"""GUI CORE tests — the headless pure functions (audit A7, A12 support).

Load dtc_gui via importlib from an arbitrary cwd (the module inserts its own
directory on sys.path, so dtc_delete imports work).
"""

import importlib.util
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
STOCK = ROOT / "stock.bin"


def load_gui():
    spec = importlib.util.spec_from_file_location("dtc_gui", ROOT / "dtc_gui.py")
    gui = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(gui)
    return gui


def test_looks_like_edc16_accepts_stock_and_rejects_empty_regions():
    gui = load_gui()
    data = STOCK.read_bytes()
    assert gui.looks_like_edc16(data) is True
    assert gui.looks_like_edc16(bytearray(len(data))) is False


def test_save_guard_refuses_input_and_stock():
    gui = load_gui()
    assert gui.save_guard(str(STOCK), str(STOCK)) is False
    assert gui.save_guard(str(STOCK), str(ROOT / "brand_new.bin")) is True


def test_toggle_dense_enable_falls_back_to_stock_never_invents():
    gui = load_gui()
    stock_bytes = STOCK.read_bytes()
    data = bytearray(stock_bytes)
    # stock.bin's dense status bytes are mostly NONZERO (277/282 measured
    # 2026-12-25 — see the distribution anchor below); the synthesis keeps
    # this round-trip deterministic regardless of which slot is enabled.
    row = gui.build_dense_rows(data)[0]
    data[row.status_off] = 0x06
    row = next(r for r in gui.build_dense_rows(data)
               if r.status_off == row.status_off)
    assert not row.disabled
    undo = {}
    assert gui.toggle_dense(data, row, stock_bytes, undo, False) is True
    assert data[row.status_off] == 0
    assert undo[row.status_off] == 0x06
    # session undo restores the original byte
    assert gui.toggle_dense(data, row, stock_bytes, undo, True) is True
    assert data[row.status_off] == 0x06
    # with no undo and a zero stock byte, enable must not invent a value
    zero = bytearray(len(data))
    row2 = gui.Row(code="4159", off=row.off, status_off=row.status_off,
                   name="", disabled=False, kind="dense")
    assert gui.toggle_dense(zero, row2, bytes(len(zero)), {}, True) is False

def test_restore_all_reverts_dense_and_main_undos():
    gui = load_gui()
    stock = STOCK.read_bytes()
    b = bytearray(stock)
    # dense: synthesize an enabled status, disable it, undo-all restores it
    row = gui.build_dense_rows(b)[0]
    b[row.status_off] = 0x06
    row = next(r for r in gui.build_dense_rows(b) if r.status_off == row.status_off)
    undo = {}
    assert gui.toggle_dense(b, row, stock, undo, False) is True
    assert gui.restore_all(b, undo) == 1
    assert b[row.status_off] == 0x06
    # main: every occurrence offset is recorded separately
    m = gui.build_main_rows(stock)[0]
    undo2 = {}
    assert gui.toggle_main(b, m, undo2, False) is True
    assert gui.restore_all(b, undo2) == len(m.offs) * 2
    for o in m.offs:
        assert b[o:o + 2] == stock[o:o + 2]
    assert gui.restore_all(bytearray(b"\x00" * 10), {}) == 0


def test_restore_all_after_enable_is_idempotent():
    gui = load_gui()
    stock = STOCK.read_bytes()
    b = bytearray(stock)
    row = gui.build_dense_rows(b)[0]
    b[row.status_off] = 0x06
    row = next(r for r in gui.build_dense_rows(b) if r.status_off == row.status_off)
    undo = {}
    gui.toggle_dense(b, row, stock, undo, False)
    gui.toggle_dense(b, row, stock, undo, True)   # enable keeps the undo entry
    assert gui.restore_all(b, undo) == 1
    assert b[row.status_off] == 0x06              # back to original, no drift


def test_context_offset_text():
    gui = load_gui()
    m = gui.Row(code="0402", off=0xCD740, status_off=None, name="", disabled=False,
                kind="main", offs=[0xCD740, 0xCD900])
    assert gui.context_offset_text(m) == "0xCD740 0xCD900"
    d = gui.Row(code="4159", off=0xCDE72, status_off=0xCE742, name="",
                disabled=False, kind="dense")
    assert gui.context_offset_text(d) == "0xCDE72 0xCE742"


def test_search_matches_name_and_code():
    gui = load_gui()
    assert gui.search_match("4159", "fuel",
                            name="fuel temperature sensor, signal") is True
    assert gui.search_match("4159", "41") is True                   # code prefix
    assert gui.search_match("4159", "zzz", name="fuel temperature") is False
    assert gui.search_match("4159", "") is True
    assert gui.search_match("4159", "  FUEL  ", name="fuel temperature") is True


def test_name_query_pulls_group_siblings():
    gui = load_gui()
    rows = gui.build_dense_rows(STOCK.read_bytes())
    hit = next(r for r in rows if r.name and "sensor" in r.name.lower())
    hits = {r.status_off for r in rows
            if gui.search_match(r.code, "sensor", r.name)}
    assert hit.status_off in hits
    # the whole group shares that status byte — all 4 siblings qualify
    assert sum(1 for r in rows if r.status_off == hit.status_off) == 4


def test_main_rows_carry_names():
    gui = load_gui()
    rows = gui.build_main_rows(STOCK.read_bytes())
    named = {r.code: r.name for r in rows if r.name}
    # 63 of 64 main codes named from the puppy DTC dictionary (BMW sections
    # for manufacturer codes, generic section for standard SAE codes)
    assert len(named) >= 60
    assert named.get("1251") == \
        "Charge-air pressure actuator Activation: Short circuit to positive"
    assert named.get("0192") == 'Fuel rail pressure sensor "A" circuit low'
    assert named.get("3000") == "DME: Vehicle speed, plausibility"  # ista wins
    assert named.get("1490", "") == ""   # no source covers it — stays blank


def test_checksum_warning_constant():
    gui = load_gui()
    assert "checksums not recomputed" in gui.CHECKSUM_WARNING.lower()
    assert "cksum" in gui.CHECKSUM_WARNING.lower()


def test_classify_diff_by_region():
    gui = load_gui()
    assert gui.classify_diff(gui.Diff("status", gui.STAT_LO, 0x06, 0, "")) == "status"
    assert gui.classify_diff(gui.Diff("code", gui.MAIN_LO, 0x0402, 0, "")) == "main-code"
    assert gui.classify_diff(gui.Diff("code", gui.CODE_LO, 0x4159, 0, "")) == "dense-code"


def test_format_table_csv():
    gui = load_gui()
    out = gui.format_table_csv(("a", "b"), [("1", "2"), ("3", "4")])
    assert out == "a,b\n1,2\n3,4\n"


def test_status_view_rows_geometry():
    gui = load_gui()
    data = bytearray(STOCK.read_bytes())
    rows = gui.status_view_rows(data)
    assert len(rows) == gui.STAT_HI - gui.STAT_LO == 282
    off, val, codes = rows[0]
    assert off == gui.STAT_LO and val == data[gui.STAT_LO]
    assert codes == tuple(gui.group_codes(data, gui.CODE_LO))
    data[gui.STAT_LO + 1] = 0x06
    assert gui.status_view_rows(data)[1][1] == 0x06


def test_notes_round_trip_and_recovery(tmp_path):
    gui = load_gui()
    p = tmp_path / "x.bin"
    assert gui.notes_path(str(p)) == str(p) + ".notes.json"
    assert gui.load_notes(str(p)) == {}                    # missing -> empty
    Path(str(p) + ".notes.json").write_text("{not json")
    assert gui.load_notes(str(p) + ".notes.json") == {}    # corrupt -> empty
    gui.save_notes(str(p) + ".notes.json", {"4159": "removed for DPF delete"})
    assert gui.load_notes(str(p) + ".notes.json") == {"4159": "removed for DPF delete"}


def test_stock_dense_status_distribution_anchor():
    """Measured 2026-12-25: 277 nonzero / 5 zero across all 282 dense status
    bytes. Refutes the old 'stock statuses are all zero' claim (review #8)."""
    gui = load_gui()
    data = STOCK.read_bytes()
    vals = [data[o] for o in range(gui.STAT_LO, gui.STAT_HI)]
    assert len(vals) == 282
    assert sum(1 for v in vals if v) == 277
    assert sum(1 for v in vals if v == 0) == 5


def test_main_row_tags_pink_when_zeroed():
    """User request: disabled MAIN rows recolor pink like dense rows.
    Main disable zeroes every code occurrence; all-zero -> 'dis', else 'row'."""
    gui = load_gui()
    data = STOCK.read_bytes()
    row = gui.build_main_rows(data)[0]
    work = bytearray(data)
    assert gui.main_row_tags(row, work) == ("row",)
    for o in row.offs:
        work[o] = 0
        work[o + 1] = 0
    assert gui.main_row_tags(row, work) == ("dis",)


def test_dense_bands_alternate_per_visible_group():
    """Fix: the band must flip at every visible group boundary in panel
    order. Absolute status-byte parity collided for 81 adjacent visible-group
    pairs (48 of 282 status bytes have no listed codes), so bands did not
    correspond to DTC groups — disabling one exposed the mismatch."""
    gui = load_gui()
    data = STOCK.read_bytes()
    rows = gui.build_dense_rows(data)
    work = bytearray(data)
    tags = [gui.dense_row_tags(r, work)[0] for r in rows]
    for i, (r_a, r_b) in enumerate(zip(rows, rows[1:])):
        if r_a.status_off == r_b.status_off:
            assert tags[i] == tags[i + 1]    # one group -> one tag
        elif data[r_a.status_off] and data[r_b.status_off]:
            assert tags[i] != tags[i + 1]    # adjacent enabled groups: band flips
    enabled = [t for r, t in zip(rows, tags) if data[r.status_off]]
    assert len(enabled) > 900
    assert set(enabled) == {"g0", "g1"}


def test_dense_pink_bands_alternate_per_group():
    """User request: disabled dense rows get two alternating pink shades,
    mirroring the green bands — adjacent disabled groups differ."""
    gui = load_gui()
    data = STOCK.read_bytes()
    rows = gui.build_dense_rows(data)
    work = bytearray(data)
    offs = []
    for r in rows:
        if r.status_off not in offs:
            offs.append(r.status_off)
        if len(offs) == 2:
            break
    work[offs[0]] = 0
    work[offs[1]] = 0
    a = next(r for r in rows if r.status_off == offs[0])
    b = next(r for r in rows if r.status_off == offs[1])
    ta, tb = gui.dense_row_tags(a, work)[0], gui.dense_row_tags(b, work)[0]
    assert ta in ("d0", "d1") and tb in ("d0", "d1")
    assert ta != tb


def test_dense_row_tags_pink_when_disabled():
    """Feature batch 2 (user decision): cleared status byte -> pink 'dis'
    tag; enabled rows keep the alternating green band tags."""
    gui = load_gui()
    data = STOCK.read_bytes()
    rows = gui.build_dense_rows(data)
    row = rows[0]   # any row; synthesize both states on its status byte
    work = bytearray(data)
    work[row.status_off] = 0
    assert gui.dense_row_tags(row, work) == (("d0",) if row.band == 0 else ("d1",))
    work[row.status_off] = 0x06
    assert gui.dense_row_tags(row, work)[0] in ("g0", "g1")
    # bands alternate per visible group, so a row from a different group
    # always gets the other band
    other = next(r for r in rows[1:] if r.status_off != row.status_off)
    work[other.status_off] = 0x06
    assert gui.dense_row_tags(other, work)[0] != gui.dense_row_tags(row, work)[0]


def test_parse_code_list_mirrors_cli_scanning(tmp_path):
    """Audit C4: GUI list parsing must match dtc_delete.load_codes scanning
    (END tokens, first 4-hex, '#' comments) and dedupe case-insensitively."""
    gui = load_gui()
    f = tmp_path / "codes.txt"
    f.write_text("# header\n"
                 "4159\n"
                 "Some name 0x0CDE72 4159 signal\n"
                 "p0001\n"          # 5 chars — not a code token
                 "4159\n"           # duplicate
                 "0abc\n")          # distinct (lowercase kept as-is)
    assert gui.parse_code_list(str(f)) == ["4159", "0abc"]


def test_parse_code_list_rejects_non_utf8(tmp_path):
    gui = load_gui()
    f = tmp_path / "bad.txt"
    f.write_bytes(b"\xff\xfe 4159\n")
    with pytest.raises(UnicodeDecodeError):
        gui.parse_code_list(str(f))


def test_plan_and_apply_batch_delete():
    """Batch delete mirrors dtc_delete.delete semantics exactly; undo entries
    are plain byte offsets so restore_all recovers the original image."""
    gui = load_gui()
    data = STOCK.read_bytes()
    dense, main = gui.scan(data)
    v_dense = next(v for v, o in dense.items() if data[gui.status_for(o)])
    v_noop = next(v for v, o in dense.items() if data[gui.status_for(o)] == 0)
    v_main = next(iter(main))
    absent = next(v for v in range(0x10000) if v not in dense and v not in main)
    codes = [f"{v_dense:04X}", f"{v_main:04X}", f"{v_noop:04X}", f"{absent:04X}"]
    plan = gui.plan_batch_delete(data, codes)
    assert [action for _, action, _ in plan] == ["dense", "main", "noop", None]
    work = bytearray(data)
    undo = {}
    assert gui.apply_batch_delete(work, codes, undo) == 2
    assert work[gui.status_for(dense[v_dense])] == 0
    assert work[gui.status_for(dense[v_noop])] == 0   # untouched, was already 0
    assert all(work[o] == 0 and work[o + 1] == 0 for o in main[v_main])
    gui.restore_all(work, undo)
    assert bytes(work) == data


def test_non_dtc_slots_counts_and_values():
    """Audit C10: 1128 dense slots minus the 934 listed = 194 non-DTC slots,
    values read from the data (read-only view material)."""
    gui = load_gui()
    data = STOCK.read_bytes()
    slots = gui.non_dtc_slots(data)
    assert len(slots) == 194
    listed = {off for off, _ in gui._dense_list_codes()}
    assert all(off not in listed for off, _ in slots)
    assert all(val == gui.u16(data, off) for off, val in slots)


def test_settings_missing_file_defaults_to_light(tmp_path):
    gui = load_gui()
    assert gui.load_settings(str(tmp_path / "absent.json")) == {"dark_mode": False}


def test_settings_corrupt_file_defaults_to_light(tmp_path):
    gui = load_gui()
    p = tmp_path / "s.json"
    p.write_text("{oops")
    assert gui.load_settings(str(p)) == {"dark_mode": False}


def test_settings_non_dict_defaults_to_light(tmp_path):
    gui = load_gui()
    p = tmp_path / "s.json"
    p.write_text("[1, 2]")
    assert gui.load_settings(str(p)) == {"dark_mode": False}


def test_settings_reads_dark_mode_true(tmp_path):
    gui = load_gui()
    p = tmp_path / "s.json"
    p.write_text('{"dark_mode": true}')
    assert gui.load_settings(str(p)) == {"dark_mode": True}


def test_settings_bad_dark_value_defaults_false(tmp_path):
    gui = load_gui()
    p = tmp_path / "s.json"
    p.write_text('{"dark_mode": "yes"}')
    assert gui.load_settings(str(p)) == {"dark_mode": False}


def test_settings_roundtrip(tmp_path):
    gui = load_gui()
    p = tmp_path / "s.json"
    gui.save_settings({"dark_mode": True}, str(p))
    assert gui.load_settings(str(p)) == {"dark_mode": True}


def test_settings_save_leaves_no_temp_file(tmp_path):
    gui = load_gui()
    p = tmp_path / "s.json"
    gui.save_settings({"dark_mode": False}, str(p))
    assert not (tmp_path / "s.json.tmp").exists()


def test_tag_backgrounds_light_matches_current_colors():
    """Light mode is frozen: the dict must carry exactly the colors the GUI
    already ships, so the toggle can never change light-mode appearance."""
    gui = load_gui()
    tags = gui.tag_backgrounds(False)
    assert tags["row"] == "#e8eef7"
    assert tags["g0"] == "#eaf3ea" and tags["g1"] == "#d8e6d8"
    assert tags["d0"] == "#f5d8e2" and tags["d1"] == "#e3c8d4"
    assert tags["dis"] == "#f5d8e2"


def test_tag_backgrounds_dark_recolors_every_tag():
    gui = load_gui()
    light, dark = gui.tag_backgrounds(False), gui.tag_backgrounds(True)
    assert set(dark) == set(light) == {"row", "g0", "g1", "d0", "d1", "dis"}
    assert all(dark[t] != light[t] for t in light)
