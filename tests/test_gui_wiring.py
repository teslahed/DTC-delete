"""GUI wiring tests — real Tk widgets on a withdrawn root (skipped without DISPLAY).

The App layer is exercised through its private methods (_load, disable, …) and
event_generate; dialogs are monkeypatched, never shown.
"""

import importlib.util
import os
import tkinter as tk
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
STOCK = ROOT / "stock.bin"
REMAP = ROOT / "bin" / "stage1-DPF-EGR-4159-YK10KMXremap.bin"
REF_NAMES = ("stage1-DPF-EGR-4159-YK10KMXremap.bin",
             "SVEDIT_DPF_OFF_EGR_OFF_Reworkfile.bin",
             "stage1--YK10KMXorig.bin")


def load_gui():
    spec = importlib.util.spec_from_file_location("dtc_gui", ROOT / "dtc_gui.py")
    gui = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(gui)
    return gui


@pytest.fixture()
def app():
    if not os.environ.get("DISPLAY"):
        pytest.skip("no DISPLAY for tkinter")
    gui = load_gui()
    root = tk.Tk()
    root.withdraw()
    a = gui.App(root)
    yield a, gui, root
    root.destroy()


@pytest.fixture(autouse=True)
def protect_reference_bins():
    """Same lesson as test_cli.protect_stock: a RED run of an unguarded-write
    test would clobber a baseline. Snapshot the three reference bins (bin/)
    and restore them if any run touches them. Hardcoded names — the safety
    net must not depend on the code it protects — and loud on missing files:
    the bin/ move once left this fixture deriving root paths that no longer
    existed, silently protecting nothing."""
    bins = [ROOT / "bin" / name for name in REF_NAMES]
    assert all(b.exists() for b in bins), "reference bins missing from bin/"
    before = {b: b.read_bytes() for b in bins}
    yield
    for b, data in before.items():
        if b.read_bytes() != data:
            b.write_bytes(data)  # recovery write; file was already clobbered
            pytest.fail(f"{b.name} was modified during a test run — restored")


def test_undo_all_button_reverts_session(app):
    a, gui, root = app
    a._load(str(STOCK))
    row = a.rows["dense"][0]
    a.work[row.status_off] = 0x06
    a.dense_tree.selection_set("0")
    a.active = "dense"
    a.disable()
    assert a.undo[row.status_off] == 0x06
    a._undo_all()
    assert a.undo == {} and a.work[row.status_off] == 0x06

def test_restore_stock_keeps_undo_recoverable(app, tmp_path):
    """Review #5: restore-from-stock must not destroy the only copy of the
    original byte — Undo all must still recover it (dense and main)."""
    a, gui, root = app
    src = tmp_path / "s.bin"
    src.write_bytes(STOCK.read_bytes())
    a._load(str(src))

    # dense: a status byte with a nonzero stock value
    idx = next(i for i, r in enumerate(a.rows["dense"]) if a.stock[r.status_off])
    st = a.rows["dense"][idx].status_off
    a.work[st] = 0x7F                      # a non-stock original
    a.undo[st] = 0x7F
    a.dense_tree.selection_set(str(idx))
    a.active = "dense"
    a.restore_stock()
    assert a.work[st] == a.stock[st]       # stock value applied
    assert a.undo.get(st) == 0x7F          # original still recoverable
    a._undo_all()
    assert a.work[st] == 0x7F              # Undo all brings it back

    # main: same contract for the 2-byte code
    midx = next(i for i, r in enumerate(a.rows["main"]) if gui.u16(a.stock, r.off))
    o = a.rows["main"][midx].offs[0]
    a.work[o] = 0xAB
    a.work[o + 1] = 0xCD
    a.undo[o] = 0x01
    a.undo[o + 1] = 0x02
    a.main_tree.selection_set(str(midx))
    a.active = "main"
    a.restore_stock()
    assert gui.u16(a.work, o) == gui.u16(a.stock, o)
    assert a.undo[o] == 0x01 and a.undo[o + 1] == 0x02
    a._undo_all()
    assert a.work[o] == 0x01 and a.work[o + 1] == 0x02


def test_context_entries_and_copy(app):
    a, gui, root = app
    a._load(str(STOCK))
    row = a.rows["dense"][0]
    labels = [label for label, _ in a._context_entries("dense", row)]
    assert labels == ["Disable", "Disable group (all 4)", "Enable",
                      "Restore from stock", "Copy offset(s)", "Note…"]
    a._copy("0x0CDE72")
    assert root.clipboard_get() == "0x0CDE72"


# NOTE: event_generate proved unreliable on this host's Tk (events silently
# dropped), so shortcut wiring is pinned structurally (binding exists) plus
# behaviorally (the bound action does the right thing when invoked directly).

def test_delete_bindings_disable_selected_rows(app):
    a, gui, root = app
    a._load(str(STOCK))
    assert a.main_tree.bind("<Delete>") and a.dense_tree.bind("<Delete>")
    row = a.rows["dense"][0]
    a.work[row.status_off] = 0x06
    a.dense_tree.selection_set("0")
    a.active = "dense"
    a.disable()                               # the Delete binding calls this
    assert a.work[row.status_off] == 0


def test_ctrl_f_focuses_search(app):
    a, gui, root = app
    assert a.root.bind("<Control-f>")
    root.deiconify()                          # withdrawn roots drop focus
    root.update()
    a._focus_search()                         # the Ctrl+F binding calls this
    root.update()
    assert root.focus_get() is a.search


def test_search_has_no_delete_binding(app):
    a, gui, root = app
    # Delete typed in the search box must not reach disable(): no binding there
    assert not a.search.bind("<Delete>")
    assert not a.root.bind("<Delete>")        # not global either


def test_name_query_shows_siblings(app):
    a, gui, root = app
    a._load(str(STOCK))
    row = next(r for r in a.rows["dense"]
               if r.name and "sensor" in r.name.lower())
    a.search_var.set("sensor")
    a._on_search()
    shown = {int(i) for i in a.dense_tree.get_children()}
    for i, r in enumerate(a.rows["dense"]):
        if r.status_off == row.status_off:      # all 4 group members shown
            assert i in shown
    matched = {r.status_off for r in a.rows["dense"]
               if "sensor" in r.name.lower()}   # every matched group included
    for iid in a.dense_tree.get_children():     # nothing unrelated shown
        r = a.rows["dense"][int(iid)]
        assert ("sensor" in r.name.lower() or r.code.lower().startswith("sensor")
                or r.status_off in matched)


def test_checksum_banner_shown(app):
    a, gui, root = app
    assert a.checksum_label.cget("text") == gui.CHECKSUM_WARNING


def test_compare_rows_collected(app):
    a, gui, root = app
    a._load(str(STOCK))
    a._set_compare(str(REMAP))
    a.run_compare()
    assert len(a.cmp_rows) == 13            # AGENTS.md anchor: remap = 13 clears


def test_export_writes_csv(app, tmp_path, monkeypatch):
    a, gui, root = app
    a._load(str(STOCK))
    a._set_compare(str(REMAP))
    a.run_compare()
    out = tmp_path / "cmp.csv"
    monkeypatch.setattr(gui.filedialog, "asksaveasfilename", lambda **k: str(out))
    a._export_compare()
    lines = out.read_text().splitlines()
    assert lines[0] == "reference,kind,offset,old,new,name"
    assert len(lines) == len(a.cmp_rows) + 1
    assert all(l.startswith(REMAP.name + ",") for l in lines[1:])


def test_two_reference_sections_stack(app):
    a, gui, root = app
    a._load(str(STOCK))
    a._set_compare(str(STOCK))          # self-compare: 0 diffs (valid anchor)
    a._set_compare(str(REMAP))
    assert len(a.cmp_refs) == 2
    a.run_compare()
    assert len(a.cmp_sections) == 2
    assert a.cmp_sections[0]["rows"] == [] and len(a.cmp_sections[1]["rows"]) == 13
    assert "2 reference" in a.cmp_var.get()


def test_save_refuses_every_reference(app, tmp_path, monkeypatch):
    a, gui, root = app
    errors = []
    monkeypatch.setattr(gui.messagebox, "showerror", lambda t, m: errors.append(m))
    ref = tmp_path / "ref.bin"          # NOT in REF_BINS — exercises the
    ref.write_bytes(STOCK.read_bytes()) # compare-reference guard itself
    a._load(str(STOCK))
    a._set_compare(str(ref))
    before = ref.read_bytes()
    a._save(str(ref))                    # refused, nothing written
    assert errors and ref.read_bytes() == before
    out = tmp_path / "new.bin"
    a._save(str(out))                    # new file still allowed
    assert out.read_bytes() == bytes(a.work)


def test_export_refuses_reference_and_baseline(app, tmp_path, monkeypatch):
    """Review #1: the CSV export must carry the same guard as _save."""
    a, gui, root = app
    errors = []
    monkeypatch.setattr(gui.messagebox, "showerror", lambda t, m: errors.append(m))
    a._load(str(STOCK))
    ref = tmp_path / "ref.bin"
    data = bytearray(STOCK.read_bytes())
    data[gui.STAT_LO] ^= 0xFF          # one status diff -> cmp_rows non-empty
    ref.write_bytes(bytes(data))
    a._set_compare(str(ref))
    a.run_compare()
    assert a.cmp_rows
    monkeypatch.setattr(gui.filedialog, "asksaveasfilename", lambda **k: str(ref))
    a._export_compare()                # refused: opened compare reference
    assert len(errors) == 1 and ref.read_bytes() == bytes(data)
    monkeypatch.setattr(gui.filedialog, "asksaveasfilename", lambda **k: str(REMAP))
    a._export_compare()                # refused: REF_BINS baseline
    assert len(errors) == 2


def test_save_refuses_ref_bins_path(app, monkeypatch):
    """Gap 9(b): _save must refuse an actual REF_BINS path (regression
    anchor — the guard already exists; this pins it)."""
    a, gui, root = app
    errors = []
    monkeypatch.setattr(gui.messagebox, "showerror", lambda t, m: errors.append(m))
    a._load(str(STOCK))
    a._save(str(REMAP))
    assert errors  # refused; the autouse fixture verifies REMAP untouched


def test_forget_sections_destroys_frames(app, tmp_path):
    """Review #7: pack_forget leaves every compare frame alive — repeated
    compares leak widgets. _forget_sections must destroy them."""
    a, gui, root = app
    a._load(str(STOCK))
    ref = tmp_path / "ref.bin"
    data = bytearray(STOCK.read_bytes())
    data[gui.STAT_LO] ^= 0xFF
    ref.write_bytes(bytes(data))
    a._set_compare(str(ref))
    a.run_compare()
    frames = [s["frame"] for s in a.cmp_sections]
    assert frames
    a._forget_sections()
    assert all(not f.winfo_exists() for f in frames)


def test_remove_ref_matches_realpath(app, tmp_path):
    """Nit 10: added via a symlink, removed via the real path — the string
    compare misses, so the ref lingers. Must match on realpath."""
    a, gui, root = app
    real = tmp_path / "ref.bin"
    real.write_bytes(STOCK.read_bytes())
    link = tmp_path / "link.bin"
    link.symlink_to(real)
    a._load(str(STOCK))
    a._set_compare(str(link))
    assert len(a.cmp_refs) == 1
    a._remove_ref(str(real))          # real path, not the symlink string
    assert a.cmp_refs == []


def test_duplicate_reference_ignored(app):
    a, gui, root = app
    a._load(str(STOCK))
    a._set_compare(str(REMAP))
    a._set_compare(str(REMAP))
    assert len(a.cmp_refs) == 1


def test_status_viewer_toggle(app):
    a, gui, root = app
    a._load(str(STOCK))
    a._toggle_status_view()
    assert a.status_frame.winfo_manager() == "pack"  # withdrawn root: geometry state
    assert len(a.status_tree.get_children()) == 282
    a._toggle_status_view()
    assert a.status_frame.winfo_manager() == ""


def test_status_view_reflects_session_edits(app):
    """Nit 12: the status table must read the working copy — after a session
    disable it showed stock bytes (stale)."""
    a, gui, root = app
    a._load(str(STOCK))
    row = next(r for r in a.rows["dense"] if a.stock[r.status_off])
    st = row.status_off
    a.work[st] = 0x00
    a._toggle_status_view()
    vals = {v[0]: v[1] for v in (a.status_tree.item(i, "values")
                                 for i in a.status_tree.get_children())}
    assert vals[f"0x{st:05X}"] == "0x00"   # stale code showed 0x{stock:02X}
    a._toggle_status_view()


def test_undo_all_keeps_search_filter(app):
    """Nit 15: undo all refilled ALL rows, dropping the active filter."""
    a, gui, root = app
    a._load(str(STOCK))
    a.search_var.set("sensor")
    a._on_search()
    before = set(a.dense_tree.get_children())
    assert before and len(before) < 1128    # the filter really narrowed
    # session edit among the VISIBLE rows so undo_all has work to do
    idx = next(int(i) for i in a.dense_tree.get_children()
               if a.work[a.rows["dense"][int(i)].status_off])
    a.dense_tree.selection_set(str(idx))
    a.active = "dense"
    a.disable()
    a._undo_all()
    assert set(a.dense_tree.get_children()) == before


def test_notes_show_in_rows(app, tmp_path):
    a, gui, root = app
    src = tmp_path / "copy.bin"
    src.write_bytes(STOCK.read_bytes())
    code = gui.build_main_rows(src.read_bytes())[0].code
    Path(str(src) + ".notes.json").write_text('{"%s": "why this was disabled"}' % code)
    a._load(str(src))
    vals = [a.main_tree.item(str(i), "values") for i in a.main_tree.get_children()]
    hit = next(v for v in vals if v[1] == code)
    assert "why this was disabled" in hit[-1]


def test_corrupt_sidecar_opens_normally(app, tmp_path):
    a, gui, root = app
    src = tmp_path / "c.bin"
    src.write_bytes(STOCK.read_bytes())
    Path(str(src) + ".notes.json").write_text("{oops")
    a._load(str(src))                       # no exception, rows present
    assert a.notes == {} and len(a.dense_tree.get_children()) > 0


def test_note_dialog_saves_sidecar(app, tmp_path, monkeypatch):
    a, gui, root = app
    src = tmp_path / "n.bin"
    src.write_bytes(STOCK.read_bytes())
    a._load(str(src))
    row = a.rows["dense"][0]
    monkeypatch.setattr(gui.simpledialog, "askstring", lambda *a_, **kw: "checked")
    a._note("dense", row, "0")
    assert a.notes[row.code] == "checked"
    assert gui.load_notes(gui.notes_path(str(src)))[row.code] == "checked"


def test_load_directory_is_friendly(app, tmp_path, monkeypatch):
    """Review #6: a directory path raises IsADirectoryError on read — must
    become a messagebox, not a Tk traceback; no half-loaded session."""
    a, gui, root = app
    errors = []
    monkeypatch.setattr(gui.messagebox, "showerror",
                        lambda t, m: errors.append((t, m)))
    a._load(str(tmp_path))          # a directory, not a file
    assert errors
    assert a.data is None           # nothing half-loaded


def test_set_compare_directory_is_friendly(app, tmp_path, monkeypatch):
    """Review #6: same for the compare file picker path."""
    a, gui, root = app
    errors = []
    monkeypatch.setattr(gui.messagebox, "showerror",
                        lambda t, m: errors.append((t, m)))
    a._set_compare(str(tmp_path))
    assert errors
    assert a.cmp_refs == []         # nothing half-added


def test_note_sidecar_failure_is_friendly(app, tmp_path, monkeypatch):
    """Review #6: an unwritable sidecar must not raise — the in-memory note
    survives and the user is told it was not saved to disk."""
    a, gui, root = app
    src = tmp_path / "n.bin"
    src.write_bytes(STOCK.read_bytes())
    a._load(str(src))
    row = a.rows["dense"][0]
    Path(gui.notes_path(str(src))).mkdir()   # directory -> save raises
    errors = []
    monkeypatch.setattr(gui.messagebox, "showerror",
                        lambda t, m: errors.append((t, m)))
    monkeypatch.setattr(gui.simpledialog, "askstring",
                        lambda *a_, **kw: "kept")
    a._note("dense", row, "0")
    assert a.notes[row.code] == "kept"       # in-memory note survives
    assert errors                            # user told about the failure
    assert "not saved" in a.status_var.get()


def test_disabled_main_row_recolors_pink(app):
    """User request: MAIN panel matches dense — disabling recolors pink
    live, enabling restores the plain row color."""
    a, gui, root = app
    a._load(str(STOCK))
    a.main_tree.selection_set("0")
    a.active = "main"
    a.disable()
    assert a.main_tree.item("0", "tags") == ("dis",)
    a.enable()
    assert a.main_tree.item("0", "tags") == ("row",)


def test_disabled_dense_row_recolors_pink(app):
    """Feature batch 2: disabling a dense row must recolor it live — pink
    'dis' tag replaces the green band; untouched rows keep their band."""
    a, gui, root = app
    a._load(str(STOCK))
    idx = next(i for i, r in enumerate(a.rows["dense"]) if a.stock[r.status_off])
    a.dense_tree.selection_set(str(idx))
    a.active = "dense"
    a.disable()
    tag = a.dense_tree.item(str(idx), "tags")[0]
    assert tag in ("d0", "d1")
    assert tag == ("d0", "d1")[a.rows["dense"][idx].band]
    other = next(i for i, r in enumerate(a.rows["dense"])
                 if i != idx and a.stock[r.status_off]
                 and r.status_off != a.rows["dense"][idx].status_off)
    assert a.dense_tree.item(str(other), "tags")[0] in ("g0", "g1")


def test_group_disable_context_op(app):
    """Audit C2 gap: explicit 'Disable group (all 4)' op — dense rows only,
    clears the shared status byte, second call reports 'already hidden'."""
    a, gui, root = app
    a._load(str(STOCK))
    dense = a.rows["dense"]
    dlabels = [lbl for lbl, _ in a._context_entries("dense", dense[0], "0")]
    assert "Disable group (all 4)" in dlabels
    mlabels = [lbl for lbl, _ in a._context_entries("main", a.rows["main"][0], "0")]
    assert "Disable group (all 4)" not in mlabels

    idx = next(i for i, r in enumerate(dense) if a.work[r.status_off])
    row = dense[idx]
    st = row.status_off
    old = a.work[st]
    a._group_disable(row, str(idx))
    assert a.work[st] == 0 and a.undo[st] == old
    assert "already hidden" not in a.status_var.get()
    a._group_disable(row, str(idx))
    assert "already hidden" in a.status_var.get()
    assert a.work[st] == 0   # no double-count, no change


def test_batch_button_exists(app):
    a, gui, root = app
    btns = [w for w in a.bottom.winfo_children() if isinstance(w, tk.ttk.Button)]
    assert any(b.cget("text") == "Batch delete from list…" for b in btns)


def test_batch_delete_from_list(app, tmp_path, monkeypatch):
    """Audit C4: pick a list file, preview, apply — work changes for exactly
    those codes, undo recorded, status reports the count."""
    a, gui, root = app
    src = tmp_path / "s.bin"
    src.write_bytes(STOCK.read_bytes())
    a._load(str(src))
    dense, main = gui.scan(a.work)
    v_dense = next(v for v, o in dense.items() if a.work[gui.status_for(o)])
    v_main = next(iter(main))
    lst = tmp_path / "codes.txt"
    lst.write_text(f"{v_dense:04X}\n{v_main:04X}\n")
    monkeypatch.setattr(gui.filedialog, "askopenfilename", lambda **k: str(lst))
    asked = {}

    def askyesno(title, msg, **k):
        asked["msg"] = msg
        return True

    monkeypatch.setattr(gui.messagebox, "askyesno", askyesno)
    a._batch_delete()
    assert a.work[gui.status_for(dense[v_dense])] == 0
    assert all(a.work[o] == 0 and a.work[o + 1] == 0 for o in main[v_main])
    assert a.undo
    assert "changed" in a.status_var.get()
    assert "1 dense" in asked["msg"] and "1 main" in asked["msg"]


def test_batch_delete_cancel_changes_nothing(app, tmp_path, monkeypatch):
    a, gui, root = app
    src = tmp_path / "s.bin"
    src.write_bytes(STOCK.read_bytes())
    a._load(str(src))
    lst = tmp_path / "codes.txt"
    lst.write_text("4159\n")
    monkeypatch.setattr(gui.filedialog, "askopenfilename", lambda **k: str(lst))
    monkeypatch.setattr(gui.messagebox, "askyesno", lambda t, m, **k: False)
    before = bytes(a.work)
    a._batch_delete()
    assert bytes(a.work) == before and a.undo == {}
    assert "cancelled" in a.status_var.get()


def test_batch_delete_missing_list_reports(app, monkeypatch):
    a, gui, root = app
    a._load(str(STOCK))
    monkeypatch.setattr(gui.filedialog, "askopenfilename",
                        lambda **k: "/nonexistent/x.txt")
    errors = []
    monkeypatch.setattr(gui.messagebox, "showerror", lambda t, m: errors.append(m))
    a._batch_delete()
    assert errors and "Cannot read" in errors[0]


def test_non_dtc_view_toggle(app):
    """Audit C10: read-only view of the 194 dense slots outside the 934 list."""
    a, gui, root = app
    a._load(str(STOCK))
    a._toggle_nondtc_view()
    assert a.nondtc_frame.winfo_manager() == "pack"  # withdrawn root geometry
    assert len(a.nondtc_tree.get_children()) == 194
    a._toggle_nondtc_view()
    assert a.nondtc_frame.winfo_manager() == ""


def test_dark_toggle_checkbutton_exists(app):
    """The toolbar carries the Dark mode Checkbutton (OBD-reader precedent)."""
    a, gui, root = app
    boxes = [w for w in root.winfo_children()
             for w in w.winfo_children() if isinstance(w, tk.ttk.Checkbutton)]
    assert boxes and boxes[0].cget("text") == "Dark mode"


def test_dark_toggle_recolors_tags_and_persists(app, tmp_path, monkeypatch):
    """Toggling recolors every band tag live and persists the setting;
    toggling back restores light exactly. Settings path redirected so the
    test never touches the project-root settings.json."""
    a, gui, root = app
    monkeypatch.setattr(gui, "SETTINGS_PATH", str(tmp_path / "settings.json"))
    start = a._dark_var.get()
    target = not start
    a._dark_var.set(target)
    a._on_dark_mode()
    expect = gui.tag_backgrounds(target)
    assert a.main_tree.tag_configure("dis")["background"] == expect["dis"]
    assert a.dense_tree.tag_configure("g0")["background"] == expect["g0"]
    assert a.dense_tree.tag_configure("d1")["background"] == expect["d1"]
    assert gui.load_settings(str(tmp_path / "settings.json")) == {"dark_mode": target}
    a._dark_var.set(start)
    a._on_dark_mode()
    expect = gui.tag_backgrounds(start)
    assert a.main_tree.tag_configure("dis")["background"] == expect["dis"]
    assert gui.load_settings(str(tmp_path / "settings.json")) == {"dark_mode": start}


def test_dark_toggle_swaps_ttk_theme(app, tmp_path, monkeypatch):
    """Dark mode layers a dark theme over the base; toggling back returns to
    the original theme (light mode untouched)."""
    a, gui, root = app
    monkeypatch.setattr(gui, "SETTINGS_PATH", str(tmp_path / "settings.json"))
    style = tk.ttk.Style(root)
    start = a._dark_var.get()
    original = style.theme_use()
    a._dark_var.set(not start)
    a._on_dark_mode()
    assert style.theme_use() != original
    a._dark_var.set(start)
    a._on_dark_mode()
    assert style.theme_use() == original
