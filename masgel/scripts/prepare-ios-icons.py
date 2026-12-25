#!/usr/bin/env python3
"""Reproduce MasGel-branded iOS icons from the checked-in vector-derived primary PNG.
Run before Xcode asset compilation. Does not touch Android assets.
"""
import struct
import zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ASSETS = ROOT / "iosApp/Assets.xcassets"
PRIMARY = ASSETS / "AppIcon.appiconset/AppIcon.png"
PALETTES = {
    "AppIcon": ("8B5CF6", "FFFFFF"),
    "ARCTIC_HAZE": ("B8E1F2", "173D5B"),
    "AURUM_DARK": ("282017", "FFD67A"),
    "AURUM_LIGHT": ("FCE8B2", "785015"),
    "GRADIENT": ("5427A5", "FFFFFF", "AA4CE8"),
    "GRADIENT_LIGHT": ("E9D5FF", "6623A8", "FCE7F3"),
    "HAZE_DARK": ("1F3345", "B4E7FF"),
    "LAVENDER_LEAP": ("DCC9FA", "6B369B"),
    "LEAP_DARK": ("332D50", "D8B7FF"),
    "METROMALLOW": ("FFD6E9", "952B64"),
    "NEURAL_AERO": ("102D49", "7DE9E6"),
    "NEURAL_SYNTH": ("2E1649", "F7A5FF"),
    "PRIDE_SPECIAL": ("803E92", "FFF3D4", "BF486C"),
    "PRIDE_SPECTRUM": ("245F86", "FFF3D4", "803E92"),
    "STATIC": ("363C46", "F1F5F9"),
    "TRAIN_BLACK": ("141414", "FAFAFA"),
    "TRAIN_WHITE": ("FAFAFA", "222222"),
    "ZENITH_BLACK": ("121E37", "B9D5FF"),
    "ZENITH_WHITE": ("EDF3FF", "24447A"),
}
SIGNATURE = b"\x89PNG\r\n\x1a\n"

def chunks(data):
    assert data.startswith(SIGNATURE)
    i = 8
    while i < len(data):
        n = struct.unpack_from(">I", data, i)[0]
        kind = data[i+4:i+8]
        payload = data[i+8:i+8+n]
        crc = struct.unpack_from(">I", data, i+8+n)[0]
        assert zlib.crc32(kind+payload) & 0xffffffff == crc
        yield kind, payload
        i += 12+n
    assert i == len(data)

def chunk(kind, data):
    return struct.pack(">I", len(data)) + kind + data + struct.pack(">I", zlib.crc32(kind+data) & 0xffffffff)

def mix(a, b, t):
    return bytes(round(x+(y-x)*t) for x, y in zip(a, b))

def main():
    original = list(chunks(PRIMARY.read_bytes()))
    header = next(v for k,v in original if k == b"IHDR")
    assert struct.unpack(">IIBBBBB", header) == (1024,1024,4,3,0,0,0), "Unexpected original icon; restore checked-in primary PNG"
    pixels = zlib.decompress(b"".join(v for k,v in original if k == b"IDAT"))
    assert len(pixels) == 1024*513 and all(pixels[y*513] == 0 for y in range(1024))
    assert set(p.stem for p in ASSETS.glob("*.appiconset")) == set(PALETTES)
    for name, palette in PALETTES.items():
        # The original primary remains the immutable coverage mask for reproducibility.
        if name == "AppIcon":
            continue
        bg, fg = map(bytes.fromhex, palette[:2])
        end = bytes.fromhex(palette[2]) if len(palette) == 3 else bg
        rows = []
        pairs = {}
        for y in range(1024):
            color = mix(bg, end, y/1023)
            if color not in pairs:
                levels = [mix(color, fg, i/15) for i in range(16)]
                pairs[color] = [levels[i>>4]+levels[i&15] for i in range(256)]
            table = pairs[color]
            row = pixels[y*513+1:(y+1)*513]
            rows.append(b"\x00"+b"".join(table[x] for x in row))
        raw = b"".join(rows)
        assert len(raw) == 1024*(1+1024*3)
        out = SIGNATURE + chunk(b"IHDR", struct.pack(">IIBBBBB",1024,1024,8,2,0,0,0)) + chunk(b"IDAT",zlib.compress(raw,9)) + chunk(b"IEND",b"")
        path = ASSETS / f"{name}.appiconset/AppIcon.png"
        path.write_bytes(out)
        assert len(list(chunks(path.read_bytes()))) == 3
    print(f"PASS: {len(PALETTES)} MasGel iOS app icon palettes (primary + {len(PALETTES)-1} generated alternatives)")
if __name__ == "__main__":
    main()
