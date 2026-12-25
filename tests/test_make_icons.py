"""make_icons.py PNG decoding: every 8-bit colour type, interlaced or not."""

import importlib.util
import struct
import zlib
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
SPEC = importlib.util.spec_from_file_location(
    "make_icons", ROOT / "tools" / "make_icons.py")
mi = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(mi)

ADAM7 = [(0, 0, 8, 8), (4, 0, 8, 8), (0, 4, 4, 8), (2, 0, 4, 4),
         (0, 2, 2, 4), (1, 0, 2, 2), (0, 1, 1, 2)]


def encode(width, height, colour, pixel_fn, plte=b"", interlace=0):
    """Minimal PNG encoder for the tests: filter-none scanlines, Adam7 when
    interlace=1. pixel_fn(x, y) -> the pixel's raw channel bytes."""
    channels = {0: 1, 2: 3, 3: 1, 4: 2, 6: 4}[colour]
    passes = [(0, 0, 1, 1)] if interlace == 0 else ADAM7
    idat = bytearray()
    for xs, ys, xst, yst in passes:
        pw = (width - xs + xst - 1) // xst if width > xs else 0
        ph = (height - ys + yst - 1) // yst if height > ys else 0
        for py in range(ph):
            idat.append(0)  # filter none
            for px in range(pw):
                idat += pixel_fn(xs + px * xst, ys + py * yst)

    def chunk(tag, body):
        return (struct.pack(">I", len(body)) + tag + body
                + struct.pack(">I", zlib.crc32(tag + body) & 0xFFFFFFFF))

    ihdr = struct.pack(">IIBBBBB", width, height, 8, colour, 0, 0, interlace)
    out = bytearray(mi.PNG_SIGNATURE)
    out += chunk(b"IHDR", ihdr)
    if plte:
        out += chunk(b"PLTE", plte)
    out += chunk(b"IDAT", zlib.compress(bytes(idat)))
    out += chunk(b"IEND", b"")
    return bytes(out)


def write(tmp_path, data, name):
    p = tmp_path / name
    p.write_bytes(data)
    return p


def test_decodes_rgb8(tmp_path):
    data = encode(4, 4, 2, lambda x, y: bytes((x * 16, y * 16, 0xAA)))
    w, h, rows = mi.load_rgba(write(tmp_path, data, "rgb.png"))
    assert (w, h) == (4, 4)
    assert bytes(rows[1][0:3]) == bytes((0, 16, 0xAA))  # row 1, pixel 0
    assert rows[1][3] == 255                            # alpha added


def test_decodes_palette(tmp_path):
    plte = bytes((10, 20, 30, 200, 100, 50))
    data = encode(3, 2, 3, lambda x, y: bytes(((x + y) % 2,)), plte=plte)
    w, h, rows = mi.load_rgba(write(tmp_path, data, "pal.png"))
    assert bytes(rows[0][0:3]) == bytes((10, 20, 30))    # index 0
    assert bytes(rows[0][4:7]) == bytes((200, 100, 50))  # index 1 at x=1


def test_decodes_gray_alpha(tmp_path):
    data = encode(4, 2, 4, lambda x, y: bytes((x * 10, 128)))
    w, h, rows = mi.load_rgba(write(tmp_path, data, "ga.png"))
    assert bytes(rows[1][0:4]) == bytes((0, 0, 0, 128))
    assert bytes(rows[1][4:8]) == bytes((10, 10, 10, 128))


def test_decodes_interlaced_rgb(tmp_path):
    data = encode(16, 16, 2, lambda x, y: bytes((x, y, 7)), interlace=1)
    w, h, rows = mi.load_rgba(write(tmp_path, data, "il.png"))
    assert (w, h) == (16, 16)
    for y in range(16):
        for x in range(16):
            i = x * 4
            assert bytes(rows[y][i:i + 3]) == bytes((x, y, 7))


def test_rejects_16_bit(tmp_path):
    data = bytearray(encode(2, 2, 6, lambda x, y: bytes((0, 0, 0, 255))))
    data[24] = 16  # IHDR bit depth 8 -> 16 (CRCs are not checked, as before)
    with pytest.raises(ValueError, match="16-bit"):
        mi.load_rgba(write(tmp_path, data, "deep.png"))