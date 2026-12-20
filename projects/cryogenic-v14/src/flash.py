"""Single-exposure opticals. Internal frame 0 is song 67 s. Playback starts at internal frame 26.
The masks, lenses and palette are original and are independent of a host application.
"""

import numpy as np
import cv2 as cv
import math, movement
from motions import pin

# ix -> display name, procedure, theoretical maximum effect strength, effect group
EVENTS = {
    44: ("蝶翼显影", "foil", 0.75, "Cut"),
    121: ("刀口分光", "star", 0.92, "Cut"),
    324: ("瞳孔退磁", "strip", 0.81, "Cut"),
    386: ("虹膜开缝", "slit", 0.85, "Cut"),
}

INKS = {
    "ink": [
        (5, 14, 42),
        (19, 51, 177),
        (34, 98, 242),
        (163, 231, 255),
        (250, 246, 228),
    ],
    "silver": [
        (6, 10, 28),
        (32, 35, 57),
        (70, 89, 121),
        (205, 222, 227),
        (252, 248, 237),
    ],
    "copper": [
        (14, 11, 32),
        (27, 20, 85),
        (140, 42, 74),
        (255, 122, 69),
        (255, 241, 186),
    ],
    "aqua": [(2, 8, 25), (9, 39, 111), (25, 95, 157), (78, 226, 235), (242, 250, 250)],
    "violet": [
        (11, 7, 29),
        (34, 17, 111),
        (79, 64, 205),
        (227, 193, 255),
        (255, 247, 226),
    ],
}


def sat(x):
    return np.clip(x, 0.0, 1.0)


def smooth(x, low, high):
    d = sat((x - low) / (high - low))
    return d * d * (3 - 2 * d)


def box(x, b, soft=1.2):
    return smooth(b - np.abs(x), -soft, soft)


def band(d, l, h, s=1.12):
    return smooth(d, l - s, l + s) * smooth(-d, -h - s, -h + s)


def ring(d, r, sz):
    return box(d - r, sz)


def seg(th, start, length):
    return band((th - start) % 360.0, 0, length, 0.17)


def path_ink(gray, name):
    p = INKS[name]
    lut = np.array(
        [
            np.interp(np.linspace(0, 1, 256), [0.0, 0.24, 0.45, 0.77, 1], col)
            for col in zip(*p)
        ],
        np.float32,
    )[::-1].T
    return lut[(sat(gray) * 255.0 + 0.5).astype("uint8")]


def offset(im, x, y=0):
    return cv.warpAffine(
        im,
        np.array([[1.0, 0, x], [0, 1.0, y]], np.float32),
        (im.shape[1], im.shape[0]),
        flags=cv.INTER_LINEAR,
        borderMode=cv.BORDER_REFLECT,
    )


def spectral(im, p, scale):
    # Independent spectral prism plates separate around an optical pole.
    c = (p[0], p[1])
    size = (im.shape[1], im.shape[0])
    z = im.copy()
    for ch, s in [(2, 1), (0, -1)]:
        m = cv.getRotationMatrix2D(c, 0, 1 + s * scale)
        z[:, :, ch] = cv.warpAffine(im[:, :, ch], m, size, borderMode=cv.BORDER_REFLECT)
    return z


def star_blur(im, p, amount, k=7):
    buf = np.zeros_like(im, np.float32)
    weights = 0
    for i in range(k):
        frac = i / (k - 1)
        m = cv.getRotationMatrix2D((p[0], p[1]), 0, 1 + amount * frac)
        w = 1 - frac * 0.77
        buf += (
            cv.warpAffine(
                im, m, (im.shape[1], im.shape[0]), borderMode=cv.BORDER_REFLECT
            )
            * w
        )
        weights += w
    return buf / weights


def origin(g, key):
    x = g.X
    y = g.Y
    if key == "foil":
        return 960, 541, 529, 528
    if key == "star":
        return x, y, 630, 570
    if key == "isobar":
        d = g.E("dolly", g.f, -2, 68)
        return 975, 931 - 160 * d + 169 * g.u, 641, 206
    if key in ["strip", "scan"]:
        return movement.pupil(g.f), 534, 1050, 209
    if key == "step" or key == "eclipse" or key == "echo":
        return (
            986 - 59 * g.E("slide", g.f, 0, 58),
            479 + 35 * g.E("slide", g.f, 0, 59),
            861,
            457,
        )
    if key == "slit":
        return 960, 681, 961, 174
    if key == "mirror":
        t = g.n - 387
        ret = g.E("linger", t, 8, 117)
        w = 1920 * (1.015 + 0.92 * (1 - g.E("dolly", t, -2, 110)) + 0.046 * (1 - ret))
        return (
            max(1920 - 0.31 * w, 1310 - 48 * ret),
            max(1081 - 0.1915 * w, 719 - 71 * ret),
            523,
            262,
        )
    if key == "counter":
        return 824, 698, 806, 306
    if key in ["blade", "screen"]:
        return x, y, 600, 569
    if key in ["fracture", "exit"]:
        return x, y, 692, 555
    if key == "tear":
        from depthstage import final_rig

        q = final_rig(g.f)
        return q["ex"], q["ey"], 294, 298
    raise ValueError(key)


def press(plane, g, matte_only=False, strength=1):
    """Choose an explicit one-frame print. No temporal accumulation across edits."""
    if g.n in exposures.CUES:
        return exposures.strike(plane, g, matte_only, strength)
    if g.n not in EVENTS:
        return plane
    name, key, amp, group = EVENTS[g.n]
    amp *= strength
    h, w = plane.shape[:2]
    ratio = w / 1920.0
    cx, cy, rx, ry = origin(g, key)
    x0 = max(0, round((cx - rx) * ratio))
    y0 = max(0, round((cy - ry) * ratio))
    x1 = min(w, round((cx + rx) * ratio))
    y1 = min(h, round((cy + ry) * ratio))
    pole = (cx * ratio - x0, cy * ratio - y0)
    # Values in flat display pixels. Use point samplers only for intentional exposure screens.
    y, x = np.ogrid[y0:y1, x0:x1]
    x = x.astype(np.float32) / ratio - cx
    y = y.astype(np.float32) / ratio - cy
    d = np.sqrt(x * x + y * y)
    th = np.arctan2(y, x) * (180 / np.pi)
    base = plane[y0:y1, x0:x1, :3].copy()
    luma = cv.cvtColor(base, cv.COLOR_BGR2GRAY).astype(np.float32) / 255.0
    tiny = cv.GaussianBlur(luma, (0, 0), 0.91 * ratio)
    broad = cv.GaussianBlur(luma, (0, 0), 3.45 * ratio)

    dark = np.interp(
        tiny, [0, 98 / 255, 154 / 255, 1], [0, 48 / 255, 211 / 255, 1]
    ).astype("float32")
    edge = sat(np.abs(tiny - broad) * 6.45 + np.abs(luma - tiny) * 2.88)
    val = sat(dark * 0.71 + luma * 0.29)
    reverse = 1 - sat(val + edge * 0.44)
    # Mechanical dot screen with a slanted plate. Vary ink coverage, never random seeds.
    hatch = (
        np.cos((x * 0.82 + y * 0.572) * 0.908) + np.cos((x * 0.572 - y * 0.82) * 0.908)
    ) * 0.25 + 0.5
    dots = smooth(reverse * 0.91 + 0.12 - hatch, -0.07, 0.07)
    bright = 1 - edge * 0.74
    expose = sat(reverse * 0.79 + dots * 0.21)
    primary = "silver"
    chromatic = 0.0036
    ink = expose
    blur = 0
    shift = 0
    pinlight = None
    colors = None
    trace = None
    if key == "foil":
        wing = np.zeros_like(d, np.uint8)
        for j in (5, 35):
            ex, ey = pin(g.n, j)[:2]
            sign = 1 if ex > cx else -1
            pts = [
                (cx + sign * 6, cy - 9),
                (ex, ey),
                (cx + sign * 333, cy + 43),
                (cx + sign * 135, cy + 236),
                (cx + sign * 7, cy + 51),
            ]
            pts = np.array(
                [
                    (int(round((ix * ratio) - x0)), int(round((iy * ratio) - y0)))
                    for ix, iy in pts
                ],
                np.int32,
            )
            cv.fillConvexPoly(wing, pts, 1, lineType=cv.LINE_8)
        wmask = wing.astype("float32")
        wmask *= smooth(val + 0.28 * edge, 0.16, 0.36) * 0.84 + 0.16
        # Paper wings and an indigo dial. Preserve the original light field through four gaps.
        foil = band(d, 74, 353) * (0.98 - 0.67 * wmask)
        short = band(d, 372, 411) * np.maximum(seg(th, 192, 91), seg(th, 10, 66))
        angle = np.radians(th)
        ticks = (
            band(d, 412, 446)
            * smooth(np.cos(56 * angle), -0.03, 0.21)
            * seg(th, 83, 103)
        )
        mask = np.maximum.reduce([foil, short, ring(d, 465, 2.4), wmask * 0.97, ticks])
        ink = sat(
            (1 - wmask) * expose
            + wmask * (0.13 + dark * 0.75 - dots * 0.21 + edge * 0.36)
        )
        colors = path_ink(ink, "ink")
        colors = (
            colors * (1 - wmask[:, :, None])
            + path_ink(ink, "copper") * wmask[:, :, None]
        )
        chromatic = 0.0055
        mask *= 1.0 - box(y, 131) * smooth(np.abs(x), 351, 387)
        pinlight = band(d, 34, 444) * box(x - y * 0.087, 2.85)
    elif key == "star":
        sh = y + 0.61 * x
        # Long cuts leave the word BROKEN legible. The same 3-D centre is used by all 6 blades.
        blade = np.maximum.reduce(
            [
                seg(th, 126, 17),
                seg(th, 151, 5),
                seg(th, -58, 19),
                seg(th, -23, 13),
                seg(th, 46, 7),
                seg(th, -126, 3.4),
            ]
        )
        cadence = band(d, 218, 379) * seg(th, 172, 123) * box((d % 23) - 10, 7)
        mask = np.maximum.reduce(
            [
                band(d, 56, 541, 9) * blade,
                box(sh, 22) * box(x, 442),
                ring(d, 225, 7.75),
                cadence * 0.64,
                box(d, 212) * 0.22,
            ]
        )
        ink = sat(expose - 0.32 * edge)
        # Outgoing HOPES comb and six blades share a single exposure.
        comb=band(-x-y*.185,245,427)*box(y,335)*box(((x+.185*y)%26)-6,3.9)
        mask=sat(mask+.49*comb)
        mask *= 1.0 - smooth(x, 343, 473)
        blur = 0.12
        chromatic = 0.011
        pinlight = box(sh + 2.62, 2.47) * box(x, 478)
    elif key == "isobar":
        dx = x * 0.998 - y * 0.064
        dy = x * 0.064 + y * 0.998
        p = np.sqrt(dx**2 + (dy * 5.9) ** 2)
        mask = np.maximum.reduce(
            [
                band(p, 303, 498) * seg(th, -178, 173) * 0.91,
                band(p, 195, 551) * box((p % 27) - 14, 4.1),
                box(dy, 3.5) * box(dx, 491),
            ]
        )
        ink = sat(1 - (val * 0.73 + edge * 0.71) + dots * 0.13)
        primary = "aqua"
        chromatic = 0.0083
        pinlight = box(p - 524, 5.1)
    elif key == "strip":
        # Collapse the strip, two raster textures and the reset rail at the last eye sample.
        clip = box(y, 154)
        shutters = np.maximum.reduce(
            [
                box(x, 194),
                box(x - 411, 58),
                box(x + 433, 61),
                box(x - 598, 17),
                box(x + 613, 17),
            ]
        )
        cut = box(x + 162, 9) + box(x - 162, 9)
        mask = clip * shutters * (1 - cut) * (0.63 + 0.37 * band(d, 71, 950))
        rail=box(y,1.75)*box(x,617)
        scan=box((y%17)-8,3.7)*band(d,178,657)*box(y,149)
        outside=band(abs(y),87,113)*box((x%27)-6,5.1)*box(x,650)
        mask=sat(mask+.47*scan+.29*outside+rail)
        ink = sat(0.06 + 0.90 * expose + 0.46 * edge)
        colors = path_ink(ink, "silver")
        lamp = box(d, 166) * 0.91
        colors = (
            colors * (1 - lamp[:, :, None])
            + path_ink(1 - val, "copper") * lamp[:, :, None]
        )
        pinlight = box(y, 2.3) * box(x, 752)
        chromatic = 0.0097
    elif key == "scan":
        lamina = box(y, 184) * box(x, 824)
        steps = box((y % 17) - 8, 4.2) * lamina
        mask = np.maximum(
            steps * band(d, 104, 671) * box(y, 163),
            box((x % 19) - 9, 2.03) * box(d, 106),
        )
        ink = sat(0.24 + dark * 0.55 - 0.77 * edge)
        primary = "aqua"
        shift = 18
        chromatic = 0.011
    elif key == "step":
        mask = box((y % 55) - 27, 8.7) * box(y, 132) * band(np.abs(x), 161, 801) * 0.88
        mask *= 1.0 - 0.74 * box(y + 141, 55) * box(x + 557, 335)
        mask *= 1.0 - 0.73 * box(y - 151, 74) * box(x - 522, 331)
        mask = np.maximum(mask, band(d, 177, 282) * seg(th, -156, 123))
        ink = sat(reverse * 0.54 + 0.78 * edge)
        primary = "ink"
        shift = 44
        chromatic = 0.0094
    elif key == "eclipse":
        # Aperture and three delayed clock hands, negative iris and a scored ring.
        fan = seg(th, -78, 88) * band(d, 249, 348)
        mask = np.maximum.reduce(
            [
                box(d, 189),
                band(d, 207, 231),
                ring(d, 250, 2.31),
                fan,
                band(d, 253, 350) * seg(th, 112, 76) * box((d % 19) - 9, 5.6),
                ring(d, 357, 2.4),
                box(y, 10) * box(x, 799) * 0.74,
            ]
        )
        colors = path_ink(expose, "silver")
        mask *= (1.0 - 0.91 * box(x - 513, 341, 15) * box(y - 159, 99, 15)) * (
            1.0 - 0.94 * box(x + 526, 293, 14) * box(y + 193, 92, 15)
        )
        mask *= 1 - smooth(y, 282, 321)
        tone = box(d, 192)
        colors = (
            colors * (1 - tone[:, :, None])
            + path_ink(sat(0.14 + expose * 0.88 + edge * 0.43), "copper")
            * tone[:, :, None]
        )
        pinlight = box(y + 0.58 * x, 2.45) * box(d, 359)
        chromatic = 0.0111
        blur = 0.092
    elif key == "echo":
        mask = band(d, 185, 307) * box((x % 14) - 7, 3.83)
        mask = np.maximum(mask, box(y, 58) * box((y % 17) - 8, 3) * box(x, 818))
        mask *= 1.0 - smooth(np.abs(x), 169, 224) * smooth(np.abs(y), 69, 103)
        ink = sat(dark * 0.36 + 0.81 * edge)
        primary = "violet"
        shift = 22
        chromatic = 0.015
    elif key == "slit":
        ribbon = box(y, 27) * box((x % 103) - 52, 42) * box(x, 503, 208)
        mask = np.maximum.reduce(
            [
                ribbon,
                box(y, 3.75) * box(x, 964),
                box(y + 0.05 * x, 9) * box(x, 600),
                box(y - 0.05 * x, 7) * box(x, 432),
            ]
        )
        disc=np.sqrt(x*x+(y+105)**2)
        crown=band(disc,72,107)*box((x%13)-6,3.2)+ring(disc,112,2.5)
        mask=sat(mask+.62*crown*box(y,152))
        ink = sat(0.16 + reverse * 0.65 - 0.95 * edge)
        primary = "aqua"
        blur = 0.17
        chromatic = 0.021
        pinlight = box(y, 2.3)
    elif key == "mirror":
        dx = x + y * 0.18
        dy = y * 0.992 - x * 0.006
        depth = np.sqrt(dx**2 + (4.11 * dy) ** 2)
        crop = box(dx, 401) * band(dy, 5, 152)
        mask = crop * box((dy % 15) - 7, 4.55) * box(depth, 486)
        mask = np.maximum(
            mask, ring(depth, 468, 6.52) * box(dx, 433) * smooth(y, -13, 16)
        )
        shift = 11
        blur = 0.08
        ink = sat(0.83 - val * 0.66 + edge * 0.72)
        primary = "aqua"
        pinlight = box(y - 5, 6) * box(x, 479)
    elif key == "counter":
        # The custom O is the physical aperture. A borrowed part of the flare passes into the stem.
        theta = np.radians(19)
        s = x * np.sin(theta) + y * np.cos(theta)
        z = np.sqrt(x * x * 0.87 + y * y)
        mask = np.maximum.reduce(
            [
                box(z, 83) * 0.85,
                band(z, 89, 131) * seg(th, 37, 279),
                box(s, 8) * box(x, 719),
                band(z, 127, 274) * box(s, 45) * box(((x + 84) % 23) - 12, 6),
            ]
        )
        mask = np.maximum(mask, ring(z, 149, 1.77) * 0.91)
        ink = sat(0.32 + 0.67 * expose - 0.46 * edge)
        primary = "ink"
        chromatic = 0.024
        pinlight = box(s, 1.77) * box(x, 721)
    elif key == "blade":
        s = 0.85 * x - 0.53 * y
        mask = np.maximum.reduce(
            [
                box(s, 26) + box(s + 99, 13) + box(s - 117, 37),
                box((s % 45) - 24, 4.8) * box(s, 235),
                ring(d, 272, 7.3),
            ]
        ) * box(d, 423)
        ink = sat(0.97 * reverse + 0.13 * dots - 0.44 * edge)
        blur = 0.16
        primary = "ink"
        chromatic = 0.013
        pinlight = box(s - 55, 3.56) * box(d, 511)
    elif key == "screen":
        mask = box(d, 338) * box((y % 37) - 19, 8.35)
        mask = np.maximum.reduce(
            [
                mask,
                band(d, 234, 392) * seg(th, 199, 64) * 0.91,
                box(d, 141) * 0.61,
                ring(d, 364, 3.94),
            ]
        )
        ink = sat(0.14 + 0.38 * dots + 0.49 * reverse - 0.51 * edge)
        primary = "silver"
        shift = 8
        chromatic = 0.009
        pinlight = box(x + 3, 3.1) * box(d, 388)
    elif key in ["fracture", "exit"]:
        idx = 35 if key == "fracture" else 5
        rx0, ry0, _ = pin(g.n, idx)
        theta = math.degrees(math.atan2(ry0 - cy, rx0 - cx))
        fade = (1 - smooth(d, 439, 524)) * smooth(x, -401, -314)
        ray = seg(th, theta - 20, 28)
        a0 = (th + 12 - theta) % 45
        spokes = band(a0, 6, 13, 0.33)
        if key == "fracture":
            mask = fade * np.maximum.reduce(
                [
                    ray,
                    spokes,
                    band(d, 204, 265) * box((x % 21) - 9, 6),
                    ring(d, 357, 4.1),
                ]
            )
            ink = sat(0.84 * reverse - 0.31 * edge + 0.17 * dots)
            primary = "silver"
            blur = 0.18
            chromatic = 0.018
            pinlight = seg(th, theta, 2) * box(d, 493)
        else:
            mask = fade * np.maximum.reduce(
                [
                    band(a0, 17, 22, 0.25),
                    ray * box((y % 13) - 6, 3),
                    band(d, 140, 288) * box((x % 24) - 11, 5.0),
                ]
            )
            ink = sat(0.22 + 0.66 * val + edge - 0.23 * dots)
            primary = "violet"
            blur = 0.15
            chromatic = 0.021
    elif key == "tear":
        # A pale prismatic cross, no negative on skin.
        sx = x * 0.987 + y * 0.157
        sy = -x * 0.157 + y * 0.987
        z = box(d, 146, 61)
        mask = z * np.maximum(box(sx, 2.11), box(sy, 3.09))
        mask = np.maximum(mask, box(d, 27, 15) * 0.45)
        chromatic = 0.031
        ink = sat(0.53 + luma * 0.44 + edge)
        primary = "aqua"
        pinlight = z * box(sy, 1.77)
    if colors is None:
        colors = path_ink(ink, primary)
    if shift:
        # Integer plate misregistration in the drawn rows only.
        delta = np.where(np.floor(y / 12) % 2 == 0, shift, -shift)
        cols = (np.arange(x1 - x0).reshape(1, -1) + delta * ratio).astype("float32")
        rows = np.broadcast_to(
            np.arange(y1 - y0).reshape(-1, 1).astype("float32"), cols.shape
        )
        colors = cv.remap(
            colors, cols, rows, cv.INTER_LINEAR, borderMode=cv.BORDER_REFLECT
        )
    if blur:
        colors = 0.63 * colors + 0.37 * star_blur(colors, pole, blur)
    colors = spectral(colors, pole, chromatic)
    if pinlight is not None:
        lamp = pinlight[:, :, None]
        glow = np.array([185, 220, 255], np.float32)
        if key in ["slit", "mirror", "tear"]:
            glow = np.array([255, 247, 237], np.float32)
        colors = colors * (1 - lamp) + glow * lamp
        mask = np.maximum(mask, pinlight)
    mask = sat(mask * amp)
    if matte_only:
        temp = np.zeros((h, w), np.uint8)
        temp[y0:y1, x0:x1] = (mask * 255 + 0.5).astype(np.uint8)
        return temp
    m = mask[:, :, None]
    final = plane.copy()
    final[y0:y1, x0:x1, :3] = np.clip((1 - m) * base + m * colors + 0.5, 0, 255).astype(
        np.uint8
    )
    return final


import exposures

EVENTS.update(exposures.CUES)
EVENTS = dict(sorted(EVENTS.items()))
