#!/usr/bin/env python3
"""Wordless Standoff: robot vacuum vs. one stubborn sock.

Draws one wordless picture, entirely in code: high noon on a living
room rug (the wall clock says a minute to noon), a round robot
vacuum in a tilted cowboy hat squared off against a lone sock in a
bandana, toe dug in toward its rival, trembling but holding its
ground, a dust bunny tumbleweed rolling between them and a dashed
sight-line locked eye to eye. No text anywhere.

Writes /output/entry.png (1024x1024). Set MAKEFUN_OUTPUT_DIR to
write somewhere else. Everything is drawn at twice final size and
downscaled, so the output is byte-identical on every run.
"""

import math
import os

from PIL import Image, ImageDraw

S = 2  # supersample factor; final picture is 1024x1024
W = H = 1024 * S


def sc(points):
    return [(x * S, y * S) for x, y in points]


def box(x0, y0, x1, y1):
    return [x0 * S, y0 * S, x1 * S, y1 * S]


def lerp(a, b, t):
    return tuple(round(a[i] + (b[i] - a[i]) * t) for i in range(3))


def vgrad(img, top, bottom, y0=0, y1=1024):
    d = ImageDraw.Draw(img)
    for y in range(y0, y1):
        d.line([(0, y * S), (W, y * S)], fill=lerp(top, bottom, (y - y0) / max(1, y1 - y0)), width=S)


def ellipse(d, cx, cy, rx, ry, **kw):
    d.ellipse(box(cx - rx, cy - ry, cx + rx, cy + ry), **kw)


def thick_line(d, p0, p1, width, fill):
    d.line(sc([p0, p1]), fill=fill, width=width * S)
    r = width / 2
    ellipse(d, p0[0], p0[1], r, r, fill=fill)
    ellipse(d, p1[0], p1[1], r, r, fill=fill)


def poly(d, points, **kw):
    d.polygon(sc(points), **kw)


def arc(d, cx, cy, rx, ry, start, end, width, fill):
    d.arc(box(cx - rx, cy - ry, cx + rx, cy + ry), start, end, fill=fill, width=width * S)


# ---------------------------------------------------------------- room

def draw_room(img):
    d = ImageDraw.Draw(img, "RGBA")
    # warm wall, high-noon light
    vgrad(img, (246, 205, 150), (232, 168, 112), 0, 560)
    d = ImageDraw.Draw(img, "RGBA")
    # window with hard sunlight, top left
    d.rounded_rectangle(box(70, 60, 330, 400), radius=14 * S, fill=(255, 238, 190), outline=(150, 96, 58), width=10 * S)
    d.line(sc([(200, 60), (200, 400)]), fill=(150, 96, 58), width=8 * S)
    d.line(sc([(70, 230), (330, 230)]), fill=(150, 96, 58), width=8 * S)
    ellipse(d, 140, 140, 44, 44, fill=(255, 214, 92))
    # sun shaft raking across the room to the rug
    poly(d, [(90, 400), (330, 400), (820, 760), (300, 760)], fill=(255, 226, 150, 70))
    # picture frame, plain landscape blobs, no words
    d.rounded_rectangle(box(720, 80, 950, 260), radius=8 * S, fill=(250, 240, 214), outline=(120, 76, 44), width=9 * S)
    ellipse(d, 880, 140, 30, 30, fill=(244, 178, 84))
    poly(d, [(735, 245), (800, 165), (855, 245)], fill=(146, 160, 110))
    poly(d, [(820, 245), (890, 180), (940, 245)], fill=(116, 138, 92))
    # wall clock a minute to noon: the draw is about to happen, no numerals
    ellipse(d, 545, 180, 66, 66, fill=(120, 76, 44))
    ellipse(d, 545, 180, 56, 56, fill=(252, 246, 226))
    for a in range(0, 360, 30):
        t = math.radians(a)
        ellipse(d, 545 + math.sin(t) * 45, 180 - math.cos(t) * 45, 4, 4, fill=(120, 76, 44))
    thick_line(d, (545, 180), (535, 154), 13, (60, 44, 34))  # hour hand nearing twelve
    thick_line(d, (545, 180), (549, 134), 6, (60, 44, 34))   # minute hand on twelve
    ellipse(d, 545, 180, 5, 5, fill=(198, 66, 52))
    # sofa silhouette along the back wall
    d.rounded_rectangle(box(430, 330, 990, 520), radius=36 * S, fill=(112, 92, 118))
    d.rounded_rectangle(box(430, 430, 990, 545), radius=30 * S, fill=(96, 78, 104))
    d.rounded_rectangle(box(455, 360, 640, 500), radius=26 * S, fill=(128, 106, 134))
    d.rounded_rectangle(box(660, 360, 845, 500), radius=26 * S, fill=(128, 106, 134))
    d.rounded_rectangle(box(560, 400, 660, 490), radius=18 * S, fill=(214, 140, 84))
    # baseboard along the exposed wall, left of the sofa
    d.rectangle(box(0, 518, 432, 548), fill=(214, 178, 138))
    d.line(sc([(0, 518), (432, 518)]), fill=(160, 118, 78), width=4 * S)
    # floorboards
    vgrad(img, (186, 128, 80), (150, 96, 56), 545, 1024)
    d = ImageDraw.Draw(img, "RGBA")
    for i, y in enumerate(range(575, 1024, 62)):
        d.line(sc([(0, y), (1024, y)]), fill=(128, 80, 46), width=3 * S)
    for x in range(-200, 1200, 190):
        d.line(sc([(x, 545), (x - 130, 1024)]), fill=(140, 90, 52), width=3 * S)
    # the rug: a dusty western street in perspective
    rug = [(120, 620), (904, 620), (990, 985), (34, 985)]
    poly(d, rug, fill=(176, 72, 58), outline=(110, 40, 34))
    inner = [(168, 652), (856, 652), (922, 950), (102, 950)]
    poly(d, inner, fill=(198, 96, 70))
    inner2 = [(215, 688), (809, 688), (855, 918), (169, 918)]
    poly(d, inner2, fill=(222, 158, 104))
    # rug pattern diamonds down the middle, like a main street
    for cx, cy, r in [(512, 735, 26), (512, 800, 34), (512, 878, 44)]:
        poly(d, [(cx, cy - r), (cx + r * 1.7, cy), (cx, cy + r), (cx - r * 1.7, cy)],
             outline=(176, 72, 58), width=5 * S)
    # fringe
    for x in range(60, 975, 26):
        thick_line(d, (x, 985), (x - 6, 1012), 5, (238, 214, 168))


# ------------------------------------------------------------- cowboy hat

def cowboy_hat(d, cx, cy, w, tilt, band=(146, 62, 44)):
    """A hat drawn in local space then rotated by tilt degrees."""
    pts_brim = []
    for a in range(0, 360, 6):
        t = math.radians(a)
        # brim curls up at the sides
        x = math.cos(t) * w
        y = math.sin(t) * w * 0.30 - abs(math.cos(t)) ** 3 * w * 0.16
        pts_brim.append((x, y))
    crown = [(-w * 0.52, -w * 0.06), (-w * 0.46, -w * 0.52), (-w * 0.20, -w * 0.66),
             (0, -w * 0.56), (w * 0.20, -w * 0.66), (w * 0.46, -w * 0.52), (w * 0.52, -w * 0.06)]

    def rot(pts):
        t = math.radians(tilt)
        return [(cx + x * math.cos(t) - y * math.sin(t),
                 cy + x * math.sin(t) + y * math.cos(t)) for x, y in pts]

    poly(d, rot(pts_brim), fill=(196, 140, 78), outline=(128, 84, 40))
    poly(d, rot(crown), fill=(214, 158, 92), outline=(128, 84, 40))
    band_pts = [(-w * 0.50, -w * 0.20), (w * 0.50, -w * 0.20),
                (w * 0.52, -w * 0.05), (-w * 0.52, -w * 0.05)]
    poly(d, rot(band_pts), fill=band)


# ---------------------------------------------------------------- vacuum

def draw_vacuum(d):
    cx, cy = 300, 742
    # long noon shadow reaching toward the sock
    poly(d, [(cx - 150, cy + 96), (cx + 170, cy + 96), (760, 905), (430, 930)],
         fill=(90, 44, 30, 90))
    # dust puffs kicked up behind it, a trail of little clouds
    for px, py, r in [(128, 800, 30), (92, 838, 40), (140, 866, 26), (66, 790, 20)]:
        ellipse(d, px, py, r, r * 0.72, fill=(238, 214, 176, 200))
        ellipse(d, px + r * 0.6, py - r * 0.3, r * 0.6, r * 0.45, fill=(246, 226, 192, 200))
    # body: squat round disc seen from slightly above
    ellipse(d, cx, cy + 58, 178, 92, fill=(52, 56, 66))            # dark underside
    ellipse(d, cx, cy + 34, 178, 94, fill=(88, 96, 112))           # side wall
    ellipse(d, cx, cy, 178, 98, fill=(226, 231, 238), outline=(70, 78, 94))
    ellipse(d, cx, cy - 6, 148, 78, fill=(240, 244, 248))
    # top lid seam and lidar turret
    arc(d, cx, cy - 6, 148, 78, 15, 165, 4, (176, 186, 200))
    ellipse(d, cx - 58, cy - 52, 52, 30, fill=(70, 78, 94))
    ellipse(d, cx - 58, cy - 62, 52, 28, fill=(104, 116, 136))
    ellipse(d, cx - 58, cy - 66, 20, 11, fill=(52, 58, 72))
    ellipse(d, cx - 66, cy - 70, 7, 4, fill=(255, 96, 84))          # sensor eye glow
    # buttons
    ellipse(d, cx + 66, cy - 44, 17, 10, fill=(150, 162, 180))
    ellipse(d, cx + 104, cy - 28, 13, 8, fill=(150, 162, 180))
    # front bumper facing the sock, with the glare
    arc(d, cx, cy + 20, 172, 92, -38, 52, 16, (58, 64, 78))
    # narrowed gunslinger eyes on the front edge
    for ex in (cx + 96, cx + 140):
        ellipse(d, ex, cy + 26, 17, 13, fill=(255, 255, 255))
        ellipse(d, ex + 6, cy + 27, 7, 7, fill=(30, 30, 36))
    thick_line(d, (cx + 76, cy + 4), (cx + 114, cy + 14), 9, (44, 48, 58))   # brow
    thick_line(d, (cx + 158, cy + 4), (cx + 122, cy + 14), 9, (44, 48, 58))  # brow
    # grim mouth slit
    thick_line(d, (cx + 104, cy + 58), (cx + 136, cy + 56), 6, (44, 48, 58))
    # side brush: short bristles fanned like a gunslinger's hovering hand,
    # kept clear of the tumbleweed so the two never merge into one blob
    hx, hy = cx + 142, cy + 118
    for ang in (-34, -12, 10, 32, 54):
        t = math.radians(ang)
        thick_line(d, (hx, hy), (hx + math.cos(t) * 54, hy + math.sin(t) * 54 + 14), 14, (232, 150, 40))
    ellipse(d, hx, hy, 20, 15, fill=(70, 78, 94))
    # cowboy hat tipped low over the turret
    cowboy_hat(d, cx - 46, cy - 92, 118, -9)


# ------------------------------------------------------------------ sock

def draw_sock(d):
    # long shadow back toward the vacuum
    poly(d, [(640, 890), (850, 890), (570, 942), (430, 918)], fill=(90, 44, 30, 90))
    # sock body in profile, unmistakably a sock: cuffed leg coming down,
    # then the foot bending forward so the toe points AT the vacuum and
    # digs in, heel bulging at the back like a boot about to draw
    body = [(722, 468), (826, 456), (832, 610), (838, 730), (854, 800),
            (850, 862), (824, 890), (640, 890), (600, 870), (594, 832),
            (618, 808), (700, 796), (714, 758), (714, 610)]
    poly(d, body, fill=(240, 236, 226), outline=(120, 108, 96))
    # soft shading down the back of the leg and along the foot
    poly(d, [(788, 460), (826, 456), (832, 610), (838, 730), (854, 800),
             (850, 862), (824, 890), (790, 890), (796, 640)], fill=(224, 216, 200))
    poly(d, [(700, 796), (772, 806), (780, 890), (640, 890), (618, 808)],
         fill=(233, 227, 213))
    # foot-top line from ankle notch to toe, and a sole line: the L-shape
    # that makes it read as a sock at thumbnail size
    thick_line(d, (712, 772), (694, 798), 5, (150, 138, 122))
    thick_line(d, (694, 798), (624, 810), 5, (150, 138, 122))
    thick_line(d, (618, 876), (820, 876), 5, (190, 178, 160))
    # striped cuff at the top, slouched a few degrees toward the vacuum
    for i, col in enumerate([(198, 66, 52), (240, 236, 226), (62, 104, 150),
                             (240, 236, 226), (198, 66, 52)]):
        y = 462 + i * 26
        poly(d, [(712 - i, y + 6), (828 + i, y - 6), (830 + i, y + 20),
                 (710 - i, y + 32)], fill=col)
    poly(d, [(712, 468), (828, 456), (834, 592), (706, 604)], outline=(120, 108, 96))
    # red toe cap on the planted foot, red heel patch at the back
    poly(d, [(618, 808), (676, 800), (682, 890), (640, 890), (600, 870),
             (594, 832)], fill=(198, 66, 52))
    arc(d, 680, 842, 12, 50, -90, 90, 5, (150, 46, 38))
    poly(d, [(800, 786), (856, 800), (852, 862), (826, 890), (796, 890)],
         fill=(198, 66, 52))
    arc(d, 798, 840, 12, 52, 90, 270, 5, (150, 46, 38))
    # crease where the ankle bends, so the foot reads as bent, not grown
    arc(d, 720, 784, 30, 24, 190, 320, 5, (170, 158, 140))
    # determined face on the leg, glaring left at the vacuum
    for ex in (742, 786):
        ellipse(d, ex, 668, 16, 19, fill=(255, 255, 255), outline=(120, 108, 96))
        ellipse(d, ex - 7, 670, 7, 8, fill=(30, 30, 36))
    thick_line(d, (724, 640), (758, 652), 9, (70, 58, 48))   # brow
    thick_line(d, (804, 640), (770, 652), 9, (70, 58, 48))   # brow
    # gritted mouth
    d.rounded_rectangle(box(744, 706, 788, 728), radius=8 * S, fill=(255, 255, 255), outline=(70, 58, 48), width=4 * S)
    for x in (755, 766, 777):
        d.line(sc([(x, 707), (x, 727)]), fill=(70, 58, 48), width=3 * S)
    d.line(sc([(745, 717), (787, 717)]), fill=(70, 58, 48), width=3 * S)
    # two sweat drops flying off the front: brave, not calm
    for sx, sy, sr in [(692, 618, 15), (676, 668, 11)]:
        poly(d, [(sx, sy - sr), (sx + sr * 0.75, sy + sr * 0.55),
                 (sx, sy + sr), (sx - sr * 0.75, sy + sr * 0.55)],
             fill=(120, 190, 230))
    # tremble arcs either side of the leg: holding its ground, shaking
    for rr in (26, 42):
        arc(d, 696, 700, rr, rr * 1.5, 130, 230, 5, (150, 110, 80))
        arc(d, 848, 700, rr, rr * 1.5, -50, 50, 5, (150, 110, 80))
    # bandana knot at the back of the cuff, tails fluttering
    ellipse(d, 842, 600, 20, 16, fill=(62, 104, 150))
    poly(d, [(850, 610), (892, 652), (858, 664)], fill=(62, 104, 150))
    poly(d, [(836, 614), (852, 668), (824, 660)], fill=(50, 88, 132))
    # little arm of lint hovering by its heel, fingers twitching to draw
    thick_line(d, (832, 700), (884, 756), 17, (232, 224, 208))
    ellipse(d, 888, 762, 17, 15, fill=(240, 236, 226), outline=(120, 108, 96))
    for ang in (-30, 0, 30, 60):
        t = math.radians(ang)
        thick_line(d, (888, 762), (888 + math.cos(t) * 30, 762 + math.sin(t) * 30), 7, (240, 236, 226))
    # dust kicked up where the toe digs in, and at the heel
    ellipse(d, 596, 888, 34, 16, fill=(238, 214, 176, 215))
    ellipse(d, 566, 878, 20, 11, fill=(238, 214, 176, 180))
    ellipse(d, 858, 890, 30, 14, fill=(238, 214, 176, 190))
    # tiny cowboy hat perched on the cuff
    cowboy_hat(d, 772, 452, 92, 7, band=(62, 104, 150))


# --------------------------------------------------------------- tumbleweed

def draw_tumbleweed(d):
    cx, cy, r = 538, 850, 42
    ellipse(d, cx + 8, cy + r - 4, r, 12, fill=(90, 44, 30, 80))
    # a dust bunny: scribbled grey fluff with two worried eyes
    for i in range(46):
        a1 = i * 2.399963  # golden angle, deterministic
        a2 = a1 + 2.1
        r1 = r * (0.45 + 0.5 * ((i * 37) % 10) / 10)
        p0 = (cx + math.cos(a1) * r1, cy + math.sin(a1) * r1 * 0.92)
        p1 = (cx + math.cos(a2) * r, cy + math.sin(a2) * r * 0.92)
        thick_line(d, p0, p1, 5, (168, 158, 146) if i % 2 else (140, 130, 118))
    ellipse(d, cx, cy, r * 0.72, r * 0.66, fill=(186, 176, 162))
    for i in range(30):
        a1 = i * 2.399963 + 1.0
        p0 = (cx + math.cos(a1) * r * 0.3, cy + math.sin(a1) * r * 0.28)
        p1 = (cx + math.cos(a1 + 1.7) * r * 0.78, cy + math.sin(a1 + 1.7) * r * 0.72)
        thick_line(d, p0, p1, 4, (152, 142, 128))
    for ex in (cx - 16, cx + 16):
        ellipse(d, ex, cy - 6, 11, 13, fill=(255, 255, 255))
        ellipse(d, ex - 4, cy - 4, 5, 6, fill=(30, 30, 36))
    arc(d, cx, cy + 22, 13, 10, 200, 340, 4, (90, 80, 68))  # worried mouth
    # motion arcs trailing behind it
    for rr in (58, 74):
        arc(d, cx - 14, cy, rr, rr * 0.8, 140, 220, 5, (200, 170, 130))


def main():
    img = Image.new("RGB", (W, H), (246, 205, 150))
    draw_room(img)
    d = ImageDraw.Draw(img, "RGBA")
    # a dashed sight-line locked between the rivals' glares, eye to eye:
    # from the vacuum's narrowed eyes up to the sock's, across the rug
    p0, p1 = (468, 762), (716, 672)
    for i in range(7):
        t0, t1 = i / 7 + 0.02, i / 7 + 0.09
        thick_line(d, (p0[0] + (p1[0] - p0[0]) * t0, p0[1] + (p1[1] - p0[1]) * t0),
                   (p0[0] + (p1[0] - p0[0]) * t1, p0[1] + (p1[1] - p0[1]) * t1),
                   6, (168, 52, 40, 175))
    draw_vacuum(d)
    draw_sock(d)
    draw_tumbleweed(d)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    img = img.resize((1024, 1024), Image.LANCZOS)
    img.save(os.path.join(out_dir, "entry.png"), optimize=True)


if __name__ == "__main__":
    main()
