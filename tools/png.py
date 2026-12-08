"""BMP de 24 bits del motor a PNG, sin dependencias. Uso: png.py a.bmp [b.bmp ...]"""
import struct, sys, zlib
for p in sys.argv[1:]:
    b = open(p, 'rb').read(); o, = struct.unpack_from('<I', b, 10); w, h = struct.unpack_from('<ii', b, 18); st = (w * 3 + 3) & ~3; r = bytearray()
    for y in range(h):
        l = bytearray(b[o + (h - 1 - y) * st:][:w * 3]); l[0::3], l[2::3] = l[2::3], l[0::3]; r += b'\0' + l
    c = lambda t, d: struct.pack('>I', len(d)) + t + d + struct.pack('>I', zlib.crc32(t + d))
    open(p[:-3] + 'png', 'wb').write(b'\x89PNG\r\n\x1a\n' + c(b'IHDR', struct.pack('>IIBBBBB', w, h, 8, 2, 0, 0, 0)) + c(b'IDAT', zlib.compress(bytes(r), 6)) + c(b'IEND', b''))
