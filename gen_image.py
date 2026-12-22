#!/usr/bin/env python3
"""Draw entry.png: a calm orange tabby sitting beside a freshly knocked-over
coffee mug, wearing its most convincing innocent face.

Procedural PIL drawing, fully deterministic (no randomness, no time, no
network). Renders at 2x supersampling, downscales with LANCZOS to 1024x1024.
Run:  python3 gen_image.py   (writes entry.png next to this file)
"""
import math
import os

from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")
FONT_PATH = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FONT_OBLIQUE = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Oblique.ttf"

S = 2  # supersample factor
W = H = 1024

# ---- palette ---------------------------------------------------------------
WALL_TOP = (247, 232, 198)
WALL_BOT = (238, 214, 168)
SKY = (178, 214, 233)
SKY_DEEP = (140, 192, 222)
WOOD = (168, 116, 63)
WOOD_DARK = (132, 88, 44)
WOOD_LINE = (110, 72, 34)
FUR = (232, 145, 58)
FUR_DARK = (198, 110, 28)
FUR_LIGHT = (251, 238, 211)
CREAM = (250, 235, 205)
EYE_GREEN = (62, 155, 79)
EYE_DARK = (38, 110, 52)
PINK = (229, 138, 138)
PINK_INNER = (238, 170, 165)
NOSE = (214, 110, 110)
MUG_WHITE = (250, 250, 246)
MUG_BLUE = (62, 124, 177)
COFFEE = (74, 44, 20)
COFFEE_DARK = (46, 28, 12)
COFFEE_MID = (107, 66, 38)
OUTLINE = (58, 38, 22)
BANNER = (46, 31, 20)


def sc(v):
    return int(round(v * S))


def lerp(a, b, t):
    return tuple(int(round(a[i] + (b[i] - a[i]) * t)) for i in range(3))


def rrect(d, box, radius, **kw):
    d.rounded_rectangle([sc(box[0]), sc(box[1]), sc(box[2]), sc(box[3])],
                        radius=sc(radius), **kw)


def ell(d, box, **kw):
    d.ellipse([sc(box[0]), sc(box[1]), sc(box[2]), sc(box[3])], **kw)


def poly(d, pts, **kw):
    d.polygon([(sc(x), sc(y)) for x, y in pts], **kw)


def line(d, pts, width, **kw):
    d.line([(sc(x), sc(y)) for x, y in pts], width=sc(width), **kw)


def arc(d, box, start, end, width, **kw):
    d.arc([sc(box[0]), sc(box[1]), sc(box[2]), sc(box[3])],
          start, end, width=sc(width), **kw)


def draw_background(img):
    d = ImageDraw.Draw(img)
    # warm wall gradient
    for y in range(0, sc(700)):
        t = y / sc(700)
        c = lerp(WALL_TOP, WALL_BOT, t)
        d.line([(0, y), (sc(W), y)], fill=c)
    # soft warm glow, upper right
    glow = Image.new("RGBA", img.size, (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    gd.ellipse([sc(620), sc(-260), sc(1300), sc(420)],
               fill=(255, 214, 140, 46))
    img.alpha_composite(glow.filter(ImageFilter.GaussianBlur(sc(90))))
    # window, top-left
    d = ImageDraw.Draw(img)
    rrect(d, (58, 58, 312, 312), 14, fill=(255, 255, 255), outline=OUTLINE,
          width=sc(4))
    for y in range(sc(72), sc(298)):
        t = (y - sc(72)) / sc(226)
        c = lerp(SKY, SKY_DEEP, t)
        d.line([(sc(72), y), (sc(298), y)], fill=c + (255,))
    ell(d, (225, 95, 285, 155), fill=(255, 240, 170, 255))
    ell(d, (232, 102, 278, 148), fill=(255, 248, 205, 255))
    d.rectangle([sc(180), sc(72), sc(190), sc(298)], fill=(255, 255, 255, 255))
    d.rectangle([sc(72), sc(180), sc(298), sc(190)], fill=(255, 255, 255, 255))
    rrect(d, (48, 312, 322, 330), 6, fill=(235, 225, 205),
          outline=OUTLINE, width=sc(3))
    # sunlight patch on the wall, from the window
    patch = Image.new("RGBA", img.size, (0, 0, 0, 0))
    pd = ImageDraw.Draw(patch)
    poly(pd, [(330, 330), (520, 330), (640, 700), (330, 700)],
         fill=(255, 240, 190, 38))
    img.alpha_composite(patch.filter(ImageFilter.GaussianBlur(sc(24))))
    # wooden table, bottom third
    d = ImageDraw.Draw(img)
    d.rectangle([0, sc(700), sc(W), sc(H)], fill=WOOD)
    for y in (782, 864, 946):
        d.line([(0, sc(y)), (sc(W), sc(y))], fill=WOOD_LINE, width=sc(3))
    for x in (300, 640, 930):
        d.line([(sc(x), sc(700)), (sc(x), sc(H))], fill=WOOD_DARK, width=sc(2))
    # wood grain strokes
    for (x0, y0, x1, y1) in [(60, 730, 260, 742), (700, 900, 900, 912),
                             (420, 980, 620, 992), (120, 830, 280, 820),
                             (760, 760, 950, 772)]:
        arc(d, (x0, y0 - 26, x1, y1 + 26), 200, 340, 2, fill=WOOD_DARK)


def draw_shadow(img):
    ov = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    ell(d, (430, 768, 930, 812), fill=(40, 20, 8, 70))
    ell(d, (120, 852, 420, 884), fill=(40, 20, 8, 60))
    img.alpha_composite(ov.filter(ImageFilter.GaussianBlur(sc(10))))


def draw_puddle(img):
    d = ImageDraw.Draw(img)
    # big irregular spill, glossy
    ell(d, (108, 818, 522, 946), fill=COFFEE_DARK, outline=COFFEE_MID,
        width=sc(3))
    ell(d, (150, 832, 480, 930), fill=COFFEE)
    ell(d, (196, 846, 330, 880), fill=COFFEE_MID)
    # glossy highlights
    ov = Image.new("RGBA", img.size, (0, 0, 0, 0))
    od = ImageDraw.Draw(od := ov)
    ell(od, (210, 852, 300, 872), fill=(255, 225, 180, 90))
    ell(od, (360, 892, 440, 910), fill=(255, 225, 180, 70))
    ell(od, (150, 900, 190, 914), fill=(255, 225, 180, 60))
    img.alpha_composite(ov)
    # small satellite drips around the edge
    d = ImageDraw.Draw(img)
    for (x, y, r) in [(540, 880, 9), (560, 905, 6), (96, 900, 7),
                      (520, 940, 6), (120, 950, 5)]:
        ell(d, (x - r, y - r, x + r, y + r), fill=COFFEE_DARK)


def draw_steam(img):
    ov = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    for cx, top, amp in [(300, 742, 14), (420, 758, 11)]:
        pts = []
        for i in range(41):
            t = i / 40.0
            y = 828 - t * (828 - top)
            x = cx + amp * math.sin(t * math.pi * 2.2)
            pts.append((x, y))
        line(d, pts, 7, fill=(255, 255, 255, 80))
    img.alpha_composite(ov.filter(ImageFilter.GaussianBlur(sc(3))))


def draw_droplets(img):
    d = ImageDraw.Draw(img)
    for (x, y, r) in [(452, 712, 11), (398, 672, 8), (498, 682, 7),
                      (350, 730, 6)]:
        ell(d, (x - r, y - r, x + r, y + r), fill=COFFEE,
            outline=COFFEE_DARK, width=sc(2))
        ell(d, (x - r + 2, y - r + 2, x - r + 7, y - r + 7),
            fill=(255, 230, 200, 255))
        line(d, [(x, y + r + 4), (x, y + r + 16)], 3, fill=COFFEE)


def draw_mug(img):
    d = ImageDraw.Draw(img)
    # body lying on its side, opening facing left
    rrect(d, (150, 745, 388, 866), 26, fill=MUG_WHITE, outline=OUTLINE,
          width=sc(5))
    # blue stripes, clipped to the mug silhouette (alpha-composited so the
    # transparent parts of the layer never paint black over the mug)
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ld = ImageDraw.Draw(layer)
    ld.rectangle([sc(228), sc(745), sc(252), sc(866)], fill=MUG_BLUE)
    ld.rectangle([sc(304), sc(745), sc(328), sc(866)], fill=MUG_BLUE)
    mask = Image.new("L", img.size, 0)
    md = ImageDraw.Draw(mask)
    md.rounded_rectangle([sc(150), sc(745), sc(388), sc(866)],
                         radius=sc(26), fill=255)
    clear = Image.new("RGBA", img.size, (0, 0, 0, 0))
    img.alpha_composite(Image.composite(layer, clear, mask))
    # rim + dark coffee inside the opening
    d = ImageDraw.Draw(img)
    ell(d, (136, 750, 178, 862), fill=MUG_WHITE, outline=OUTLINE,
        width=sc(5))
    ell(d, (144, 762, 172, 850), fill=COFFEE_DARK)
    arc(d, (148, 770, 168, 842), 250, 60, 4, fill=COFFEE_MID)
    # handle arching above the body
    arc(d, (222, 700, 310, 772), 180, 360, 15, fill=OUTLINE)
    arc(d, (226, 704, 306, 768), 180, 360, 9, fill=MUG_WHITE)
    # coffee drips from the rim
    ell(d, (158, 872, 174, 890), fill=COFFEE_DARK)
    ell(d, (182, 884, 194, 900), fill=COFFEE_DARK)


def draw_tail(img):
    d = ImageDraw.Draw(img)
    # one smooth band curling around the cat's right side: a wide dark arc
    # underneath gives the band a clean outline, then the fur arc on top;
    # round caps at both ends, base tucked behind the body
    box = (688, 525, 988, 855)
    arc(d, box, -78, 100, 66, fill=OUTLINE)
    arc(d, box, -78, 100, 58, fill=FUR)
    cx, cy, rx, ry = 838, 690, 150, 165
    for ang_deg, r_out, r_in in ((-78, 33, 29), (100, 28, 24)):
        ang = math.radians(ang_deg)
        x = cx + rx * math.cos(ang)
        y = cy + ry * math.sin(ang)
        ell(d, (x - r_out, y - r_out, x + r_out, y + r_out), fill=OUTLINE)
        ell(d, (x - r_in, y - r_in, x + r_in, y + r_in), fill=FUR)
    # tail stripes: short dark bands across the tail
    for (a0, a1) in [(-48, -28), (-2, 18), (44, 64)]:
        arc(d, box, a0, a1, 12, fill=FUR_DARK)


def draw_cat(img):
    d = ImageDraw.Draw(img)
    # loaf body: big dome sitting on the table
    ell(d, (468, 428, 912, 792), fill=FUR, outline=OUTLINE, width=sc(5))
    # cream chest patch
    ell(d, (560, 640, 790, 792), fill=FUR_LIGHT)
    # (no stripes on the body dome: arcs placed near the dome's edge
    # floated outside the outline; the tabby marking lives on the
    # forehead, cheeks and tail instead)
    # ears
    poly(d, [(536, 300), (592, 172), (648, 296)], fill=FUR, outline=OUTLINE)
    poly(d, [(690, 296), (746, 172), (802, 300)], fill=FUR, outline=OUTLINE)
    poly(d, [(560, 282), (594, 208), (624, 282)], fill=PINK_INNER)
    poly(d, [(712, 282), (742, 208), (776, 282)], fill=PINK_INNER)
    # head
    ell(d, (508, 238, 812, 542), fill=FUR, outline=OUTLINE, width=sc(5))
    # forehead stripes
    for x in (600, 660, 720):
        line(d, [(x, 262), (x, 306)], 9, fill=FUR_DARK)
    # cheek stripes
    line(d, [(528, 420), (566, 436)], 6, fill=FUR_DARK)
    line(d, [(530, 452), (566, 460)], 6, fill=FUR_DARK)
    line(d, [(772, 436), (810, 420)], 6, fill=FUR_DARK)
    line(d, [(772, 460), (808, 452)], 6, fill=FUR_DARK)
    # cream muzzle
    ell(d, (572, 428, 748, 516), fill=CREAM)
    # wide deadpan green eyes, staring straight at the viewer
    for cx in (598, 722):
        ell(d, (cx - 46, 330, cx + 46, 422), fill=(255, 255, 255),
            outline=OUTLINE, width=sc(4))
        ell(d, (cx - 40, 336, cx + 40, 416), fill=EYE_GREEN,
            outline=EYE_DARK, width=sc(3))
        ell(d, (cx - 19, 357, cx + 19, 395), fill=(20, 20, 20))
        ell(d, (cx - 30, 344, cx - 12, 362), fill=(255, 255, 255))
    # nose + neutral mouth
    poly(d, [(646, 442), (684, 442), (665, 464)], fill=NOSE, outline=OUTLINE)
    line(d, [(665, 464), (665, 480)], 4, fill=OUTLINE)
    line(d, [(650, 482), (680, 482)], 4, fill=OUTLINE)
    # calm whiskers
    for (x0, y0, x1, y1) in [(580, 452, 516, 438), (580, 468, 514, 468),
                             (580, 484, 518, 498), (750, 452, 814, 438),
                             (750, 468, 816, 468), (750, 484, 812, 498)]:
        line(d, [(x0, y0), (x1, y1)], 3, fill=(138, 109, 75))
    # tucked front paws at the base of the loaf
    ell(d, (566, 736, 656, 788), fill=FUR, outline=OUTLINE, width=sc(4))
    ell(d, (692, 736, 782, 788), fill=FUR, outline=OUTLINE, width=sc(4))
    line(d, [(606, 748), (606, 782)], 3, fill=FUR_DARK)
    line(d, [(626, 748), (626, 782)], 3, fill=FUR_DARK)
    line(d, [(722, 748), (722, 782)], 3, fill=FUR_DARK)
    line(d, [(742, 748), (742, 782)], 3, fill=FUR_DARK)
    # the betraying evidence: one paw stained with coffee
    ov = Image.new("RGBA", img.size, (0, 0, 0, 0))
    od = ImageDraw.Draw(ov)
    ell(od, (578, 742, 640, 782), fill=(74, 44, 20, 200))
    ell(od, (596, 756, 622, 776), fill=(46, 28, 12, 220))
    img.alpha_composite(ov)


def draw_pawprints(img):
    d = ImageDraw.Draw(img)
    for (x, y, s) in [(478, 838, 1.0), (532, 806, 0.85), (578, 778, 0.7)]:
        r = 9 * s
        ell(d, (x - r, y - r * 0.8, x + r, y + r * 0.8), fill=COFFEE)
        for (dx, dy) in [(-8, -10), (0, -13), (8, -10)]:
            tr = 3.4 * s
            ell(d, (x + dx * s - tr, y + dy * s - tr,
                    x + dx * s + tr, y + dy * s + tr), fill=COFFEE)


def draw_caption(img):
    d = ImageDraw.Draw(img)
    rrect(d, (312, 956, 712, 1002), 22, fill=BANNER + (235,),
          outline=(20, 12, 6, 255), width=sc(2))
    path = FONT_OBLIQUE if os.path.exists(FONT_OBLIQUE) else FONT_PATH
    font = ImageFont.truetype(path, sc(30))
    text = "I was never here."
    box = d.textbbox((0, 0), text, font=font)
    tw, th = box[2] - box[0], box[3] - box[1]
    d.text((sc(512) - tw // 2 - box[0], sc(979) - th // 2 - box[1]),
           text, font=font, fill=(255, 246, 225, 255))


def draw_vignette(img):
    mask = Image.new("L", img.size, 0)
    md = ImageDraw.Draw(mask)
    md.ellipse([sc(-140), sc(-140), sc(W + 140), sc(H + 140)], fill=255)
    mask = mask.filter(ImageFilter.GaussianBlur(sc(150)))
    # mask is white in the centre: keep the picture there, darken the edges.
    black = Image.new("RGBA", img.size, (0, 0, 0, 70))
    clear = Image.new("RGBA", img.size, (0, 0, 0, 0))
    img.alpha_composite(Image.composite(clear, black, mask))


def main():
    img = Image.new("RGBA", (sc(W), sc(H)), (0, 0, 0, 0))
    draw_background(img)
    draw_shadow(img)
    draw_puddle(img)
    draw_steam(img)
    draw_droplets(img)
    draw_mug(img)
    draw_tail(img)
    draw_cat(img)
    draw_pawprints(img)
    draw_caption(img)
    draw_vignette(img)
    img = img.convert("RGB").resize((W, H), Image.LANCZOS)
    img.save(OUT, format="PNG")
    print("wrote %s (%d bytes)" % (OUT, os.path.getsize(OUT)))


if __name__ == "__main__":
    main()
