"""Printing through a shallow depth field. Original plate remains unmodified.
The sharpness mattes are artistic masks in original coordinates, they are not measured depths.
"""

import cv2 as cv, skia as sk, numpy as np
from functools import lru_cache
from motions import travel as K, echo
from score import P

cv.setNumThreads(1)


def ease(x, lo, hi):
    v = np.clip((x - lo) / (hi - lo), 0, 1)
    return v * v * (3 - 2 * v)


def density(a, sz):
    return cv.GaussianBlur(a, (0, 0), sz, borderType=cv.BORDER_REPLICATE)


@lru_cache(6)
def depth(name):
    pix = cv.imread(str(P / f"art/{name}.png")).astype(np.float32)
    h, w = pix.shape[:2]
    y, x = np.ogrid[:h, :w]
    u = x.astype("float32") / w
    v = y.astype("float32") / w

    def focus(x, y, rx, ry):
        return np.exp(-(((u - x) / rx) ** 2 + ((v - y) / ry) ** 2) * 1.6)

    # Eye, butterfly and distant highlight are on distinct focus islands.
    if name == "key":
        zone = np.maximum(
            focus(0.593, 0.253, 0.192, 0.128), focus(0.269, 0.312, 0.134, 0.142)
        )
        lips = focus(0.531, 0.351, 0.115, 0.084)
        zone = np.maximum(zone, lips)
        rim = focus(0.804, 0.162, 0.18, 0.177)
        depth = 1 - ease(zone, 0.025, 0.42)
        temp = (v - 0.24) * 0.81 + 0.28 * rim
        saturation = 0.985
    if name == "fall":
        zone = np.maximum(
            focus(0.675, 0.190, 0.20, 0.151), focus(0.523, 0.254, 0.173, 0.223)
        )
        zone = np.maximum(zone, focus(0.534, 0.089, 0.074, 0.102))
        depth = 1 - ease(zone, 0.026, 0.32)
        temp = 0.51 - v * 1.77 - 0.36 * focus(0.18, 0.137, 0.42, 0.276)
        saturation = 0.95
    if name == "lake":
        zone = focus(0.689, 0.277, 0.106, 0.205)
        depth = (1 - ease(zone, 0.018, 0.41)) * (
            0.31 + 0.69 * ease(abs(v - 0.359), 0.035, 0.114)
        )
        temp = 0.54 - 0.86 * ease(v, 0.183, 0.44)
        saturation = 0.97
    if name == "breath":
        zone = np.maximum(
            focus(0.28, 0.256, 0.238, 0.119), focus(0.388, 0.34, 0.099, 0.113)
        )
        depth = 1 - ease(zone, 0.03, 0.41)
        temp = 0.48 - 0.37 * u - 0.38 * v
        saturation = 0.94
    tiny = density(pix, 0.82)
    bokeh = density(pix, 2.86)
    y = cv.cvtColor(pix, cv.COLOR_BGR2GRAY)
    light = (ease(y, 173, 248) ** 2)[:, :, None]
    # Diffuse a duplicate highlight branch only. The complementary mask retains local separation.
    cloud = density(light * pix, 10)
    edge = np.clip((pix - tiny) * 0.385, -6.75, 6.75)
    crisp = pix + edge * (1 - depth[:, :, None] * 0.43)
    tint = np.array([9.1, 1.2, -7.8], np.float32)
    mix = (0.38 + ease(y, 26, 116) * 0.62) * (1 - ease(y, 183, 256) * 0.63)
    crisp = crisp + (mix * temp)[:, :, None] * tint
    crisp += (1.0 - saturation) * (y[:, :, None] - pix)
    radius = (0.056 + 0.31 * depth)[:, :, None]
    base = (
        crisp
        + (tiny - crisp) * radius
        + cloud * (0.034 + depth * 0.081)[:, :, None] * (1 - crisp / 255)
    )
    # A brighter foreground shoulder and violet shadow form the outer defocus pass.
    zoned = (0.065 + depth * 0.885)[:, :, None]
    b2 = 0.77 * bokeh + 0.23 * density(pix, 6.17)
    focus = base + (b2 - base) * zoned
    focus += cloud * ((0.21 + depth * 0.19)[:, :, None]) * (1 - focus / 255)

    def image(bgr):
        dat = cv.cvtColor(np.clip(bgr + 0.5, 0, 255).astype("uint8"), cv.COLOR_BGR2BGRA)
        return sk.Image.fromarray(
            dat, colorType=sk.kBGRA_8888_ColorType, alphaType=sk.kOpaque_AlphaType
        )

    return image(base), image(focus)


def pull(g, key):
    """Time support from individual shot clocks. Re-focus is never keyed to a frame-rate guess."""
    n = g.n
    if n < 29:
        return 0.09 + 0.66 * (1 - K("matrix", n, 3, 21)) + 0.22 * K("return", n, 21, 9)
    if n < 41:
        return 0.32 * (1 - K("rotate", n, 29 if n < 35 else 35, 4))
    if n < 121:
        return 0.13 + 0.54 * (1 - K("matrix", n, 77, 18))
    if n < 188:
        return 0.13 + 0.39 * echo(n, (121, 156, 174), 2.0, 6.0)
    if n < 276:
        return (
            0.14 + 0.64 * (1 - K("rotate", n, 188, 31)) + 0.37 * K("return", n, 253, 23)
        )
    if n < 325:
        return 0.13 + 0.29 * echo(n, (276, 305, 314), 3.1, 5.2)
    if n < 387:
        return 0.12 + 0.79 * K("pressure", n, 368, 18)
    if n < 512:
        return (
            0.086
            + 0.43 * (1 - K("rotate", n, 387, 29))
            + 0.56 * K("pressure", n, 480, 31)
        )
    if n < 585:
        return (
            0.14
            + 0.38 * (1 - K("matrix", n, 512, 16))
            + 0.67 * K("pressure", n, 545, 23)
        )
    if n < 684:
        return 0.16 + 0.52 * echo(n, (585, 598, 679), 3.1, 6.0)
    if n < 857:
        return (
            0.16 + 0.52 * (1 - K("rotate", n, 779, 27)) + 0.35 * K("return", n, 837, 20)
        )
    return 0.1


def glass(g, im, alpha):
    """A second, weakly scaled ghost of bright fragments. Premultiplied source and a clipped additive pass.
    The ratio is derived from the ice focus distance, never applied to glyph shapes.
    """
    if im is None or not g.FX:
        return
    t = g.n
    if t < 41 or t in range(188, 325) or t in range(387, 585):
        return
    # At most two copies on glass. Peak shift 1.29%, neutral at the projected glass pole.
    hit = echo(
        t,
        (
            41,
            63,
            66,
            78,
            94,
            120,
            136,
            156,
            184,
            325,
            343,
            358,
            377,
            585,
            598,
            648,
            681,
            697,
            737,
            764,
            870,
        ),
        1.3,
        4.07,
    )
    if t >= 857:
        hit *= 0.48
    if 325 <= g.n < 387:
        hit *= 0.42
    if hit < 0.045:
        return
    x, y = g.X * g.ratio, g.Y * g.ratio
    c = g.c
    for s, coeff in ((-1, (1.0, 0.49, 0.31)), (1, (0.31, 0.86, 1.0))):
        v = 1 + s * (0.0043 + 0.0086 * hit)
        color = sk.ColorFilters.Matrix(
            [
                coeff[0],
                0,
                0,
                0,
                0,
                0,
                coeff[1],
                0,
                0,
                0,
                0,
                0,
                coeff[2],
                0,
                0,
                0,
                0,
                0,
                1,
                0,
            ]
        )
        p = sk.Paint(
            Alphaf=hit * 0.132 * alpha,
            ColorFilter=color,
            BlendMode=sk.BlendMode.kScreen,
        )
        c.save()
        c.translate(x, y)
        c.scale(v, v)
        c.translate(-x, -y)
        c.drawImage(im, 0, 0, sk.SamplingOptions(sk.FilterMode.kLinear), p)
        c.restore()
