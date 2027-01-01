#!/usr/bin/env python3
"""
DTC GUI — single-file tkinter tool for browsing, deleting and restoring DTCs
in EDC16C35 flash dumps.

Geometry and primitives are reused from core.py by import (never
restated). Deletion semantics (user-confirmed, see AGENTS.md):

  dense delete = clear the status byte only (2-byte code intact; hides the
                 4 group siblings sharing that status byte). Reversible.
  main delete  = zero the 2-byte code at every occurrence. Reversible.

Task 1 delivers the pure core below ('# CORE'): importable, headless, no Tk
at import time. Task 2 appends the tkinter layer ('# GUI').
"""

import csv
import io
import json
import os
import re
import sys
from dataclasses import dataclass, field

# Make `import core` work no matter the cwd (tests load this module
# via importlib from an arbitrary cwd; direct runs likewise).
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from core import (CODE_HI, CODE_LO, CODE_RE, MAIN_HI, MAIN_LO, STAT_HI,
                  STAT_LO, delete, group_codes, scan, status_for, u16,
                  CHECKSUM_WARNING, save_guard, looks_like_edc16)

HERE = os.path.dirname(os.path.abspath(__file__))

# Hard rule (AGENTS.md): this tool never recomputes checksums. The banner is
# shown at all times; saving flags the output as checksum-stale.
NAMES_CSV = os.path.join(HERE, "dtc_names.csv")
DENSE_LIST = os.path.join(HERE, "dense_cluster_dtc_list.txt")
STOCK_BIN = os.path.join(HERE, "stock.bin")


# CORE

_NAMES = None


def load_names():
    """dtc_names.csv (code,name,source) is the single name source.
    Loaded once; quoted CSV fields tolerated; unnamed = blank."""
    global _NAMES
    if _NAMES is None:
        _NAMES = {}
        with open(NAMES_CSV, newline="") as f:
            for row in csv.DictReader(f):
                code = (row.get("code") or "").strip().upper()
                if code:
                    _NAMES[code] = (row.get("name") or "").strip()
    return _NAMES


@dataclass
class Row:
    code: str              # 4-hex-digit string
    off: int               # first code offset
    status_off: int | None  # dense status byte offset, None for main rows
    name: str              # may be ""
    disabled: bool         # semantic anchor for tests/report semantics;
                           # mirrors CLI no-op rules (nit 13 — kept, documented)
    kind: str              # "main" | "dense"
    offs: list = field(default_factory=list)  # every occurrence (main codes may repeat)
    group_head: str = ""   # dense only: first nonzero code of the status-byte
                           # group ("----" if the whole group is zero)
    band: int = 0          # 0/1 alternating band per panel order: dense flips
                           # per visible group (48 of 282 status bytes have no
                           # listed codes, so absolute parity would collide),
                           # main flips per row


def build_main_rows(data):
    """One row per nonzero main P-code (region has 64 unique codes).
    Main rows carry no status byte; disabled is False (nonzero by
    construction — a zeroed code would show up only after toggling)."""
    names = load_names()
    _, main = scan(data)
    rows = []
    for value, offs in main.items():
        code = f"{value:04X}"
        rows.append(Row(code=code, off=offs[0], status_off=None,
                        name=names.get(code, ""), disabled=False,
                        kind="main", offs=list(offs)))
    rows.sort(key=lambda r: r.off)
    for i, r in enumerate(rows):   # alternating blue bands, per panel order
        r.band = i % 2
    return rows


def build_dense_rows(data):
    """Exactly 934 rows — one per DTC in dense_cluster_dtc_list.txt (the
    934-code basis, NOT all 1128 dense slots). disabled = status byte == 0."""
    names = load_names()
    rows = []
    last_st, seq = None, -1
    for off, code in _dense_list_codes():
        st = status_for(off)
        if st != last_st:      # new visible group -> flip the band
            seq += 1
            last_st = st
        grp = [v for v in group_codes(data, off) if v]
        rows.append(Row(code=code, off=off, status_off=st,
                        name=names.get(code, ""), disabled=(data[st] == 0),
                        kind="dense", band=seq % 2,
                        group_head=f"{grp[0]:04X}" if grp else "----"))
    return rows


def _dense_list_codes():
    """(offset, code) pairs from dense_cluster_dtc_list.txt — 934 entries.
    Parsed from the END of each line: `name  0xOFF  CODE signal|electrical`
    (the name may be absent; section headers and prose lines never match)."""
    out = []
    with open(DENSE_LIST) as f:
        for line in f:
            t = line.split()
            if (len(t) >= 3 and t[-1] in ("signal", "electrical")
                    and re.fullmatch(r"[0-9A-F]{4}", t[-2])
                    and t[-3].startswith("0x")):
                out.append((int(t[-3], 16), t[-2].upper()))
    if len(out) != 934:
        raise RuntimeError(f"dense_cluster_dtc_list.txt has {len(out)} entries, "
                           f"expected 934 — file may be corrupted")
    return out


def main_row_tags(row, work):
    """Treeview tags for one main row: pink 'dis' when every occurrence of
    the code is zeroed (disabled), else the alternating blue band 'm0'/'m1'
    (user-requested 2026-12-28, mirroring the dense green bands)."""
    if all(work[o] == 0 and work[o + 1] == 0 for o in row.offs):
        return ("dis",)
    return ("m0",) if row.band == 0 else ("m1",)


def dense_row_tags(row, work):
    """Treeview tags for one dense row: disabled (status byte cleared) rows
    get the alternating pink band 'd0'/'d1', enabled rows the alternating
    green band 'g0'/'g1' — both from the row's panel-order band, flipping at
    every visible group boundary (colors user-decided, 2026-12-25)."""
    if work[row.status_off] == 0:
        return ("d0",) if row.band == 0 else ("d1",)
    return ("g0",) if row.band == 0 else ("g1",)


def toggle_main(b, row, undo, enable):
    """Mutate bytearray b in place.
    Disable: zero every occurrence offset, remembering each old byte in
    undo keyed by offset. Enable: restore from undo. Returns True if bytes
    changed."""
    if enable:
        changed = False
        for o in row.offs:
            if o in undo:
                b[o] = undo[o]
                b[o + 1] = undo[o + 1]
                changed = True
        return changed
    changed = False
    for o in row.offs:
        if b[o] or b[o + 1]:
            undo.setdefault(o, b[o])        # keep first-seen value: safe on re-toggle
            undo.setdefault(o + 1, b[o + 1])
            b[o] = 0
            b[o + 1] = 0
            changed = True
    return changed


def toggle_dense(b, row, stock_data, undo, enable):
    """Mutate bytearray b in place.
    Disable: clear the status byte, remembering the old value in
    undo[status_off]. Enable: restore undo[status_off] if present, else
    stock_data[status_off]; if that resolves to 0, change nothing and return
    False — 'stock has no value', never invented. Returns True when the
    status byte ends up set to a nonzero value."""
    st = row.status_off
    if not enable:
        if b[st] == 0:
            return False
        undo.setdefault(st, b[st])
        b[st] = 0
        return True
    old = undo.get(st, stock_data[st])
    if old == 0:
        return False  # nothing to restore — report "stock has no value"
    b[st] = old
    return True


def context_offset_text(row):
    """Offsets for the clipboard: main rows list EVERY occurrence; dense rows
    list the code offset and its status-byte offset."""
    if row.kind == "main":
        return " ".join(f"0x{o:05X}" for o in row.offs)
    return f"0x{row.off:05X} 0x{row.status_off:05X}"


def restore_all(b, undo):
    """Restore every undo entry in place; returns the count restored.
    Caller clears undo afterwards. Idempotent: enabling keeps the undo
    entry, so restoring twice lands on the same original bytes."""
    for o, v in undo.items():
        b[o] = v
    return len(undo)


@dataclass
class Diff:
    kind: str  # "code" | "status"
    off: int
    old: int
    new: int
    name: str


def compare_bins(a, b):
    """Diff every DTC-region byte: main codes (step 2), dense codes
    (step 2), dense status (step 1). old from a, new from b. Names from
    dtc_names.csv (status diffs named by their group's first code in a)."""
    names = load_names()
    diffs = []
    for lo, hi, step, kind in ((MAIN_LO, MAIN_HI, 2, "code"),
                               (CODE_LO, CODE_HI, 2, "code"),
                               (STAT_LO, STAT_HI, 1, "status")):
        for o in range(lo, hi, step):
            if kind == "code":
                va, vb = u16(a, o), u16(b, o)
                if va == vb:
                    continue
                name = _name_for(names, va or vb)
            else:
                va, vb = a[o], b[o]
                if va == vb:
                    continue
                name = _name_for(names, u16(a, CODE_LO + (o - STAT_LO) * 8))
            diffs.append(Diff(kind, o, va, vb, name))
    return diffs


def classify_diff(d):
    """Display category for a diff: status byte, main-region code or
    dense-region code (extracted from run_compare's inline logic)."""
    if d.kind == "status":
        return "status"
    return "main-code" if MAIN_LO <= d.off < MAIN_HI else "dense-code"


def format_table_csv(headers, rows):
    """Headers + rows -> CSV text (\\n line endings, quoting per csv rules)."""
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(headers)
    w.writerows(rows)
    return buf.getvalue()


def status_view_rows(data):
    """Read-only view of the dense status region: one row per status byte —
    (offset, value, the 4 group code values sharing it)."""
    rows = []
    for i, off in enumerate(range(STAT_LO, STAT_HI)):
        base = CODE_LO + i * 8  # first code offset of this byte's 4-slot group
        rows.append((off, data[off], tuple(group_codes(data, base))))
    return rows


def non_dtc_slots(data):
    """(offset, value) for dense slots NOT in the 934-code list — 194 in
    stock (1128 slots - 934 listed). Read-only view material (audit C10)."""
    listed = {off for off, _ in _dense_list_codes()}
    return [(o, u16(data, o)) for o in range(CODE_LO, CODE_HI, 2)
            if o not in listed]


def notes_path(p):
    """Sidecar path for per-code notes: <binfile>.notes.json beside the bin."""
    return p + ".notes.json"


def load_notes(p):
    """Notes dict; missing or corrupt sidecar -> {} (never blocks opening)."""
    try:
        with open(p, "r", encoding="utf-8") as f:
            notes = json.load(f)
        return notes if isinstance(notes, dict) else {}
    except (OSError, ValueError):
        return {}


def save_notes(p, notes):
    """Write the sidecar (sorted keys, indent 2) for human diffing."""
    with open(p, "w", encoding="utf-8") as f:
        json.dump(notes, f, sort_keys=True, indent=2)


def _name_for(names, code_value):
    return names.get(f"{code_value:04X}", "") if code_value else ""


def save_guard(in_path, out_path):
    """False if out resolves to the input path, or to stock.bin (always
    refused); True otherwise. The GUI only ever saves to a NEW file."""
    out = os.path.realpath(out_path)
    if out == os.path.realpath(in_path):
        return False
    if out == os.path.realpath(STOCK_BIN):
        return False
    return True


def looks_like_edc16(data):
    """True if the main and dense code regions hold plausible nonzero codes.
    Catches empty/corrupt files that pass the size gate; a random file of the
    right size cannot be ruled out without EDC16 signatures."""
    main_hits = sum(1 for o in range(MAIN_LO, MAIN_HI, 2) if u16(data, o))
    dense_hits = sum(1 for o in range(CODE_LO, CODE_HI, 2) if u16(data, o))
    return main_hits > 0 and dense_hits > 0


def search_match(code, query, name=""):
    """True if the row matches the search query: empty (or whitespace-only)
    query matches everything; '0x'/'0X' prefix tolerated; case-insensitive;
    prefix match on the hex code OR substring match on the descriptive name."""
    q = query.strip().lower().removeprefix("0x")
    if not q:
        return True
    return code.lower().startswith(q) or q in name.lower()


# Settings remembered between runs: a tiny JSON file beside the script (OBD
# data-reader precedent). Lenient on read — a missing or corrupt file falls
# back to defaults, never fatal; atomic on write (tmp + os.replace).
SETTINGS_PATH = os.path.join(HERE, "settings.json")


def load_settings(path=SETTINGS_PATH):
    """Settings dict; missing/corrupt file or malformed values -> defaults."""
    try:
        with open(path, encoding="utf-8") as f:
            data = json.load(f)
    except (OSError, ValueError):
        return {"dark_mode": False}
    if not isinstance(data, dict):
        return {"dark_mode": False}
    return {"dark_mode": data.get("dark_mode") is True}


def save_settings(settings, path=SETTINGS_PATH):
    """Atomic JSON write; a failed write leaves no stale temp file behind."""
    tmp = path + ".tmp"
    try:
        with open(tmp, "w", encoding="utf-8") as f:
            json.dump(settings, f, indent=2)
            f.write("\n")
        os.replace(tmp, path)
    except OSError:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise


# Row-band tag backgrounds, light and dark. Tag NAMES are stable across modes
# (pure tag functions never change); only the colors swap.
# Light: alternating blue bands for MAIN rows (user-requested 2026-12-28),
# greens for enabled dense bands, pinks for disabled — same semantics as dark.
TAG_BG_LIGHT = {"m0": "#e8eef7", "m1": "#d8e2f0",
                "g0": "#eaf3ea", "g1": "#d8e6d8",
                "d0": "#f5d8e2", "d1": "#e3c8d4", "dis": "#f5d8e2"}
# Dark: blue-gray main accent bands, dark greens for enabled dense bands, dark
# pinks for disabled — same semantics as light.
TAG_BG_DARK = {"m0": "#2e3440", "m1": "#252b38",
               "g0": "#24352a", "g1": "#1c2a21",
               "d0": "#46283a", "d1": "#371f2d", "dis": "#46283a"}


def tag_backgrounds(dark):
    """Copy of the tag -> background map for the requested mode."""
    return dict(TAG_BG_DARK if dark else TAG_BG_LIGHT)


# Dark theme (OBD data-reader precedent): ttk's clam honours colour overrides
# on every platform, so the dark theme layers over clam. Light mode keeps the
# base theme untouched (user decision: light mode frozen).
_DARK_THEME = "dtc_dark"
_BG = "#2b2b2b"
_FIELD = "#3c3c3c"
_FG = "#e6e6e6"
_HOVER = "#4a4a4a"
_SELECT = "#4a6fa5"

_DARK_STYLE = {
    ".": {"background": _BG, "foreground": _FG, "fieldbackground": _FIELD,
          "troughcolor": _FIELD, "selectbackground": _SELECT,
          "selectforeground": "#ffffff", "insertcolor": _FG,
          "bordercolor": "#555555", "lightcolor": _FIELD, "darkcolor": _BG,
          "arrowcolor": _FG},
    "TButton": {"background": _FIELD, "foreground": _FG},
    "TCheckbutton": {"background": _BG, "foreground": _FG,
                     "indicatorbackground": _FIELD},
    "TScrollbar": {"background": _FIELD, "troughcolor": _BG},
    "Treeview": {"background": "#333333", "fieldbackground": "#333333",
                 "foreground": _FG},
    "Treeview.Heading": {"background": _FIELD, "foreground": _FG},
}
_DARK_MAPS = {
    "TButton": {"background": [("active", _HOVER), ("pressed", "#2e2e2e")],
                "foreground": [("disabled", "#777777")]},
    "TCheckbutton": {"background": [("active", _BG)],
                     "indicatorbackground": [("selected", _SELECT)]},
    "Treeview": {"background": [("selected", _SELECT)],
                 "foreground": [("selected", "#ffffff")]},
}
_SIZED_STYLES = ("TButton", "TCheckbutton", "TEntry", "TLabel", "TScrollbar")
_SIZE_OPTIONS = ("font", "padding", "borderwidth", "width", "anchor")


def _dark_theme_settings(style):
    """Clam-based dark settings, preserving each style's size options
    (OBD-reader precedent); the caller's theme is restored afterwards."""
    saved = style.theme_use()
    style.theme_use("clam")
    settings = {}
    for name in set(_SIZED_STYLES) | _DARK_STYLE.keys() | _DARK_MAPS.keys():
        configure = {option: style.lookup(name, option) for option in _SIZE_OPTIONS}
        configure = {option: value for option, value in configure.items() if value}
        configure.update(_DARK_STYLE.get(name, {}))
        entry = {}
        if configure:
            entry["configure"] = configure
        if name in _DARK_MAPS:
            entry["map"] = _DARK_MAPS[name]
        settings[name] = entry
    style.theme_use(saved)
    return settings


# GUI

# tkinter is imported here: a plain module import needs no display and opens
# no window (the headless `import dtc_gui` check relies on that). The core
# above stays pure — no Tk objects exist outside main()/App.
import hashlib
import tkinter as tk
from tkinter import filedialog, messagebox, simpledialog, ttk

# AGENTS.md hard rule: stock.bin and the three reference bins are baselines —
# never a SAVE target. save_guard() refuses the input path and stock.bin; the
# GUI additionally refuses these three here. Inputs open read-only, and the
# tool only ever writes to a NEW user-chosen file — never to any input, under
# any code path.
REF_BINS = ("bin/stage1-DPF-EGR-4159-YK10KMXremap.bin",
            "bin/SVEDIT_DPF_OFF_EGR_OFF_Reworkfile.bin",
            "bin/stage1--YK10KMXorig.bin")


class App:
    """Thin wiring over the pure core: owns the Tk widgets, the working
    bytearray, the session undo dict, and the status bar. All byte logic
    lives in CORE."""

    def __init__(self, root):
        self.root = root
        root.title("DTC GUI — EDC16C35 DTCs")
        self.data = None        # raw bytes of the opened file (never written)
        self.work = None        # bytearray working copy
        self.undo = {}          # byte offset -> old byte (session undo)
        self.stock = None       # stock.bin bytes; loaded once, enable fallback
        self.in_path = None
        self.notes = {}        # per-code notes from the .notes.json sidecar
        self.cmp_refs = []     # list of (path, data) — every compare baseline
        self.cmp_sections = [] # one dict per ref: path/frame/tree/rows
        self.cmp_rows = []     # displayed compare rows (reference basename first)
        self.rows = {"main": [], "dense": []}
        self.active = "main"    # table Disable/Enable act on (follows focus)
        # State filter: "all" | "enabled" | "disabled"
        self.state_filter = tk.StringVar(value="all")
        # Dark mode (OBD-reader precedent): base theme remembered so light mode
        # returns to it untouched; the setting persists in settings.json.
        self._base_theme = ttk.Style(self.root).theme_use()
        self._dark_var = tk.BooleanVar(value=load_settings()["dark_mode"])

        top = ttk.Frame(root, padding=4)
        top.pack(side="top", fill="x")
        # Brand the window's top-left with the app icon. The title bar itself is
        # controlled by the window manager, so the icon is embedded in the toolbar.
        try:
            self._toolbar_icon = tk.PhotoImage(file=_APP_ICON_SMALL)
        except tk.TclError:
            self._toolbar_icon = None
        if self._toolbar_icon is not None:
            ttk.Label(top, image=self._toolbar_icon).pack(side="left", padx=(0, 8))
        ttk.Button(top, text="Open…", command=self.open_file).pack(side="left")
        self.path_var = tk.StringVar(value="no file open")
        ttk.Label(top, textvariable=self.path_var).pack(side="left", padx=8)
        self.search_var = tk.StringVar()
        self.search = ttk.Entry(top, textvariable=self.search_var, width=10)
        self.search.pack(side="left")
        self.search.bind("<KeyRelease>", self._on_search)
        self.search.bind("<Return>", self._search_jump)
        # State filter radio buttons
        filter_frame = ttk.Frame(top)
        filter_frame.pack(side="left", padx=8)
        ttk.Label(filter_frame, text="Filter:").pack(side="left")
        for val, label in (("all", "All"), ("enabled", "Enabled"), ("disabled", "Disabled")):
            ttk.Radiobutton(filter_frame, text=label, value=val,
                            variable=self.state_filter,
                            command=lambda: self._fill(self.search_var.get())).pack(side="left", padx=2)
        # keyboard shortcuts: Ctrl+F focuses search, Ctrl+D Disable, Ctrl+E Enable,
        # Ctrl+Z Undo all, Delete on a tree disables its selected rows.
        self.root.bind("<Control-f>", lambda e: self._focus_search())
        self.root.bind("<Control-d>", lambda e: self.disable())
        self.root.bind("<Control-e>", lambda e: self.enable())
        self.root.bind("<Control-z>", lambda e: self._undo_all())
        ttk.Button(top, text="Status view", command=self._toggle_status_view).pack(side="left", padx=4)
        ttk.Button(top, text="Non-DTC view", command=self._toggle_nondtc_view).pack(side="left", padx=4)
        ttk.Checkbutton(top, text="Dark mode", variable=self._dark_var,
                        command=self._on_dark_mode).pack(side="left", padx=4)
        ttk.Button(top, text="Compare with…", command=self.pick_compare).pack(side="right")
        ttk.Button(top, text="Export compare…", command=self._export_compare).pack(side="right")
        ttk.Button(top, text="Compare", command=self.run_compare).pack(side="right")
        self.cmp_var = tk.StringVar(value="")
        ttk.Label(top, textvariable=self.cmp_var).pack(side="right", padx=8)

        center = ttk.Frame(root, padding=4)
        center.pack(side="top", fill="both", expand=True)
        self.main_tree = self._make_table(
            center, "MAIN P-codes (no status bytes)",
            ("state", "code", "offset", "name"), (44, 64, 84, 320))
        self.dense_tree = self._make_table(
            center, "DENSE chassis (934 codes)",
            ("state", "code", "group", "offset", "status", "name"),
            (44, 64, 64, 84, 64, 320))
        # main rows: alternating blue bands per panel order (user-requested);
        # pink for disabled (zeroed) rows. Dense rows carry band tags instead.
        self.main_tree.tag_configure("m0", background="#e8eef7")
        self.main_tree.tag_configure("m1", background="#d8e2f0")
        self.main_tree.tag_configure("dis", background="#f5d8e2")
        # alternating bands mark 4-slot group boundaries (user-decided);
        # dense rows carry a band tag instead of a plain row tag.
        self.dense_tree.tag_configure("g0", background="#eaf3ea")
        self.dense_tree.tag_configure("g1", background="#d8e6d8")
        # cleared status byte = disabled rows: two pink shades alternating
        # per visible group, mirroring the green bands (user-decided)
        self.dense_tree.tag_configure("d0", background="#f5d8e2")
        self.dense_tree.tag_configure("d1", background="#e3c8d4")
        if self._dark_var.get():  # persisted dark mode applies at startup
            self._apply_dark(True)
        # right-click opens the row context menu (disable/enable/restore/copy)
        self.main_tree.bind("<Button-3>", lambda e: self._context_menu("main", e))
        self.dense_tree.bind("<Button-3>", lambda e: self._context_menu("dense", e))
        # Delete key = Disable on the focused table's selection
        self.main_tree.bind("<Delete>", lambda e: self.disable())
        self.dense_tree.bind("<Delete>", lambda e: self.disable())

        # Compare sections are built per reference in run_compare (stacked
        # above self.bottom); no pre-built single compare table.

        # side="bottom" stacks upward: status bar first => very bottom.
        self.status_var = tk.StringVar(value="open a bin to begin")
        ttk.Label(root, textvariable=self.status_var, relief="sunken",
                  anchor="w", padding=2).pack(side="bottom", fill="x")
        self.bottom = ttk.Frame(root, padding=4)
        self.bottom.pack(side="bottom", fill="x")
        # persistent checksum warning, stacked directly above the button row
        self.checksum_label = ttk.Label(root, text=CHECKSUM_WARNING,
                                        foreground="#b00000", padding=2)
        self.checksum_label.pack(side="bottom", fill="x")
        ttk.Button(self.bottom, text="Disable", command=self.disable).pack(side="left")
        ttk.Button(self.bottom, text="Enable", command=self.enable).pack(side="left", padx=4)
        ttk.Button(self.bottom, text="Restore from stock",
                   command=self.restore_stock).pack(side="left", padx=4)
        ttk.Button(self.bottom, text="Undo all", command=self._undo_all).pack(side="left", padx=4)
        ttk.Button(self.bottom, text="Clear compares",
                   command=self._reset_compare).pack(side="left", padx=4)
        ttk.Button(self.bottom, text="Export CSV…", command=self._export_csv).pack(side="left", padx=4)
        ttk.Button(self.bottom, text="Save as…", command=self.save).pack(side="right")

    def _on_dark_mode(self):
        """Toolbar toggle: recolor + theme + persist (settings.json)."""
        dark = self._dark_var.get()
        self._apply_dark(dark)
        save_settings({"dark_mode": dark}, SETTINGS_PATH)

    def _apply_dark(self, dark):
        """Dark layers a dark theme over clam; light returns to the base theme
        untouched (user decision: light mode frozen). Band tags recolor from
        tag_backgrounds(); tag NAMES never change, so rows keep their tags."""
        style = ttk.Style(self.root)
        if dark:
            if _DARK_THEME not in style.theme_names():
                style.theme_create(_DARK_THEME, parent="clam",
                                   settings=_dark_theme_settings(style))
            style.theme_use(_DARK_THEME)
        else:
            style.theme_use(self._base_theme)
        bg = tag_backgrounds(dark)
        for tag in ("m0", "m1", "dis"):
            self.main_tree.tag_configure(tag, background=bg[tag])
        for tag in ("g0", "g1", "d0", "d1"):
            self.dense_tree.tag_configure(tag, background=bg[tag])

    def _make_table(self, parent, title, columns, widths, wire=True):
        frame = ttk.LabelFrame(parent, text=title, padding=2)
        tree = ttk.Treeview(frame, columns=columns, show="headings",
                            selectmode="extended")
        for c, w in zip(columns, widths):
            tree.heading(c, text=c, command=lambda col=c: self._sort_column(tree, col))
            tree.column(c, width=w, stretch=(c == "name"))
        vsb = ttk.Scrollbar(frame, orient="vertical", command=tree.yview)
        tree.configure(yscrollcommand=vsb.set)
        tree.pack(side="left", fill="both", expand=True)
        vsb.pack(side="right", fill="y")
        if wire:
            tree.bind("<<TreeviewSelect>>", self._on_select)
            tree.bind("<FocusIn>", self._on_focus)
        frame.pack(side="left", fill="both", expand=True, padx=4)
        return tree

    def _sort_column(self, tree, col, descending=None):
        """Sort tree by column `col`. Toggles direction if called repeatedly."""
        # Get current sort state for this column
        current_desc = tree._sort_state.get(col, False) if hasattr(tree, '_sort_state') else False
        if descending is None:
            descending = not current_desc
        if not hasattr(tree, '_sort_state'):
            tree._sort_state = {}
        tree._sort_state[col] = descending

        # Extract data for sorting
        items = [(tree.set(iid, col), iid) for iid in tree.get_children()]
        
        # Special handling for numeric columns
        if col in ("code", "offset", "status", "group"):
            def key_func(x):
                try:
                    return int(x[0], 16) if col == "code" else int(x[0])
                except ValueError:
                    return 0
            items.sort(key=key_func, reverse=descending)
        elif col == "name":
            # Empty names at bottom regardless of sort direction
            items.sort(key=lambda x: (x[0] == "", x[0].lower()))
            if descending:
                # Reverse only the non-empty items, keep empty at bottom
                non_empty = [item for item in items if item[0]]
                empty = [item for item in items if not item[0]]
                items = non_empty[::-1] + empty
        else:
            items.sort(key=lambda x: x[0].lower(), reverse=descending)
        
        # Reorder items
        for index, (_, iid) in enumerate(items):
            tree.move(iid, "", index)

    # -- events ---------------------------------------------------------

    def _on_focus(self, event):
        self.active = "main" if event.widget is self.main_tree else "dense"

    def _on_select(self, event):
        kind = "main" if event.widget is self.main_tree else "dense"
        sel = event.widget.selection()
        if not sel or not self.work:
            return
        row = self.rows[kind][int(sel[0])]
        info = self._sel_info(kind, row)
        if len(sel) > 1:
            info = f"{len(sel)} selected — {info}"
        self.status_var.set(info)

    def _sel_info(self, kind, row):
        """Status-bar selection info: hex offsets, code/status bytes, name,
        group members (dense), pending-undo count."""
        name = f" | {row.name}" if row.name else ""
        if kind == "main":
            offs = " ".join(f"0x{o:05X}" for o in row.offs)
            return (f"P{row.code} @ {offs} | bytes {self.work[row.off]:02X} "
                    f"{self.work[row.off + 1]:02X}{name} | undo {len(self.undo)}")
        st = row.status_off
        grp = " ".join(f"{v:04X}" for v in group_codes(self.work, row.off))
        return (f"{row.code} @ 0x{row.off:05X} | status 0x{st:05X} = "
                f"0x{self.work[st]:02X} | group {grp}{name} | undo {len(self.undo)}")

    def _on_search(self, event=None):
        """Live-filter both panels by code prefix or name substring; counts."""
        if not self.rows["main"] and not self.rows["dense"]:
            return  # nothing loaded yet
        q = self.search_var.get()
        self._fill(q)
        m = len(self.main_tree.get_children())
        d = len(self.dense_tree.get_children())
        if q.strip():
            self.status_var.set(
                f"search {q.strip()!r}: {m + d} match(es) — main {m}, dense {d}")
        else:
            self.status_var.set("search cleared — all rows shown")

    def _search_jump(self, event=None):
        """Enter: select + scroll to the first match (dense panel first,
        then main). No-op on an empty query."""
        q = self.search_var.get()
        if not self.work or not q.strip():
            return
        for kind, tree in (("dense", self.dense_tree), ("main", self.main_tree)):
            for iid in tree.get_children():  # filtered view: visible rows only
                row = self.rows[kind][int(iid)]
                if search_match(row.code, q, row.name):
                    self.active = kind
                    tree.selection_set(iid)
                    tree.focus(iid)
                    tree.see(iid)
                    return
        self.status_var.set(f"no match for {q.strip()!r}")

    # -- open / load ------------------------------------------------------

    def open_file(self):
        path = filedialog.askopenfilename(
            title="Open flash dump (read-only)",
            filetypes=[("Binary", "*.bin"), ("All files", "*")])
        if path:
            self._load(path)

    def _load(self, path):
        try:
            with open(path, "rb") as f:
                data = f.read()  # read-only: inputs are never written
        except OSError as e:  # review #6: friendly, no half-loaded session
            messagebox.showerror("Cannot open", f"Cannot read {path}: {e}")
            return
        if len(data) < STAT_HI:  # too small for the DTC regions: refuse before
            messagebox.showerror(  # touching state — no half-loaded session
                "Bad file",
                f"{os.path.basename(path)} is smaller than the DTC regions "
                f"({len(data)} < {STAT_HI} bytes) — not a valid flash dump.")
            return
        if not looks_like_edc16(data):
            messagebox.showerror(
                "Bad file",
                f"{os.path.basename(path)} has no codes in the DTC regions — "
                "not a valid EDC16 dump.")
            return
        if self.stock is None:  # loaded once; dense enable fallback
            try:
                with open(STOCK_BIN, "rb") as f:
                    self.stock = f.read()
            except OSError as e:
                messagebox.showerror(
                    "stock.bin unavailable",
                    f"Cannot load stock.bin ({e}) — dense enable/restore "
                    "needs it as the fallback source.")
                return
        self.data, self.work = data, bytearray(data)
        self.undo = {}
        self.in_path = path
        self.notes = load_notes(notes_path(path))  # sidecar; corrupt -> {}
        self.rows["main"] = build_main_rows(data)
        self.rows["dense"] = build_dense_rows(data)
        self.search_var.set("")  # fresh session: no stale filter
        self._fill()
        self._reset_compare()
        self.path_var.set(os.path.basename(path))
        self.status_var.set(
            f"opened {path}: {len(self.rows['main'])} main codes, "
            f"{len(self.rows['dense'])} dense rows")

    def _fill(self, query=""):
        """(Re)build both panels; with a query, insert only matching rows —
        iid stays the original row index so selection/toggle mapping holds.
        A dense match also shows its whole group (siblings share the status
        byte); dense rows carry an alternating band tag per group.
        State filter ("all"/"enabled"/"disabled") further restricts visible rows."""
        q = query.strip()
        state_filter = self.state_filter.get()
        grp_hits = {r.status_off for r in self.rows["dense"]
                    if search_match(r.code, q, r.name)}
        for kind, tree in (("main", self.main_tree), ("dense", self.dense_tree)):
            tree.delete(*tree.get_children())
            for i, row in enumerate(self.rows[kind]):
                # Apply text search filter
                if kind == "main":
                    text_match = search_match(row.code, q, row.name)
                else:
                    text_match = (search_match(row.code, q, row.name)
                                  or row.status_off in grp_hits)
                if not text_match:
                    continue
                # Apply state filter
                if state_filter != "all":
                    if kind == "main":
                        enabled = any(self.work[o] or self.work[o + 1] for o in row.offs)
                    else:
                        enabled = bool(self.work[row.status_off])
                    if state_filter == "enabled" and not enabled:
                        continue
                    if state_filter == "disabled" and enabled:
                        continue
                if kind == "main":
                    tree.insert("", "end", iid=str(i),
                                values=self._main_vals(row),
                                tags=main_row_tags(row, self.work))
                else:
                    tree.insert("", "end", iid=str(i),
                                values=self._dense_vals(row),
                                tags=dense_row_tags(row, self.work))

    def _display_name(self, row):
        """Name plus any per-code session note from the sidecar."""
        note = self.notes.get(row.code, "")
        return row.name + (" — " + note if note else "")

    def _main_vals(self, row):
        on = any(self.work[o] or self.work[o + 1] for o in row.offs)
        return ("✓" if on else "✗", row.code, f"0x{row.off:05X}",
                self._display_name(row))

    def _dense_vals(self, row):
        st = row.status_off
        return ("✓" if self.work[st] else "✗", row.code, row.group_head,
                f"0x{row.off:05X}", f"0x{self.work[st]:02X}",
                self._display_name(row))

    def _refresh(self, rows):
        for kind, row, iid in rows:
            tree = self.main_tree if kind == "main" else self.dense_tree
            vals = self._main_vals(row) if kind == "main" else self._dense_vals(row)
            if kind == "dense":
                # tags too: a toggle must recolor the row live (pink <-> band)
                tree.item(iid, values=vals, tags=dense_row_tags(row, self.work))
            else:
                # main rows recolor live too: pink when zeroed, else blue band
                tree.item(iid, values=vals, tags=main_row_tags(row, self.work))

    def _refresh_all(self, rows):
        """Refresh the selected rows AND every visible dense row sharing
        their status byte — group siblings must never show stale values."""
        st_hit = {row.status_off for kind, row, _ in rows if kind == "dense"}
        todo = list(rows)
        seen = {(kind, iid) for kind, _, iid in rows}
        if st_hit:
            for iid in self.dense_tree.get_children():
                row = self.rows["dense"][int(iid)]
                if row.status_off in st_hit and ("dense", iid) not in seen:
                    todo.append(("dense", row, iid))
        self._refresh(todo)

    def _group_note(self, row, verb):
        grp = "/".join(f"{v:04X}" for v in group_codes(self.work, row.off))
        return (f"{row.code} → group {grp} {verb} "
                f"(status 0x{row.status_off:05X})")

    # -- toggles ----------------------------------------------------------

    def _selected_rows(self):
        """Selected rows from whichever table HAS a selection; when both do,
        prefer the focused one (self.active). Buttons act where the rows are,
        not wherever focus happens to sit."""
        if not self.work:
            return []
        order = (self.active, "dense" if self.active == "main" else "main")
        for kind in order:
            tree = self.main_tree if kind == "main" else self.dense_tree
            sel = tree.selection()
            if sel:
                return [(kind, self.rows[kind][int(i)], i) for i in sel]
        return []

    def disable(self):
        if not self.work:
            self.status_var.set("open a file first")
            return
        rows = self._selected_rows()
        changed = 0
        notes = []
        for kind, row, _ in rows:
            if kind == "dense":
                if toggle_dense(self.work, row, self.stock, self.undo, False):
                    changed += 1
                    notes.append(self._group_note(row, "hidden"))
            else:
                changed += toggle_main(self.work, row, self.undo, False)
        self._refresh_all(rows)
        base = f"disable: {changed} of {len(rows)} row(s) changed"
        if notes:
            base += " — " + "; ".join(notes)
        self.status_var.set(f"{base}; undo {len(self.undo)}")

    def enable(self):
        if not self.work:
            self.status_var.set("open a file first")
            return
        rows = self._selected_rows()
        fails = []
        notes = []
        for kind, row, _ in rows:
            if kind == "dense":
                # False <=> resolved value (undo else stock) is 0: never invented.
                if toggle_dense(self.work, row, self.stock, self.undo, True):
                    notes.append(self._group_note(row, "restored"))
                else:
                    fails.append("dense re-enable needs a session undo or a "
                                 "nonzero stock byte")
            else:
                if not toggle_main(self.work, row, self.undo, True):
                    fails.append("main enable cannot restore without a "
                                 "session undo value")
        self._refresh_all(rows)
        base = (f"enable: {len(notes)} restored, {len(fails)} not possible; "
                f"undo {len(self.undo)}")
        if notes:
            base += " — " + "; ".join(notes)
        if fails:
            base += f" | {fails[0]}"
            if len(fails) > 1:
                base += f" (+{len(fails) - 1} more)"
        self.status_var.set(base)

    def restore_stock(self):
        """Dense: apply the stock status byte. Main: stock.bin carries no
        per-row metadata, so 'restore' copies the stock's 2 bytes at the
        SAME offsets when nonzero (brief-mandated); if the loaded bin differs
        from stock there, this is not a true original-value restore.
        Unavailable when stock is zero there. Session undo entries are KEPT,
        so Undo all still recovers the original bytes (which may differ from
        stock) — review #5: the old code popped them and destroyed the only
        copy of the original."""
        if not self.work:
            self.status_var.set("open a file first")
            return
        rows = self._selected_rows()
        fails = []
        notes = []
        for kind, row, _ in rows:
            if kind == "dense":
                st = row.status_off
                sv = self.stock[st]
                if sv:
                    # Direct write, NOT toggle_dense(..., True): enable
                    # prefers the undo value, restore-stock must prefer the
                    # stock byte. The undo entry stays for Undo all.
                    self.work[st] = sv
                    notes.append(self._group_note(row, "restored from stock"))
                else:
                    fails.append("stock has no value — dense restore unavailable")
            else:
                hit = False
                for o in row.offs:
                    v = u16(self.stock, o)
                    if v:
                        self.work[o] = v >> 8
                        self.work[o + 1] = v & 0xFF
                        hit = True
                if not hit:
                    fails.append("stock has no value at these offsets — main "
                                 "restore unavailable")
        self._refresh_all(rows)
        base = (f"restore from stock: {len(notes)} restored, "
                f"{len(fails)} not possible; undo {len(self.undo)}")
        if notes:
            base += " — " + "; ".join(notes)
        if fails:
            base += f" | {fails[0]}"
            if len(fails) > 1:
                base += f" (+{len(fails) - 1} more)"
        self.status_var.set(base)

    def _undo_all(self):
        """Revert every session change at once (undo dict -> working bytes)."""
        if not self.work:
            self.status_var.set("open a file first")
            return
        if not self.undo:
            self.status_var.set("nothing to undo")
            return
        n = restore_all(self.work, self.undo)
        self.undo = {}
        self._fill(self.search_var.get())  # keep the active filter (nit 15)
        self.status_var.set(f"undo all: {n} byte(s) restored")

    def _export_csv(self):
        """Export currently visible rows from both panels to a CSV file."""
        if not self.work:
            self.status_var.set("open a file first")
            return
        path = filedialog.asksaveasfilename(
            title="Export visible rows to CSV",
            defaultextension=".csv",
            filetypes=[("CSV", "*.csv"), ("All files", "*")])
        if not path:
            return
        rows = []
        # Main panel: state, code, offset, name
        for iid in self.main_tree.get_children():
            vals = self.main_tree.item(iid, "values")
            rows.append(vals)
        # Dense panel: state, code, group, offset, status, name
        for iid in self.dense_tree.get_children():
            vals = self.dense_tree.item(iid, "values")
            rows.append(vals)
        if not rows:
            self.status_var.set("no rows to export")
            return
        # Headers covering both panels (dense has more columns; main rows get empty padding)
        main_headers = ("state", "code", "offset", "name")
        dense_headers = ("state", "code", "group", "offset", "status", "name")
        # Pad main rows to dense width for a single CSV
        padded_rows = []
        for iid in self.main_tree.get_children():
            vals = list(self.main_tree.item(iid, "values"))
            vals += ["", ""]  # pad group, status
            padded_rows.append(vals)
        for iid in self.dense_tree.get_children():
            padded_rows.append(list(self.dense_tree.item(iid, "values")))
        csv_text = format_table_csv(dense_headers, padded_rows)
        try:
            with open(path, "w", encoding="utf-8") as f:
                f.write(csv_text)
            self.status_var.set(f"exported {len(padded_rows)} rows to {os.path.basename(path)}")
        except OSError as e:
            messagebox.showerror("Export failed", f"Cannot write {path}: {e}")

    def _context_entries(self, kind, row, iid=None):
        """Right-click menu entries for a row."""
        entries = [("Disable", self.disable)]
        if kind == "dense":
            # all 4 siblings share one status byte; the explicit entry makes
            # that group effect visible in the menu (audit C2 gap)
            entries.append(("Disable group (all 4)",
                            lambda: self._group_disable(row, iid)))
        entries += [
            ("Enable", self.enable),
            ("Restore from stock", self.restore_stock),
            ("Copy offset(s)", lambda: self._copy(context_offset_text(row))),
            ("Note…", lambda: self._note(kind, row, iid)),
        ]
        return entries

    def _group_disable(self, row, iid):
        """Clear the one status byte shared by all 4 dense siblings. The
        plain Disable does the same when one row is selected; this entry
        states the group effect. Already-hidden -> report, no double-count."""
        st = row.status_off
        if self.work[st] == 0:
            self.status_var.set("group already hidden")
            return
        toggle_dense(self.work, row, self.stock, self.undo, False)
        self._refresh_all([("dense", row, iid)])
        self.status_var.set(f"group hidden: {self._group_note(row, 'hidden')}; "
                            f"undo {len(self.undo)}")

    def _context_menu(self, kind, event):
        """Pop up the row menu; clicking an unselected row selects it first."""
        tree = self.main_tree if kind == "main" else self.dense_tree
        iid = tree.identify_row(event.y)
        if not iid:
            return
        if iid not in tree.selection():
            tree.selection_set(iid)
        self.active = kind
        row = self.rows[kind][int(iid)]
        menu = tk.Menu(self.root, tearoff=0)
        for label, cmd in self._context_entries(kind, row, iid):
            menu.add_command(label=label, command=cmd)
        menu.tk_popup(event.x_root, event.y_root)

    def _copy(self, text):
        self.root.clipboard_clear()
        self.root.clipboard_append(text)
        self.status_var.set(f"copied {text}")

    def _note(self, kind, row, iid):
        """Ask for a note on this row's code; empty text removes it. Saved to
        the sidecar immediately; the row refreshes to show the change. An
        unwritable sidecar keeps the in-memory note (review #6) and says so.
        Notes are keyed by code VALUE: a code present in both regions shares
        one note (nit 11 — changing the key would orphan existing sidecars)."""
        note = simpledialog.askstring(
            "Note", f"Note for {row.code} (empty to remove):",
            initialvalue=self.notes.get(row.code, ""))
        if note is None:  # dialog cancelled: leave the note alone
            return
        if note.strip():
            self.notes[row.code] = note
        else:
            self.notes.pop(row.code, None)
        saved = True
        try:
            save_notes(notes_path(self.in_path), self.notes)
        except OSError as e:
            saved = False
            messagebox.showerror("Note not saved",
                                 f"Sidecar write failed: {e} — the note is "
                                 "kept in this session only.")
        self._refresh([(kind, row, iid)])
        self.status_var.set(f"note for {row.code}: "
                            + (self.notes.get(row.code, "(removed)")
                               if saved else "(kept in session, not saved)"))

    def _focus_search(self):
        self.search.focus_set()

    # -- save -------------------------------------------------------------

    def save(self):
        if not self.work:
            self.status_var.set("open a file first")
            return
        stem = os.path.splitext(os.path.basename(self.in_path))[0]
        out = filedialog.asksaveasfilename(
            title="Save edited dump as…", defaultextension=".bin",
            initialfile=f"{stem}Ed.bin", filetypes=[("Binary", "*.bin")])
        if out:
            self._save(out)

    def _guard_out(self, out, what):
        """True if `out` is a safe write target; refuse with a messagebox
        otherwise. Covers input + stock (save_guard), the REF_BINS baselines,
        and every opened compare reference. normcase on both sides so Windows
        case differences cannot slip a guard (nit 14). Used by _save and
        _export_compare — the baseline rule has one door, not two."""
        if not save_guard(self.in_path, out):
            messagebox.showerror(f"{what} refused",
                                 "Target is the input file or stock.bin — "
                                 "choose a NEW file.")
            return False
        target = os.path.normcase(os.path.realpath(out))
        protected = {os.path.normcase(os.path.realpath(os.path.join(HERE, r)))
                     for r in REF_BINS}
        if target in protected:
            messagebox.showerror(f"{what} refused",
                                 "Reference bins are baselines — never a "
                                 "save/export target.")
            return False
        for ref_path, _ in self.cmp_refs:
            if target == os.path.normcase(os.path.realpath(ref_path)):
                messagebox.showerror(f"{what} refused",
                                     "Compare reference is an opened baseline "
                                     "— never a save/export target; choose a "
                                     "NEW file.")
                return False
        return True

    def _save(self, out):
        # Invariant: never write to the input file or stock.bin (save_guard)
        # nor to the reference bins (REF_BINS) nor to any opened compare
        # reference — they are baselines. One shared guard, see _guard_out.
        if not self._guard_out(out, "Save"):
            return
        with open(out, "wb") as f:
            f.write(self.work)
        # AGENTS.md hard rule: flag that checksums are NOT recomputed whenever
        # output is meant to be flashed (EDC16 checksum regions: decomp/CKSUM*).
        self.status_var.set(
            f"saved {out}  md5 {hashlib.md5(bytes(self.work)).hexdigest()}  — "
            "checksums NOT recomputed: recompute before flashing (decomp/CKSUM*)")

    # -- compare ----------------------------------------------------------

    def pick_compare(self):
        path = filedialog.askopenfilename(
            title="Compare with…",
            filetypes=[("Binary", "*.bin"), ("All files", "*")])
        if path:
            self._set_compare(path)

    def _set_compare(self, path):
        try:
            with open(path, "rb") as f:
                data = f.read()  # read-only
        except OSError as e:  # review #6: friendly, nothing half-added
            messagebox.showerror("Bad compare file", f"Cannot read {path}: {e}")
            return
        if len(data) < STAT_HI:  # same gate as open: refuse before touching state
            messagebox.showerror(
                "Bad compare file",
                f"{os.path.basename(path)} is smaller than the DTC regions "
                f"({len(data)} < {STAT_HI} bytes) — cannot compare.")
            return
        if any(os.path.realpath(p) == os.path.realpath(path)
               for p, _ in self.cmp_refs):
            self.status_var.set(f"{os.path.basename(path)} already added as a reference")
            return
        self.cmp_refs.append((path, data))
        self.cmp_var.set(f"{len(self.cmp_refs)} reference(s)")
        self.status_var.set(f"compare reference added: {os.path.basename(path)}")

    def run_compare(self):
        """Compares the ORIGINAL opened file (self.data) against each
        reference — session edits are deliberately not part of the compare
        (nit 12, documented decision: the compare answers 'how does this
        dump differ from the references', not 'what did I edit')."""
        if self.data is None or not self.cmp_refs:
            self.status_var.set("open a file AND pick a compare file first")
            return
        self._forget_sections()
        names = load_names()
        self.cmp_rows = []
        for path, ref_data in self.cmp_refs:
            diffs = compare_bins(self.data, ref_data)
            tree = self._make_table(
                self.root, f"vs {os.path.basename(path)} — {len(diffs)} diff(s)",
                ("kind", "offset", "old", "new", "name"),
                (100, 84, 64, 64, 320), wire=False)
            frame = tree.master
            rows = []
            ref = os.path.basename(path)
            for d in diffs:
                kind = classify_diff(d)
                fmt = "04X" if d.kind == "code" else "02X"
                row = (ref, kind, f"0x{d.off:05X}", f"0x{d.old:{fmt}}",
                       f"0x{d.new:{fmt}}", self._diff_name(d, names, ref_data))
                rows.append(row)
                self.cmp_rows.append(row)
                tree.insert("", "end", values=row[1:])
            # per-section Remove: drop this reference and re-run the compare
            ttk.Button(frame, text="Remove", width=8,
                       command=lambda p=path: self._remove_ref(p)).pack(
                           side="right", padx=2)
            frame.pack(side="top", fill="both", before=self.bottom)
            self.cmp_sections.append({"path": path, "frame": frame,
                                      "tree": tree, "rows": rows})
        self.status_var.set(
            f"compare vs {len(self.cmp_refs)} reference(s): "
            f"{len(self.cmp_rows)} diff(s) total")

    def _remove_ref(self, path):
        """Drop one compare reference (section Remove button) and re-run.
        Match on realpath: the Remove button carries the added path, but a
        symlink add vs real-path remove must still hit (nit 10)."""
        keep = os.path.realpath(path)
        self.cmp_refs = [(p, d) for p, d in self.cmp_refs
                         if os.path.realpath(p) != keep]
        self.cmp_var.set(f"{len(self.cmp_refs)} reference(s)"
                         if self.cmp_refs else "")
        if self.cmp_refs and self.data is not None:
            self.run_compare()
        else:
            self._forget_sections()
            self.cmp_rows = []
            self.status_var.set("all compare references removed")

    def _diff_name(self, d, names, ref_data):
        """Status diffs are named by the core from the group's first slot,
        which may be unnamed; prefer a named sibling of the group (review
        note). Blank honestly when the whole group is unnamed."""
        if d.name:
            return d.name
        if d.kind != "status":
            return ""
        base = CODE_LO + (d.off - STAT_LO) * 8
        for src in (self.data, ref_data):
            for k in range(4):
                n = names.get(f"{u16(src, base + 2 * k):04X}", "")
                if n:
                    return n
        return ""

    def _toggle_status_view(self):
        """Show/hide a read-only view of all 282 dense status bytes with
        their group codes (button: Status view)."""
        if self.data is None:
            self.status_var.set("open a file first")
            return
        if getattr(self, "status_visible", False):
            self.status_frame.pack_forget()
            self.status_visible = False
            return
        if not hasattr(self, "status_tree"):
            self.status_tree = self._make_table(
                self.root, "Dense status (read-only)",
                ("offset", "value", "group codes"), (90, 70, 300), wire=False)
            self.status_frame = self.status_tree.master
            self.status_frame.pack_forget()
        tree = self.status_tree
        tree.delete(*tree.get_children())
        # Working copy, not self.data: session edits must show (nit 12).
        for off, val, codes in status_view_rows(self.work):
            tree.insert("", "end", values=(
                f"0x{off:05X}", f"0x{val:02X}",
                " ".join(f"{c:04X}" for c in codes)))
        self.status_frame.pack(side="top", fill="both", before=self.bottom)
        self.status_visible = True

    def _toggle_nondtc_view(self):
        """Show/hide a read-only view of the dense slots outside the 934-code
        list (button: Non-DTC view). Values come from the working copy."""
        if self.data is None:
            self.status_var.set("open a file first")
            return
        if getattr(self, "nondtc_visible", False):
            self.nondtc_frame.pack_forget()
            self.nondtc_visible = False
            return
        if not hasattr(self, "nondtc_tree"):
            self.nondtc_tree = self._make_table(
                self.root, "Non-DTC dense slots (read-only)",
                ("offset", "value"), (90, 70), wire=False)
            self.nondtc_frame = self.nondtc_tree.master
            self.nondtc_frame.pack_forget()
        tree = self.nondtc_tree
        tree.delete(*tree.get_children())
        for off, val in non_dtc_slots(self.work):
            tree.insert("", "end", values=(f"0x{off:05X}", f"0x{val:04X}"))
        self.nondtc_frame.pack(side="top", fill="both", before=self.bottom)
        self.nondtc_visible = True

    def _forget_sections(self):
        for sec in self.cmp_sections:
            sec["frame"].destroy()  # review #7: pack_forget leaked widgets
        self.cmp_sections = []

    def _reset_compare(self):
        self.cmp_refs = []
        self.cmp_rows = []
        self.cmp_var.set("")
        self._forget_sections()

    def _export_compare(self):
        """Write the displayed compare table to a CSV chosen by the user."""
        if not self.cmp_rows:
            self.status_var.set("no compare results to export")
            return
        stem = os.path.splitext(os.path.basename(self.in_path))[0]
        out = filedialog.asksaveasfilename(
            title="Export compare results…", defaultextension=".csv",
            initialfile=f"{stem}-compare.csv", filetypes=[("CSV", "*.csv")])
        if out:
            if not self._guard_out(out, "Export"):
                return  # same baseline rule as _save (review #1)
            with open(out, "w", newline="") as f:
                f.write(format_table_csv(
                    ("reference", "kind", "offset", "old", "new", "name"),
                    self.cmp_rows))
            self.status_var.set(f"exported {len(self.cmp_rows)} row(s) to {out}")


# App icon: assets/icon.png (the branded icon). Tk's window-manager icon needs
# a PhotoImage kept alive on the root, so the image is returned and referenced.
_APP_ICON = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                         "assets", "icon.png")
# Small toolbar-size copy for the window's top-left (Tk cannot downscale the
# 900x900 master in stdlib; this pre-rendered 32x32 file is what the Label shows).
_APP_ICON_SMALL = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                               "assets", "icon-32.png")


def _load_icon(root):
    """Set the window/taskbar icon; a missing icon file must not break the GUI."""
    try:
        img = tk.PhotoImage(file=_APP_ICON)
    except tk.TclError:
        return
    root.iconphoto(True, img)
    root._app_icon = img  # keep a reference alive


def main():
    root = tk.Tk()
    root.tk.call('wm', 'client', '.', 'R56-DTC-Delete')  # unique WM_CLASS
    _load_icon(root)
    App(root)
    root.mainloop()


if __name__ == "__main__":
    main()
