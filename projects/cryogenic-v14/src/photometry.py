"""Aperture, flare and lab stock. Control in 1080p units after the three depth planes.
Settings are original tests, not presets or values borrowed from third-party plugins.
"""

from math import pi, cos, sin, sqrt, exp, radians
import skia as sk
import os
import numpy as np
from functools import lru_cache
from motions import echo, norm, level
from camera import smooth
from depthstage import final_rig, water_rig
from movement import pupil, window, iris


ENABLED = os.getenv("CRYO_GLASS", "1") != "0"
STRENGTH = float(os.getenv("CRYO_STOCK", "1"))
KEYS = (
    29,
    35,
    41,
    47,
    75,
    119,
    122,
    154,
    183,
    188,
    275,
    277,
    324,
    327,
    358,
    383,
    387,
    442,
    510,
    513,
    584,
    587,
    681,
    685,
    737,
    774,
    779,
    839,
    865,
)
# [R/B aberration *at 980px*, negative grain in 8 bit code values, veiling glare, diffusion, edge lens blur]
MEDIA = {
    "iris": (1.36, 4.25, 0.73, 0.34, 0.62),
    "pearl": (0.65, 3.15, 0.44, 0.16, 0.34),
    "brine": (1.87, 4.68, 0.89, 0.39, 0.88),
    "dawn": (1.08, 3.88, 0.58, 0.29, 0.68),
    "indigo": (1.74, 4.39, 0.82, 0.35, 0.74),
}


def relay(t):
    return echo(t, KEYS, 1.72, 3.47)


def params(t, name):
    p = relay(t)
    z = 1.0 if ENABLED else 0.0
    if 543 <= t < 575:
        p = 0.0
    if 240 <= t <= 268:
        p = 0.0
    ca, grain, glow, diff, focus = MEDIA[name]
    front = smooth(t, 779, 793) * (1 - smooth(t, 838, 854))
    return dict(
        chrome=ca * (1 + 0.84 * p),
        grain=grain * (1 + 0.15 * p),
        halo=glow * (1 + 0.37 * p),
        diffusion=z * diff * (0.64 + 0.81 * p),
        edge_defocus=z * (0.18 + focus * (0.11 + 0.90 * p)) * (1 - 0.41 * front),
        burst=p,
    )


def spot(g):
    t = g.n
    if t < 29:
        return (486, 272)
    if t < 41:
        return (969, 537)
    if t < 188 or 585 <= t < 779 or t >= 857:
        return g.X, g.Y
    if t < 276:
        x, y, w, *_ = water_rig(g.f)
        return x + 0.494 * w, y + 0.072 * w
    if t < 325:
        return pupil(g.f), 534+iris(g.f)[2]
    if t < 387:
        return (959, 657 if t > 373 else 501)
    if t < 512:
        return (1387 - 55 * g.u, 650)
    if t < 585:
        return (478, 311)
    rig = final_rig(g.f)
    return rig["bx"], rig["by"]


@lru_cache(64)
def pupil_disc(c, sz, orientation):
    # Seven-leaf stop with a rolled rim and a small field tint. Premultiplied optical light.
    w = 196
    s = sk.Surface(w, w)
    o = s.getCanvas()
    o.clear(0)
    o.translate(w / 2, w / 2)
    steps = 7
    th = radians(orientation)
    edge = sk.Path()
    for j in range(steps + 1):
        a = th + 2 * pi * j / steps
        pos = (77 * cos(a), 77 * sin(a))
        if not j:
            edge.moveTo(*pos)
        else:
            b = a - pi / steps
            edge.quadTo(79 * cos(b), 79 * sin(b), *pos)
    edge.close()
    color = lambda a: (a << 24) | c
    tint = sk.GradientShader.MakeRadial(
        (0, 0),
        79,
        [color(119), color(145), color(170), color(222), color(204)],
        [0.0, 0.67, 0.86, 0.945, 1.0],
    )
    o.drawPath(edge, sk.Paint(Shader=tint, AntiAlias=True))
    o.drawPath(
        edge,
        sk.Paint(
            Color=color(180),
            Style=sk.Paint.kStroke_Style,
            StrokeWidth=2.2,
            AntiAlias=True,
        ),
    )
    out = sk.Surface(w, w)
    c2 = out.getCanvas()
    c2.clear(0)
    c2.drawImage(
        s.makeImageSnapshot(),
        0,
        0,
        sk.SamplingOptions(),
        sk.Paint(ImageFilter=sk.ImageFilters.Blur(sz, sz)),
    )
    return out.makeImageSnapshot()


def pupil_sprite(g, x, y, r, alpha, index):
    if alpha < 0.004 or r < 1 or x + r < 0 or y + r < 0 or x - r > 1920 or y - r > 1080:
        return
    colors = (0x98E6FF, 0xFFE8C6, 0x9995FF, 0x72BFFF)
    shape = pupil_disc(
        colors[index % 4], (2.56, 5.24, 8.65)[(index // 4) % 3], (3, 12, 23)[index % 3]
    )
    # Off-axis entrance pupil foreshortens along the radial axis.
    a = (x - 960) / 1220
    b = (y - 540) / 1220
    c = g.c
    c.save()
    c.translate(x, y)
    c.rotate(np.degrees(np.arctan2(b, a)))
    c.scale(1 - 0.54 * min(1, a * a + b * b), 1)
    c.drawImageRect(
        shape,
        sk.Rect.MakeXYWH(-r, -r, 2 * r, 2 * r),
        sk.SamplingOptions(sk.FilterMode.kLinear),
        sk.Paint(Alphaf=norm(alpha), BlendMode=sk.BlendMode.kScreen, AntiAlias=True),
    )
    c.restore()


def ghosts(g):
    if not (g.LENS and g.FX and ENABLED):
        return
    t = g.n
    if t > 839 and t < 864:
        return
    if 276 <= t < 325 and (t < 282 or t > 317):
        return
    x, y = spot(g)
    # Move the ghosts with the light source, never independently across a face or lyric.
    z = relay(t)
    if 240 <= t <= 268 or 543 <= t < 575:
        z = 0
    base = 0.52 if 47 <= t < 121 or 585 <= t < 684 else 1.0
    if 779 <= t < 857:
        base = 0.71
    strength = (0.73 + 0.81 * z + 0.25 * g.HI[t]) * base
    if 235 <= t < 270:
        strength = 0.88
    dx, dy = 960 - x, 540 - y
    if (dx * dx + dy * dy) > 333**2 and t < 780:
        for j, (m, r, a) in enumerate(
            (
                (0.177, 85, 0.21),
                (0.273, 27, 0.46),
                (0.312, 14, 0.37),
                (0.644, 47, 0.18),
                (1.343, 69, 0.16),
                (1.525, 124, 0.145),
                (1.65, 23, 0.21),
            )
        ):
            ox = x + dx * m
            oy = y + dy * m
            if 512 <= t < 585 and 480 < oy < 822:
                continue
            if 387 <= t < 512 and ox < 870:
                continue
            if (t < 188 or (585 <= t < 779)) and (
                (ox > 935 and x < 900) or (ox < 943 and x > 1020)
            ):
                continue
            pupil_sprite(g, ox, oy, r * (0.84 + 0.08 * z), a * 0.88 * strength, j)
    # Foreground point lights pass the gate in 3D. Do not scale them with an O or kick.
    if 276 <= t < 387 or t >= 857 or 47 <= t < 121:
        return
    if 121 <= t < 188 or 585 <= t < 779:
        cluster = 0 if t < 684 else 1
        A = [
            (87, 704, 79),
            (150, 642, 27),
            (211, 692, 13),
            (748, 961, 59),
            (655, 1041, 27),
            (182, 252, 69),
        ]
        if cluster:
            A = [(1920 - u, v, r) for u, v, r in A]
    elif t < 276:
        A = [
            (68, 479, 84),
            (133, 338, 42),
            (99, 389, 23),
            (437, 135, 28),
            (823, 980, 37),
            (680, 1060, 101),
            (1706, 925, 81),
            (1909, 354, 136),
            (1561, 954, 33),
            (1893, 830, 53),
        ]
    elif t < 512:
        A = [
            (1409, 907, 84),
            (1784, 277, 52),
            (1902, 464, 142),
            (1694, 880, 102),
            (1756, 923, 24),
            (1482, 965, 39),
            (47, 792, 57),
        ]
    elif t < 585:
        A = [
            (82, 250, 77),
            (1794, 376, 103),
            (1690, 288, 32),
            (1577, 105, 22),
            (1840, 163, 72),
        ]
    else:
        A = [
            (96, 201, 126),
            (195, 343, 50),
            (93, 388, 19),
            (610, 802, 42),
            (128, 661, 33),
            (143, 839, 115),
            (536, 947, 75),
            (856, 785, 17),
            (896, 842, 93),
            (979, 911, 54),
        ]
    for j, (px, py, r) in enumerate(A):
        z = 0.79 + 0.29 * sin(t * 0.045 + j * 2.4)
        px += cos(j * 1.331 + t * 0.023) * 62
        py += sin(t * 0.038 + 2.79 * j) * 48
        if 779 <= t < 857:
            px -= (t - 779) * 1.67
        opacity = (
            0.09 + 0.14 * (j % 3 > 0) + 0.063 * cos(j * 0.45 + t * 0.123)
        ) * strength
        pupil_sprite(g, px, py, r * z, opacity, j + 4)
    # Anamorphic spill only when light is exposed. Three wavelengths share a common horizontal axis.
    if 188 <= t < 276 or 387 <= t < 512 or 779 <= t < 857:
        pos = echo(t, (188, 206, 231, 271, 389, 442, 466, 491, 779, 823, 833), 2.4, 5)
        if pos > 0.02:
            for i, hue in enumerate([0x2589FF, 0xE0FDFF, 0xFF9C77]):
                g.grad(
                    x - 13 + i * 13,
                    y + 1.1 * i,
                    271 + 179 * pos,
                    hue,
                    (0.053 + 0.094 * pos) * pos,
                    1.74 + 5 * (i == 0),
                    True,
                )
