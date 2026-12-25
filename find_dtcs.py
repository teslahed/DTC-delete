#!/usr/bin/env python3
"""
Find DTC code offsets in a firmware .bin file.

DTC codes are stored as 2-byte big-endian values. This script searches
for all occurrences of one or more DTC codes and reports their file offsets
plus surrounding hex context so you can verify they're real table entries.

Usage:
    python3 find_dtcs.py input.bin 0x0402 0x0401 0x0545 ...
    python3 find_dtcs.py input.bin 0402 0401 0545 ...   (0x prefix optional)
"""
import sys


def find_code(data, code):
    """Return list of (offset, context_hex) for every occurrence of code (2 bytes BE)."""
    hb = code.to_bytes(2, 'big')
    offsets = []
    i = 0
    while True:
        i = data.find(hb, i)
        if i < 0:
            break
        # Show 8 bytes before and 8 after for context
        lo = max(0, i - 8)
        hi = min(len(data), i + 10)
        ctx = data[lo:hi].hex(' ')
        offsets.append((i, ctx))
        i += 1  # advance by 1 to find overlapping occurrences
    return offsets


def main():
    if len(sys.argv) < 3:
        print(f"Usage: {sys.argv[0]} input.bin <DTC code> [more codes...]")
        print("  DTC codes can be given as 0x0402 or just 0402")
        print("  Example: python3 find_dtcs.py my.bin 0402 0401 0545 0546")
        sys.exit(1)

    bin_path = sys.argv[1]
    with open(bin_path, 'rb') as f:
        data = f.read()

    print(f"File: {bin_path} ({len(data):,} bytes)\n")

    for arg in sys.argv[2:]:
        s = arg.lower()
        if s.startswith('0x'):
            s = s[2:]
        try:
            code = int(s, 16)
        except ValueError:
            print(f"  SKIP invalid code: {arg}")
            continue

        if code > 0xFFFF:
            print(f"  SKIP {arg}: value > 0xFFFF (not a 2-byte code)")
            continue

        hits = find_code(data, code)
        print(f"DTC 0x{code:04X}: {len(hits)} occurrence(s)")
        for off, ctx in hits:
            print(f"   offset 0x{off:07X}  context: {ctx}")
        print()

    # Also scan for any 2-byte value that looks like a DTC (nonzero, appears
    # multiple times, surrounded by zeros) as a bonus hint.
    print("--- Bonus: repeated 2-byte values surrounded by zeros (possible table entries) ---")
    seen = {}
    n = len(data)
    for i in range(n - 1):
        b0, b1 = data[i], data[i + 1]
        if b0 == 0 and b1 == 0:
            continue
        val = (b0 << 8) | b1
        # Only consider values in the real DTC ranges: main P-codes
        # (0x0400-0x05FF) and dense codes (0x4000-0x4DFF). The old
        # 0x1000-0x3000 band matched zero real DTCs (verified 2026-12-25).
        if not (0x0400 <= val <= 0x05FF or 0x4000 <= val <= 0x4DFF):
            continue
        left_zero = (i > 0 and data[i - 1] == 0) or i == 0
        right_zero = (i + 2 < n and data[i + 2] == 0) or i + 2 >= n
        if left_zero and right_zero:
            seen.setdefault(val, []).append(i)

    # Show values that appear 2+ times (likely table entries, not coincidental)
    repeated = {v: offs for v, offs in seen.items() if len(offs) >= 2}
    if repeated:
        for val in sorted(repeated):
            offs = repeated[val]
            print(f"   0x{val:04X}: {len(offs)} hits at "
                  + ", ".join(f"0x{o:07X}" for o in offs[:6])
                  + (f" ..." if len(offs) > 6 else ""))
    else:
        print("   (none found)")


if __name__ == "__main__":
    main()
