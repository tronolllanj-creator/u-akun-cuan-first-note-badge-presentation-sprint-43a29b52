import struct, zlib, binascii

class Canvas:
    def __init__(self, w, h, bg=(255, 255, 255)):
        self.w, self.h = int(w), int(h)
        self.bg = bg
        self.buf = bytearray(self.w * self.h * 3)
        self.clear(bg)

    def clear(self, color):
        r, g, b = color
        for i in range(0, len(self.buf), 3):
            self.buf[i] = r
            self.buf[i+1] = g
            self.buf[i+2] = b

    def _clip(self, x, y):
        return 0 <= x < self.w and 0 <= y < self.h

    def _idx(self, x, y):
        return (y * self.w + x) * 3

    def set_px(self, x, y, color):
        x, y = int(x), int(y)
        if not self._clip(x, y):
            return
        i = self._idx(x, y)
        self.buf[i], self.buf[i+1], self.buf[i+2] = color

    def fill_rect(self, x, y, w, h, color):
        x, y, w, h = int(x), int(y), int(w), int(h)
        x0, y0 = max(x, 0), max(y, 0)
        x1, y1 = min(x + w, self.w), min(y + h, self.h)
        if x0 >= x1 or y0 >= y1:
            return
        r, g, b = color
        for yy in range(y0, y1):
            base = yy * self.w * 3 + x0 * 3
            for xx in range(x0, x1):
                i = base + (xx - x0) * 3
                self.buf[i], self.buf[i+1], self.buf[i+2] = r, g, b

    def draw_line(self, x0, y0, x1, y1, color, width=1):
        x0, y0, x1, y1 = map(int, (x0, y0, x1, y1))
        dx, dy = abs(x1 - x0), abs(y1 - y0)
        sx, sy = (1 if x0 < x1 else -1), (1 if y0 < y1 else -1)
        err = dx - dy
        w = max(1, int(width))
        while True:
            if w == 1:
                self.set_px(x0, y0, color)
            else:
                r = w // 2
                for yy in range(-r, r+1):
                    for xx in range(-r, r+1):
                        if xx*xx + yy*yy <= r*r:
                            self.set_px(x0+xx, y0+yy, color)
            if x0 == x1 and y0 == y1:
                break
            e2 = 2 * err
            if e2 > -dy:
                err -= dy
                x0 += sx
            if e2 < dx:
                err += dx
                y0 += sy

    def fill_circle(self, cx, cy, r, color):
        cx, cy, r = int(cx), int(cy), int(r)
        r = max(0, r)
        for dy in range(-r, r+1):
            dx = int((r*r - dy*dy)**0.5)
            self.fill_rect(cx - dx, cy + dy, 2*dx + 1, 1, color)

    def fill_ellipse(self, cx, cy, rx, ry, color):
        cx, cy, rx, ry = map(int, (cx, cy, rx, ry))
        rx, ry = max(0, rx), max(0, ry)
        if rx == 0 or ry == 0:
            return
        for dy in range(-ry, ry+1):
            dx = int(rx * (1 - (dy*dy)/(ry*ry))**0.5)
            self.fill_rect(cx - dx, cy + dy, 2*dx + 1, 1, color)

    def fill_polygon(self, points, color):
        pts = [(int(x), int(y)) for x, y in points]
        if len(pts) < 3:
            return
        ys = [y for _, y in pts]
        ymin, ymax = max(min(ys), 0), min(max(ys), self.h - 1)
        for y in range(ymin, ymax + 1):
            nodes = []
            for i in range(len(pts)):
                x0, y0 = pts[i]
                x1, y1 = pts[(i+1) % len(pts)]
                if (y0 <= y < y1) or (y1 <= y < y0):
                    t = (y - y0) / (y1 - y0) if y1 != y0 else 0
                    nodes.append(x0 + t * (x1 - x0))
            nodes.sort()
            for i in range(0, len(nodes), 2):
                if i+1 >= len(nodes):
                    break
                x0, x1 = int(nodes[i]), int(nodes[i+1]) + 1
                self.fill_rect(x0, y, x1 - x0, 1, color)

    def save_png(self, path):
        scanlines = bytearray()
        for y in range(self.h):
            scanlines.append(0)
            scanlines.extend(self.buf[y*self.w*3:(y+1)*self.w*3])
        compressed = zlib.compress(scanlines, 6)
        def chunk(tag, data):
            return struct.pack('>I', len(data)) + tag + data + struct.pack('>I', binascii.crc32(tag + data) & 0xffffffff)
        with open(path, 'wb') as f:
            f.write(b'\x89PNG\r\n\x1a\n')
            f.write(chunk(b'IHDR', struct.pack('>IIBBBBB', self.w, self.h, 8, 2, 0, 0, 0)))
            f.write(chunk(b'IDAT', compressed))
            f.write(chunk(b'IEND', b''))