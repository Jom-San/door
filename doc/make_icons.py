#!/usr/bin/env python3
# สร้างไอคอนแอป "ทางเข้า" (ประตูสีอ่อน + ลูกบิดเขียว บนพื้นมืด) เป็น PNG ไม่ต้องใช้ PIL
import zlib, struct, sys, os

def png(path, n):
    bg, door, frame, knob = (12, 13, 16), (241, 243, 246), (62, 207, 142), (62, 207, 142)
    r = n * 0.22  # มุมมนของพื้น (maskable ใช้พื้นเต็ม)
    rows = []
    dx0, dx1, dy0, dy1 = n * 0.32, n * 0.68, n * 0.20, n * 0.82
    kx, ky, kr = n * 0.61, n * 0.53, n * 0.035
    for y in range(n):
        row = bytearray([0])
        for x in range(n):
            c = bg
            if dx0 - n * 0.03 <= x < dx1 + n * 0.03 and dy0 - n * 0.03 <= y < dy1:
                c = frame
            if dx0 <= x < dx1 and dy0 <= y < dy1:
                c = door
            if (x - kx) ** 2 + (y - ky) ** 2 <= kr ** 2:
                c = (12, 13, 16)
            row += bytes(c)
        rows.append(bytes(row))
    raw = b''.join(rows)
    def chunk(t, d):
        return struct.pack('>I', len(d)) + t + d + struct.pack('>I', zlib.crc32(t + d) & 0xffffffff)
    data = b'\x89PNG\r\n\x1a\n' + chunk(b'IHDR', struct.pack('>IIBBBBB', n, n, 8, 2, 0, 0, 0)) \
        + chunk(b'IDAT', zlib.compress(raw, 9)) + chunk(b'IEND', b'')
    open(path, 'wb').write(data)

out = sys.argv[1]
for n, name in [(180, 'apple-touch-icon.png'), (192, 'icon-192.png'), (512, 'icon-512.png')]:
    png(os.path.join(out, name), n)
print('ok')
