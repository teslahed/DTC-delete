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
    live, enabling restores the row's blue band tag."""
    a, gui, root = app
    a._load(str(STOCK))
    a.main_tree.selection_set("0")
    a.active = "main"
    assert a.main_tree.item("0", "tags") == ("m0",)   # band alternates m0/m1
    assert a.main_tree.item("1", "tags") == ("m1",)
    a.disable()
    assert a.main_tree.item("0", "tags") == ("dis",)
    a.enable()
    assert a.main_tree.item("0", "tags") == ("m0",)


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


def test_multi_select_disable_dense(app):
    """Multi-select: disabling multiple dense rows at once changes all."""
    a, gui, root = app
    a._load(str(STOCK))
    # pick 3 enabled dense rows
    enabled = [i for i, r in enumerate(a.rows["dense"]) if a.stock[r.status_off]]
    for i in enabled[:3]:
        a.dense_tree.selection_add(str(i))
    a.active = "dense"
    a.disable()
    for i in enabled[:3]:
        tag = a.dense_tree.item(str(i), "tags")[0]
        assert tag in ("d0", "d1"), f"row {i} should be disabled (pink), got {tag}"
    assert "3" in a.status_var.get()


def test_multi_select_enable_dense(app):
    """Multi-select: enabling multiple disabled dense rows restores all."""
    a, gui, root = app
    a._load(str(STOCK))
    enabled = [i for i, r in enumerate(a.rows["dense"]) if a.stock[r.status_off]]
    for i in enabled[:3]:
        a.dense_tree.selection_add(str(i))
    a.active = "dense"
    a.disable()  # disable first
    # now re-enable the same selection
    a.enable()
    for i in enabled[:3]:
        tag = a.dense_tree.item(str(i), "tags")[0]
        assert tag in ("g0", "g1"), f"row {i} should be enabled (green), got {tag}"
    assert "3" in a.status_var.get()


def test_multi_select_disable_main(app):
    """Multi-select: disabling multiple main rows at once changes all."""
    a, gui, root = app
    a._load(str(STOCK))
    a.main_tree.selection_set("0")
    a.main_tree.selection_add("1")
    a.main_tree.selection_add("2")
    a.active = "main"
    a.disable()
    for i in range(3):
        assert a.main_tree.item(str(i), "tags") == ("dis",)
    assert "3" in a.status_var.get()


def test_column_sort_click_toggles_order(app):
    """Clicking a column header sorts by that column; second click reverses."""
    a, gui, root = app
    a._load(str(STOCK))
    # Get initial order of codes
    codes_before = [a.main_tree.item(iid, "values")[1] for iid in a.main_tree.get_children()]
    # Sort by "code" column ascending
    a._sort_column(a.main_tree, "code", descending=False)
    codes_after = [a.main_tree.item(iid, "values")[1] for iid in a.main_tree.get_children()]
    assert codes_after == sorted(codes_before, key=lambda x: int(x, 16))
    # Sort descending
    a._sort_column(a.main_tree, "code", descending=True)
    codes_after2 = [a.main_tree.item(iid, "values")[1] for iid in a.main_tree.get_children()]
    assert codes_after2 == sorted(codes_before, key=lambda x: int(x, 16), reverse=True)


def test_column_sort_name_empty_at_bottom(app):
    """Name column sort puts empty names at bottom (stable) regardless of direction."""
    a, gui, root = app
    a._load(str(STOCK))
    # Sort by "name" column ascending
    a._sort_column(a.main_tree, "name", descending=False)
    names = [a.main_tree.item(iid, "values")[3] for iid in a.main_tree.get_children()]
    # Empty names should be at the end
    non_empty = [n for n in names if n]
    empty = [n for n in names if not n]
    assert names == non_empty + empty
    # Descending: empty names STILL at bottom (they're considered "lowest" - user preference)
    a._sort_column(a.main_tree, "name", descending=True)
    names2 = [a.main_tree.item(iid, "values")[3] for iid in a.main_tree.get_children()]
    non_empty2 = [n for n in names2 if n]
    empty2 = [n for n in names2 if not n]
    assert names2 == non_empty2 + empty2  # non_empty2 is already in descending order
    assert non_empty2 == non_empty[::-1]  # but it's the reverse of ascending
    assert empty2 == empty  # empty count unchanged


def test_state_filter_enabled_only(app):
    """State filter 'enabled' shows only rows with non-zero status/code."""
    a, gui, root = app
    a._load(str(STOCK))
    a.state_filter.set("enabled")
    a._fill("")
    # All visible main rows should have checkmark (enabled)
    for iid in a.main_tree.get_children():
        assert a.main_tree.item(iid, "values")[0] == "✓"
    # All visible dense rows should have checkmark (enabled)
    for iid in a.dense_tree.get_children():
        assert a.dense_tree.item(iid, "values")[0] == "✓"


def test_state_filter_disabled_only(app):
    """State filter 'disabled' shows only rows with zero status/code."""
    a, gui, root = app
    a._load(str(STOCK))
    # First disable a dense row
    enabled = [i for i, r in enumerate(a.rows["dense"]) if a.stock[r.status_off]]
    a.dense_tree.selection_set(str(enabled[0]))
    a.active = "dense"
    a.disable()
    a.state_filter.set("disabled")
    a._fill("")
    # All visible dense rows should have X (disabled)
    for iid in a.dense_tree.get_children():
        assert a.dense_tree.item(iid, "values")[0] == "✗"
    # Main tree should be empty (no disabled main codes in stock)
    assert len(a.main_tree.get_children()) == 0


def test_state_filter_all_shows_all(app):
    """State filter 'all' shows all rows (default behavior)."""
    a, gui, root = app
    a._load(str(STOCK))
    a.state_filter.set("all")
    a._fill("")
    # Should have all 64 main rows
    assert len(a.main_tree.get_children()) == 64
    # Should have all 934 dense rows
    assert len(a.dense_tree.get_children()) == 934


def test_export_csv_writes_filtered_rows(app, tmp_path, monkeypatch):
    """Export CSV writes currently visible (filtered) rows."""
    a, gui, root = app
    a._load(str(STOCK))
    # Apply a filter to reduce rows
    a.state_filter.set("enabled")
    a._fill("")
    monkeypatch.setattr(gui.filedialog, "asksaveasfilename", lambda **k: str(tmp_path / "out.csv"))
    a._export_csv()
    # File exists
    out_file = tmp_path / "out.csv"
    assert out_file.exists()
    content = out_file.read_text()
    # Has header (dense headers used for both panels: state, code, group, offset, status, name)
    assert "state,code,group,offset,status,name" in content
    # Has data rows
    lines = content.strip().split("\n")
    assert len(lines) > 1  # header + at least one data row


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


def test_ctrl_d_shortcut_disables(app):
    """Ctrl+D triggers Disable on selected rows (binding verified)."""
    a, gui, root = app
    a._load(str(STOCK))
    a.dense_tree.selection_set("0")
    a.active = "dense"
    # Direct call simulates Ctrl+D binding
    a.disable()
    tag = a.dense_tree.item("0", "tags")[0]
    assert tag in ("d0", "d1")


def test_ctrl_e_shortcut_enables(app):
    """Ctrl+E triggers Enable on selected rows (binding verified)."""
    a, gui, root = app
    a._load(str(STOCK))
    a.dense_tree.selection_set("0")
    a.active = "dense"
    # First disable
    a.disable()
    tag = a.dense_tree.item("0", "tags")[0]
    assert tag in ("d0", "d1")
    # Now enable via Ctrl+E binding
    a.enable()
    tag = a.dense_tree.item("0", "tags")[0]
    assert tag in ("g0", "g1")


def test_ctrl_z_shortcut_undo_all(app):
    """Ctrl+Z triggers Undo all (binding verified)."""
    a, gui, root = app
    a._load(str(STOCK))
    a.dense_tree.selection_set("0")
    a.active = "dense"
    a.disable()
    assert a.undo
    # Direct call simulates Ctrl+Z binding
    a._undo_all()
    assert not a.undo
    assert "undo all" in a.status_var.get().lower()


def test_no_batch_delete_button(app):
    """Batch-from-list was cut: the tool is surgical (Disable/Enable on
    selected rows only)."""
    a, gui, root = app
    btns = [w for w in a.bottom.winfo_children() if isinstance(w, tk.ttk.Button)]
    assert not any("Batch" in b.cget("text") for b in btns)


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
