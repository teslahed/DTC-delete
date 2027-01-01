#!/usr/bin/env python3
"""
EDC16C35 DTC-delete tool — code-value driven, minimal & reversible.

Deletion mechanism (reverse-engineered from stock.bin / sved / remap and
verified byte-for-byte):

  DENSE chassis bank  (codes 0xCDE72..0xCE742, 934 DTCs)
      Each code has a status byte in the table 0xCE742..0xCE85B (282 bytes),
      and every status byte covers 4 consecutive codes (a "group").  Deleting
      a code CLEARS its status byte only — the 2-byte code stays intact.  This
      hides the code and its 3 group siblings.  Reversible: restore the byte.
          status_off = 0xCE742 + ((code_off - 0xCDE72) // 2) // 4

  MAIN P-code table  (codes 0xCD740..0xCDE72, 64 codes)
      Sparse bare 2-byte codes with NO status byte.  Deleting a code ZEROS its
      2-byte code (all occurrences).  Reversible: restore the bytes.

Usage:
    python3 dtc_delete.py input.bin output.bin CODE [CODE ...]
    python3 dtc_delete.py input.bin output.bin CODE [CODE ...] --dry-run
    python3 dtc_delete.py input.bin output.bin CODE... --emit-patch p.patch
    python3 dtc_delete.py --apply-patch p.patch input.bin output.bin

Output must be a NEW file; --force allows overwriting an existing output.
CODE is a 4-hex-digit DTC value, e.g. 4159, 0402.
"""

import datetime
import hashlib
import os
import sys
import re

HERE = os.path.dirname(os.path.abspath(__file__))
CODE_RE = re.compile(r'[0-9A-Fa-f]{4}')

# Hard rule (AGENTS.md): the tool only ever writes to a NEW file — never over
# the input and never over a baseline. Mirrors the GUI's save guards.
BASELINES = ("stock.bin",
             "bin/stage1-DPF-EGR-4159-YK10KMXremap.bin",
             "bin/SVEDIT_DPF_OFF_EGR_OFF_Reworkfile.bin",
             "bin/stage1--YK10KMXorig.bin")

CODE_LO, CODE_HI   = 0xCDE72, 0xCE742   # dense code region [lo, hi)
STAT_LO, STAT_HI   = 0xCE742, 0xCE85C   # dense status table [lo, hi), 282 bytes
MAIN_LO, MAIN_HI   = 0xCD740, 0xCDE72   # main P-code region [lo, hi)


def u16(b, o):
    return (b[o] << 8) | b[o + 1]


def scan(data):
    """Build code -> offset maps for the main and dense regions."""
    dense = {}   # value -> offset (dense codes appear once)
    main = {}    # value -> [offsets] (a value may repeat)
    for o in range(CODE_LO, CODE_HI, 2):
        v = u16(data, o)
        if v:
            dense.setdefault(v, o)
    for o in range(MAIN_LO, MAIN_HI, 2):
        v = u16(data, o)
        if v:
            main.setdefault(v, []).append(o)
    return dense, main


def status_for(dense_off):
    return STAT_LO + ((dense_off - CODE_LO) // 2) // 4


def group_codes(data, dense_off):
    """The 4 code values sharing dense_off's status byte."""
    idx = (dense_off - CODE_LO) // 2
    base = CODE_LO + (idx // 4) * 4 * 2
    return [u16(data, base + 2 * k) for k in range(4)]


def delete(data, code, dry=False):
    """Delete one code value. Returns (action, detail) or (None, reason)."""
    dense, main = scan(data)
    v = int(code, 16)

    if v in dense:
        off = dense[v]
        st = status_for(off)
        grp = group_codes(data, off)
        cur = data[st]
        if cur == 0:
            # Already hidden — a no-op, not a delete (GUI toggle_dense
            # returns False for the same case; the tools must agree).
            return ("noop", f"{v:04X} @{off:05X}  status 0x{st:05X} "
                            f"already 0x00 — nothing to clear")
        if not dry:
            data[st] = 0
        return ("dense", f"{v:04X} @{off:05X}  status 0x{st:05X} "
                         f"0x{cur:02X}->0x00  hides group "
                         + " ".join(f"{c:04X}" for c in grp))

    if v in main:
        offs = main[v]
        if not dry:
            for o in offs:
                data[o] = 0
                data[o + 1] = 0
        return ("main", f"{v:04X} @{[hex(o) for o in offs]}  zeroed 2-byte code")

    return (None, f"{code} not present in main or dense region")


def change_comment(original, o):
    """Best-effort label for a changed byte: the code it belongs to."""
    if STAT_LO <= o < STAT_HI:
        base = CODE_LO + ((o - STAT_LO) // 4) * 8
        for k in range(4):
            code = u16(original, base + 2 * k)
            if code:
                return f"{code:04X} dense status-clear"
        return "dense status-clear"
    if MAIN_LO <= o < MAIN_HI:
        return f"{u16(original, o & ~1):04X} main zero"
    return "byte change"


def format_patch(original, data, in_path):
    """Human-readable patch text for every byte change original->data:
    header (version, source md5, date, count) then `offset old new  # comment`
    lines. Offsets are 6 hex digits, bytes 2."""
    changes = [(o, original[o], data[o]) for o in range(len(original))
               if original[o] != data[o]]
    lines = [
        "# DTC-delete patch v1",
        f"# source: {in_path} md5 {hashlib.md5(original).hexdigest()}",
        f"# generated: {datetime.date.today().isoformat()}",
        f"# {len(changes)} changes",
    ]
    for o, old, new in changes:
        lines.append(f"{o:06X} {old:02X} {new:02X}  # {change_comment(original, o)}")
    return "\n".join(lines) + "\n"


def format_patch_json(original, data, in_path):
    """JSON patch for every byte change original->data."""
    import json
    changes = [(o, original[o], data[o]) for o in range(len(original))
               if original[o] != data[o]]
    patch = {
        "version": 1,
        "source": in_path,
        "source_md5": hashlib.md5(original).hexdigest(),
        "generated": datetime.date.today().isoformat(),
        "changes": [
            {"offset": o, "old": old, "new": new, "comment": change_comment(original, o)}
            for o, old, new in changes
        ],
    }
    return json.dumps(patch, indent=2)


class PatchError(Exception):
    """Malformed patch file."""


def parse_patch(text):
    """Parse patch text -> list of (offset, old, new). Raises PatchError on
    anything malformed. Comments (#...) and blank lines are ignored; the
    version header must be the first non-blank line."""
    entries, seen = [], set()
    version_seen = False
    for lineno, raw in enumerate(text.splitlines(), 1):
        line = raw.strip()
        if not line:
            continue
        if line.startswith('#'):
            if not version_seen:
                if line == "# DTC-delete patch v1":
                    version_seen = True
                elif line.startswith("# DTC-delete patch"):
                    raise PatchError(f"line {lineno}: unsupported patch "
                                     f"version (expected v1)")
            continue
        body = line.split('#')[0].strip()
        if not version_seen:
            raise PatchError(f"line {lineno}: change line before the "
                             f"'# DTC-delete patch v1' header")
        m = re.fullmatch(r'([0-9A-Fa-f]{6})\s+([0-9A-Fa-f]{2})\s+'
                         r'([0-9A-Fa-f]{2})', body)
        if not m:
            raise PatchError(f"line {lineno}: malformed change line "
                             f"{line!r}")
        off, old, new = (int(g, 16) for g in m.groups())
        if old == new:
            raise PatchError(f"line {lineno}: old == new (0x{old:02X}) "
                             f"at {off:06X}")
        if off in seen:
            raise PatchError(f"line {lineno}: duplicate offset {off:06X}")
        seen.add(off)
        entries.append((off, old, new))
    if not version_seen:
        raise PatchError("missing '# DTC-delete patch v1' header")
    return entries


def main():
    argv = sys.argv[1:]
    dry = "--dry-run" in argv
    argv = [a for a in argv if a != "--dry-run"]
    force = "--force" in argv
    argv = [a for a in argv if a != "--force"]

    status_mode = "--status" in argv
    argv = [a for a in argv if a != "--status"]

    json_output = "--json" in argv
    argv = [a for a in argv if a != "--json"]

    emit_patch = None
    if "--emit-patch" in argv:
        i = argv.index("--emit-patch")
        if i + 1 >= len(argv):
            print("--emit-patch needs a patch path argument", file=sys.stderr)
            sys.exit(2)
        emit_patch = argv[i + 1]
        argv = argv[:i] + argv[i + 2:]

    apply_patch = None
    if "--apply-patch" in argv:
        i = argv.index("--apply-patch")
        if i + 1 >= len(argv):
            print("--apply-patch needs a patch path argument", file=sys.stderr)
            sys.exit(2)
        apply_patch = argv[i + 1]
        argv = argv[:i] + argv[i + 2:]

    if status_mode:
        # --status requires: input.bin CODE [CODE...]
        if len(argv) < 2:
            print("Usage: dtc_delete.py input.bin --status CODE [CODE...]", file=sys.stderr)
            sys.exit(1)
        in_path = argv[0]
        codes = argv[1:]
        for code in codes:
            if not CODE_RE.fullmatch(code):
                print(f"Invalid code {code!r}: expected a 4-hex-digit code "
                      f"(e.g. 4159).", file=sys.stderr)
                sys.exit(2)
        
        with open(in_path, "rb") as f:
            data = bytearray(f.read())
        
        if len(data) < STAT_HI:
            print(f"{in_path} is smaller than the DTC regions "
                  f"({len(data)} < {STAT_HI} bytes) — not a valid flash dump.",
                  file=sys.stderr)
            sys.exit(2)
        if not (any(u16(data, o) for o in range(MAIN_LO, MAIN_HI, 2))
                and any(u16(data, o) for o in range(CODE_LO, CODE_HI, 2))):
            print(f"{in_path} has no codes in the DTC regions (main and dense) — "
                  f"not a valid EDC16 dump.", file=sys.stderr)
            sys.exit(2)

        for code in codes:
            action, detail = delete(data, code, dry=True)
            if action is None:
                print(f"  SKIP  {detail}")
            elif action == "noop":
                print(f"  NOOP  {detail}")
            else:
                state = "enabled" if action in ("dense", "main") else "unknown"
                print(f"  {action.upper():5} {detail} ({state})")
        return

    if len(argv) < 2:
        print(__doc__)
        sys.exit(1)

    in_path, out_path = argv[0], argv[1]

    # Never overwrite the input, never touch a baseline bin. normcase on both
    # sides so Windows case differences cannot slip a guard (nit 14).
    def _norm(p):
        return os.path.normcase(os.path.realpath(p))

    if _norm(out_path) == _norm(in_path):
        print(f"Refusing to overwrite the input file ({in_path}) — "
              f"choose a NEW output path.", file=sys.stderr)
        sys.exit(2)
    baselines = {_norm(os.path.join(HERE, b)) for b in BASELINES}
    if _norm(out_path) in baselines:
        print(f"Refusing baseline target ({out_path}) — stock.bin and the "
              f"reference bins are never written.", file=sys.stderr)
        sys.exit(2)
    # Nit 17: the tool only ever writes to a NEW file; --force overrides.
    if os.path.exists(out_path) and not force:
        print(f"Refusing to overwrite existing file ({out_path}) — choose a "
              f"NEW output path, or pass --force.", file=sys.stderr)
        sys.exit(2)

    extra = argv[2:]
    entries = None
    if apply_patch:
        if extra or emit_patch:
            print("--apply-patch cannot be combined with code arguments "
                  "or --emit-patch.", file=sys.stderr)
            sys.exit(2)
        try:
            with open(apply_patch, encoding="utf-8") as f:
                patch_text = f.read()
        except (OSError, UnicodeDecodeError) as e:
            print(f"Cannot read patch {apply_patch}: {e}", file=sys.stderr)
            sys.exit(2)
        try:
            entries = parse_patch(patch_text)
        except PatchError as e:
            print(f"Invalid patch: {e}", file=sys.stderr)
            sys.exit(2)
    else:
        for code in extra:
            if not CODE_RE.fullmatch(code):
                print(f"Invalid code {code!r}: expected a 4-hex-digit code "
                      f"(e.g. 4159).", file=sys.stderr)
                sys.exit(2)

        codes = list(extra)

    with open(in_path, "rb") as f:
        data = bytearray(f.read())
    original = bytes(data)   # snapshot for --emit-patch diffs

    # Same gate as the GUI open path (review #2, bugcheck #3): refuse before
    # scan() can index out of range, and refuse files whose code regions are
    # empty — main AND dense, matching the GUI's looks_like_edc16 (a dump with
    # codes in only one region is not a valid EDC16 dump).
    if len(data) < STAT_HI:
        print(f"{in_path} is smaller than the DTC regions "
              f"({len(data)} < {STAT_HI} bytes) — not a valid flash dump.",
              file=sys.stderr)
        sys.exit(2)
    if not (any(u16(data, o) for o in range(MAIN_LO, MAIN_HI, 2))
            and any(u16(data, o) for o in range(CODE_LO, CODE_HI, 2))):
        print(f"{in_path} has no codes in the DTC regions (main and dense) — "
              f"not a valid EDC16 dump.", file=sys.stderr)
        sys.exit(2)

    if entries is not None:
        # Strict verification: every `old` byte must match, or nothing is
        # written. Already-applied bytes are reported, not double-counted.
        mismatches, applied, already = [], 0, 0
        for off, old, new in entries:
            if off >= len(data):
                mismatches.append((off, None, old, new))
                continue
            cur = data[off]
            if cur == old:
                data[off] = new
                applied += 1
            elif cur == new:
                already += 1
                print(f"  ALREADY-APPLIED {off:06X} already 0x{new:02X}")
            else:
                mismatches.append((off, cur, old, new))
        if mismatches:
            for off, cur, old, _new in mismatches:
                has = ("beyond end of bin" if cur is None
                       else f"has 0x{cur:02X}")
                print(f"  MISMATCH {off:06X}: {has}, expected 0x{old:02X}",
                      file=sys.stderr)
            print(f"Aborted: {len(mismatches)} mismatch(es) — nothing "
                  f"written.", file=sys.stderr)
            sys.exit(2)
        if dry:
            for off, old, new in entries:
                print(f"  WOULD-APPLY {off:06X} 0x{old:02X}->0x{new:02X}")
            print(f"\nDry run: {applied} would apply, {already} "
                  f"already-applied. No file written.")
            return
        try:
            with open(out_path, "wb") as f:
                f.write(data)
        except OSError as e:
            print(f"Cannot write output {out_path}: {e}", file=sys.stderr)
            sys.exit(2)
        print(f"\nWrote {out_path} ({applied} applied, {already} "
              f"already-applied)")
        return

    ok = skipped = dups = 0
    seen = set()
    for code in codes:
        if code.upper() in seen:
            if not json_output:
                print(f"  DUP   {code} already handled — no second action")
            dups += 1
            continue
        seen.add(code.upper())
        action, detail = delete(data, code, dry=dry)
        if action is None:
            if not json_output:
                print(f"  SKIP  {detail}")
            skipped += 1
        elif action == "noop":
            if not json_output:
                print(f"  NOOP  {detail}")
            skipped += 1
        else:
            if not json_output:
                print(f"  {action.upper():5} {detail}")
            ok += 1

    if dry:
        if not json_output:
            print(f"\nDry run: {ok} would delete, {skipped} skipped, "
                  f"{dups} duplicate(s). No file written.")
        if emit_patch:
            # Dry runs don't mutate `data`, so simulate the edits on a copy
            # to preview the patch. Dedupe is irrelevant for a byte diff.
            sim = bytearray(original)
            for code in codes:
                delete(sim, code, dry=False)
            if json_output:
                print(format_patch_json(original, sim, in_path))
            else:
                print("\nPatch (dry-run, not written):")
                print(format_patch(original, sim, in_path), end="")
        return

    if emit_patch and os.path.exists(emit_patch) and not force:
        print(f"Refusing to overwrite existing patch ({emit_patch}) — choose "
              f"a NEW patch path, or pass --force.", file=sys.stderr)
        sys.exit(2)

    try:
        with open(out_path, "wb") as f:
            f.write(data)
    except OSError as e:
        print(f"Cannot write output {out_path}: {e}", file=sys.stderr)
        sys.exit(2)
    if emit_patch:
        try:
            with open(emit_patch, "w", encoding="utf-8") as f:
                if json_output:
                    f.write(format_patch_json(original, data, in_path))
                else:
                    f.write(format_patch(original, data, in_path))
        except OSError as e:
            print(f"Cannot write patch {emit_patch}: {e}", file=sys.stderr)
            try:
                os.unlink(out_path)   # no orphan output on patch failure
            except OSError:
                pass
            sys.exit(2)
    print(f"\nWrote {out_path}  ({ok} deleted, {skipped} skipped, "
          f"{dups} duplicate(s))")


if __name__ == "__main__":
    main()