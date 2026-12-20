import os
"""2D typography, print layers, trails and the 3D plate. Coordinates use 1920 x 1080."""

from camera import *
import emulsion, reel, foil, rime, domes
import refraction, movement, depthstage, photometry
from functools import lru_cache
from math import *
from pathlib import Path
import subprocess, multiprocessing as mp, random

D = Path("/usr/share/fonts/opentype")
FACES = {
    k: sk.Typeface.MakeFromFile(
        str(
            D
            / (
                "urw-base35/" + v + ".otf"
                if not v.startswith("Noto")
                else "noto/" + v + ".ttc"
            )
        ),
        0,
    )
    for k, v in dict(
        J="NotoSerifCJK-Regular",
        K="NotoSerifCJK-Bold",
        G="NotoSansCJK-Bold",
        N="NimbusSansNarrow-Bold",
        L="NimbusSans-Regular",
        B="NimbusSans-Bold",
        I="NimbusRoman-Italic",
        R="NimbusRoman-Regular",
        Q="NimbusRoman-BoldItalic",
        M="NimbusMonoPS-Bold",
        X="C059-Italic",
        Z="Z003-MediumItalic",
    ).items()
}


def bodoni(file, weight, optical):
    font = sk.Typeface.MakeFromFile(str(P / "art/fonts" / file))
    pos = sk.FontArguments.VariationPosition
    coords = pos.Coordinates(
        [pos.Coordinate(0x77676874, weight), pos.Coordinate(0x6F70737A, optical)]
    )
    return font.makeClone(sk.FontArguments().setVariationDesignPosition(pos(coords)))


FACES.update(
    D=bodoni("Bodoni.ttf", 495, 32),
    E=bodoni("BodoniItalic.ttf", 470, 63),
    T=bodoni("Bodoni.ttf", 590, 32),
    H=bodoni("Bodoni.ttf", 460, 54),
)
FACES.update(
    P=sk.Typeface.MakeFromFile(str(P / "art/fonts/Poppins/Poppins-ExtraBold.ttf")),
    W=sk.Typeface.MakeFromFile(str(P / "art/fonts/Poppins/Poppins-Regular.ttf")),
    U=sk.Typeface.MakeFromFile(str(P / "art/fonts/SourceHan/SourceHanSerif-Heavy.otf")),
)
assert all(FACES.values())


@lru_cache(maxsize=96)
def ft(face, size):
    font = sk.Font(FACES[face], size)
    font.setSubpixel(True)
    font.setLinearMetrics(True)
    font.setHinting(sk.FontHinting.kNone)
    return font


white = 0xF5FBFF
pearl = 0xEBF2FF
blue = 0x153CF4
ink = 0x060E20
navy = 0x030819
cyan = 0x7CDDFF
green = 0xAAFFF2


def C(col, a=1):
    return int(norm(a) * 255 + 0.5) * 16777216 | int(col) & 0xFFFFFF


def paint(col, a=1, w=0):
    p = sk.Paint(Color=C(col, a), AntiAlias=True)
    if w:
        p.setStyle(sk.Paint.kStroke_Style)
        p.setStrokeWidth(w)
    return p


def line(x, y, xx, yy, col, a=1, w=1):
    if a > 0:
        c.drawLine(x, y, xx, yy, paint(col, a, w))


def box(x, y, w, h, col, a=1):
    if a > 0 and h > 0 and w > 0:
        c.drawRect(sk.Rect.MakeXYWH(x, y, w, h), paint(col, a))


def circle(x, y, r, col, a=1, w=0):
    if a > 0 and r > 0:
        c.drawCircle(x, y, r, paint(col, a, w))


def ring(x, y, r, h, angle, col, a, w=1, arc=360, st=0):
    if a <= 0:
        return
    c.save()
    c.translate(x, y)
    c.rotate(angle)
    c.drawArc(sk.Rect.MakeLTRB(-r, -h, r, h), st, arc, False, paint(col, a, w))
    c.restore()


def path2(pts, col, a=1, w=1):
    p = sk.Path()
    p.moveTo(*pts[0])
    for x, y in pts[1:]:
        p.lineTo(x, y)
    c.drawPath(p, paint(col, a, w))


def grad(x, y, r, col, a=1, h=None, blend=False):
    if a <= 0 or r < 1:
        return
    c.save()
    c.translate(x, y)
    c.scale(1, h / r if h else 1)
    p = sk.Paint(
        Shader=sk.GradientShader.MakeRadial(
            (0, 0),
            r,
            [C(col, a), C(col, a * 0.52), C(col, a * 0.15), C(col, 0)],
            [0, 0.32, 0.65, 1],
        )
    )
    if blend:
        p.setBlendMode(sk.BlendMode.kPlus)
    c.drawRect(sk.Rect.MakeLTRB(-r, -r, r, r), p)
    c.restore()


def text(
    label,
    x,
    y,
    h,
    face="N",
    col=white,
    w=0,
    a=1,
    track=0,
    align=0.5,
    stroke=0,
    tilt=0,
    dance=None,
    design=None,
):
    # Optical centre / bounding-box height. Negative tracking is in 1000ths.
    if a < 0.003 or h < 0.05:
        return
    size = 512 if h > 55 else 96
    font = ft(face, size)
    bounds = sk.Rect()
    adv = font.measureText(label, bounds=bounds)
    spacing = track * size * 0.001
    left = bounds.left()
    bwidth = bounds.width() + (len(label) - 1) * spacing
    if bwidth <= 0 or bounds.height() <= 0:
        return
    sy = h / bounds.height()
    sx = w / bwidth if w else sy
    p = paint(col, a, stroke / sy)
    c.save()
    c.translate(x, y)
    c.rotate(tilt)
    c.scale(sx, sy)
    pos = -left - bwidth * align
    base = -bounds.centerY()
    if not spacing and not dance:
        c.drawString(label, pos, base, font, p)
    else:
        for i, ch in enumerate(label):
            dy, alpha = dance(i) if dance else (0, 1)
            p.setAlphaf(norm(a * alpha))
            if alpha > 0:
                if design is None or design[i] == ch:
                    c.drawString(ch, pos, base + dy / sy, font, p)
                else:
                    # A cipher occupies the final glyph's advance. The settled letters never jump.
                    diff = 0.5 * (font.measureText(ch) - font.measureText(design[i]))
                    c.drawString(design[i], pos + diff, base + dy / sy, font, p)
            pos += font.measureText(ch) + spacing
    c.restore()


def stack(s, x, y, h, dy, face="J", col=white, a=1, w=0):
    for j, ch in enumerate(s):
        text(ch, x, y + dy * j, h, face, col, w, a)


def spark(x, y, r, col=white, a=1, angle=0, six=False):
    if a <= 0 or r < 0.5:
        return
    c.save()
    c.translate(x, y)
    c.rotate(angle)
    p = sk.Path()
    p.moveTo(0, -r)
    for j in range(4):
        z = j * pi / 2
        p.cubicTo(
            r * 0.04 * cos(z) + r * 0.07 * sin(z),
            r * 0.04 * sin(z) - r * 0.07 * cos(z),
            r * 0.07 * cos(z) + r * 0.04 * sin(z),
            r * 0.07 * sin(z) - r * 0.04 * cos(z),
            r * cos(z),
            r * sin(z),
        )
    p.close()
    c.drawPath(p, paint(col, a))
    if six:
        c.rotate(45)
        c.scale(0.5, 0.5)
        c.drawPath(p, paint(col, a))
    c.restore()


def flare(x, y, r, col=white, a=1):
    grad(x, y, r * 0.87, 0x637DFF, a * 0.53, blend=True)
    grad(x, y, r * 0.38, cyan, a * 0.61, blend=True)
    grad(x, y, r * 1.66, white, a * 0.71, r * 0.032, True)
    spark(x, y, r * 0.46, col, a)


def seal(x, y, r, col, a=1, ang=0):
    c.save()
    c.translate(x, y)
    c.rotate(ang)
    for i in range(6):
        ring(0, -r * 0.45, r * 0.142, r * 0.54, 0, col, a, 1.65 if r > 30 else 1.3)
        line(0, -r * 0.18, 0, -r * 1.07, col, a, 0.9)
        c.rotate(60)
    c.restore()


def image3(alpha=1, rect=None):
    p = sk.Paint(Alphaf=norm(alpha), AntiAlias=True)
    c.save()
    if rect:
        c.clipRect(sk.Rect.MakeLTRB(*rect))
    c.scale(1 / ratio, 1 / ratio)
    c.drawImage(img, 0, 0, sk.SamplingOptions(), p)
    if LENS:
        lenspass.glass(sys.modules[__name__], img, alpha)
    c.restore()


def starfield(seed, count):
    rng = random.Random(seed)
    return [
        (rng.random(), rng.random(), rng.random(), rng.random()) for _ in range(count)
    ]


stars = starfield(145, 375)


def dust(col, a=1, direction=0, dist=1, numb=235):
    for i, (x, y, r, v) in enumerate(stars[:numb]):
        X = (x * 1920 + cos(direction) * tm * (34 + v * 54) * dist) % 1920
        Y = (y * 1080 + sin(direction) * tm * (34 + v * 54) * dist) % 1080
        power = (0.5 + 0.45 * sin(v * 13 + tm * (v + 0.2) * 3)) * a
        if i % 17:
            circle(X, Y, r * 1.68 + 0.24, col, power)
        else:
            spark(X, Y, 3 + 6 * r, col, power, 15 * v * tm)


def dome(x, y, r, q, col, a=1):
    for j in range(18):
        height = r * (0.13 + 0.86 * j / 17)
        ring(
            x,
            y,
            r,
            height,
            18 + q * 17,
            col,
            a * (0.49 + 0.47 * cos(0.34 * j - q)),
            1,
            206 + 68 * sin(q),
            q * 22 + j * 3,
        )


def ripples(x, y, maxr, q, col, a=1, ct=10):
    for j in range(ct):
        u = (j / ct + q) % 1
        circle(
            x,
            y,
            maxr * (0.085 + u * 0.92),
            col,
            a * pow(sin(pi * u), 0.6),
            0.7 + 1.1 * u,
        )


def glint(x, y, rx, ry, theta, phi, col, s):
    ang = radians(theta)
    dx = rx * cos(phi)
    dy = ry * sin(phi)
    spotx = x + dx * cos(ang) - dy * sin(ang)
    spoty = y + dx * sin(ang) + dy * cos(ang)
    spark(spotx, spoty, s, col, 1, 10)


def paper(x=1050, y=400):
    c.clear(C(0xF5F5F0))
    grad(x, y, 980, 0x91B7FF, 0.57)
    grad(x + 140, y + 145, 635, 0x335DFC, 0.52)


def dark(x=980, y=580, scale=1):
    c.clear(C(0x020412))
    grad(x, y, 1050 * scale, 0x0D31B6, 0.91, 720 * scale)
    grad(x, y, 530 * scale, blue, 0.96)


def cobalt(x=960, y=410):
    c.clear(C(0x0B21B8))
    grad(x, y, 1310, 0x184EFF, 0.98)
    grad(x, y, 720, 0x4993FF, 0.93)


def guide(s, x, y, wid, col=white, rot=0, alpha=1):
    text(s, x, y, 15, "M", col, wid, alpha, track=27, tilt=rot)


def burst(x, y, sc, ro, col, a, numb=104):
    for j in range(numb):
        angle = j * 2 * pi / numb + ro
        z = stars[j][1]
        base = sc * (0.23 + 0.32 * z)
        radius = base + (sc - base) * (0.09 + 0.72 * stars[j][2] ** 2)
        line(
            x + cos(angle) * base,
            y + sin(angle) * base,
            x + cos(angle) * radius,
            y + sin(angle) * radius,
            col,
            a * (0.2 + z * 0.67),
            1 + 2 * (j % 13 == 0),
        )


def wash(x, y, w, h, col, a, vertical=False):
    # A plateau rather than a gaussian keeps small type clear against hot speculars.
    c.save()
    c.translate(x, y)
    sh = sk.GradientShader.MakeLinear(
        [(-w * 0.5, 0), (w * 0.5, 0)],
        [
            C(col, 0),
            C(col, a * 0.53),
            C(col, a),
            C(col, a),
            C(col, a * 0.53),
            C(col, 0),
        ],
        [0, 0.11, 0.26, 0.74, 0.89, 1],
    )
    if vertical:
        c.rotate(90)
    c.drawRect(sk.Rect.MakeXYWH(-w * 0.5, -h * 0.5, w, h), sk.Paint(Shader=sh))
    c.restore()


red = 0xE62246
aqua = 0x9CEBFF
deep = 0x031639
frost = 0xE1F9FF
plates = {
    name: sk.Image.open(str(P / "art" / (name + ".png")))
    for name in ("key", "lake", "fall", "breath")
}


def plate(key, x, y, width, alpha=1):
    if depthstage.ACTIVE and key == "key" and 26 <= n < 585:
        return depthstage.close(sys.modules[__name__], x, y, width, alpha)
    obj = plates[key]
    rect = sk.Rect.MakeXYWH(x, y, width, width * obj.height() / obj.width())
    opts = sk.SamplingOptions(sk.FilterMode.kLinear)
    if FX and LENS:
        original, blur = lenspass.depth(key)
        weight = lenspass.pull(sys.modules[__name__], key)
        # Source-over preserves the prescribed alpha by distributing the opacity between passes.
        a2 = norm(alpha) * weight
        a1 = (norm(alpha) - a2) / max(0.00001, 1 - a2)
        c.drawImageRect(original, rect, opts, sk.Paint(Alphaf=a1))
        c.drawImageRect(blur, rect, opts, sk.Paint(Alphaf=a2))
    else:
        c.drawImageRect(obj, rect, opts, sk.Paint(Alphaf=norm(alpha), AntiAlias=True))


def veil(a, b, tint, amount, end=1080):
    sh = sk.GradientShader.MakeLinear([a, b], [C(tint, 0), C(tint, amount)], [0.0, 1.0])
    c.drawRect(sk.Rect.MakeXYWH(0, 0, 1920, end), sk.Paint(Shader=sh))


def spline(start, pairs, col=red, weight=3, alpha=1):
    if alpha <= 0:
        return
    path = sk.Path()
    path.moveTo(*start)
    for segment in pairs:
        path.cubicTo(*segment)
    c.drawPath(path, paint(col, alpha, weight))


def cord(y, amp, phase, alpha=1, w=4, slope=0):
    # Interwoven silk filaments bend on alternate beats.
    def strip(u, d):
        a = amp * sin(phase + u * 5.1)
        q = amp * cos(phase * 0.65 - u * 10.3)
        return (
            1920 * u,
            y
            + u * slope
            + a
            + 0.39 * q
            + d * (0.49 + 0.49 * sin(u * 11.8 + phase)) * w,
        )

    for d, weight, color, v in [
        (-2, 0.23, red, 0.82),
        (0, 1, 0xB4062D, 1),
        (0.54, 0.23, 0xFF445B, 1),
        (1.4, 0.18, red, 0.85),
    ]:
        path2(
            [strip(i / 88, d) for i in range(-2, 92)],
            color,
            alpha * v,
            max(0.9, weight * w),
        )


def orbit(x, y, a, b, angle, col, phase=0, alpha=1):
    ring(x, y, a, b, angle, col, 0.69 * alpha, 1.65, 282, phase)
    ring(x, y, a + 11, b + 8, angle, col, 0.39 * alpha, 1, 146, phase + 101)
    c.save()
    c.translate(x, y)
    c.rotate(angle)
    for offset in [0, 66, 242, 282]:
        z = radians(offset + phase)
        spark(a * cos(z), b * sin(z), 15 if offset != 66 else 31, col, alpha, -angle)
    c.restore()


def brand(x, y, w, col=white, alpha=1, travel=1, motion=0):
    # Custom C, italic lowercase, two-line orbit. Base is 1200 x 306.
    if alpha < 0.002:
        return
    c.save()
    c.translate(x, y)
    c.scale(w / 1200, w / 1200)
    c.translate(-600, 0)

    def reveal(i):
        a = smooth(travel, i * 0.043, 0.55 + i * 0.043)
        return (50 * (1 - a), a)

    ring(598, 0, 658, 104, -8.8, col, 0.52 * alpha, 1.4, 267, 164 + motion)
    ring(607, 0, 656, 111, -9.2, col, 0.62 * alpha, 1.25, 68, 76 + motion)
    text("C", 118, -18, 267, "H", col, 223, alpha)
    text("ryogenic", 239, 29, 228, "E", col, 958, alpha, -24, align=0, dance=reveal)
    spark(190, -124, 50, col, 0.97 * alpha, 0, True)
    spark(1105, -149, 25, col, alpha, -4)
    spark(24, 105, 16, col, alpha)
    spark(605, -112, 14, col, 0.88 * alpha)
    circle(1110, -151, 47, col, 0.55 * alpha, 1.1)
    c.restore()


def artist(x, y, w, col=white, alpha=1):
    text("CAMELLIA", x - w * 0.285, y, w * 0.033, "L", col, w * 0.39, alpha, 121)
    spark(x - w * 0.024, y, w * 0.018, col, alpha)
    text(
        "FEAT.  PETRA GURIN",
        x + w * 0.268,
        y,
        w * 0.031,
        "L",
        col,
        w * 0.471,
        alpha,
        113,
    )


def ocean(x, y, w=1320):
    c.clear(C(0x01081E))
    grad(x, y, w, 0x143C96, 0.98, w * 0.73)
    grad(x, y, w * 0.65, 0x006BCB, 0.82, w * 0.49)
    grad(x, y, w * 0.31, 0x35D7FF, 0.56, w * 0.26)


# Chapter IV. A circular aperture is the zero, the boundary of the ice and a pupil.
jet = 0x071129
bone = 0xF8F7F1
ultra = 0x183ECF
ruby = 0xCC1340
mist = 0xC9DFFF


def rectclip(x, y, w, h):
    c.save()
    c.clipRect(sk.Rect.MakeXYWH(x, y, max(w, 0), max(h, 0)), doAntiAlias=True)


def lens(x, y, r):
    c.save()
    c.clipPath(sk.Path().addCircle(x, y, r), doAntiAlias=True)


def space(x, y, ang=0, s=1):
    c.save()
    c.translate(x, y)
    c.rotate(ang)
    c.scale(s, s)
    c.translate(-x, -y)


def rhythm(x, y, w, labels, color, a=1, sz=17):
    for i, label in enumerate(labels):
        xx = x + w * i / (len(labels) - 1)
        text(label, xx, y, sz, "M", color, 0, a, 64, i / (len(labels) - 1))


def marks(x, y, rad, ang, light, a=1, span=360, amount=120):
    c.save()
    c.translate(x, y)
    c.rotate(ang)
    for j in range(amount):
        ln = 23 if j % 10 == 0 else 12 if j % 5 == 0 else 5
        line(
            rad,
            0,
            rad + ln,
            0,
            light,
            a * (0.94 if j % 5 == 0 else 0.68),
            2.45 if j % 5 == 0 else 1.32,
        )
        c.rotate(span / amount)
    c.restore()


def emblem(x, y, r, co, angle=0, a=1):
    c.save()
    c.translate(x, y)
    c.rotate(angle)
    for j in range(3):
        ring(0, 0, r, 0.275 * r, 0, co, a, max(1.4, r * 0.046))
        c.rotate(60)
    circle(0, 0, 0.146 * r, co, a)
    c.restore()


def tex(
    s,
    x,
    y,
    h,
    w,
    face="L",
    co=white,
    lag=0,
    track=-20,
    align=0,
    when=None,
    a=1,
    sign=1,
    rot=0,
):
    # Independent line easing and a travelling ink front, bounded by the optical box.
    tick = f if when is None else when
    j = tick - lag
    b = E("brake", j, -2, 19)
    if j <= -2:
        return
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    y0 = h * 0.48 * sign
    c.clipRect(
        sk.Rect.MakeXYWH(-align * w - 8, -0.57 * h, w + 16, h * 1.14), doAntiAlias=True
    )

    def letter(i):
        t = j - i * min(1.2, 4.5 / len(s))
        v = E("press", t, -2, 10)
        return y0 * (1 - v), v

    text(
        s,
        (1 - b) * 39 * sign,
        0,
        h,
        face,
        co,
        w,
        a,
        track,
        align,
        dance=letter if j < 16 else None,
    )
    c.restore()


def crest(x, y, width, col, alpha=1, phase=1, angle=0):
    # The broken O is a pair of semi-ellipses and a rotating crystal star.
    c.save()
    c.translate(x, y)
    c.rotate(angle)
    c.scale(width / 1500, width / 1500)
    c.translate(-750, 0)
    line(-12, 88, 1512, 88, col, alpha * 0.48, 1.35)
    for j, (s, xx, ww) in enumerate([("CRY", 0, 498), ("GENIC", 732, 768)]):
        a = E("lift", phase, 0.1 * j, 0.8 + 0.16 * j)
        text(s, xx, 4 + (1 - a) * 35, 155, "L", col, ww, alpha * a, -78, 0)
    ring(611, 0, 110, 79, -32, col, alpha * phase, 9, 341 * phase, 32)
    ring(611, 0, 124, 62, -32, col, alpha * 0.91, 2.6, 342 * phase, 166)
    spark(611, 0, 90 * phase, col, alpha, 19 * (1 - phase), True)
    for side in [-1, 1]:
        circle(611 + 118 * side, -61 * side, 6, col, alpha)
    text("°", 1518, -57, 46, "L", col, 0, phase * alpha)
    c.restore()


def slats(phase, col, count=20, reverse=False, a=1):
    if phase <= 0:
        return
    w = 1920 / count
    for j in range(count):
        d = E("lift", phase, (j / count) * 0.49, 0.54 + (j / count) * 0.46)
        box(j * w + (1 - d) * w * reverse, 0, w * d + 0.1, 1080, col, a)


def snow(col, a, travel, angle=0):
    # Points projected from a moving cloud with individual depth, not a screen texture.
    for i, (xx, yy, zz, rnd) in enumerate(stars[:215]):
        z = ((zz * 2.8 + 0.35 - travel) % 2.8) + 0.42
        px = 960 + ((xx - 0.5) * 3330 + 60 * sin(3 * zz + tm * 0.52)) / z
        py = 540 + ((yy - 0.5) * 1950 - 58 * cos(tm * 1.07 + zz * 5)) / z
        d = (
            a
            * (0.41 + 0.36 * cos(zz * 51 + tm * 1.55))
            * min(1, (z - 0.42) * 3, (3.22 - z) * 4)
        )
        if not (-50 < px < 1970 and -50 < py < 1130):
            continue
        if i % 15 == 0:
            spark(px, py, (7 + 12 * rnd) / z, col, d, angle + 20 * zz)
        elif z < 0.87 and rnd > 0.8:
            grad(px, py, 28 / z, col, 0.51 * d)
        else:
            circle(px, py, (1.3 + rnd * 2.7) / z, col, d)


def framing(x, y, w, h, col, a, rad=18):
    for i in [0, 1]:
        for j in [0, 1]:
            xx = x + w * i
            yy = y + h * j
            line(xx, yy, xx + rad * (1 - 2 * i), yy, col, a, 1.45)
            line(xx, yy, xx, yy + rad * (1 - 2 * j), col, a, 1.45)


def cardline(x, y, w, co, s, a=1):
    emblem(x + 17, y, 20, co, 22 * tm, a)
    text(s, x + 58, y, 16, "L", co, w - 58, a, 84, 0)


def knife(m, co, origin=960):
    if m <= 0:
        return
    c.save()
    c.translate(origin, 540)
    c.rotate(-11)
    for j in (-1, 1):
        if origin == 1285:
            d, a = movement.shutter_left(n)
        else:
            d, a = 1210 - E("fall", m, 0, 1) * 834, 1.0
        box(d * j - (0 if j > 0 else 1800), -1100, 1800, 2200, co, 0.958 * a)
        for i in range(4):
            x = (d - i * 13 - 10) * j
            line(x, -1100, x, 1100, co, 0.82 * a, 3 if i == 0 else 1.25)
    c.restore()


# V07 uses separate masks for lettering, the physical surface and the instrument ink.
import sys
import json
from motions import travel as K, echo, level as band, pin, VERT
from engrave import Printer
import optics, flash, lens as lenspass

LENS = os.getenv("CRYO_LENS", "1") != "0"
from printshop import Print
from contextlib import contextmanager

FX = os.getenv("CRYO_FX", "1") != "0"
FUI = os.getenv("CRYO_FUI", "1") != "0"
settype = Print(sys.modules[__name__])
inst = Printer(sys.modules[__name__], settype)
scope = json.loads((P / "edit/scope.json").read_text())
events = [
    x["frame"] for x in json.loads((P / "edit/strikes.json").read_text())["events"]
]
opts6 = sk.SamplingOptions(sk.FilterMode.kLinear)
# Original four-stop frost and dye palettes. Order is spatial.
inks = {
    "ice": [0xA1DCFF, 0xFFFFFF, 0xEDF6FF, 0x93EDFF],
    "brine": [0xB3F8FF, 0xFFFFFF, 0xD1F3FF, 0x8CB5FF],
    "salt": [0x11289B, 0x3159F2, 0x111C9C, 0x236CCC],
    "navy": [0x050D28, 0x0C1635, 0x162960, 0x060E20],
    "vellum": [0x94C8F0, 0xC4E1F4, 0xCDE7FF, 0x87C4EB],
    "milk": [0xE7F6FF, 0xFFFFFF, 0xF7FBFF, 0xB3D8FF],
}


@contextmanager
def isolate(bounds, dye="ice", glow=0.0, shade=0.0, prism=0.0, beam=0.0, refract=None, silver=None, pose=None, frost_width=None, frost_age=1.):
    """Ink seen through a cropped offscreen precomp. All radii are our own px at HD."""
    global c
    if not FX:
        yield
        return
    parent = c
    x, y, w, h = bounds
    sc = max(0.5, ratio)
    buf = sk.Surface(ceil(w * sc), ceil(h * sc))
    c = buf.getCanvas()
    c.clear(0)
    c.scale(sc, sc)
    c.translate(-x, -y)
    try:
        yield
        if dye:
            # Fill only the glyph alpha. A travelling blade never touches underlying plates.
            fill = sk.GradientShader.MakeLinear(
                [(x, y + h * 0.87), (x + w, y + h * 0.15)],
                [C(q) for q in inks[dye]],
                [0, 0.32, 0.68, 1],
            )
            c.drawPaint(sk.Paint(Shader=fill, BlendMode=sk.BlendMode.kSrcATop))
            if 0 < beam < 1:
                d = x - 0.25 * w + 1.5 * w * beam
                cl = white if dye not in ("ice", "milk", "brine") else 0x65E4FF
                g = sk.GradientShader.MakeLinear(
                    [(d - 0.14 * w, y), (d + 0.10 * w, y + h * 0.22)],
                    [C(cl, 0), C(cl, 0.04), C(cl, 0.69), C(cl, 0.08), C(cl, 0)],
                    [0, 0.34, 0.47, 0.65, 1],
                )
                c.drawPaint(sk.Paint(Shader=g, BlendMode=sk.BlendMode.kSrcATop))
        im = refraction.fracture(
            sys.modules[__name__], buf.makeImageSnapshot(), bounds, sc, refract
        )
    finally:
        c = parent
    if frost_width:
        im=rime.face(im,sc,bounds,frost_width,frost_age)
    emit = silver and foil.active
    if emit:
        im, light, spread = foil.silver(im,sc,bounds,silver,f,pose)
    target = sk.Rect.MakeXYWH(x, y, im.width() / sc, im.height() / sc)
    # Defocus in a reduced pass. Soft shadow and 3 radii of luminous ink selected by alpha.
    if glow or shade:
        fac = 4
        tiny = sk.Surface(max(1, ceil(w / fac)), max(1, ceil(h / fac)))
        tiny.getCanvas().clear(0)
        tiny.getCanvas().drawImageRect(
            im, sk.Rect.MakeWH(tiny.width(), tiny.height()), opts6
        )
        alpha = tiny.makeImageSnapshot()
        halo = sk.Surface(tiny.width(), tiny.height())

        def cloud(tint, px, amp, dx, dy, mode):
            if amp <= 0.003:
                return
            pa = sk.Paint(
                ImageFilter=sk.ImageFilters.Blur(
                    px / fac, px / fac, sk.TileMode.kDecal
                ),
                ColorFilter=sk.ColorFilters.Blend(C(tint), sk.BlendMode.kSrcIn),
            )
            hc = halo.getCanvas()
            hc.clear(0)
            hc.drawImage(alpha, 0, 0, opts6, pa)
            c.drawImageRect(
                halo.makeImageSnapshot(),
                sk.Rect.MakeXYWH(x + dx, y + dy, w, h),
                opts6,
                sk.Paint(Alphaf=norm(amp), BlendMode=mode),
            )

        if shade:
            cloud(0x030C33, 21, shade, 5, 7, sk.BlendMode.kSrcOver)
            cloud(0x01052C, 5, shade * 0.66, 1.8, 2.8, sk.BlendMode.kSrcOver)
        if glow:
            for tint, px, amp in [
                (0x224AFF, 32, 0.46),
                (0x3AA9FF, 12, 0.40),
                (0xBAF8FF, 4.5, 0.69),
            ]:
                cloud(tint, px, glow * amp, 0, 0, sk.BlendMode.kScreen)
    if emit:
        foil.shine(sys.modules[__name__],light,target,spread,sc)
    if prism > 0.05:
        # Lateral separation is confined to the two ink ghosts. Original centre stays opaque.
        for sg, col in [(-1, 0xFF236B), (1, 0x23EFFF)]:
            p0 = sk.Paint(
                Alphaf=min(0.66, 0.24 + 0.068 * prism),
                ColorFilter=sk.ColorFilters.Blend(C(col), sk.BlendMode.kSrcIn),
            )
            c.drawImageRect(
                im,
                sk.Rect.MakeXYWH(x + sg * prism, y - sg * 0.32 * prism, w, h),
                opts6,
                p0,
            )
    c.drawImageRect(im, target, opts6)


def stepped(t, fps=12):
    return floor(t * fps / 30) * 30 / fps if FX else t


def starlet(x, y, R, co, a=1, rot=0):
    if R <= 0.02 or a <= 0.002:
        return
    from lettering import four

    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.drawPath(four(0, 0, R), paint(co, a))
    c.restore()


def iceflower(x, y, rad, co, a=1, ang=0):
    c.save()
    c.translate(x, y)
    c.rotate(ang)
    c.scale(rad / 100, rad / 100)
    for i in range(6):
        arm = (
            sk.Path()
            .moveTo(0, -9)
            .cubicTo(-6, -23, -23, -37, 0, -99)
            .cubicTo(23, -37, 6, -23, 0, -9)
        )
        c.drawPath(arm, paint(co, a, 3.3))
        line(0, -45, 0, -87, co, a, 3)
        line(-10, -64, 0, -78, co, a, 2.3)
        line(10, -64, 0, -78, co, a, 2.3)
        circle(0, -107, 3.9, co, a)
        c.rotate(60)
    starlet(0, 0, 18, co, a, 15)
    c.restore()


def arcscript(s, x, y, rad, deg, spacing, size, co, a=1, inv=False):
    if not FUI or a < 0.01:
        return
    c.save()
    c.translate(x, y)
    c.rotate(deg)
    for j, k0 in enumerate(s):
        if k0 not in (" ", "*"):
            text(k0, 0, -rad, size, "M", co, 0, a, tilt=180 * inv)
        if k0 == "*":
            starlet(0, -rad, size * 0.65, co, a)
        c.rotate(spacing * (-1 if inv else 1))
    c.restore()


def ladder(x, y, width, height, ink0, alpha=1, angle=0, count=36, t=0):
    if not FUI:
        return
    c.save()
    c.translate(x, y)
    c.rotate(angle)
    for i in range(count + 1):
        u0 = i / count
        sz = (0.38 if i % 3 else 0.67) if i % 6 else 1.0
        l0 = 0.56 + 0.44 * cos(8.5 * u0 - 1.2 * t)
        line(
            width * u0,
            0,
            width * u0,
            -height * sz,
            ink0,
            alpha * (0.55 + 0.45 * l0),
            1.6 if i % 6 else 2.3,
        )
    c.restore()


def trace(x, y, width, h, co, a=1, band=1, j=0, segments=64, flip=1):
    if not FUI:
        return
    data = scope[band]
    pos = int(stepped(n, 14) * 5) + j
    for i in range(segments):
        v = data[min(4499, max(0, pos - 2 * (segments - 1 - i)))] * 0.01
        xx = x + width * i / segments
        line(
            xx,
            y,
            xx,
            y - flip * (2 + h * v**1.4),
            co,
            a,
            max(1.65, 0.59 * width / segments),
        )


def folio(x, y, index, name, co, alpha=1, accent=None, angle=0):
    if not FUI or alpha <= 0.005:
        return
    c.save()
    c.translate(x, y)
    c.rotate(angle)
    accent = accent or co
    path2(
        [(0, 0), (0, -18), (58, -18), (69, -7), (69, 16), (0, 16), (0, 0)],
        co,
        alpha,
        1.6,
    )
    text(index, 34, 0, 17, "M", co, 36, alpha, 38)
    for i in range(3):
        line(84 + i * 8, 14, 96 + i * 8, -15, accent, alpha, 3)
    text(name, 127, -4, 17, "P", co, 0, alpha, -20, 0)
    line(128, 13, 179, 13, co, alpha * 0.86, 2)
    circle(193, 13, 3, accent, alpha)
    c.restore()


def ribbon(x, y, w, co, a=1, tilt=0, phase=0):
    if not FUI or a < 0.01:
        return
    c.save()
    c.translate(x, y)
    c.rotate(tilt)
    for j in range(-2, 3):
        line(0, j * 8, w, j * 8, co, a * (0.65 if j else 1), 1.2 if j else 1.8)
    for j in range(4):
        xx = (0.18 + j * 0.205 + 0.09 * sin(j + phase)) * w
        yy = (j % 3 - 1) * 8
        if j == 2:
            starlet(xx, yy, 16, co, a)
        else:
            circle(xx, yy, 4.1, co, a)
    for xx in [0, w]:
        line(xx, -18, xx, 18, co, a, 1.7)
    c.restore()


def rosette(x, y, rad, word, co, a, spin, rupture=0, span=12):
    # One text fan, reflected across each sector's axis. Keep corners open.
    if not FX or a < 0.002:
        return
    c.save()
    c.translate(x, y)
    c.rotate(spin)
    for j in range(span):
        c.save()
        c.scale([-1, 1][j % 2], 1)
        path = (
            sk.Path()
            .moveTo(0, 0)
            .lineTo(-0.24 * rad, -1.23 * rad)
            .lineTo(0.24 * rad, -1.23 * rad)
            .close()
        )
        c.clipPath(path, doAntiAlias=True)
        text(
            word,
            0,
            -rad * (0.83 - 0.29 * rupture),
            rad * (0.29 + 0.69 * rupture),
            "D",
            co,
            rad * (0.51 + rupture),
            a,
            -22,
            tilt=rupture * 65,
        )
        line(0, -rad * 0.96, 0, -rad * (1.03 + 0.15 * rupture), co, a, 1.7)
        c.restore()
        c.rotate(360 / span)
    c.restore()


def cryomark(x, y, r0, co, a=1, ang=0):
    # A six direction flake has twelve cut corners and a hole like a small iris.
    c.save()
    c.translate(x, y)
    c.rotate(ang)
    c.scale(r0 / 100, r0 / 100)
    for j in range(6):
        shape = (
            sk.Path()
            .moveTo(-11, -17)
            .lineTo(-15, -37)
            .lineTo(-41, -64)
            .lineTo(-27, -73)
        )
        shape.lineTo(-10, -55).lineTo(-10, -96).lineTo(10, -96).lineTo(10, -55)
        shape.lineTo(27, -73).lineTo(41, -64).lineTo(15, -37).lineTo(11, -17).close()
        c.drawPath(shape, paint(co, a))
        c.rotate(60)
    c.restore()


def sidetype(x, y, width, co, a=1, ang=90):
    if not FUI or a <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.rotate(ang)
    c.scale(width / 480, width / 480)
    # Decompose the rail into a logotype, gate and three pulse cells.
    text("CRY", 0, 0, 37, "P", co, 97, a, -55, 0)
    ring(123, 0, 22, 17, -21, co, a, 3.5)
    starlet(123, 0, 12, co, a)
    text("GENIC", 149, 0, 37, "P", co, 172, a, -55, 0)
    for j in range(3):
        yy = 18 if j != 1 else 14
        line(349 + j * 12, yy, 362 + j * 12, -yy, co, a, 6)
    for j in range(3):
        h1 = (16, 26, 39)[j]
        box(409 + j * 17, -h1 * 0.5, 10, h1, co, a)
    c.restore()


def spine(x, co, alpha, flip=1):
    if not FUI:
        return
    c.save()
    c.translate(x, 540)
    c.rotate(90 * flip)

    sidetype(-476, 0, 276, co, alpha, 0)
    line(-183, 0, -107, 0, co, alpha, 1.5)
    for i in range(3):
        xx = -145 + 14 * i
        starlet(xx, 0, 9 if i == 1 else 5, co, alpha)
    circle(0, 0, 14, co, alpha, 1.5)
    cryomark(0, 0, 12, co, alpha, tm * 60)
    text(
        "BAND   /   " + ("HI" if flip == 1 else "LO"),
        58,
        1,
        14,
        "P",
        co,
        132,
        alpha,
        35,
        0,
    )
    line(221, 0, 272, 0, co, alpha, 1.8)
    for j in range(36):
        wid = 2 if j % 3 else 4
        colh = [9, 13, 19, 27, 14, 18, 26, 11, 16][j % 9]
        box(297 + j * 5.2, -0.5 * colh, wid, colh, co, alpha)
    c.restore()


def pixelflake(x, y, r0, co, a=1):
    if not FUI:
        return
    unit = r0 / 6
    for j, v in enumerate(
        [
            "0000011100000",
            "0100011100010",
            "0110011100110",
            "0011011101100",
            "0001111111000",
            "1111100011111",
            "1111101011111",
            "1111100011111",
            "0001111111000",
            "0011011101100",
            "0110011100110",
            "0100011100010",
            "0000011100000",
        ]
    ):
        for i, ch in enumerate(v):
            if ch == "1":
                box(
                    x + (i - 6.5) * unit,
                    y + (j - 6.5) * unit,
                    unit + 0.26,
                    unit + 0.26,
                    co,
                    a,
                )


def metergrid(x, y, w, h, co, a, mode="eye"):
    if not FUI or a <= 0.01:
        return
    c.save()
    c.translate(x, y)
    v = stepped(n, 12)
    d = 3.3 * sin(v * 0.11)
    # Negative space around the target remains transparent.
    for j in range(1, 6):
        p1 = w * j / 6
        line(p1, 0, p1, h, co, a * 0.27, 1)
    for j in range(1, 4):
        q = h * j / 4
        line(0, q, w, q, co, a * 0.31, 1)
    framing(0, 0, w, h, co, a, 12)
    if mode == "eye":
        px, py = w * 0.5, h * 0.5
        pts = [
            (px + w * 0.36 * cos(i * pi / 32), py + h * 0.285 * sin(i * pi / 32) ** 1.7)
            for i in range(33)
        ]
        path2(pts + [(x1, h - y1) for x1, y1 in pts[::-1]], co, a, 2.25)
        ring(px + d, py, h * 0.21, h * 0.21, 0, co, a, 1.9)
        circle(px + d, py, h * 0.115, co, a)
    elif mode == "ice":
        cryomark(w / 2, h / 2, h * 0.38, co, a, 8 + d * 4)
    elif mode == "bars":
        for j in range(5):
            level0 = scope[j % 3 + 1][max(0, round(v * 5) - j * 13)] * 0.01
            maxh = h * (0.145 + 0.53 * level0)
            box(w * (0.12 + 0.161 * j), h * 0.86 - maxh, w * 0.125, maxh, co, a)
    c.restore()


def glyph_cells(s, x, y, side, start, col, light, pattern, spacing=0, axis=1):
    # Pair dense CJK blocks with a linen field. Inverted cells, counters, rule.
    for ix, ch in enumerate(s):
        tau = f - start - ix * 1.64
        if tau < 0:
            continue
        q = E("press", tau, -0.45, 9)
        j = pattern[ix]
        rev = j == 1
        sw = side + spacing
        xx = x + (sw * ix if axis == 1 else 0)
        yy = y + (sw * ix if axis == 0 else 0)
        c.save()
        c.translate(xx, yy + (1 - q) * side * (0.22 if not ix % 2 else -0.22))
        if FUI:
            box(0, 0, side, side, col if rev else light, q * (1 if rev else 0.86))
            c.drawRect(sk.Rect.MakeXYWH(0, 0, side, side), paint(col, q, 0.009 * side))
            text(
                "%02d" % (ix + 1 if x < 960 else ix + 3),
                side * 0.5,
                side * 0.929,
                side * 0.049,
                "W",
                light if rev else col,
                side * 0.12,
                q,
            )
        co = light if rev and FUI else col
        rectclip(0, 0, side, side)
        text(
            ch,
            side * 0.5,
            side * (0.456 - 0.39 * (1 - q)),
            side * 0.73,
            "U" if j == 0 else "J",
            co,
            side * 0.73,
            q,
        )
        c.restore()
        c.restore()


def scoreline(x, y, width, h, co, a=1, tempo=1):
    if not FUI or a < 0.006:
        return
    c.save()
    c.translate(x, y)
    for j in range(-2, 3):
        line(0, h * j, width, h * j, co, a * (0.74 if j else 0.97), 1.55)
    for xx in (0, width):
        line(xx, -2.1 * h, xx, 2.1 * h, co, a, 2)
        line(xx - 7, -2.1 * h, xx - 7, 2.1 * h, co, a, 1.13)
    for i in range(8):
        xx = (0.085 + i * 0.118) * width
        yy = sin(2.5 * i + stepped(n, 14) * 0.17 * tempo) * h * 1.55
        if i % 3 == 0:
            ring(xx, yy, 8, 5, -32, co, a, 2.1)
            line(xx + 6, yy - 4, xx + 6, yy - h * 2, co, a, 2.2)
        else:
            circle(xx, yy, 3.2, co, a)
    c.restore()


def typefan(x, y, rad, co, a, v, word="ICE"):
    if not FX:
        return
    c.save()
    c.translate(x, y)
    c.rotate(17 * v - 9)
    amount = 24
    for j in range(amount):
        s = 0.56 + 0.59 * (1 - v)
        h = rad * s
        text(
            word[j % len(word)],
            0,
            -rad * (0.71 + 0.49 * (1 - v)),
            h,
            "J",
            co,
            rad * 0.105,
            a,
        )
        circle(0, -rad * 0.91, 4, co, a)
        c.rotate(360 / amount)
    c.restore()


def memory(x, y, width, co, a, seq):
    if not FUI:
        return
    c.save()
    c.translate(x, y)
    c.scale(width / 270, width / 270)
    for i in range(4):
        xx = i * 35
        if i == 0 or i == 3:
            c.drawRect(sk.Rect.MakeXYWH(xx, -11, 22, 22), paint(co, a, 2.1))
        else:
            path2(
                [(xx - 4, 11), (xx + 9, -11), (xx + 22, 11), (xx - 4, 11)], co, a, 1.9
            )
    line(48, 11, 68, -11, co, a, 1.5)
    text(seq, 160, 0, 16, "W", co, 109, a, -25, 0)
    c.restore()


def titlepiece(x, y, w, co, a):
    if not FUI:
        return
    c.save()
    c.translate(x, y)
    c.scale(w / 401, w / 401)
    text("Absolute", 0, 2, 20, "W", co, 139, a, -50, 0)
    text("Zero", 148, 0, 36, "W", co, 130, a, -64, 0)
    starlet(296, -15, 11, co, a)
    text("0 K", 318, 5, 17, "P", co, 52, a, -25, 0)
    c.restore()


def wordwindow(x, y, w, h, co, alpha, label="SILENCE"):
    if not FUI:
        return
    c.save()
    c.translate(x, y)
    rectclip(0, 0, w, h)
    for j in range(2):
        text(
            label,
            w * 0.5 - 4 * j,
            h * (0.53 + 0.09 * j),
            h * 1.07,
            "D",
            co,
            w * 1.08,
            alpha * (0.91 if j == 0 else 0.51),
            -49,
            stroke=1.7,
        )
    c.restore()
    line(0, h, w, h, co, alpha, 1.6)
    c.restore()


def early():
    # Four accents live on F29, F35, F41 and F47. Voice remains on F44.
    j = 0 if n < events[1] else 1 if n < events[2] else 2
    q = n - events[j]
    kick = E("press", q, 0, 7)
    if j == 2:
        return facet()
    c.clear(C(jet))
    w = (5010 - 940 * kick) if not j else 3260 - 710 * kick
    if j == 0:
        plate("key", 960 - 0.58 * w, 545 - 0.25 * w, w)
        veil((811, 280), (811, 921), jet, 0.49)
        grad(957, 531, 505, 0x005CF1, 0.19)
        rad = 305 - 64 * kick
        for s in [-1, 1]:
            y = 540 + s * (380 + 28 * kick)
            box(0, y - 149 * (1 - s), 1920, 300, navy, 0.98)
            line(0, y, 1920, y, aqua, 1, 2)
            ladder(106, y - s * 5, 477, 29 * s, white, 0.91, 0, 72, q)
            ladder(1337, y - s * 5, 477, 29 * s, white, 0.91, 0, 72, q)
        inst.reticle(960, 540, rad + 26, q + 1, white, 0.94, 12 * kick)
        inst.roll(960, 540, rad + 70, q + 1, white, 0.94, 63, thick=13)
        flare(960, 540, 112, white, 0.81)
        line(0, 528, 1920, 528, ruby, 0.92, 2.3)
        with isolate((169, 129, 1584, 782), "ice", 0.27, 0.75, 5 - 4 * kick):
            for i, sign in enumerate([-1, 1]):
                tx = 960 + sign * (404 + 135 * kick)
                text("0" if i == 0 else "K", tx, 535, 511, "H", white, 299, 1)
        inst.folio(94, 78, 363, "PUPIL", "01", q + 10, white, 1, red)
        inst.calendar(1508, 75, 297, white, q + 8, 0, aqua)
        inst.thermograph(128, 1021, 302, 43, q + 1, aqua, 1, accent=white)
        inst.thermograph(1792, 981, 302, 43, q + 1, aqua, 1, 180, white)
        if FUI:
            settype.fit("01 / 04", 960, 1000, 39, 246, white, 1, 10, align=0.5)
            for sign in (-1, 1):
                line(960 + sign * 166, 1003, 960 + sign * 399, 1003, aqua, 0.87, 1.6)
                circle(960 + sign * 399, 1003, 4.55, white)

    else:
        c.clear(C(0x101F98))
        grad(960, 510, 920, 0x1584FF, 0.8)
        rad = 433 + 58 * kick
        typefan(960, 532, 1056 - 178 * kick, white, 0.87, kick, "CRYOGENIC")
        rosette(960, 532, 805 - 185 * kick, "ICE", white, 0.47, 12 * kick, 1 - kick, 20)
        if FUI:
            # Keep the corner idents free of the fast moving fan.
            grad(1592, 96, 482, jet, 0.88, 234)
            grad(207, 91, 462, jet, 0.87, 205)
            inst.folio(94, 78, 363, "WING", "02", q + 11, white, 1, red)
            inst.calendar(1508, 75, 297, white, q + 10, 1, aqua)
            inst.roll(960, 532, rad + 53, q + 1, white, 0.88, 98, thick=26)

        circle(960, 532, rad, navy, 0.62)
        lens(960, 532, rad - 13)
        plate("key", 960 - 0.264 * w, 534 - 0.249 * w, w)
        c.restore()
        ring(960, 532, rad, rad, 0, white, 1, 1.8)
        marks(960, 532, rad + 10, 27 + 36 * kick, white, 0.96, 360, 145)
        inst.reticle(960, 532, rad - 52, q + 1, white, 0.83, 28)
        for s in [-1, 1]:
            starlet(960 + s * (rad + 8), 532, 42, white)
            line(960 + s * (rad + 4), 532, 960 + s * 994, 532, white, 1, 2.3)
        flare(951, 524, 120, white, 0.45)
        if FUI:
            grad(960, 1001, 343, jet, 0.94, 99)
            settype.fit("02 / 04", 960, 1000, 39, 246, white, 1, 10, align=0.5)


def cutletter(ch, w, h, col, alpha):
    """Mechanical A and open E. The lozenge is the same petal as the registration sign."""
    c.save()
    c.scale(w / 100, h / 100)

    def poly(points, co):
        path = sk.Path().moveTo(*points[0])
        for pt in points[1:]:
            path.lineTo(*pt)
        path.close()
        c.drawPath(path, paint(co, alpha))

    if ch == "E":
        poly(
            [(-47, -50), (50, -50), (43, -34), (-27, -34), (-27, -12), (-47, -12)], col
        )
        poly([(-47, 12), (-27, 12), (-27, 34), (50, 34), (42, 50), (-47, 50)], col)
        poly([(-50, -7), (39, -7), (33, 7), (-50, 7)], col)
    if ch == "A":
        poly(
            [(-50, 50), (-12, -50), (11, -50), (50, 50), (28, 50), (0, -26), (-29, 50)],
            col,
        )
        starlet(0, 22, 14, col, alpha, 0)
    c.restore()


def metering(x, y, rad, deg, co, a=1, inv=False):
    if not FUI or a < 0.02:
        return
    c.save()
    c.translate(x, y)
    c.rotate(deg)
    for j in range(44):
        ln = rad * (
            0.015
            + 0.044 * scope[3][max(0, min(4499, int(stepped(n, 12) * 5) - j * 3))] / 100
        )
        line(0, -rad, 0, -rad - ln, co, a, 2 if j % 3 else 3)
        c.rotate(-0.82 if inv else 0.82)
    c.restore()


def sight(x, y, size, co, a=1):
    if not FUI:
        return
    framing(x - size, y - size, size * 2, size * 2, co, a, size * 0.42)
    starlet(x, y, size * 0.44, co, a)
    circle(x, y, size * 0.75, co, a * 0.68, 1.4)


def stanza(x, y, idx, txt, co, alpha=1):
    if not FUI:
        return
    c.save()
    c.translate(x, y)
    text(idx, 0, 0, 47, "E", co, 58, alpha, -14, 0)
    line(81, -24, 81, 24, co, alpha, 1.6)
    text(txt, 101, -11, 19, "P", co, 0, alpha, -20, 0)
    text("C R Y O G E N I C", 102, 15, 12, "M", co, 139, alpha, 70, 0)
    c.restore()


def horizon(x, y, co, a, phase):
    if not FUI:
        return
    for j in (0, 1, 2, 3, 4):
        ring(
            x,
            y,
            235 + 34 * j,
            12 + 7 * j,
            0,
            co,
            (0.8 - 0.08 * j) * a,
            1.45,
            273,
            66 * j + phase,
        )
    starlet(x + 103, y - 29, 11, co, a)


def emblemline(x, y, w0, co, a, txt):
    if not FUI:
        return
    line(x, y, x + w0, y, co, 0.69 * a, 1.25)
    for i in [0, 1]:
        starlet(x + i * w0, y, 12, co, a)
    text(txt, x + 9, y - 24, 15, "M", co, 0, a, 78, 0)


def strike_cover(x, y, h, co, accent, a=1):
    # A three-position escapement keyed to actual musical attack positions.
    if not FUI:
        return
    for j, hit in enumerate(events):
        xx = x + j * h
        edge = hit <= n
        circle(xx, y, h * 0.24, co, a * 0.92, 1.75)
        starlet(xx, y, h * (0.41 if edge else 0.13), accent if edge else co, a, 0)
        if j:
            line(xx - h * 0.69, y, xx - h * 0.31, y, co, a * 0.75, 1.5)


def edgecode(x, y, co, idx, seq, a, ang=0):
    if not FUI:
        return
    c.save()
    c.translate(x, y)
    c.rotate(ang)
    iceflower(0, 0, 23, co, a, tm * 14)
    text(idx, 51, 0, 16, "M", co, 65, a, 75, 0)
    line(136, 0, 183, 0, co, a, 1.7)
    text(seq, 202, 0, 13.5, "L", co, 0, a, 102, 0)
    c.restore()


def rail(x, y, h, co, accent, t, alpha):
    if not FUI:
        return
    N = 60
    for i in range(N + 1):
        yy = y + i * h / N
        dist = abs(t * N - i)
        w0 = 21 if not i % 10 else 12 if not i % 5 else 6
        line(
            x,
            yy,
            x + w0,
            yy,
            co,
            alpha * (0.84 if dist > 4 else 1),
            1.8 if i % 5 else 2.4,
        )
    yy = y + t * h
    path2(
        [(x - 13, yy - 12), (x + 2, yy), (x - 13, yy + 12), (x - 13, yy - 12)],
        accent,
        alpha,
        3,
    )
    line(x, yy, x + 46, yy, accent, alpha, 2.2)


def grain_band(x, y, w, h, co, a, phase):
    if not FUI:
        return
    rectclip(x, y, w, h)
    for j in range(-5, int(w / 10) + 1):
        xx = x + j * 10 + phase % 10
        line(xx, y + h, xx + 17, y, co, a, 1.45)
    c.restore()


def zero_rig(d, v):
    if not FUI:
        return
    t = f + 4
    leave = K("return", t, 28, 7)
    # Hand-off from the four accents to continuous lettering.
    inst.roll(
        960, 541, 449, t, ultra, 0.98, -45 + f * 0.58, thick=18, span=317, out=leave
    )
    inst.roll(
        960, 541, 397, t - 2, jet, 0.75, 142 - f * 0.46, thick=6, span=141, out=leave
    )
    inst.calendar(1508, 75, 297, jet, t + 10, 2, ultra)
    inst.folio(94, 78, 363, "ZERO POINT", "04", t + 2, jet, 1, ruby)
    arcscript(
        "A B S O L U T E    Z E R O", 960, 541, 486, -46 + 15 * v, 1.83, 14, jet, d
    )
    arcscript("C R Y O G E N I C", 960, 541, 479, 192 + 10 * v, 2.8, 14, jet, d, True)
    metering(960, 541, 475, -76 + 10 * v, ultra, 0.95 * d)
    metering(960, 541, 474, 116 + 6 * v, ruby, 0.89 * d)
    inst.wingplan(1615, 918, t - 2, d * (1 - leave))
    # The first optical O also functions as the zero register.
    settype.fit("0", 91, 912, 136, 98, ultra, d)
    settype.fit("K", 194, 938, 84, 99, jet, d)
    line(314, 864, 314, 985, jet, d, 1.6)
    settype.sub("KELVIN", 345, 914, 111, 19, jet, t, d, 5, 10, face="P")
    settype.sub("ABSOLUTE", 345, 955, 128, 16, jet, t, d, 4, 10, face="W")
    inst.baseline(102, 739, 415, t - 2, jet, d, ruby, leave)
    inst.baseline(1407, 350, 386, t - 2, jet, d, ruby, leave, 1)
    inst.courier([(102, 739), (517, 739)], n - 53, 10, jet, ruby, d)
    inst.courier([(1407, 350), (1793, 350)], n - 56, 10, ultra, ruby, d, 1, 0.82)


def opening():
    if n >= events[0]:
        return early()
    c.clear(C(jet))
    d = E("dolly", f, 0, 35)
    b = E("reach", f, 30, 44)
    w = 3480 - 1250 * d + 614 * b
    xx = 1180 - 0.58 * w + 95 * b
    yy = 402 - 0.25 * w - 46 * d - 22 * b
    plate("key", xx, yy, w)
    bx, by = depthstage.butterfly_xy(xx, yy, w)
    veil((0, 505), (0, 1090), jet, 0.9)
    snow(white, 1.06, 0.72 * d + 0.15 * u)
    r0 = E("lift", f, 0, 40)
    rad = 191 + 124 * r0 + 570 * b
    rx = bx + 480 * (1 - d)
    ac = E("press", f, 0, 16)
    if FUI:
        # The route shares both projected coordinates with the plate.
        grad(bx, by, rad, 0x2C61D6, 0.21, rad * 0.88)
        inst.roll(rx, by, rad, f + 2, white, 0.94, -116 + 20 * u, thick=7, span=226)
        inst.reticle(
            1180 + 95 * b,
            402 - 46 * d - 22 * b,
            66 + 27 * (1 - d),
            f,
            white,
            0.74,
            24 * u,
        )
        inst.route(
            [
                (bx, by),
                (bx + 96, by - 120),
                (819, by - 120),
                (1098, 402 - 46 * d - 22 * b),
            ],
            f - 4,
            20,
            white,
            0.9,
            1.64,
            curve="rotate",
            dot=5,
        )
        inst.knot(bx, by, 48 - 12 * d, white, d, 0.88)
        inst.knot(819, by - 120, 12, white, d, 0.98, 0, 1)
        settype.sub(
            "ABSOLUTE ZERO", 813, by - 145, 186, 16, jet, f, 0.89 * ac, 5, 12, align=1
        )
        inst.ladder(1495, 948, 305, 23, f, white, d, 0.18 + 0.72 * ac, 36, 0, ruby)
        inst.calendar(1483, 863, 319, white, f, 0, aqua, d)
    flare(bx, by, 94 + HI[n] * 85, white, 0.74)
    flare(1180 + 95 * b, 402 - 46 * d - 22 * b, 69, white, 0.33 + HI[n] * 0.4)
    grad(345, 766, 666, jet, 0.71, 345)
    with isolate((18, 482, 1078, 516), "milk", 0.15, 0.93, 0, E("slide", f, 0, 23)):
        settype.kanji("探", 237, 742 - 24 * d, 276, 261, white, f, -2, "K")
        tex("してるの", 397, 801 - 26 * d, 94, 507, "J", white, 0, 122)
    if FUI:
        grad(785, 632, 313, jet, 0.54 * d, 79)
        inst.iris_mark(437, 627, 54, white, d, f, foil=red)
        inst.baseline(497, 634, 199, f + 1, white, d, ruby)
        settype.sub("SEEK", 733, 632, 97, 21, white, f, d, 4, 8, face="W", tracking=50)
        inst.grid(868, 618, 10.5, white, f - 4, 0.98, aqua, 0, 0, 0.53)
        inst.route(
            [(102, 898), (733, 898), (957, 898), (1204, 914, 1153, 590, 1277, 576)],
            f - 1,
            24,
            white,
            0.83,
            1.6,
            smooth(f, 23, 29),
            "rotate",
            5.5,
        )
        settype.fit("CRYOGENIC", 106, 962, 26, 260, white, d, 7)
        line(392, 942, 392, 979, white, d, 1.6)
        settype.sub("0 K", 424, 963, 63, 19, aqua, f, d, 3, 9)
        arcscript(
            "I C E   /   F O C U S", rx, by, rad - 12, 113 - 28 * u, 3.4, 15, ultra, d
        )
    knife(b, jet, bx + 240)


def facet():
    q = n - 41
    d = E("press", q, -1, 8)
    c.clear(C(0x060B24))
    grad(962, 533, 839, 0x073AE3, 0.94)
    grad(962, 533, 381, 0x53D9FF, 0.95)
    for j in (-1, 1):
        marks(960, 540, 354 + 74 * d, 19 + 38 * d + 180 * (j > 0), white, 0.87, 157, 67)
        ring(960, 540, 594, 594, 0, white, 0.78, 1.8, 112, 47 + 33 * d + 180 * (j > 0))
        line(960 + 547 * j, 539, 960 + 941 * j, 539, white, 0.8, 1.9)
        starlet(960 + (603 - 56 * d) * j, 540, 21, ruby, 0.97)
    if FUI:
        inst.folio(94, 78, 363, "FACET", "03", q + 9, white, 1, red)
        inst.calendar(1508, 75, 297, white, q + 11, 2, aqua)
        inst.roll(
            960,
            540,
            483 + 44 * (1 - d),
            q + 6,
            white,
            0.8,
            53 + 46 * d,
            thick=23,
            span=317,
        )
        for j, (x, ch) in enumerate(((260, "絶対"), (1660, "零度"))):
            sign = 1 - 2 * j
            for k0, glyph in enumerate(ch):
                sx = x + (k0 - 0.5) * (205 - 15 * d)
                sy = 536 + sign * (0.5 - k0) * (99 - 59 * d)
                text(glyph, sx, sy, 184, "J", 0xE1EFFF, 181, 0.96, 0, 0.5, stroke=2.8)
                line(sx - 79, sy + 122, sx + 79, sy + 122, aqua, 0.51, 1.4)
                circle(sx + 72, sy + 122, 3.6, ruby)
            settype.fit(
                "ABSOLUTE" if not j else "ZERO",
                x,
                342,
                22,
                159 if j == 0 else 85,
                white,
                0.88,
                8,
                align=0.5,
            )
    image3()
    flare(X, Y, 136, white, 0.66)
    snow(white, 0.73, 1 - d)
    if FUI:
        grad(960, 1001, 233, jet, 0.83, 81)
        settype.fit("03 / 04", 960, 1000, 39, 246, white, 1, 10, align=0.5)


def zero():
    if n < events[3]:
        return facet()
    d = E("brake", f, -4, 21)
    c.clear(C(bone))
    grad(980, 509, 960, 0xABE0FF, 0.81)
    v = E("thread", f, -3, 22)
    d = 0.59 + 0.41 * d
    typefan(
        960,
        541,
        871,
        ultra,
        0.39 * (1 - smooth(f, 0, 10)),
        1 - smooth(f, -4, 17),
        "ZERO",
    )
    rosette(
        960,
        541,
        692,
        "0",
        ultra,
        0.26 * (1 - smooth(f, 1, 12)),
        120 + 35 * v,
        1 - v,
        18,
    )
    circle(960, 541, 360 * d + 31 * u, 0x14289D)
    grad(960, 544, 441, 0x3155FF, 0.72)
    for j in (0, 180):
        marks(960, 541, 401 + 45 * u, 36 + j - 6 * u, jet, 0.67, 119, 45)
        ring(960, 541, 454, 454, 0, ultra, 0.6, 1.6, 131 * d, 25 + j)
    text("0", 960, 550, 659, "L", white, 475, 0.67 * d, stroke=2.1)
    cord(565, 190 - 108 * v, 3.8 + 1.2 * u, 0.95, 4, -106)
    zero_rig(d, v)
    image3()
    if FUI:
        # Terminals in front of the moving plane. Never cover the character cells.
        fade = d * (1 - K("return", f, 24, 7))
    flare(X, Y, 176 + 95 * p, white, 0.52)
    if f >= 0:
        # Four glyphs unwind in pairs along the wings. The aperture is the
        # dividing line between ink and reserve, not the border of a type card.
        d0=reel.landing(f+4)
        space(960,534,-7.6+4.7*d0-3.9*u,1+.06*(1-d0)+.07*k)
        c.translate(24-47*u, 18-25*u)
        for i,(ch,x,y,sz) in enumerate([('絶',228,481,309),('対',511,544,219),
                                        ('零',1406,510,309),('度',1680,598,232)]):
            a0 = E('dolly',f,1+i*.88,20+i*.7)
            a1 = E('bank',f,2+i*.76,22+i)
            side=1 if i%2 else -1
            xx=x+side*(105*(1-a0)+40*k)
            yy=y+side*(163*(1-a0)+30*(u-.5)+8*k)
            grad(xx,yy,sz*.72,bone,.76*a0,sz*.75)
            # Oversized outline pulls through the paper, 2f behind the cap.
            text(ch,xx-22+side*42*(1-a1),yy-26,sz*1.17,'U',ultra,sz*1.06,.38*a1,stroke=1.45)
            if i in (1,2):text(ch,xx,yy,sz,'U' if i==2 else 'K',bone,sz*.91,a0*.94,stroke=10)
            text(ch,xx,yy,sz,'U' if i in [0,2] else 'K',ultra if i==2 else jet,sz*.91,a0)
            if FUI:
                by=yy+side*(sz*.58+22)
                line(xx-sz*.43,by,xx+sz*.43,by,jet,.74*a0,1.3)
                starlet(xx+sz*.43,by,9, ruby,a0)
                text('0'+str(i+1),xx-sz*.42,by+side*21,16,'M',jet,29,a0,align=0)
        tex('へ',1813,694,49,61,'J',jet,7)
        c.restore()
    if FUI:
        a4 = 1 - smooth(f, 8, 15)
        grad(960, 1005, 244, bone, 0.99 * a4, 66)
        box(807, 970, 306, 60, bone, 0.87 * a4)
        settype.fit('04 / 04', 960, 1000, 39, 246, jet, a4, 10, align=0.5)
        text('−273.15 °C',105,178,29,'W',jet,187,d,-30,0)
        inst.thermograph(1380,213,216,30,f+4,ultra,d,accent=ruby)
    slats(E("whip", f, 26, 33), bone, 24, True, 0.85)


def hopes():
    d = reel.landing(f)
    a = reel.pull(f)
    v = 1-E('bank',f,30,47)
    c.clear(C(bone))
    grad(X,Y,1190,0x96CBFF,.64)
    rad = 511+124*d+122*a
    # A crescent of pinholes, registered to the glass plate.
    for i in range(3):
        ring(X,Y,rad+i*18,rad+i*18,0,ultra,.53-.085*i,1.35,223-31*i,32+27*i-38*u)
    circle(X,Y,rad-17,white,.67)
    lens(X,Y,rad-29)
    depthstage.render(sys.modules[__name__],'firmament',X-1640+85*d-63*a,Y-783,2622,.96,1.3)
    text('SING',X-34,Y-90,565,'H',white,1223,.35,-79,.5,1.5,-12+u*7)
    c.restore()
    marks(X,Y,rad-11,-40*u,ultra,.85,202,76)
    inst.roll(X,Y,rad+3,f+1,ultra,.84,-77+26*u,thick=8,span=110,out=a)
    if FUI:
        inst.folio(96,83,305,'VOCAL','03',f+1,jet,d,ultra)
        inst.ladder(479,85,190,16,f,jet,d,.08+.83*u,34,0,ruby)
        inst.thermograph(1502,982,275,36,f-2,jet,.86*d,accent=ultra)
    # A stack of light words hangs off the ascending stroke of the H.
    def carrier(depth):
        b=reel.pull(f-1.25*(1-depth))
        space(765,574,-5.6-4.1*u-3.6*b*depth,1+depth*(.14*(1-d)+.21*b))
        c.translate((87*(1-d)-55*u+425*b)*depth,(-80*(1-d)+23*u-177*b)*depth)
    carrier(.81)
    if FUI:
        inst.route([(162,223),(192,192),(466,192),(485,211)],f,18,jet,.84*v,1.5,curve='linear',dot=4.1)
        settype.sub('FINAL VOICE',509,189,169,15,jet,f,d*v,2,10)
        inst.staff(118,327,617,14,f,ultra,.54*d,1-v,notes=False)
    tex('I’ll',127,320,113,120,'E',ultra,0,-56)
    tex('sing',271,331,122,203,'W',jet,1,-66)
    tex('out',505,311,85,153,'W',jet,2,-53)
    tex('my',250,496,65,118,'E',jet,3,-48)
    tex('final',372,467,170,364,'E',ultra,4,-45)
    starlet(703,319,22+8*p,ruby,d)
    starlet(752,473,10+6*p,ruby,d)
    c.restore()
    # Leading keyline and each thin contour pass behind the approaching left wing.
    carrier(.95)
    settype.fit('HOPES',67,738,288,1281,ultra,.54*d,7.5,1.8)
    c.restore()
    image3()
    if FUI:
        inst.stalk(45,1464,860,1729,f-6,white,.89*d*v,'HARMONIC',ruby,34)
    # One glyph plate straddles paper and sky. Ink reverses at the moving
    # aperture, never at a fixed screen column. No per-letter departure.
    for inv in (False,True):
        c.save()
        c.clipPath(sk.Path().addCircle(X,Y,rad-29),sk.ClipOp.kIntersect if inv else sk.ClipOp.kDifference,True)
        carrier(1.12)
        if inv:
            grad(1075,794,541,0x030A34,.79*d,222)
        with isolate((-45,396,1590,730),'milk' if inv else 'navy',.18 if inv else .0,.55 if inv else .05,2.4*exp(-((f-13)/3)**2),smooth(f,9,28)):
            settype.cypher('HOPES',118,755,263,1222,white if inv else jet,f,4,None,'voice',7.5)
        c.restore()
        c.restore()
    carrier(1.12)
    if FUI:
        settype.sub('0 K     /     ABSOLUTE',151,978,313,18,jet,f,v*d,5,12)
        inst.baseline(522,977,355,f-8,jet,d,ruby,1-v,1)
    c.restore()
    # A single red thread leads through the counters and exits through the foil.
    spline((-35,972-109*a),[(523,938,663,383-104*a,1053,436-69*a),(1467,498,1511,875,1950,199-94*a)],ruby,3,.88)
    flare(X,Y,146+HI[n]*95,white,.8)
    snow(white,.67,.56+.6*u)
    knife((n-103.5)/17.5,jet,1285)


def level(n):
    if n < 29:
        return 0.83 + 0.17 * smooth(n, 26, 28)
    if n < 857:
        return 1 - smooth(n, 840, 857)
    return smooth(n, 860, 883)


def plateframe(nf, w=1920, aa=2):
    global n, r, f, u, k, p, tm, c, ratio, img, X, Y
    n = nf
    tm = n / 30
    r, f, u, k = where(n)
    p = pulse(n)
    X, Y = path(n)[:2]
    img = shutter(n, w, aa)
    ratio = w / 1920.0
    surf = sk.Surface(w, round(w * 9 / 16))
    c = surf.getCanvas()
    c.scale(ratio, ratio)
    (
        opening,
        zero,
        hopes,
        broken,
        gravity,
        trapped,
        noise,
        hopepath,
        hopepath,
        title,
        suspend,
        release,
        coda,
    )[r]()
    # Keep the aperture ghosts below the matte. No specular discs in negative letterbox space.
    c.save()
    if 29 <= n < 35:
        pad = 160 - 28 * E("press", n - 29, 0, 7)
        c.clipRect(sk.Rect.MakeXYWH(0, pad, 1920, 1080 - 2 * pad))
    if 387 <= n < 512:
        hush = E("open", n - 387, 70, 113)
        pad = 204 * hush
        side = 190 * hush + 167 * E("rise", n - 387, 99, 125)
        c.clipRect(sk.Rect.MakeXYWH(side, pad, 1920 - 2 * side, 1080 - 2 * pad))
    if 512 <= n < 538:
        off = 1 - E("open", n - 512, 2, 26)
        c.clipRect(
            sk.Rect.MakeXYWH(288 * off, 220 * off, 1920 - 576 * off, 1080 - 440 * off)
        )
    photometry.ghosts(sys.modules[__name__])
    c.restore()
    if not LENS and (r in (3, 4, 6, 7, 8, 9, 11, 12) or n < 41):
        sheen(surf)
    plate=optics.matrix(surf.makeImageSnapshot())
    if r==9 and FX:
        z=E('lift',f,7,33)
        plate=rime.develop(plate,(953,698+56*(1-z),1588,172),.98,f/72.0)
    return plate


def finish(a, grade=True, marks=True):
    """Print the special plate once, then the shared optics. The two fades are post-print."""
    if marks and FX and n in flash.EVENTS:
        a = flash.press(a, sys.modules[__name__])
    if grade:
        a = optics.grade(a, sys.modules[__name__])
        a = emulsion.process(a, n-26)
    opacity = level(n)
    if opacity < 1:
        a = optics.cv.convertScaleAbs(a, alpha=opacity)
        a[:, :, 3] = 255
    return a


def filmframe(nf, w=1920, aa=2, grade=True, marks=True):
    return finish(plateframe(nf, w, aa), grade, marks)


def draw(nf, w=1920, aa=2):
    return optics.img(filmframe(nf, w, aa))


def proof(fs, out="sheet", wd=608, cols=3):
    h = round(wd * 9 / 16)
    surf = sk.Surface(wd * cols, (h + 4) * ceil(len(fs) / cols))
    page = surf.getCanvas()
    page.clear(C(0x1E232B))
    for i, q in enumerate(fs):
        shot = draw(q, max(960, wd * 2), 1)
        page.drawImageRect(
            shot,
            sk.Rect.MakeXYWH(i % cols * wd, i // cols * (h + 4), wd, h),
            sk.SamplingOptions(sk.FilterMode.kLinear),
        )
    surf.makeImageSnapshot().save(str(CACHE.parent / (out + ".jpg")), sk.kJPEG, 94)


def broken():
    d = E("dolly", f, 0, 36)
    z = E("rise", f, 39, 67)
    c.clear(C(0x030712))
    v = E("orbit", f, 0, 58)
    grad(X, Y, 1170, 0x144491, 0.81)
    grad(X, Y, 540, 0x4DD8FF, 0.45)
    aperture = 163 + 48 * u + 519 * z
    lens(X, Y, aperture)
    depthstage.render(
        sys.modules[__name__],
        "abyss",
        X - 1369 + 47 * u,
        Y - aperture - 7,
        2738,
        0.92,
        1.4,
    )
    c.restore()
    marks(X, Y, aperture + 12, 53 - 65 * v, white, 0.67, 360, 98)
    for i in range(8):
        R = 308 + i * 65 + 54 * d + 880 * z
        ring(
            X,
            Y,
            R,
            R,
            0,
            0x95C9FF,
            0.33,
            1.2,
            252 + 32 * sin(i * 0.7),
            68 * i - v * 179,
        )
    typefan(
        X,
        Y,
        553 + 387 * z,
        white,
        0.29 * (1 - 0.57 * d + 0.56 * z),
        0.8 - 0.46 * z,
        "ECHO",
    )
    arcscript(
        "T H R O U G H   *   T H E   D O M E   *   E C H O",
        X,
        Y,
        aperture + 51,
        84 - 16 * v,
        4,
        13,
        white,
        0.82 * d,
    )
    snow(white, 0.85, 0.71 + 0.22 * u + z)
    image3()
    flare(X, Y, 170 + 158 * p + 371 * z, white, 0.86)
    veil((566, 0), (1274, 0), 0x01071A, 0.95 - 0.54 * z)
    # The spinning vault is the counter of O. A hanging upper phrase and a
    # descender cross its two tangents at different optical distances.
    ctrl,ox,oy,size,ink_d,z=domes.rig(f)
    sh=domes.hold(f,43,68)
    beat = E('dolly',f,-1,72)
    if FUI:
        inst.cage(X,Y,aperture+153+50*u,f+2,aqua,.49*sh,-8+44*v,z)
        inst.roll(X,Y,aperture+42,f+1,aqua,sh,-101-21*u,thick=6,span=224,out=z)
        inst.folio(88,80,319,'RESONANCE','04',f+4,white,sh,red)
        inst.caustic(250,983,274,70,f+2,sh)
        settype.sub('ECHO',438,984,122,17,white,f,sh,4,9,face='P')
        inst.ladder(1820,301,433,22,f,white,.88*sh,.13+.71*u,50,90,ruby,z)
        inst.route([(X,Y),(X+296,Y-302),(917,159),(987,159)],f,20,aqua,.72*sh,1.4,z,'rotate',5)
    c.save()
    c.translate(ctrl[0],ctrl[1])
    c.rotate(ctrl[3])
    c.scale(ctrl[2]*.01,ctrl[2]*.01)
    c.translate(-960,-540)
    c.save()
    c.translate(105*(1-beat)-74*u+108*z,34-68*beat-182*z)
    space(1298,263,-1.8-2*u,1+.07*z)
    if FUI:
        settype.sub('UNDER THE ICE',1264,96,231,16,aqua,f,d*sh,3,9)
        inst.baseline(1510,96,187,f+1,aqua,d*sh,red,z)
    tex('R',928,208,157,151,'E',aqua,0,-45)
    tex('esounding',1084,232,99,595,'W',white,1,-56)
    tex('through these',1191+49*(1-beat),339,54,397,'E',aqua,5,-31)
    c.restore()
    c.restore()
    # Partial echo of the upper quadrant, tangent behind the main line.
    ink0=E('lift',f,5,28)*sh
    space(ox,oy,-2+9*u-15*z,1+.06*z)
    bx = 108+48*(1-ink_d)-11*u
    kw=878+20*u
    kx=ox+166
    brw=ox-161-bx
    grad(bx+brw*.61,oy,484,0x03092C,.88*ink0,260)
    grad(kx+334,oy,654,0x060F3B,.80*ink0,245)
    # The contour is visible through fracture, the core advances two frames.
    settype.fit('BR',bx-7,oy+14,size+8,brw,cyan,.51*ink0,7,1.65)
    settype.fit('KEN',kx+6,oy-17,size+11,kw,aqua,.49*ink0,7,1.65)
    fall = domes.hold(f,52,70)
    settype.fit('BR',bx-103*z,oy+89*z,size,brw,navy,.91*E('bank',f,11,24)*fall,9,9.4)
    with isolate((-44,130,2096,839),'ice',.22+.11*p,.68,4.2*exp(-((f-13)/4)**2)+3*z+3.4*(n==121),smooth(f,10,33),refract='fracture',silver='echo',pose=(963,oy,1660,size)):
        settype.cypher('BR',bx-103*z,oy+89*z,size,brw,white,f,6,None,'shatter',9,fall,8)
        settype.cypher('KEN',kx+153*z,oy-42*z,size,kw,white,f,9,None,'shatter',7,fall,8)
    rO=size*.51
    reg=E('dolly',f,6,26)*fall
    circle(ox,oy,rO+7,navy,reg*.73,39)
    circle(ox,oy,rO,white,reg,24)
    ring(ox,oy,rO+13,rO+13,0,aqua,reg,2.4,246,-210*u)
    ring(ox,oy,rO-27,rO-27,0,aqua,.92*reg,2,194,355*u)
    starlet(ox+rO*cos(5*u),oy+rO*sin(5*u),30,ruby,reg)
    starlet(ox,oy,33+13*p,white,reg)
    c.restore()
    # The last word falls out through the crack. Echo contours trail the text.
    space(1104,850,-7+3.5*u+7*z,1+.11*z)
    c.translate(59*(1-beat)-98*u-245*z,9*u+163*z-23)
    if FUI:
        inst.route([(500,868),(606,869),(687,788),(832,788)],f-14,23,aqua,.85*sh,1.45,z,'rotate',5)
        settype.sub('REVERB',674,939,112,15,aqua,f,sh,18,12)
    for j in (2,1):
        text('domes',1239-16*j,859+22*j,230,'E',cyan,873,.42*E('dolly',f,14+j,42)*sh,-42,stroke=1.55)
    with isolate((631,576,1171,567),'brine',.24,.65,0,smooth(f,19,43)):
        tex('domes',807,855,223,864,'E',white,15,-42)
    c.restore()
    spline((-10,786+31*u),[(281,859,ox-320,oy+72,ox,oy),(1143,oy-128,1321,519,1938,369+103*u)],red,3.4,.83)
    c.restore()
    if z>0:grad(722,100,1400,0xAAE7FF,z*smooth(z,0,.18)*.45,710,True)


def bubbles(s, g):
    for i, (a, b, z, rnd) in enumerate(stars[:94]):
        x = a * 2180 - 130 + (a - 0.5) * s * 310 + 32 * sin(7 * b + tm * 2)
        y = (b * 1260 - 480 * g * (0.45 + z) - 34 * tm) % 1260 - 80
        size = (2 + 13 * rnd**3) * (0.41 + z)
        ag = 0.51 + 0.32 * cos(12 * a + tm * 2)
        if size >= 7:
            ring(x, y, size * 0.77, size, 39, white, ag * 0.73, 1.4, 302, 9 * tm + i)
            circle(x - size * 0.26, y - size * 0.45, size * 0.23, white, ag)
            ring(x, y, size * 0.62, size * 0.79, 39, cyan, ag, 2.3, 99, 34)
        else:
            circle(x, y, size * 0.49, frost, ag)


def column(s, x, y, ht, dy, when, lag, color, sign=1):
    for i, ch in enumerate(s):
        q = E("lift", when - i * 1.65 - lag, -2, 21)
        text(ch, x, y + i * dy + (1 - q) * 103 * sign, ht, "J", color, ht * 0.92, q)


def gravity():
    c.clear(C(0x031230))
    d, push, left, top, w = movement.dive(f)
    def orbital_plate(ax,ay):
        if not FUI or os.getenv('CRYO_ORBITS','1')=='0':return
        col = E("lift", f, 0, 45)
        basin = 931 - 160*d + 169*u
        c.save()
        # The newly exposed side portions carry the ellipse around the fabric.
        inst.orbitfield(975,basin,602,85,f,white,.78*col*(1-k),-6+9*u,9,6*tm)
        inst.fall(ax,ay,975,basin,w,f,1-k)
        c.restore()

    if depthstage.ACTIVE:
        sx, sy = depthstage.below(sys.modules[__name__],orbital_plate)
    else:
        orbital_plate(left+.488*w,top+.057*w)
        plate("fall", left, top, w)
        sx, sy = left + 0.488 * w, top + 0.057 * w
    grad(0, 530, 680, jet, 0.66)
    grad(1930, 570, 627, jet, 0.69)
    yy = sy
    flare(sx - 61, yy, 121 + 46 * HI[n], white, 0.28)
    bubbles(1 - d, u)
    # Two moving rails. The orbital field runs behind the script and follows the fall.
    x = 1669 + 62 * (1 - d) - 49 * u
    col = E("lift", f, 0, 45)
    xx = 221 + 52 * u
    lift = K("rotate", f, 9, 48)
    rev = E("lift", f, 22, 58)
    hot = echo(n, [206, 231, 240, 256, 265], 1.1, 5)
    tail = K("return", f, 69, 19)
    y0 = 311 - 81 * u
    if FUI:
        grad(227, 68, 391, jet, 0.83 * (1 - k), 98)
        inst.folio(84, 77, 355, "GRAVITY", "05", f + 4, white, 1 - k, red)
        inst.depth_strip(
            1795,
            137,
            776,
            f + 2,
            0.025 + 0.947 * E("linger", f, 0, 89),
            white,
            (1 - k),
            aqua,
            1,
        )
        # A plumb line crosses the type card and terminates in a red weight.
        inst.route(
            [(1523, 66), (1523, y0 + 655), (1489, y0 + 687)],
            f + 2,
            42,
            white,
            0.85,
            1.6,
            tail,
            "rotate",
            6,
            ruby,
        )
        settype.sub("FREE FALL", 1492, 557, 187, 17, aqua, f, 0.92, 5, 12, -90)
        for j in range(6):
            t = f - 2 - j * 1.97
            a0 = K("rotate", t, 0, 8)
            py = 181 + j * 29 + 7 * hot
            if a0 > 0:
                wid = 44 * (0.82 + 0.18 * a0)
                path2(
                    [(1490 - wid, py), (1490, py + 25), (1490 + wid, py)],
                    white,
                    a0 * (0.96 if j == int((u * 12) % 6) else 0.67),
                    3.65 if j in (2, 5) else 1.9,
                )
        inst.baseline(1513, 962, 275, f - 4, white, col, aqua, tail, 2)
        settype.sub("GRAVITY", 1463, 980, 143, 15, white, f, col, 9, 13)
        inst.route(
            [(92, 175), (92, 896), (128, 932), (451, 932)],
            f - 5,
            43,
            white,
            0.91,
            1.65,
            tail,
            "rotate",
            7,
        )
        inst.ladder(
            93, 286, 522, 18, f - 12, white, col, 0.14 + 0.7 * lift, 66, 90, red, tail
        )
        inst.knot(127, 932, 18, white, col, col, 15 + 15 * u, 1)
        inst.thermograph(162, 996, 222, 32, f - 26, white, rev, accent=aqua)
        text("g", 443, 981, 65, "E", white, 52, rev)
        # Tracking box is bound to the first glyph, with a single contrasting key.
        q = K("rotate", f, -1, 14)
        bx = x + 42 * (1 - q)
        s = 146 * q
        box(bx - s * 0.5, y0 - 83, s, 158, 0x14258B, 0.78 * q)
        inst.route(
            [
                (bx - s * 0.5, y0 + 75),
                (bx - s * 0.5, y0 - 83),
                (bx + s * 0.5, y0 - 83),
                (bx + s * 0.5, y0 + 75),
                (bx - s * 0.5, y0 + 75),
            ],
            f + 1,
            15,
            white,
            0.97,
            2,
        )
        for m in (1, -1):
            line(x - m * 29, y0 - 128, x - m * 29, y0 - 101, white, col, 2.2)
            line(x - m * 15, y0 - 116, x - m * 44, y0 - 116, white, col, 2.2)
        for j in range(1, 5):
            starlet(x, y0 + 135 * j - 67, 4.9 + hot * 3.7, white, col)
    with isolate((1407, 65, 497, 991), "milk", 0.14, 0.88):
        settype.kanji("囚", x, y0, 114, 108, white, f, -1, "U")
        column("われてる", x, y0 + 136, 89, 135, f, 3, white)
    column("必然の", xx + 14, 232 - 69 * u, 81, 103, f, 15, white)
    if FUI:
        inst.staff(
            xx - 88,
            502 - 64 * u,
            253,
            7,
            f - 17,
            white,
            0.78 * rev,
            tail,
            1,
            aqua,
            True,
        )
        settype.sub("g  /  FALL", xx + 187, 558, 150, 16, white, f, rev, 29, 11, 90)
        inst.knot(xx + 185, 516, 15, white, rev, rev, 0, 0)
        inst.route(
            [(xx + 151, 738), (xx + 179, 766), (xx + 179, 873), (xx + 152, 900)],
            f - 29,
            24,
            white,
            0.86 * rev,
            1.75,
            tail,
            "rotate",
            5,
        )
    with isolate((86, 341, 455, 723), "ice", 0.14, 0.93, 0, smooth(f, 42, 66)):
        for i, ch in enumerate("重力"):
            vv = K("rotate", f, 30 + i * 4, 21)
            settype.kanji(
                ch,
                xx + 30,
                612 + 228 * i - 54 * u + 93 * (1 - vv),
                203,
                218,
                white,
                f,
                30 + 4 * i,
                "U",
                vv,
                1 - i * 2,
                tail * 0.58,
            )

    snow(white, 0.69, 1.34 - 0.51 * d - 0.29 * u)
    # Let the water shot end with its one camera push. The bars belong to the next shot.


def trapped():
    c.clear(C(0x071127))
    d = E("brake", f, -1, 23)
    # The aperture and rails are siblings of the image null. All three openings
    # are locked in the final frame. Only the exposed image is in motion.
    maskx, masky, maskw, maskh = movement.EYE_RECT
    h = maskh / 2
    off, w, pan_y = movement.iris(f)
    eye = 955 + off
    for j in (-1, 0, 1):
        mid = 534 + j * (h + 44)
        sample = f
        dx, sw, sy = movement.iris(sample)
        if j:
            rectclip(0, mid - 16, 1920, 32)
        else:
            rectclip(maskx, masky, maskw, maskh)
        plate(
            "key",
            955 - 0.58 * sw + dx + movement.strip_x(j,f,d),
            534 + sy - 0.25 * sw + j * 8,
            sw, 1 if not j else .52,
        )
        c.restore()
    for j in (-1, 1):
        line(0, 534 + j * (h + 6), 1920, 534 + j * (h + 6), white, 0.76, 1.25)
    grad(eye - 29, 535 + pan_y, 146, 0x6DDDFF, 0.58, 97, True)
    cord(599, 72 - 47 * d, 2 + u * 1.26, 0.91, 3.6, -88)
    q = K("rotate", f, -2, 22)
    if FUI:
        hot = echo(n, (283, 289, 299, 305, 314, 321), 1.4, 4)
        # A dial traverses the pupil. Its large caps sit outside the line of sight.
        rectclip(0, 534 - h, 1920, 2 * h)
        c.translate(0, pan_y)
        grad(eye, 534, 342, 0x071561, 0.26)
        inst.reticle(eye, 534, 98 + 52 * (1 - d), f + 2, white, 0.88, 37 * u)
        inst.roll(
            eye,
            534,
            224 + 69 * (1 - d),
            f + 2,
            white,
            0.94,
            -57 + 21 * u,
            thick=9 + 5 * hot,
            span=313,
            out=k,
        )
        for i in [-1, 1]:
            x0 = eye + i * 139
            x1 = eye + i * (261 + 62 * d)
            x2 = eye + i * (327 + 62 * d)
            y1 = 534 - 82 * i
            inst.route(
                [(x0, 534), (x1, 534), (x2, y1), (x2 + 271 * i, y1)],
                f - 2 * i - 1,
                23,
                white,
                0.98,
                1.7,
                k,
                "rotate",
                5.3,
                ruby,
            )
            inst.courier(
                [(x0, 534), (x1, 534), (x2, y1), (x2 + 271 * i, y1)],
                n - 290,
                9,
                white,
                ruby,
                1 - k,
                -1,
            )
            X1 = x2 + (24 if i > 0 else -229)
            grad(X1 + 104, y1 - 18, 225, jet, 0.62, 79)
            settype.sub(
                "LOCK" if i > 0 else "IRIS",
                X1 + 107,
                y1 - 20,
                156,
                18,
                white,
                f,
                1 - k,
                1,
                9,
                0,
                0.5,
                "P",
            )
            inst.thermograph(
                X1 + 7,
                y1 + 56,
                206,
                30,
                f - 3,
                white,
                1 - k,
                0,
                aqua,
                7 if i > 0 else 0,
            )
            inst.irisgate(i, eye, h, f + 1, 1 - k, hot)
            inst.knot(x2, y1, 14, white, d, 0.86, 0, 3)
        resolve = K("tile", n, 294, 13)
        kick = echo(n, (299, 305), 0.8, 3.7)
        iris = (1 - smooth(n, 310, 320)) * smooth(n, 291, 296)
        for sign in (-1, 1):
            yy = 534 + sign * (104 + 62 * (1 - resolve) - 20 * kick)
            for sid in (-1, 1):
                xx = eye + sid * (147 + 222 * (1 - resolve) - 33 * kick)
                path2(
                    [(xx, yy - sign * 35), (xx, yy), (xx - sid * 56, yy)],
                    white,
                    iris,
                    3.65,
                )
                box(xx - 4, yy - 4, 8, 8, ruby, iris)
        c.restore()
        for j in (0, 1):
            yy = 534 + (h + 68) * (j * 2 - 1)
            inst.ladder(
                93 if j == 0 else 1827,
                yy,
                612 if j == 0 else 186,
                19,
                f + 1,
                white,
                0.87,
                0.12 + 0.77 * u,
                90,
                180 * j,
                aqua,
                k,
            )
            inst.route(
                [(1841 if j == 0 else 79, yy), (1140 if j == 0 else 780, yy)],
                f + 1,
                14,
                white,
                0.84,
                1.6,
                k,
                "trim",
                5,
            )
            inst.knot(960, yy, 12, white, d, 0.91, 45 * (1 - d), 1)
        for x0, s in [(138, 1), (1782, -1)]:
            inst.knot(x0, 143, 64, white, d, 1 - k, 0, 0)
            if s > 0:
                inst.iris_mark(x0, 142, 73, white, 1 - k, f + 1, foil=red)
            else:
                inst.grid(x0 - 34, 120, 14, white, f + 3, (1 - k) * q, red, 0, 0, 0.54)
            inst.route(
                [(x0 - 57, 899), (x0 + 57, 899)], f + 3, 13, white, 0.95, 1.5, dot=4
            )
            inst.thermograph(
                x0 - 51,
                882,
                102,
                45,
                f + 2,
                white,
                q,
                0,
                aqua if s > 0 else red,
                8 if s > 0 else 0,
            )
            settype.sub(
                "VOCAL" if s == 1 else "PULSE",
                x0,
                927,
                98,
                15,
                white,
                f,
                q,
                1,
                7,
                0,
                0.5,
            )
        inst.folio(91, 1021, 302, "STASIS", "06", f + 1, aqua, 1 - k, red)
        inst.calendar(1557, 1021, 244, white, f + 2, 0, aqua, d * (1 - k))
        # Two strokes reach inward until they meet the word on the downbeat.
        inst.baseline(520, 1023, 355, f - 6, white, q, aqua, k, 1)
        inst.baseline(1040, 1023, 355, f - 9, white, q, red, k, 1)
        settype.sub("HOLD", 960, 1023, 86, 15, white, f, q, 6, 10, 0, 0.5)
    # The type carriage is a sibling of the aperture. Never transform the matte.
    rail = off/sqrt(1+(off/409.)**2)
    top = .135*rail - .60*(f-24)
    space(962,141,-.36+.71*u,1+.014*cos(u*pi))
    c.translate(top,0)
    # A short contour precedes the opaque face by two frames.
    settype.fit('PARALYZED,',247-.10*rail,146,178,1426,aqua,.36*E('bank',f,0,11)*(1-smooth(f,39,46)),7.85,1.5)
    with isolate((107,-36,1704,409),'milk',.18+.18*p,0,1.02+4.3*(1-d)+3*k,smooth(f,6,23),silver='stasis'):
        settype.cypher('PARALYZED,',268,139,166,1394,white,f,1,42,'zip',7.85,attack=10)
    c.restore()
    c.save()
    c.translate(-.083*rail+19*(u-.5),6*sin(4*u))
    tex('it won’t',317,883,95,393,'W',white,5,-49,sign=-1)
    tex('set us',817,896,78,321,'W',white,10,-50,sign=-1)
    space(1392,873,-5.4+3*u-4.6*k,1+.068*E('bank',f,14,49))
    tex('free',1415+62*(1-E('dolly',f,12,45)),884,135,374,'E',aqua,14,-49,.5,sign=-1)
    if FUI:inst.feather(1262,956,351,f-13,aqua,.84,k)
    c.restore()
    if FUI:inst.knot(770,881,13,red,q,q,45,0)
    c.restore()
    if k:
        c.save()
        c.clipRect(sk.Rect.MakeXYWH(0,284,1920,500),sk.ClipOp.kDifference)
        slats(k, jet, 42, True, 0.58)
        c.restore()


def cross(x, y, r, col, a=1):
    for s in [-1, 1]:
        line(x - r, y - s * r, x + r, y + s * r, col, a, 1.5)
    circle(x, y, r * 1.7, col, a * 0.63, 1.1)


def torn(
    word,
    x,
    y,
    h,
    w,
    face,
    color,
    start,
    track,
    scatter=1,
    release=99,
    orbit_index=-1,
    stepped=-1,
):
    # Profile derived from changes in visible strokes, not an actual AE ease.
    F = ft(face, 512)
    bounds = sk.Rect()
    F.measureText(word, bounds=bounds)
    kern = track * 0.512
    sx = w / (bounds.width() + kern * (len(word) - 1))
    sy = h / bounds.height()
    x0 = x - bounds.left() * sx
    for i, ch in enumerate(word):
        rect = sk.Rect()
        adv = F.measureText(ch, bounds=rect)
        cx = x0 + rect.centerX() * sx
        cy = y + (rect.centerY() - bounds.centerY()) * sy
        local = f - start
        e = (i + 0.5) / len(word)
        lag = i * 4.45 / max(len(word) - 1, 1)
        q = local - lag
        a = E("press", q, -1.6, 4.6)
        reveal = smooth(q, -1.35, 2.13)
        out = E("fall", f, release + (1 - e) * 4.7, release + 7.55 + (1 - e) * 4.7)
        local_scale = (1 - a) * scatter
        direction = -1 if i % 2 else 1
        dx = (e - 0.5) * w * 0.31 * local_scale + out * (e - 0.5) * 161
        dy = (
            sin(i * 3.27 + 1.6) * local_scale * h * (0.72 - 0.4 * e)
            + direction * out * h * 0.58
        )
        ox = cx + dx
        oy = cy + dy
        angle = (1 - a) * direction * 17 * scatter + direction * out * 21
        # outline precedes fill, then a stable interval for reading
        c.save()
        c.translate(ox, oy)
        c.rotate(angle)
        width = rect.width() * sx
        height = rect.height() * sy
        if -4 < q < 3.7:
            t = (1 - smooth(q, -0.18, 3.7)) * smooth(q, -4, -1)
            text(
                ch,
                -direction * 9 * t,
                t * 8,
                height,
                face,
                color,
                width,
                t * 0.76,
                stroke=2.1,
            )
        if reveal > 0.001 and out < 0.992:
            alpha = reveal * (1 - out**2)
            if (ch == "E" and word in ("HOPES", "NOISE", "BROKEN", "PARALYZED,")) or (
                ch == "A" and word in ("BANISH", "PARALYZED,")
            ):
                c.save()
                c.skew(direction * (1 - a) * 0.2, 0)
                cutletter(ch, width, height, color, alpha)
                c.restore()
            elif i == orbit_index:
                # An empty letter doubles as an aperture. It follows this word's real bounds.
                ring(0, 0, width * 0.446, height * 0.462, -12, color, alpha, h * 0.066)
                ring(
                    0,
                    0,
                    width * 0.56,
                    height * 0.351,
                    -35,
                    color,
                    alpha,
                    2.1,
                    335,
                    tm * 55,
                )
                spark(0, 0, 13 + 12 * p, ruby if color == jet else aqua, alpha, tm * 22)
                circle(0.43 * width, -0.28 * height, 4.4, color, alpha)
            else:
                split = (1 - smooth(q, -0.5, 3.4)) + 0.91 * out
                if stepped == i and 0 < q < 11:
                    split += 0.085 * (1 - smooth(q, 5, 11))
                if split > 1e-4:
                    for j in range(5):
                        y1 = height * (j / 5 - 0.5)
                        rectclip(
                            -width - 80, y1 - 0.45, width * 2 + 160, height / 5 + 0.92
                        )
                        text(
                            ch,
                            (j % 2 - 0.5) * split * h * 0.54,
                            0,
                            height,
                            face,
                            color,
                            width,
                            alpha,
                        )
                        c.restore()
                else:
                    text(ch, 0, 0, height, face, color, width, alpha)
        c.restore()
        x0 += (adv + kern) * sx


def silk(x, y, w, h, body, col, lag):
    # A single expressive initial draws the eye. The second group has a distinct baseline.
    t = f - lag
    e = E("press", t, 0, 10)
    q = E("brake", t, -1.8, 16)
    a = 1 - smooth(t, 44, 54)
    text(
        body[0],
        x + 0.163 * w - 38 * (1 - q),
        y - 0.078 * h + 90 * (1 - q),
        h * 1.49,
        "Z",
        col,
        0.412 * w,
        e * a,
        tilt=(1 - q) * -16,
    )
    torn(
        body[1:],
        x + 0.328 * w,
        y + 0.025 * h,
        h * 0.86,
        w * 0.672,
        "L",
        col,
        lag + 2,
        -47,
        0.46,
        lag + 43,
        stepped=1,
    )
    # Sloping filigree follows the entrance of the capital.
    rectclip(x - 0.14 * w, y - 0.74 * h, w * (0.98 * e + 0.01), 1.65 * h)
    spline(
        (x - 0.103 * w, y + 0.79 * h),
        [
            (
                x + 0.19 * w,
                y + 0.95 * h,
                x + 0.17 * w,
                y - 0.58 * h,
                x + 0.43 * w,
                y - 0.57 * h,
            ),
            (
                x + 0.55 * w,
                y - 0.562 * h,
                x + 0.49 * w,
                y - 0.31 * h,
                x + 0.439 * w,
                y - 0.41 * h,
            ),
        ],
        col,
        1.75,
        e * a,
    )
    c.restore()


def noise():
    c.clear(C(0x030914))
    d = E("iris", f, -2, 43)
    z = E("reach", f, 43, 62)
    x = 986 - 59 * E("slide", f, 0, 58)
    y = 479 + 35 * E("slide", f, 0, 59)
    # Recess the chamber into shadow. Typography remains on the glass.
    darken = 1 - E("rise", f, 38, 62)
    aperture = 147 - 72 * d + 129 * z
    rectclip(0, aperture, 1920, 1080 - 2 * aperture)
    image3(0.46 * darken)
    box(0, 0, 1920, 1080, 0x030914, 0.32)
    veil((910, 0), (171, 0), 0x010412, 0.69)
    veil((1040, 0), (1830, 0), 0x010412, 0.56)
    c.restore()
    for side in (aperture, 1080 - aperture):
        line(0, side, 1920, side, 0x8BB5EE, 0.42, 1.25)
    if FUI:
        c.saveLayerAlpha(None, round(255 * (1 - K("focus", f, 49, 12))))
        # Each strip has a stable outer frame, regardless of the fast central tunnel.
        both = 1 - K("return", f, 45, 61 - 45)
        for i, s in enumerate((1, -1)):
            cx = 63 if i == 0 else 1857
            inst.margin(cx, 540, s, f + 3, both, u)
            # Body type is measured in pixels. No font height is derived from the aperture radius.
            xx = 101 if i == 0 else 1819
            count = 94
            for j in range(count):
                yy = 82 + j * 9.65
                line(
                    xx,
                    yy,
                    xx,
                    yy + (8 if j % 12 == 0 else 4),
                    white,
                    0.83,
                    2.3 if j % 12 == 0 else 1.48,
                )
        inst.route(
            [(118, 76), (711, 76), (748, 50), (1165, 50), (1194, 76), (1802, 76)],
            f + 1,
            21,
            aqua,
            0.78,
            1.45,
            1 - both,
            "trim",
            4,
        )
        settype.sub("07", 137, 41, 48, 23, white, f, 1, 0, 7, face="H")
        line(198, 29, 198, 54, white, d, 1.45)
        settype.sub(
            "TWO CHANNELS", 223, 42, 204, 14, white, f, 1, 1, 7, face="W", tracking=95
        )
        inst.caustic(956, 54, 378, 38, f + 2, 0.94 * both)

        settype.sub("CAMELLIA", 1431, 42, 101, 14, white, f, 1, 1, 11, face="P")
        settype.sub("PETRA GURIN", 1570, 42, 178, 14, white, f, 1, 1, 11, face="P")
        line(1551, 29, 1551, 54, white, d, 1.55)
        settype.sub("SPECTRUM", 151, 1027, 166, 15, white, f, d, 1, 9, face="W")
        inst.grid(343, 1011, 10, white, f, 0.91, red, 0, 0, 0.29)
        inst.thermograph(669, 1049, 585, 38, f - 3, white, both, 0, aqua)
        settype.sub("SIGNAL", 1531, 1032, 121, 15, white, f, 1, 2, 11, face="W")
        box(1677, 1021, 18, 19, ruby, d)
        box(1701, 1021, 75, 19, white, d)
        c.restore()

    rd = 306 - 139 * d - 151 * z
    grad(x, y, 727, 0x104794, 0.47, 533)
    hit = echo(n, [334, 343, 355, 368, 383], 1.4, 6)
    if FUI:
        rot = K("rotate", f, 0, 23)
        inst.roll(
            x,
            y,
            rd + 66,
            f + 1,
            white,
            0.87 * darken,
            41 - 119 * u,
            thick=14 + 15 * hit,
            span=311,
            out=z,
        )
        inst.roll(
            x,
            y,
            rd + 16,
            f - 5,
            aqua,
            0.88 * darken,
            -36 + 88 * u,
            thick=5.6,
            span=170,
            out=z,
        )
        marks(x, y, rd + 31, 148 + 58 * u, white, 0.68 * darken, 360, 135)
        inst.vanes(x, y, rd + 117 + 16 * hit, f + 3, 0.84 * darken, hit)
        inst.limbus(x, y, rd + 117 + 16 * hit, f + 3, 0.84 * darken, hit)

        # Eye and last word are linked by two traces at unequal depths.
        for s in (-1, 1):
            tx = x + s * (rd + 67)
            ty = y - s * 62
            endX = 1569 if s > 0 else 347
            endY = 262 if s > 0 else 700
            dx = endX - s * 156
            ex = K("rotate", f, 4 + s * 2, 22)
            inst.route(
                [(tx, ty), (dx - 93 * s, ty), (dx, endY), (endX, endY)],
                f - 4 - s * 2,
                22,
                aqua,
                0.9 * darken,
                2.1,
                z,
                "rotate",
                5.4,
                red,
            )
            inst.courier(
                [(tx, ty), (dx - 93 * s, ty), (dx, endY), (endX, endY)],
                n - (346 if s > 0 else 349),
                9,
                white,
                ruby,
                darken,
            )
            inst.probe(endX, endY, f - 5 - s * 2, ex * darken, s, hit)
            inst.knot(tx, ty, 11, aqua, ex, 0.98 * darken, 0, 0)
    k0 = stepped(f, 14) / 62
    rosette(
        x,
        y,
        rd + 227 + 354 * z,
        "O",
        aqua,
        (0.56 - 0.45 * d + 0.38 * z) * darken,
        21 - 41 * k0,
        0.17 + 0.81 * z,
        16,
    )
    lens(x, y, rd)
    w = 3150 - 529 * d - 133 * u
    plate("key", x - 0.58 * w, y - 0.25 * w, w, 1 - 0.88 * z)
    c.restore()
    # 32 measured audio bands form three paths. The height folds into the next horizon.
    if FUI:
        grad(466, 291, 432, jet, 0.8 * darken, 246)
        grad(1525, 665, 404, jet, 0.85 * darken, 254)
    freeze = 1 - K("focus", f, 39, 18)
    if FUI:
        yline = y + (681 - y) * K("pressure", f, 49, 9)
        yline += 38 * K("focus", n, 383, 4)
        for j in range(3):
            pts = []
            for i in range(385):
                pos = i * 32 / 385
                idx = int(pos)
                v = lerp(
                    band(n - 5 * j, idx),
                    band(n - 5 * j, min(31, idx + 1)),
                    smooth(pos % 1, 0, 1),
                )
                sigma = (1 - 0.96 * exp(-(((i / 384 - x / 1920) / 0.093) ** 2))) * (
                    1 - 0.49 * exp(-(((i / 384 - 0.264) / 0.14) ** 4))
                )
                amp = (5 + v * v * (52 + 34 * hit)) * freeze * (0.26 + 0.74 * sigma)
                phase = pos * pi * 1.03 + tm * 1.5 + j * 0.47
                pts.append(
                    (
                        i * 5,
                        yline + amp * sin(phase) * (0.91 + 0.09 * cos(pos * 1.6 + j)),
                    )
                )
            # An electrical interruption reaches the side spans first. The last centre
            # closes to a single bright line as the chamber falls away.
            cut = K("tile", n, 367, 10)
            for side in (-1, 1):
                if cut < 0.001 and side == 1:
                    continue
                c.save()
                if cut >= 0.001:
                    keep = 960 * (1 - cut)
                    c.clipRect(
                        sk.Rect.MakeXYWH(960 - keep if side < 0 else 960, 0, keep, 1080)
                    )
                path2(
                    pts,
                    [ruby, white, aqua][j],
                    1 if j == 0 else 0.72,
                    3 if j == 0 else 1.24,
                )
                c.restore()
            if cut > 0 and j == 0:
                for side in (-1, 1):
                    tx = 960 + side * 960 * (1 - cut)
                    line(960 + side * 960, yline, tx, yline, aqua, 0.94, 2.7)
                    g0 = 1 - smooth(n, 375, 381)
                    starlet(tx, yline, 21 * g0, white, g0)
                    inst.knot(tx, yline, 26 + 9 * (1 - cut), white, d, g0, 44 * cut, 1)
        inst.reticle(x, y, rd * 0.71, f + 2, white, 0.74 * darken, 12 * u)
        inst.thread(n - 375, 960, yline, 1)
    flare(x + 15, y, 73 + 111 * HI[n], white, 0.8 * darken)
    dust(white, 0.59, -0.4, 0.61, 90)
    # An engraved initial enters over a repeated, miniature reading.
    if FUI:
        inst.route(
            [(171, 377), (171, 171), (263, 171)],
            f + 1,
            26,
            white,
            0.93 * darken,
            1.83,
            z,
            "hair",
            5,
        )
        settype.sub("DECAY", 297, 169, 116, 16, white, f, d * darken, 1, 8, face="W")
        inst.caustic(554, 167, 218, 38, f - 3, 0.97 * d * darken)
        inst.route(
            [(1190, 751), (1190, 799), (1430, 799), (1477, 764), (1717, 764)],
            f - 9,
            24,
            white,
            darken,
            1.83,
            z,
            "hair",
            6,
        )
        inst.knot(1190, 798, 17, white, d, darken, 0, 3)
        inst.knot(1745, 764, 17, white, d, darken, 10, 1)
        # Output from the extended middle arm of the E sits in its own two-column rail.
        envelope = K("tile", f, 18, 11) * (1 - K("return", f, 39, 11))
        xend = 1786
        if envelope > 0:
            hval = (24 + 33 * band(n, 27, 14) + hit * 27) * envelope
            hmid = 646 + 17 * d
            for jj in (0, 1):
                hsig = hval * (1 - 0.36 * jj)
                line(
                    xend + jj * 10,
                    hmid - hsig,
                    xend + jj * 10,
                    hmid + hsig,
                    white,
                    0.88 * envelope,
                    3 if jj else 1.67,
                )
            starlet(xend, hmid, 10 * envelope, ruby, envelope)
            line(1724, hmid, xend, hmid, aqua, 0.82 * envelope, 1.62)
        inst.ladder(1252, 788, 161, 19, f - 10, aqua, darken, 0.73 * u, 30, 0, ruby, z)
    # The two words move along opposite tangents of the chamber.
    # Decay into the same close-up before the slit.
    swing=(.56+u)*darken
    space(x,y,-5.6*swing+2.8*E('bank',f,0,50)*darken,1+.13*swing)
    c.translate(52*d*darken, 24*darken)
    with isolate(
        (65, 85, 852, 419),
        "ice",
        0.28,
        0.75,
        5 * exp(-(((f - 7) / 4) ** 2)),
        smooth(f, 4, 26),
        refract="silent",
    ):
        silk(177, 318 - 19 * d, 511, 123, "Silent", white, 0)
    c.restore()
    space(x,y,3.35*swing,1+.04*swing)
    c.translate(-67*d*darken,-35*darken)
    settype.fit("NOISE",1210,671,154,601,aqua,.47*d*darken*(1-z),7.25,1.5)
    with isolate(
        (993, 388, 926, 511),
        "brine",
        0.23 + 0.22 * HI[n],
        0.91,
        1.35 + 5.7 * exp(-(((f - 15) / 4) ** 2)),
        smooth(f, 17, 37),
        refract="noise",
    ):
        settype.cypher(
            "NOISE",
            1215,
            639 + 17 * d,
            149,
            582,
            white,
            f,
            9,
            48,
            "signal",
            7.25,
            attack=9.4,
        )
    c.restore()
    c.save()
    c.translate((35-73*u)*darken,8*sin(5*u)*darken)
    tex("is all", 557, 893, 77, 201, "W", white, 15, -54, 0, a=darken)
    tex("we", 819, 887, 77, 136, "E", aqua, 19, -34, 0, a=darken)
    tex("can see", 1024, 893, 77, 351, "W", white, 22, -48, 0, a=darken)
    if FUI:
        inst.baseline(157, 892, 331, f + 2, white, darken, aqua, z, 0)
        inst.baseline(1443, 892, 311, f + 6, white, darken, red, z, 1)
        inst.staff(797, 911, 188, 7, f - 15, white, 0.79 * darken, z, 1, notes=False)
    c.restore()
    if k:
        hym = 681 + 38 * K("focus", n, 383, 4)
        grad(1106, hym, 1640, cyan, 0.86 * k, 41 + 51 * k, True)
        line(0, hym, 1920, hym, white, k**2, 1 + 7 * k**4)


def hopepath():
    # A 125 frame pullback with continuous velocity at the lyric join (443).
    t = n - 387
    z = E("dolly", t, -2, 110)
    hush = E("open", t, 70, 113)
    retreat = E("linger", t, 8, 117)
    w = 1920 * (1.015 + 0.92 * (1 - z) + 0.046 * (1 - retreat))
    ch = 1310 - 48 * retreat
    ground = 719 - 71 * retreat
    x = max(1920 - w, ch - 0.69 * w)
    y = max(1081 - w * 0.5625, ground - 0.371 * w)
    ground = y + 0.371 * w
    ch = x + 0.69 * w
    c.clear(C(0x030815))
    # Window height and position contract independently of the source plate.
    pad = 204 * hush
    v = E("rise", t, 99, 125)
    side = 190 * hush + 167 * v
    rectclip(side, pad, 1920 - 2 * side, 1080 - 2 * pad)
    if depthstage.ACTIVE:
        depthstage.lake(sys.modules[__name__], t, ch, ground)
    else:
        plate("lake", x, y, w)
    veil((1005, 0), (44, 0), jet, 0.68)
    active = 1 - hush * 0.9
    for i in range(3):
        q = (t / 69 + i / 3) % 1
        ring(
            ch,
            ground,
            334 * q,
            32 * q,
            0,
            white,
            0.72 * sin(pi * q) * active,
            1.52,
            243,
            12 + i * 119,
        )
    snow(white, 0.84 * active, 1.46 - 0.9 * z - 0.09 * retreat)
    inst.thread(
        n - 375,
        960 + (ch - 960) * K("pressure", t, 0, 13),
        719 + (ground - 719) * K("pressure", t, 0, 13),
        1 - smooth(t, 1, 15),
    )
    flare(x + 0.743 * w, y + 0.375 * w, 107 + 93 * HI[n], white, 0.62 * active)
    flare(x + 0.504 * w, y + 0.216 * w, 54 + 71 * HI[n], white, 0.61 * active)
    # A blink of starlight above the handoff.
    gleam = exp(-(((t - 43) / 3) ** 2))
    flare(x + 0.682 * w, y + 0.206 * w, 51 + 265 * gleam, white, 0.64 * gleam)
    # One continuous gesture transfers from the previous signal, across the written phrase,

    if r == 7:
        d = E("lift", f, 1, 43)
        q = K("rotate", f, 0, 18)
        xx = 120 + 34 * (1 - d)
        withdraw = K("return", f, 44, 12)
        grad(438, 484, 723, jet, 0.59, 463)
        if FUI:
            inst.staff(xx + 5, 211, 408, 9, f + 2, white, 0.89, withdraw, 1, aqua)
            inst.baseline(xx + 464, 213, 142, f - 2, white, 0.88, aqua, withdraw, 0)
            inst.ribbon_path(
                [
                    (48, 681),
                    (336, 683, 583, 691, 786, 704),
                    (907, 708, 1064, ground, ch, ground),
                ],
                f + 32,
                white,
                0.72 * (1 - withdraw),
                withdraw,
            )
            inst.wing(xx + 495, 294, 29, white, q, q * (1 - withdraw), -4 + 9 * u, True)
        tex("消えかけの", xx, 298, 66, 423, "J", frost, 0, 87)
        # Pale horizontal echo is present for just a few frames beneath the written lock-up.
        with isolate((5, 292, 798, 450), "milk", 0.19, 0.84, 0, smooth(f, 13, 40)):
            settype.duo(
                "希望",
                xx - 6,
                500,
                245,
                493,
                white,
                f,
                4,
                0.075,
                "J",
                1,
                1,
                0.79 * withdraw,
            )
        grad(xx + 672, 580, 301, jet, 0.76, 166)
        with isolate((xx + 422, 461, 506, 293), "milk", 0, 0.91):
            tex("辿って", xx + 541, 594, 74, 263, "J", white, 16, 82)
        if FUI:
            inst.route(
                [(xx + 526, 381), (xx + 664, 381), (xx + 695, 423), (xx + 695, 519)],
                f - 8,
                24,
                aqua,
                0.83,
                1.69,
                withdraw,
                "rotate",
                5.1,
            )
            settype.sub(
                "HOPE",
                xx + 551,
                468,
                118,
                39,
                white,
                f,
                1 - withdraw,
                13,
                12,
                face="E",
                tracking=26,
            )
            inst.knot(xx + 526, 381, 12, white, q, 1 - withdraw, 0, 1)
            inst.feather(
                xx + 60, 794, 476, f - 8, white, 0.77 * (1 - withdraw), withdraw
            )
            # Tears of light follow the hem with the swept musical phrase.
            inst.orbitfield(ch, ground, 228, 26, f, white, 0.73 * q, 0, 5, tm * 9)
    else:
        c.save()
        c.translate(466 + 213 * hush, 511 - 4 * hush)
        c.scale(1 - hush * 0.29, 1 - hush * 0.29)
        grad(68, -3, 519, jet, 0.64, 185)
        with isolate((-461, -193, 934, 397), "milk", 0.18, 0.82):
            # Accented, independent steps. No cut on the join.
            for i, s in enumerate("歩き出した"):
                dx = -282 + 141 * i
                q = K("rotate", f, i * 2.5 - 1, 12)
                settype.kanji(
                    s,
                    dx,
                    29 * (1 - q),
                    103,
                    98,
                    white,
                    f,
                    i * 2.5 - 1,
                    "K" if i in [0, 2] else "J",
                    1,
                    (-1) ** i,
                )
        if FUI:
            xp = K("linear", f, 0, 23)
            line(-282, -107, -282 + 564 * xp, -107, white, 0.67, 1.65)
            for i in range(5):
                d0 = K("rotate", n, [442, 449, 455, 461, 466][i], 8)
                if d0:
                    starlet(-282 + 141 * i, -107, 9 if i != 2 else 17, white, d0)
                    if i in (0, 2, 4):
                        circle(-282 + 141 * i, -107, 18.5 * d0, aqua, 0.73, 1.6)
            inst.baseline(-327, 104, 646, f + 3, white, 0.75, aqua, 0, 1)
        c.restore()
        inst.ripples(ch, ground, f + 1, hush)
        # The long pull-back anchors the line to two increasingly distant subjects.
        if FUI:
            inst.ribbon_path(
                [
                    (x + 0.222 * w, ground + 22),
                    (
                        x + 0.332 * w,
                        ground + 58,
                        x + 0.547 * w,
                        ground - 17,
                        ch,
                        ground,
                    ),
                ],
                f,
                white,
                0.59 * (1 - hush),
            )
    c.restore()
    if hush > 0:
        framing(
            side - 18, pad - 18, 1956 - 2 * side, 1116 - 2 * pad, mist, 0.72 * hush, 31
        )
        if FUI:
            inst.staff(676, 947, 570, 8, f - 16, white, 0.89 * hush, 0, 1, aqua)
            inst.folio(213, 942, 301, "FOOTSTEPS", "09", f - 18, aqua, hush)
            settype.fit("CRYOGENIC", 1692, 939, 22, 227, white, hush, align=1)
            inst.wing(960, 99, 40, white, hush, hush)
            for i in (-1, 1):
                line(960 + i * 77, 99, 960 + i * 224, 99, white, 0.68 * hush, 1.76)
                starlet(960 + i * 224, 99, 9, white, hush)
    box(0, 0, 1920, 1080, navy, 0.43 * hush + 0.39 * v)


def wordmark(x, y, w, co, t, a=1, isfinal=False, h=0):
    # Centre of the circumstellar O is calculated from the same pair table as the type.
    from lettering import layout

    letters, total = layout("CRYOGENIC", 7.1)
    _, ox, ow = letters[3]
    pos = x - w * 0.5 + (ox + ow * 0.5) / total * w
    wd = w / 1592
    y1 = y
    if h == 0:
        h = 172 * wd
    # A stepped inking front encloses the custom logotype. Its delay radiates from O.
    settype.cypher("CRYOGENIC", x - w * 0.5, y1, h, w, co, t, 0, None, "title", 7.1, a)
    if FUI:
        aa = K("rotate", t, 3, 22) * a
        shoulder = 55 * wd
        rad = h * 0.5
        for sign in (-1, 1):
            # Kept below the baseline, with a small gap at the centre of O.
            x0 = pos + sign * (rad + 8 * wd)
            x1 = x + sign * w * 0.5
            inst.route(
                [
                    (x0, y1 + rad + 28 * wd),
                    (x1 - sign * 19 * wd, y1 + rad + 28 * wd),
                    (x1 + sign * 5 * wd, y1 + rad + 5 * wd),
                ],
                t - 4,
                19,
                co,
                0.84 * a,
                1.72 * wd,
                0,
                "rotate",
                3.8 * wd,
            )
        if not isfinal:
            g0 = K("hair", t, 1, 21)
            ring(
                pos,
                y1,
                rad + 30 * wd,
                rad + 30 * wd,
                -14,
                co,
                0.65 * a,
                1.48 * wd,
                120 * g0,
                -143 + 14 * g0,
            )
            for u0 in (0, 1, 2):
                ang = radians(55 + u0 * 11 + 31 * g0)
                circle(
                    pos + cos(ang) * (rad + 33 * wd),
                    y1 + sin(ang) * (rad + 33 * wd),
                    3.6 * wd,
                    co,
                    a * g0,
                )
        circle(x + w * 0.5 + 32 * wd, y1 - rad + 9 * wd, 11.8 * wd, co, aa, 4.5 * wd)
    return pos


def title_art(q, isposter=False):
    # Uniform scale only. Focus transfers from the eye to the name.
    a = E("lift", q, -4, 25)
    w, left, top, d = movement.title(q)
    c.clear(C(jet))
    vv = E("open", q, 2, 26)
    side = 288 * (1 - vv)
    rectclip(side, 220 * (1 - vv), 1920 - 2 * side, 1080 - 440 * (1 - vv))
    plate("key", left, top, w)
    veil((0, 364), (0, 922), 0x02163E, 0.97)
    veil((0, 530), (0, 1080), 0x010717, 0.84)
    snow(white, 0.91, 1.61 - 0.64 * d + q * 0.002)
    flare(left + 0.264 * w, top + 0.249 * w, 112 + HI[n] * 52, white, 0.8)
    flare(left + 0.58 * w, top + 0.25 * w, 46, white, 0.40)
    box(0, 0, 1920, 1080, jet, 0.88 * (1 - a))
    c.restore()
    z = E("lift", q, 7, 33)
    dy = 56 * (1 - z)
    if not isposter:
        grad(894, 496, 739, 0x03143E, 0.69 * a, 167)
        # Main voice straddles the O. The soft word lives above the staff.
        inst.staff(
            563, 493, 793, 8, q, white, 0.67 * a, smooth(q, 51, 69), 1, notes=False
        )
        tex("IT", 608, 494 + 34 * (1 - a), 60, 74, "W", white, 0, -8, 0, when=q)
        tex("feels", 762, 474 + 31 * (1 - a), 107, 311, "E", white, 3, -52, 0, when=q)
        tex("SO", 1170, 494 + 35 * (1 - a), 60, 130, "W", white, 5, -10, 0, when=q)
    if FUI:
        inst.baseline(181, 515, 289, q - 2, white, a, aqua, k, 1)
        inst.baseline(1436, 515, 279, q - 3, white, a, aqua, k, 1)
        inst.wing(1701, 447, 56, white, z, z, 8 - 6 * z, True)
        inst.sweepglass(322, 545, q, 0.84 * a * (1 - k))
        inst.sweepglass(1574, 545, q - 2, 0.84 * a * (1 - k))
        inst.calendar(1488, 958, 256, white, q - 6, 2, aqua, z)
        inst.folio(162, 951, 337, "ZERO POINT", "10", q - 6, white, z, red)
    with isolate(
        (22, 423, 1876, 587),
        "vellum",
        0.20 + 0.15 * p,
        0.64,
        4 * (1 - z),
        0, frost_width=1920, frost_age=q/72.0,
    ):
        cx = wordmark(953, 698 + dy, 1588 + 33 * (1 - z) + 9 * p, white, q - 8, 1)
    if not isposter:
        h = exp(-(((q - 54) / 3.3) ** 2))
        flare(cx, 698 + dy, 94 + 223 * h, white, z * (0.23 + 0.71 * h))
        if FUI:
            inst.route(
                [(cx, 831), (cx, 875), (961, 875), (961, 901)],
                q - 22,
                25,
                white,
                0.82,
                1.53,
                k,
                "rotate",
                4,
                ruby,
            )
            inst.ladder(582, 966, 134, 21, q - 14, white, z, 0.67 * u, 18, 0, red)
            inst.ladder(1339, 938, 134, 21, q - 15, white, z, 0.66 * u, 18, 180, red)
        settype.duo("絶対零度", 778, 947, 49, 362, white, q, 17, 1.09, "J", z)
    else:
        artist(960, 916, 712, white)


def title():
    title_art(f)
    if k:
        slats(E("whip", k), bone, 17, True, 0.93)


def suspend():
    c.clear(C(bone))
    d = E("brake", f, -3, 53)
    v = E("reach", f, 49, 99)
    grad(X, Y, 1045, 0x75B9FF, 0.82)
    grad(X + 233, Y + 23, 751, 0xBCC5FF, 0.63)
    rd = 173 + 60 * d + 230 * v
    circle(X, Y, rd, jet)
    lens(X, Y, rd - 7)
    depthstage.render(
        sys.modules[__name__], "tide", X - 0.31 * 1825, Y - 469, 1825, 0.94, 1.8
    )
    grad(X, Y, 484, 0x294CFF, 0.35)
    c.restore()
    for i in range(3):
        R = 545 + 61 * i + 45 * u + 310 * v
        ring(X, Y, R, R, 0, ultra, 0.46, 1.3, 297 + 19 * i, 51 * i + 79 * u)
    marks(X, Y, 517 + 46 * u + 304 * v, -32 * u, ultra, 0.72, 246, 100)
    rosette(
        X,
        Y,
        575 + 377 * v,
        "0",
        ultra,
        0.27 - 0.17 * d + 0.39 * v,
        44 + 16 * u,
        0.32 + 0.41 * v,
        20,
    )
    arcscript(
        "V  O  I  D     *   P H A S E    /    V A C U U M",
        X,
        Y,
        rd + 21,
        38 + 34 * u,
        4,
        13,
        white,
        d,
    )
    if FUI:
        inst.cage(X, Y, rd + 182 + 199 * v, f + 3, ultra, 0.83 * d, 28 * u, v)
        inst.roll(
            X,
            Y,
            429 + 477 * v,
            f + 1,
            jet,
            0.89 * d,
            148 + 68 * u,
            thick=17,
            span=229,
            out=v,
        )
        inst.roll(
            X,
            Y,
            479 + 434 * v,
            f - 5,
            ultra,
            0.8 * d,
            -28 - 35 * u,
            thick=6,
            span=185,
            out=v,
        )
    # A suspended glyph on the far wall. Only its broken cross-strokes are
    # legible through the rotating glass. The near face lives on the radius.
    spin=rotor.turn(10,f)
    reveal=E("dolly",f,7,35)
    sz=274+37*(1-d)+23*v
    reg=E("dolly",f,8,37)*(1-smooth(f,83,98))
    space(X,Y,10-13*spin)
    for i in (1,2,3):
        settype.fit('ID',X+245+i*26,Y-12*i,sz,352,ultra,.42*reg/i**.4,11,1.55)
    c.restore()
    image3()
    flare(X,Y,115+HI[n]*129,white,.67)
    veil((813,0),(1271,0),bone,.91-.41*v)
    if FUI:
        grad(181,74,460,bone,.92,181)
        inst.folio(83,83,317,'SUSPENSION','11',f+2,jet,d,ruby)
        with inst.at(1834,91,90):
            settype.fit('CRYOGENIC',0,0,22,217,jet,d)
            inst.ladder(277,11,184,21,f+2,jet,d,.12+.77*u,36,0,ruby)
            inst.wing(533,0,33,jet,d,d,26*u)
        inst.caustic(225,932,287,58,f+3,d*(1-v),ultra,jet)
        inst.calendar(162,999,228,jet,f+3,1,ultra,d*(1-v))
    # The big italic lives across the top tangent. Unequal ascenders exchange
    # foreground and background as the O passes below the model.
    drift = E('dolly',f,-2,107)
    c.save()
    c.translate(69-165*drift+165*v,72-56*drift-82*v)
    space(1162,312,-6+8*spin,1+.14*v)
    grad(930,229,513,bone,.65*d,213)
    for j in (2,1):
        text('Float',1244+14*j,211-14*j,269,'E',ultra,1008,.32*E('dolly',f,1+j,19)*(1-v),-38,stroke=1.8)
    with isolate((472,-48,1480,662),'salt',0,.07,3.4*exp(-((f-6)/3)**2),smooth(f,6,32)):
        tex('Float',753,212,267,1012,'E',ultra,0,-38)
    if FUI:
        inst.route([(1387,410),(1461,410),(1508,365),(1733,365)],f-9,31,jet,d,1.5,v,'rotate',5.2,ruby)
    tex('into',1264,450,70,194,'W',jet,5,-65)
    tex('the',1513,457,82,146,'E',jet,7,-35)
    c.restore()
    # Read V [mechanical O] I D across the axle. Leave the aperture open.
    ax=503+.43*(X-439)
    ay=Y+47+36*spin
    twist=-6+10*spin
    space(ax,ay,twist,1+.27*v)
    rad=186+26*(1-d)+31*v
    grad(ax-274,ay,249,bone,reg*.89,244)
    grad(ax+394,ay,363,bone,reg*.81,235)
    circle(ax,ay,rad+19,bone,reg*.81,22)
    circle(ax,ay,rad+16,ultra,reg,12)
    ring(ax,ay,rad-4,rad-4,0,ink,.83*reg,4,297,18+174*spin)
    ring(ax,ay,rad+47,rad*.42,-22-75*spin,ruby,.90*reg,2.5,337,95*spin)
    starlet(ax+rad*cos(7*spin),ay+rad*sin(7*spin),24,jet,reg)
    starlet(ax,ay,51+9*p,ultra,reg)
    with isolate((-173,183,1672,993),'navy',0,.07,2.9*exp(-((f-16)/4)**2),smooth(f,18,43)):
        settype.cypher("V",ax-406-36*v,ay,sz+18,221,jet,f,10,82,"fall",9)
        settype.cypher("ID,",ax+211+40*v,ay,sz,397,jet,f,13,85,"fall",13)
    c.restore()
    # Rule bends around the tracked axle, then forms the descender of the coda.
    spline((-20,840),[(335,1024,ax+71,ay+55,ax+332,ay-39),(1052,412,1432,654+119*u,1956,535-68*v)],ruby,3.6,.85)
    c.save()
    c.translate(64-95*u+111*v,18*(1-d)+85*v)
    space(1310,830,-7.3+3.5*spin)
    if FUI:
        inst.thermograph(1167,688,119,37,f-29,ultra,d*(1-v),accent=ruby)
        inst.staff(865,815,321,7,f-28,jet,.54*d,v,1,ruby,False)
    tex('where it all',1327,728,61,398,'W',jet,29,-37)
    with isolate((610,627,1304,563),'salt',0,.11,2*v,smooth(f,51,82)):
        tex('disappears',1078,902,133,706,'E',ultra,42,-31)
    c.restore()
    c.restore()
    if f>77:knife(v,ultra,843)


def release():
    d = E("press", f, -1, 52)
    v = E("fall", f, 32, 95)
    c.clear(C(0x081441))
    grad(1463, 521, 1544, 0x1153EC, 0.96, 1060)
    grad(1414, 540, 816, 0x33B9FA, 0.71)
    z = E("lift", f, 32, 67)
    # Fracture and lettering belong to two different depth planes.
    for i in range(12):
        h = 491 + i * 9.6
        ring(
            1337,
            506,
            h + v * 329,
            154 + i * 19,
            12 * u - 29 - i * 3,
            white,
            0.18 + 0.16 * (i % 3 == 0),
            1.24,
            189 + 18 * sin(i),
            11 + i * 17 - u * 130,
        )
    space(X,Y,17-44*u)
    text('fears',X+118,Y,596,'E',frost,1315,.46*z*(1-v),-33,stroke=2.2)
    c.restore()
    image3()
    snow(white, 1, 0.21 + u * 0.56 + v)
    flare(X, Y, 143 + 167 * HI[n], white, 0.7)
    veil((1422, 0), (802, 0), 0x040F39, 0.95)
    cord(581, 27 + 33 * v, 1.4 + 0.61 * u, 0.91, 4, -48)
    grad(916, 835, 536, 0x020B30, 0.94, 284)
    if FUI:
        hit = echo(n, (684, 697, 710, 724, 737, 749, 762, 774), 1.1, 7)
        inst.folio(92, 81, 362, "RELEASE", "12", f + 3, white, d, red)
        inst.ladder(586, 95, 329, 21, f + 1, white, d, 0.12 + 0.76 * v, 48, 0, ruby)
        inst.roll(
            X,
            Y,
            247 + 178 * v,
            f + 1,
            white,
            0.91 * d,
            121 - 166 * u,
            thick=11 + 12 * hit,
            span=211,
            out=0.64 * v,
        )
        inst.cage(X, Y, 359 + 269 * v, f + 2, aqua, 0.77 * d, -30 + 58 * u, v)
        # Three echoes move in the direction of the breaking tips.
        for idx, slot, on in ((0, 39, 697), (1, 24, 724), (2, 51, 737)):
            if on - 3 <= n <= on + 13:
                pt0 = pin(n, slot)
                h0 = K("hair", n, on - 3, 12)
                aa = (1 - smooth(n, on, on + 12)) * smooth(n, on - 3, on)
                ring(
                    pt0[0],
                    pt0[1],
                    35 + 102 * h0,
                    35 + 102 * h0,
                    0,
                    white,
                    0.94 * aa,
                    3,
                    299 * h0,
                    211 + idx * 90,
                )
                inst.wing(
                    pt0[0], pt0[1], 27 + 29 * h0, white, h0, aa, -25 + 52 * h0, True
                )
        inst.reticle(X, Y, 111 + 91 * v, f + 1, white, 0.85 * d, -31 * u)
        # The secondary radius releases on the word 'worries'.
        inst.roll(
            X,
            Y,
            302 + 214 * v,
            f - 33,
            aqua,
            0.88 * z,
            50 + 56 * u,
            thick=5 + 7 * hit,
            span=180,
            out=v,
        )
        inst.depth_strip(
            1826,
            142,
            777,
            f + 4,
            0.059 + 0.836 * E("linger", f, 0, 93),
            white,
            d,
            aqua,
            1,
        )
        # Physical facet 39 and the two lower wing tips remain connected while separating.
        inst.stalk(39, 1408, 160, 1190, f - 2, white, d * (1 - k), "UPPER", red, 84)
        inst.stalk(24, 1159, 944, 1393, f - 11, aqua, d * (1 - k), "LOWER", white, 70)
        inst.stalk(51, 1636, 867, 1758, f - 19, white, d * (1 - k), "ICE", aqua, 66)
        inst.caustic(237, 991, 219, 56, f - 1, d * (1 - k))
        settype.sub(
            "DISPERSION", 411, 977, 181, 18, white, f, d * (1 - k), 4, 14, face="P"
        )
        inst.captiontrack(670, 978, f - 4, d * (1 - k))
        settype.sub("WING / 02", 411, 1002, 163, 12, aqua, f, d * (1 - k), 8, 13)
        for i in range(4):
            q1 = K("rotate", f, 1 + i * 2.1, 18)
            x1 = 1041 + 49 * i + v * 268
            y1 = 82 + 26 * i + (1 - q1) * 91 + 34 * sin(1.3 * i + u * 9)
            inst.wing(
                x1,
                y1,
                (31 - 4 * i) * q1,
                white,
                q1,
                d * (1 - 0.17 * i) * (1 - v),
                i * 11 - 22,
                i > 0,
            )
    grad(870, 450, 367, 0x030F37, 0.71 * d, 136)
    grad(1003, 797, 338, 0x020C29, 0.86 * z, 163)
    # At the end of the refrain the printed word follows the lift of the broken
    # wing. A near-boundary filament ties it back to the tracked upper facet.
    arm=E('dolly',f,-3,107)
    lag=E('lift',f,2,108)
    xx=130+148*(1-arm)-14*u
    space(830,505,-5+3.4*arm-7.5*u,1+.083*v)
    c.translate(46*u-72*v,33-24*u)
    grad(846,317,609,0x030F37,.93*d,262)
    if FUI:
        inst.baseline(478,188,302,f-8,white,d,aqua,v,1)
        starlet(866,176,19,red,d*(1-v))
    for j in (2,1):
        settype.fit('BANISH',xx+34*j+29*(1-lag),311-13*j,244,1135,aqua,.42/j**.5*E('lift',f,1+j,25)*(1-v),8,1.75)
    with isolate((-165,-26,1690,721),'ice',.17,.68,4*exp(-((f-7)/4)**2)+3*v,smooth(f,9,29),refract='banish',silver='release',pose=(xx+547,324,1095,230)):
        settype.cypher('BANISH',xx,324,230,1095,white,f,0,80,'shatter',8,attack=9.4)
    tex('all my',xx+87,549,69,218,'W',white,5,-52)
    with isolate((xx+263,290,975,562),'brine',.24,.85):
        tex('thoughts,',xx+383-25*lag,563,144,576,'E',aqua,9,-36)
    c.restore()
    # Collapsing diagonal echoes are progressively occluded by the front facets.
    # Keep legible descenders apart from the caption track at the bottom.
    space(831,794,1.8-4.5*u+6*v,1-.019*u)
    c.translate(125-102*lag+133*v,57*(1-lag)-19*u)
    if FUI:
        inst.route([(191,713),(248,713),(290,667),(427,667)],f-21,18,aqua,.86,1.7,k,'rotate',5)
        inst.knot(190,713,31,white,z,z,42*v,1)
        inst.baseline(664,734,271,f-31,aqua,z,white,v)
    tex('no more',308,708,64,316,'W',white,31,-43)
    with isolate((1,601,959,377),'milk',.19,.80):
        tex('worries',114,835,160,577,'E',white,40,-41)
    tex('or',754,836,49,92,'W',aqua,47,-47)
    grad(1148,817,308,0x030623,.82*z,161)
    with isolate((697,548,884,566),'milk',.18,.97,0,smooth(f,59,75)):
        tex('fears',899,817,160,399,'E',white,51,-33)
    c.restore()

    grad(1761, 368, 1249, white, 0.32 * v, 1281, True)
    if k:
        slats(E("rise", k), white, 31, False, 0.83)


def coda():
    if n < 857:
        d = E("dolly", f, -2, 69)
        v = E("linger", f, 18, 78)
        anchors = depthstage.coda(sys.modules[__name__])
        x1, y1 = anchors["ex"], anchors["ey"]
        inst.tearline(x1, y1, x1 + 67, y1 + 215, f - 28, 0.69)
        snow(white, 1.21, 1.38 - 0.51 * d - 0.09 * v)
        xx = 1124 + 60 * (1 - d)
        vanish = K("pressure", f, 55, 12)
        tex("私", xx + 1, 284, 83, 79, "J", jet, 0)
        if FUI:
            inst.staff(
                xx + 3, 156, 658, 12, f + 1, ultra, 0.82 * d, vanish, 1, ruby, True
            )
            inst.baseline(xx + 114, 285, 522, f + 2, ultra, d, ruby, vanish, 0)
            inst.orbitfield(
                xx + 232,
                633,
                314,
                38,
                f - 14,
                ultra,
                0.62 * d * (1 - vanish),
                0,
                9,
                tm * 6,
            )
            inst.wing(xx + 582, 433, 67, ultra, v, 1 - vanish, -9 * u, True)
            inst.caustic(
                xx + 280, 667, 395, 32, f - 13, 0.7 * (1 - vanish), ultra, ultra
            )
            inst.route(
                [(xx + 445, 430), (xx + 499, 430), (xx + 534, 466), (xx + 600, 466)],
                f - 6,
                22,
                ultra,
                0.7,
                1.56,
                vanish,
                "hair",
                4,
            )
            inst.thermograph(
                xx + 463,
                924,
                211,
                44,
                f - 20,
                jet,
                0.91 * v * (1 - vanish),
                accent=ultra,
            )
        with isolate((xx - 143, 259, 685, 517), "salt", 0, 0.16, 0, smooth(f, 20, 51)):
            settype.duo(
                "透明",
                xx - 16,
                494,
                224,
                450,
                ultra,
                f,
                8,
                0.089,
                "J",
                1 - 0.89 * smooth(f, 66, 75),
                -1,
                vanish,
            )
        tex("なんだ", xx + 464, 552, 69, 234, "J", jet, 17, 32)
        tex("氷のように", xx + 25, 757, 87, 638, "J", jet, 30, 121)
        if FUI:
            inst.folio(xx + 3, 901, 348, "CLEAR", "13", f - 28, jet, d, ultra)
            inst.ribbon_path(
                [
                    (xx - 45, 838),
                    (xx + 85, 854, xx + 140, 806, xx + 212, 847),
                    (xx + 301, 898, xx + 470, 738, xx + 690, 827),
                ],
                f - 28,
                ultra,
                0.61,
                vanish,
            )
    else:
        c.clear(C(0x030818))
        grad(X, Y, 730, 0x155BBA, 0.67)
        outro = n - 860
        inst.cage(X, Y, 414, outro + 4, aqua, 0.55, -31 + 7 * u)
        orbit(X, Y, 428, 248, -34, white, tm * 13, 0.7)
        inst.roll(X, Y, 416, outro + 3, white, 0.94, 164 + tm * 4, thick=10, span=169)
        image3()
        snow(white, 0.88, 0.412 + 0.0008 * f)
        arcscript(
            "C R Y O G E N I C     *    A B S O L U T E   Z E R O",
            X,
            Y,
            471,
            -59 - 7 * u,
            2.33,
            13,
            aqua,
            0.88,
        )
        metering(X, Y, 472, 116 + 12 * u, white, 0.92)
        inst.stalk(5, 314, 170, 512, outro + 1, white, 0.82, "WING / L", aqua)
        inst.stalk(55, 604, 887, 812, outro + 2, white, 0.85, "WING / R", aqua)
        # A cushion of dark ink opens a small eye of negative space at C.
        grad(933, 492, 188, 0x030818, 0.98, 162)
        grad(913, 492, 162, 0x030818, 0.91, 105)
        with isolate((701, 257, 1238, 452), "milk", 0.27, 0.53, 0, smooth(f, 91, 114)):
            wordmark(1340, 487, 927, white, outro + 4, 1, True)
        inst.wing(1340, 295, 45, white, K("rotate", outro, 0, 19), 1, 0)
        inst.caustic(1340, 789, 523, 73, outro - 5, 0.96)
        artist(1340, 668, 675, white)


def shutter(t, w, aa):
    # Sub-frame geometry integration confined to the rapidly turning glass.
    main = frame(t, w, aa)
    if (
        main is None
        or aa == 1
        or not any(
            a < t < b
            for a, b in [
                (41, 46),
                (47, 54),
                (69, 76),
                (76, 86),
                (114, 121),
                (121, 134),
                (166, 188),
                (325, 335),
                (376, 387),
                (585, 598),
                (655, 684),
                (684, 697),
                (756, 779),
            ]
        )
    ):
        return main
    surf = sk.Surface(w, round(w * 9 / 16))
    layer = surf.getCanvas()
    layer.clear(0)
    blend = sk.Paint(Alphaf=0.50)
    layer.drawImage(main, 0, 0, sk.SamplingOptions(), blend)
    blend.setAlphaf(0.25)
    blend.setBlendMode(sk.BlendMode.kPlus)
    for adjacent in [t - 1, t + 1]:
        # Extrapolate for the final shutter sample. Never blend the first pose of the next shot.
        state = path(adjacent)
        if t + 1 == adjacent and (
            adjacent in (47, 76, 121, 188, 387, 684, 779)
            or where(adjacent)[0] != where(t)[0]
        ):
            state = tuple(2 * z - y for z, y in zip(path(t), path(t - 1)))
        # 162 deg exposure approximation, no ghosted letters.
        x, y, rad, *args = [0.775 * z + 0.225 * u for z, u in zip(path(t), state)]
        im = ice.render(
            w, round(w * 9 / 16), 1, x * w / 1920, y * w / 1920, rad * w / 1920, *args
        )
        layer.drawImage(im, 0, 0, sk.SamplingOptions(), blend)
    return surf.makeImageSnapshot()


def sheen(surf):
    # Low gain diffusion through the bright ice; suppress it for the white paper.
    im = surf.makeImageSnapshot()
    tiny = sk.Surface(320, 180)
    opts = sk.SamplingOptions(sk.FilterMode.kLinear)
    tiny.getCanvas().drawImageRect(im, sk.Rect.MakeWH(320, 180), opts)
    pnt = sk.Paint(
        Alphaf=0.15 if r in (4, 7, 9, 3) else 0.086, BlendMode=sk.BlendMode.kScreen
    )
    gau = sk.Surface(320, 180)
    blur = sk.Paint(ImageFilter=sk.ImageFilters.Blur(2.5, 2, sk.TileMode.kClamp))
    gau.getCanvas().drawImage(tiny.makeImageSnapshot(), 0, 0, opts, blur)
    c.drawImageRect(gau.makeImageSnapshot(), sk.Rect.MakeWH(1920, 1080), opts, pnt)
