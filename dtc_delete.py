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
import sys

from core import (CODE_HI, CODE_LO, CODE_RE, MAIN_HI, MAIN_LO, STAT_HI, STAT_LO,
                  BASELINES, CHECKSUM_WARNING, HERE, delete, format_patch,
                  format_patch_json, looks_like_edc16, parse_patch, PatchError,
                  save_guard, scan, status_for, u16)


def main():
    argv = sys.argv[1:]
    dry = "--dry-run" in argv
    argv = [a for a in argv if a != "--dry-run"]
    force = "--force" in argv
    argv = [a for a in argv if a != "--force"]

    status_mode = "--status" in argv
    argv = [a for a in argv if a != "--status"]

    list_codes_mode = "--list-codes" in argv
    argv = [a for a in argv if a != "--list-codes"]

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

    if list_codes_mode:
        # --list-codes requires: input.bin
        if len(argv) < 1:
            print("Usage: dtc_delete.py input.bin --list-codes", file=sys.stderr)
            sys.exit(1)
        in_path = argv[0]
        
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

        dense, main = scan(data)
        for v, off in dense.items():
            st = status_for(off)
            cur = data[st]
            state = "enabled" if cur else "disabled"
            print(f"DENSE {v:04X} @{off:05X} status 0x{st:05X}={cur:02X} ({state})")
        for v, offs in main.items():
            off = offs[0]
            enabled = any(data[o] or data[o+1] for o in offs)
            state = "enabled" if enabled else "disabled"
            print(f"MAIN  {v:04X} @{off:05X} ({state})")
        return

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
                if not json_output:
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
            if not json_output:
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
        if not json_output:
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
    if not json_output:
        print(f"\nWrote {out_path}  ({ok} deleted, {skipped} skipped, "
              f"{dups} duplicate(s))")


if __name__ == "__main__":
    import os
    main()