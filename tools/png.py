"""Small helpers for reading and writing the pixel art PNGs. No installs needed."""
import struct, zlib
from pathlib import Path

IMAGES = Path(__file__).resolve().parent.parent / 'assets' / 'images'


def hx(s):
    """'ff9cc8' -> (255, 156, 200, 255)"""
    return tuple(int(s[i:i + 2], 16) for i in (0, 2, 4)) + (255,)


def write(path, w, h, raw):
    chunk = lambda t, d: struct.pack('>I', len(d)) + t + d + struct.pack('>I', zlib.crc32(t + d))
    path.write_bytes(b'\x89PNG\r\n\x1a\n' + chunk(b'IHDR', struct.pack('>IIBBBBB', w, h, 8, 6, 0, 0, 0))
                     + chunk(b'IDAT', zlib.compress(bytes(raw), 9)) + chunk(b'IEND', b''))


def save(path, px, w, h):
    """px maps (x, y) to a colour; anything missing is see-through."""
    write(path, w, h, b''.join(b'\0' + b''.join(bytes(px.get((x, y), (0, 0, 0, 0))) for x in range(w)) for y in range(h)))


def load(path):
    """Read back a PNG made by write()."""
    d = path.read_bytes(); w, h = struct.unpack('>II', d[16:24]); i, z = 8, b''
    while i < len(d):
        n = struct.unpack('>I', d[i:i + 4])[0]
        if d[i + 4:i + 8] == b'IDAT': z += d[i + 8:i + 8 + n]
        i += 12 + n
    return w, h, bytearray(zlib.decompress(z))
