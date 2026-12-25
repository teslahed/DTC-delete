"""Ensure the launcher icons exist: assets/icon.png and assets/icon.ico.

Standard library only. Any 8-bit PNG is accepted (gray, RGB, palette,
gray+alpha, RGBA; interlaced or not). If the user has not supplied
assets/icon.png yet, a simple default square is generated so the shortcut
never points at a missing icon; replace it with the real PNG and rerun to
rebuild icon.ico. icon.ico is
built with nearest-neighbour scaling into uncompressed 32-bit entries (16/32/
48/256 px), the most widely supported ICO layout. Run from the project root:
`python3 tools/make_icons.py`.
"""

import struct
import zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
SOURCE = ASSETS / "icon.png"
TARGET = ASSETS / "icon.ico"
SIZES = (16, 32, 48, 256)
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
WHITE = (255, 255, 255)


def default_png(width: int = 256, height: int = 256) -> bytes:
    """A simple placeholder: dark background, amber inner square."""
    background = (34, 48, 68, 255)
    accent = (232, 184, 75, 255)
    inset = width // 5
    rows = bytearray()
    for y in range(height):
        rows.append(0)  # filter type 0
        for x in range(width):
            inside = inset <= x < width - inset and inset <= y < height - inset
            rows += bytes(accent if inside else background)
    return _png(width, height, rows)


def _png(width: int, height: int, rows: bytearray) -> bytes:
    def chunk(tag: bytes, body: bytes) -> bytes:
        return struct.pack(">I", len(body)) + tag + body + struct.pack(">I", zlib.crc32(tag + body) & 0xFFFFFFFF)

    ihdr = struct.pack(">IIBBBBB", width, height, 8, 6, 0, 0, 0)
    return PNG_SIGNATURE + chunk(b"IHDR", ihdr) + chunk(b"IDAT", zlib.compress(bytes(rows), 9)) + chunk(b"IEND", b"")


ADAM7 = [(0, 0, 8, 8), (4, 0, 8, 8), (0, 4, 4, 8), (2, 0, 4, 4),
         (0, 2, 2, 4), (1, 0, 2, 2), (0, 1, 1, 2)]


def load_rgba(path: Path) -> tuple[int, int, list[bytearray]]:
    """Decode any 8-bit PNG — gray, RGB, palette, gray+alpha or RGBA,
    interlaced or not — into RGBA rows (4 bytes/pixel), the format
    scaled_pixels expects."""
    data = path.read_bytes()
    if data[:8] != PNG_SIGNATURE:
        raise ValueError(f"{path} is not a PNG file")
    pos, width, height, depth, colour, interlace = 8, 0, 0, 8, 6, 0
    idat, plte = [], None
    while pos < len(data):
        length = struct.unpack(">I", data[pos:pos + 4])[0]
        tag = data[pos + 4:pos + 8]
        body = data[pos + 8:pos + 8 + length]
        if tag == b"IHDR":
            width, height, depth, colour, _, _, interlace = struct.unpack(">IIBBBBB", body)
        elif tag == b"PLTE":
            plte = body
        elif tag == b"IDAT":
            idat.append(body)
        elif tag == b"IEND":
            break
        pos += 12 + length

    if depth != 8:
        raise ValueError(f"{depth}-bit PNG not supported — save an 8-bit PNG")
    channels = {0: 1, 2: 3, 3: 1, 4: 2, 6: 4}.get(colour)
    if channels is None:
        raise ValueError(f"PNG colour type {colour} not supported")
    if colour == 3 and not plte:
        raise ValueError("palette PNG without a PLTE chunk")

    raw = zlib.decompress(b"".join(idat))
    canvas: list[list] = [[None] * width for _ in range(height)]
    passes = ADAM7 if interlace else [(0, 0, 1, 1)]
    pos = 0
    for xstart, ystart, xstep, ystep in passes:
        pw = (width - xstart + xstep - 1) // xstep if width > xstart else 0
        ph = (height - ystart + ystep - 1) // ystep if height > ystart else 0
        stride = pw * channels
        prev = bytearray(stride)
        for py in range(ph):
            kind = raw[pos]
            pos += 1
            line = bytearray(raw[pos:pos + stride])
            pos += stride
            _unfilter(kind, line, prev, channels)
            prev = line
            y = ystart + py * ystep
            for px in range(pw):
                canvas[y][xstart + px * xstep] = line[px * channels:(px + 1) * channels]

    rows = []
    for y in range(height):
        row = bytearray()
        for px in canvas[y]:
            row += _to_rgba(px, colour, plte)
        rows.append(row)
    return width, height, rows


def _to_rgba(px, colour: int, plte) -> bytes:
    if colour == 0:                      # gray
        g = px[0]
        return bytes((g, g, g, 255))
    if colour == 2:                      # RGB
        return bytes(px) + b"\xff"
    if colour == 3:                      # palette
        return bytes(plte[px[0] * 3:px[0] * 3 + 3]) + b"\xff"
    if colour == 4:                      # gray + alpha
        g, a = px
        return bytes((g, g, g, a))
    return bytes(px)                     # colour 6: already RGBA


def _unfilter(kind: int, line: bytearray, prev: bytearray, bpp: int = 4) -> None:
    if kind == 0:
        return
    for i in range(len(line)):
        a = line[i - bpp] if i >= bpp else 0
        b = prev[i]
        c = prev[i - bpp] if i >= bpp else 0
        if kind == 1:
            predicted = a
        elif kind == 2:
            predicted = b
        elif kind == 3:
            predicted = (a + b) >> 1
        elif kind == 4:
            p = a + b - c
            pa, pb, pc = abs(p - a), abs(p - b), abs(p - c)
            predicted = a if pa <= pb and pa <= pc else (b if pb <= pc else c)
        else:
            raise ValueError(f"unknown PNG filter type {kind}")
        line[i] = (line[i] + predicted) & 0xFF


def scaled_pixels(rows: list[bytearray], width: int, height: int, size: int) -> list[list[tuple[int, int, int]]]:
    """Nearest-neighbour fit of the whole image inside the square, centred."""
    scale = size / max(width, height)
    out_w, out_h = max(1, round(width * scale)), max(1, round(height * scale))
    left, top = (size - out_w) // 2, (size - out_h) // 2
    canvas = [[WHITE] * size for _ in range(size)]
    for dy in range(out_h):
        row = rows[min(int((dy + 0.5) / scale), height - 1)]
        for dx in range(out_w):
            x = min(int((dx + 0.5) / scale), width - 1)
            i = x * 4
            a = row[i + 3] / 255
            canvas[top + dy][left + dx] = tuple(
                round(row[i + k] * a + WHITE[k] * (1 - a)) for k in range(3)
            )
    return canvas


def bitmap_entry(pixels: list[list[tuple[int, int, int]]]) -> bytes:
    size = len(pixels)
    header = struct.pack("<IiiHHIIiiII", 40, size, size * 2, 1, 32, 0, 0, 0, 0, 0, 0)
    colour = bytearray()
    for row in reversed(pixels):
        for r, g, b in row:
            colour += bytes((b, g, r, 255))
    mask_row = ((size + 31) // 32) * 4
    return header + bytes(colour) + bytes(mask_row * size)


def ico_bytes(entries: list[tuple[int, bytes]]) -> bytes:
    header = struct.pack("<HHH", 0, 1, len(entries))
    directory = b""
    body = b""
    offset = 6 + 16 * len(entries)
    for size, data in entries:
        dim = size if size < 256 else 0
        directory += struct.pack("<BBBBHHII", dim, dim, 0, 0, 1, 32, len(data), offset)
        body += data
        offset += len(data)
    return header + directory + body


def main() -> None:
    ASSETS.mkdir(parents=True, exist_ok=True)
    if not SOURCE.exists():
        SOURCE.write_bytes(default_png())
        print(f"wrote default {SOURCE} (replace with the real icon, then rerun)")
    width, height, rows = load_rgba(SOURCE)
    entries = [(size, bitmap_entry(scaled_pixels(rows, width, height, size))) for size in SIZES]
    TARGET.write_bytes(ico_bytes(entries))
    print(f"wrote {TARGET}")


if __name__ == "__main__":
    main()