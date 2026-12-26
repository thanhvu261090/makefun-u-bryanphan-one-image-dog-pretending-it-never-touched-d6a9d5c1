#!/usr/bin/env python3
"""One Image: Dog Pretending It Never Touched the Sofa Cushion.

Pure-stdlib procedural illustration. Renders a proud, innocent golden
retriever sitting in the wreckage of an exploded sofa cushion, with
stuffing everywhere and one damning tuft of fluff stuck to its nose.
Writes entry.png (1024x1024) into $MAKEFUN_OUTPUT_DIR (default /output).
"""
import math
import os
import struct
import zlib

W = H = 1024
SS = 2  # supersampling factor for anti-aliasing


class Canvas:
    def __init__(self, w, h):
        self.w, self.h = w, h
        self.buf = bytearray(w * h * 3)

    def _span(self, y, x0, x1, rgb):
        if y < 0 or y >= self.h:
            return
        x0 = max(0, x0)
        x1 = min(self.w - 1, x1)
        if x1 < x0:
            return
        i = (y * self.w + x0) * 3
        n = x1 - x0 + 1
        self.buf[i:i + n * 3] = bytes(rgb) * n

    def rect(self, x, y, w, h, rgb):
        x, y, w, h = int(x * SS), int(y * SS), int(w * SS), int(h * SS)
        for yy in range(y, y + h):
            self._span(yy, x, x + w - 1, rgb)

    def ellipse(self, cx, cy, rx, ry, rgb):
        cx, cy, rx, ry = cx * SS, cy * SS, rx * SS, ry * SS
        y0, y1 = int(cy - ry), int(cy + ry)
        for yy in range(y0, y1 + 1):
            t = (yy - cy) / ry
            if abs(t) > 1:
                continue
            dx = rx * math.sqrt(1 - t * t)
            self._span(yy, int(cx - dx), int(cx + dx), rgb)

    def circle(self, cx, cy, r, rgb):
        self.ellipse(cx, cy, r, r, rgb)

    def polygon(self, pts, rgb):
        pts = [(x * SS, y * SS) for x, y in pts]
        ys = [p[1] for p in pts]
        y0, y1 = int(min(ys)), int(max(ys))
        n = len(pts)
        for yy in range(y0, y1 + 1):
            xs = []
            for i in range(n):
                x1, y1p = pts[i]
                x2, y2p = pts[(i + 1) % n]
                if (y1p <= yy < y2p) or (y2p <= yy < y1p):
                    xs.append(x1 + (yy - y1p) * (x2 - x1) / (y2p - y1p))
            xs.sort()
            for i in range(0, len(xs) - 1, 2):
                self._span(yy, int(xs[i]), int(xs[i + 1]), rgb)

    def line(self, x1, y1, x2, y2, width, rgb):
        dist = math.hypot(x2 - x1, y2 - y1)
        steps = max(2, int(dist / 2))
        for i in range(steps + 1):
            t = i / steps
            self.circle(x1 + (x2 - x1) * t, y1 + (y2 - y1) * t, width / 2, rgb)

    def rrect(self, x, y, w, h, r, rgb):
        self.rect(x + r, y, w - 2 * r, h, rgb)
        self.rect(x, y + r, w, h - 2 * r, rgb)
        for cx, cy in ((x + r, y + r), (x + w - r, y + r),
                       (x + r, y + h - r), (x + w - r, y + h - r)):
            self.circle(cx, cy, r, rgb)


# palette
WALL = (246, 231, 205)
WALL_D = (238, 218, 186)
FLOOR = (176, 124, 84)
FLOOR_D = (156, 106, 70)
RUG = (196, 84, 72)
RUG_D = (172, 66, 58)
SOFA = (64, 128, 138)
SOFA_D = (48, 104, 114)
SOFA_L = (92, 156, 164)
CUSHION = (238, 178, 84)
CUSHION_D = (214, 150, 62)
DOG = (232, 172, 92)
DOG_L = (248, 205, 138)
DOG_D = (198, 132, 60)
DOG_XD = (168, 104, 44)
CREAM = (252, 238, 214)
FLUFF = (255, 253, 248)
FLUFF_S = (226, 224, 216)
INK = (52, 38, 30)
PINK = (240, 140, 140)
GREEN = (86, 150, 92)
GREEN_D = (62, 120, 70)
POT = (186, 96, 64)


def fluff(c, cx, cy, scale=1.0, seed=0):
    """A puffy cloud of cushion stuffing."""
    puffs = [(-34, 6, 26), (-14, -12, 30), (12, -16, 32), (34, 2, 26),
             (0, 10, 30), (-24, 16, 20), (24, 16, 20)]
    for i, (dx, dy, r) in enumerate(puffs):
        wob = ((seed * 7 + i * 13) % 9) - 4
        c.circle(cx + (dx + wob) * scale, cy + dy * scale + 4 * scale,
                 r * scale, FLUFF_S)
    for i, (dx, dy, r) in enumerate(puffs):
        wob = ((seed * 7 + i * 13) % 9) - 4
        c.circle(cx + (dx + wob) * scale, cy + dy * scale, r * scale, FLUFF)
    c.ellipse(cx - 10 * scale, cy - 14 * scale, 16 * scale, 9 * scale,
              (255, 255, 255))


def draw():
    c = Canvas(W * SS, H * SS)

    # ---- room ----
    for i in range(16):  # gentle wall gradient
        t = i / 15
        col = tuple(int(WALL[j] + (WALL_D[j] - WALL[j]) * t) for j in range(3))
        c.rect(0, i * 48, W, 48, col)
    c.rect(0, 742, W, 282, FLOOR)
    for x in range(-80, W, 170):  # floor boards
        c.line(x, 742, x - 60, 1024, 5, FLOOR_D)
    c.rect(0, 736, W, 10, (222, 198, 164))  # skirting

    # crooked picture frame (collateral damage)
    c.polygon([(96, 108), (292, 84), (306, 248), (110, 272)], (150, 102, 62))
    c.polygon([(114, 124), (278, 103), (289, 232), (126, 253)], (214, 232, 238))
    c.circle(232, 146, 24, (250, 206, 96))          # sun
    c.polygon([(126, 253), (190, 178), (238, 226), (289, 190), (289, 232)],
              GREEN)                                  # hills

    # small wall clock, knocked slightly askew by the incident
    c.circle(856, 168, 62, (150, 102, 62))
    c.circle(856, 168, 52, (252, 248, 238))
    c.line(856, 168, 856, 132, 7, INK)
    c.line(856, 168, 886, 184, 7, INK)
    c.circle(856, 168, 7, INK)

    # rug
    c.ellipse(512, 902, 448, 104, RUG_D)
    c.ellipse(512, 896, 428, 96, RUG)
    c.ellipse(512, 896, 330, 68, (206, 102, 88))

    # ---- sofa ----
    c.rrect(96, 368, 832, 330, 46, SOFA_D)          # back
    c.rrect(118, 386, 796, 210, 38, SOFA)
    # back cushions: left intact, right = the victim
    c.rrect(150, 404, 330, 196, 34, SOFA_L)
    c.rrect(512, 404, 330, 196, 34, SOFA_L)
    # seat cushions
    c.rrect(146, 592, 340, 104, 30, SOFA)
    c.rrect(508, 592, 340, 104, 30, SOFA)
    c.rrect(96, 640, 832, 96, 34, SOFA_D)           # base
    # arms
    c.rrect(74, 500, 104, 236, 44, SOFA_D)
    c.rrect(846, 500, 104, 236, 44, SOFA_D)
    c.ellipse(126, 516, 50, 30, SOFA)
    c.ellipse(898, 516, 50, 30, SOFA)
    # throw cushion, left, still smug and intact
    c.polygon([(196, 470), (300, 448), (326, 560), (220, 584)], CUSHION)
    c.polygon([(214, 486), (292, 470), (308, 546), (232, 564)], CUSHION_D)
    c.polygon([(228, 498), (284, 486), (296, 536), (242, 550)], CUSHION)
    c.circle(262, 518, 9, CUSHION_D)                # button

    # THE victim cushion: ripped open on the right seat, clear of the dog
    c.polygon([(668, 452), (800, 430), (862, 540), (820, 656), (692, 646),
               (630, 552)], CUSHION)
    c.polygon([(706, 486), (796, 470), (832, 544), (788, 614), (712, 604),
               (672, 546)], (120, 82, 40))          # dark torn interior
    # torn fabric flaps, peeled back
    c.polygon([(706, 486), (664, 424), (744, 452)], CUSHION_D)
    c.polygon([(832, 544), (896, 508), (852, 600)], CUSHION_D)
    c.polygon([(788, 614), (820, 676), (726, 640)], CUSHION_D)
    c.polygon([(672, 546), (612, 574), (668, 612)], CUSHION_D)
    # stuffing erupting from the hole (kept off the torn edges)
    fluff(c, 758, 536, 1.05, seed=3)
    fluff(c, 706, 584, 0.8, seed=5)
    fluff(c, 812, 470, 0.7, seed=8)

    # airborne fluff, frozen mid-explosion
    for cx, cy, s, sd in ((560, 392, 0.55, 1), (838, 420, 0.6, 4),
                          (884, 330, 0.45, 6), (486, 300, 0.4, 9),
                          (640, 300, 0.5, 7), (792, 262, 0.38, 11),
                          (356, 348, 0.42, 12), (930, 520, 0.5, 13)):
        fluff(c, cx, cy, s, seed=sd)

    # ---- the dog: sitting upright, proud chest, total innocence ----
    # tail sweeping out to the left, fluffy and wagging (no remorse)
    for i in range(11):
        t = i / 10
        c.circle(356 - 150 * t, 838 - 96 * math.sin(t * 1.7),
                 36 - 9 * t, DOG_D if i % 2 else DOG)
    c.circle(198, 748, 32, DOG_L)
    c.circle(214, 772, 28, DOG)

    # haunches
    c.ellipse(368, 800, 96, 118, DOG)
    c.ellipse(656, 800, 96, 118, DOG)
    c.ellipse(352, 838, 70, 84, DOG_L)
    c.ellipse(672, 838, 70, 84, DOG_L)
    # hind paws
    c.ellipse(330, 922, 62, 30, DOG_L)
    c.ellipse(694, 922, 62, 30, DOG_L)
    for px in (306, 334, 670, 698):
        c.line(px, 906, px, 928, 5, DOG_D)

    # body / proud chest
    c.ellipse(512, 724, 168, 206, DOG)
    c.ellipse(512, 748, 118, 172, DOG_L)
    c.ellipse(512, 700, 86, 128, CREAM)
    # chest fluff zigzag
    for i, (dx, dy) in enumerate(((-52, 640), (0, 664), (52, 640),
                                  (-38, 716), (38, 716), (0, 748))):
        c.polygon([(512 + dx - 26, dy), (512 + dx + 26, dy),
                   (512 + dx, dy + 40)], CREAM)

    # front legs, ramrod straight, paws neatly together
    c.rrect(430, 742, 56, 196, 26, DOG)
    c.rrect(538, 742, 56, 196, 26, DOG)
    c.ellipse(458, 944, 46, 26, DOG_L)
    c.ellipse(566, 944, 46, 26, DOG_L)
    for px in (442, 472, 550, 580):
        c.line(px, 930, px, 952, 5, DOG_D)

    # ears (floppy, darker) behind head
    c.ellipse(366, 428, 62, 128, DOG_D)
    c.ellipse(658, 428, 62, 128, DOG_D)
    c.ellipse(376, 452, 40, 96, DOG_XD)
    c.ellipse(648, 452, 40, 96, DOG_XD)

    # head, held high
    c.ellipse(512, 420, 168, 152, DOG)
    c.ellipse(512, 372, 132, 104, DOG_L)
    # cheeks
    c.ellipse(408, 492, 66, 58, DOG_L)
    c.ellipse(616, 492, 66, 58, DOG_L)
    # muzzle
    c.ellipse(512, 516, 96, 66, CREAM)
    c.ellipse(512, 492, 62, 40, (255, 246, 228))
    # nose
    c.ellipse(512, 478, 34, 24, INK)
    c.ellipse(500, 470, 12, 7, (120, 104, 96))
    # smug little smile, mouth firmly shut, corners turned UP
    c.line(512, 500, 512, 520, 6, INK)
    c.line(512, 520, 484, 534, 6, INK)
    c.line(484, 534, 458, 530, 6, INK)
    c.line(458, 530, 448, 516, 6, INK)  # upturned corner
    c.line(512, 520, 542, 534, 6, INK)
    c.line(542, 534, 568, 528, 6, INK)
    c.line(568, 528, 580, 512, 6, INK)  # extra-smug upturned corner
    # blush of innocence
    c.ellipse(392, 522, 30, 16, PINK)
    c.ellipse(632, 522, 30, 16, PINK)

    # huge innocent eyes, looking up and AWAY (to the left)
    for ex in (440, 584):
        c.ellipse(ex, 414, 40, 46, (255, 255, 255))
        c.circle(ex - 13, 396, 21, (94, 58, 34))     # iris, averted
        c.circle(ex - 13, 396, 11, INK)              # pupil
        c.circle(ex - 20, 388, 6, (255, 255, 255))   # sparkle
        c.circle(ex - 4, 406, 3, (255, 255, 255))
    # raised brows: "who, me?"
    c.line(402, 348, 448, 332, 11, DOG_XD)
    c.line(448, 332, 484, 344, 11, DOG_XD)
    c.line(544, 344, 580, 332, 11, DOG_XD)
    c.line(580, 332, 626, 348, 11, DOG_XD)

    # ---- the tells ----
    # tuft of stuffing stuck on top of the head, like a tiny hat
    fluff(c, 512, 268, 0.85, seed=21)
    # fluff stuck right on the nose
    fluff(c, 548, 462, 0.42, seed=22)
    # scrap of torn cushion fabric under the right front paw
    c.polygon([(540, 958), (626, 946), (648, 982), (560, 992)], CUSHION)
    c.polygon([(540, 958), (590, 952), (576, 978)], CUSHION_D)
    fluff(c, 640, 966, 0.5, seed=23)

    # ---- fluff drifts across the floor ----
    for cx, cy, s, sd in ((196, 940, 1.15, 31), (812, 936, 1.25, 32),
                          (916, 852, 0.95, 33), (118, 848, 0.9, 34),
                          (430, 982, 0.8, 35), (720, 986, 0.85, 36),
                          (262, 800, 0.7, 37), (788, 768, 0.75, 38),
                          (150, 726, 0.6, 39), (872, 716, 0.62, 40)):
        fluff(c, cx, cy, s, seed=sd)
    # stray single puffs
    for cx, cy, r in ((300, 700, 16), (700, 700, 14), (240, 620, 13),
                      (830, 640, 15), (512, 972, 12), (96, 640, 12),
                      (940, 620, 13), (420, 250, 12), (610, 210, 11)):
        c.circle(cx, cy + 3, r, FLUFF_S)
        c.circle(cx, cy, r, FLUFF)

    return c


def downsample(c):
    out = bytearray(W * H * 3)
    src, sw = c.buf, c.w
    for y in range(H):
        r0 = (2 * y) * sw * 3
        r1 = (2 * y + 1) * sw * 3
        o = y * W * 3
        for x in range(W):
            i0 = r0 + 6 * x
            i1 = r1 + 6 * x
            j = o + 3 * x
            out[j] = (src[i0] + src[i0 + 3] + src[i1] + src[i1 + 3]) >> 2
            out[j + 1] = (src[i0 + 1] + src[i0 + 4] + src[i1 + 1] + src[i1 + 4]) >> 2
            out[j + 2] = (src[i0 + 2] + src[i0 + 5] + src[i1 + 2] + src[i1 + 5]) >> 2
    return out


def write_png(path, pixels):
    raw = bytearray()
    stride = W * 3
    for y in range(H):
        raw.append(0)
        raw += pixels[y * stride:(y + 1) * stride]

    def chunk(tag, data):
        return (struct.pack(">I", len(data)) + tag + data +
                struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF))

    png = (b"\x89PNG\r\n\x1a\n"
           + chunk(b"IHDR", struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0))
           + chunk(b"IDAT", zlib.compress(bytes(raw), 9))
           + chunk(b"IEND", b""))
    with open(path, "wb") as f:
        f.write(png)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    pixels = downsample(draw())
    write_png(os.path.join(out_dir, "entry.png"), pixels)


if __name__ == "__main__":
    main()
