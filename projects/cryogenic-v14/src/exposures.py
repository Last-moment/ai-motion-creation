"""Single-frame transition cels. Each stage addresses an area of the exposed film,
not an effect added globally to the entire frame. Listed indices use the internal source clock. Subtract 26 for V14.
"""

import math
import cv2 as cv
import numpy as np
from movement import shutter_left, window
from flash import path_ink, box, band, smooth, sat, seg

PI = math.pi
# absolute source frames, last dimension is always an exclusive out
CUES = {
    75: ("折翼", "fold", 0.81, "Fold / projection"),

    188: ("水面底片", "bath", 0.96, "Cut"),
    276: ("显像断层", "column", 0.85, "Clamp"),

    442: ("鞋底的反写", "mirror", 0.82, "Mirror"),
    511: ("瞳孔暗房", "slot", 0.87, "Film + Edge"),
    585: ("字腔消光楔", "gate", 0.83, "Shards"),
    683: ("离心破茧", "plates", 0.88, "Disc + Negative"),
    778: ("蝶粉泪光", "facet", 0.93, "Fold + Veil"),
}


# Original design. Same random field for each deterministic probe.
def strike(src, g, matte_only=False, strength=1):
    t = g.n
    if t not in CUES:
        return np.zeros(src.shape[:2], np.uint8) if matte_only else src
    _, style, amp, _ = CUES[t]
    rng = np.random.default_rng(27 + t)
    h, w = src.shape[:2]
    r = w / 1920
    yi, xi = np.ogrid[:h, :w]
    x = xi.astype(np.float32) / r
    y = yi.astype(np.float32) / r
    sh = (h, w)

    def X(x):
        return np.broadcast_to(x, sh).astype(np.float32, copy=False)

    def sample(u, v):
        return cv.remap(
            src, X(u) * r, X(v) * r, cv.INTER_LINEAR, borderMode=cv.BORDER_REFLECT_101
        )[:, :, :3]

    def luma(a):
        return cv.cvtColor(a, cv.COLOR_BGR2GRAY).astype(np.float32) / 255.0

    def ink(sampled, color, inverse=0):
        L = luma(sampled)
        return path_ink(sat(L * (1 - inverse) + (1 - L) * inverse), color)

    def ring(d, rr, weight):
        return box(d - rr, weight * 0.5, 1.0)

    def around(x, y):
        return np.sqrt(x * x + y * y), np.arctan2(y, x)

    def reticule(d, a, R, N):
        on = box(((a * N / (2 * PI) + 0.5) % 1) - 0.5, 0.053, 0.01)
        return np.maximum(ring(d, R, 2.85), on * band(d, R - 21, R - 5))

    def mix(q, a, b):
        return a + (b - a) * q[:, :, None]

    def co(c):
        return np.array(c[::-1], np.float32)

    def light(a, c, v):
        return mix(sat(v), a, co(c))

    mask = 0
    if style == "fold":
        # Six sectors, pivot of the same 3D butterfly. The line-up of four kanji survives.
        dx = x - g.X
        dy = y - g.Y
        d, an = around(dx, dy)
        alpha = abs(((an + 0.405) % (PI / 3)) - PI / 6) - 1.57
        col = sample(g.X + 0.77 * d * np.cos(alpha), g.Y + 0.77 * d * np.sin(alpha))
        c = ink(col, "ink", 0.12)
        rim = reticule(d, an, 347, 64)
        keep = 1 - box(y - 528, 167) * smooth(abs(x - 960), 292, 348)
        mask = (
            sat(
                band(d, 104, 344, 0.9)
                * (0.93 - 0.47 * box(np.cos(an * 3), 0.25, 0.015))
                + rim
            )
            * keep
        )
        c = light(c, (236, 247, 255), rim)
    elif style == "comb":
        # Pull phase-coloured fragments of HOPES into combs behind the moving blade.
        a = math.radians(11)
        edge = -(shutter_left(t)[0]) / math.cos(a) + (y - 540) * math.tan(a) + 1285
        dx = edge - x
        line = dx % 27
        banding = box(line - 6.4, 4.3, 1)
        ar = np.floor((y - 316) / 16)
        pos = 655 + 46 * np.sin(ar * 0.933) + 120 * np.cos(ar * 0.17)
        q = sample(pos + (line > 17) * 52, y)
        zone = band(dx, 12, 386) * band(y, 131, 936)
        window1 = band(y, 149, 388) * band(dx, 33, 319)
        window2 = band(y, 452, 841) * band(dx, 10, 489)
        test = band(y, 513, 771) * band(dx, 94, 128)
        mask = sat(
            (0.14 + 0.77 * banding) * zone
            + 0.73 * test
            + 0.78 * box(dx - 8, 1.45)
            + 0.88 * box((y % 55) - 22, 1.9) * band(dx, 12, 98)
        )
        c = ink(q, "aqua", 0.11)
        c = light(c, (8, 26, 87), window1 * 0.61)
        c = light(c, (124, 237, 255), test * 0.43)
        c = light(c, (238, 35, 70), box(dx - 36, 1.8) * window2)
    elif style == "portal":
        # One square aperture inserted into an expanding orrery. No interference with right-hand type.
        X0, Y0 = g.X, g.Y
        dx = x - X0
        dy = y - Y0
        d, ang = around(dx, dy)
        sq = np.maximum(abs(dx), abs(dy))
        sector = np.floor((ang + PI) * 56 / PI).astype("int32")
        idx = np.clip(sector, 0, 111)
        L = rng.uniform(91, 431, 112).astype(np.float32)[idx]
        comb = box((ang * 56 / PI + 0.5) % 1 - 0.5, 0.074, 0.035)
        ray = comb * band(d, 47, L, 1)
        frame = ring(sq, 281, 4) + ring(sq, 291, 1.61)
        mask = sat(
            box(sq, 274) * (0.77 + 0.23 * ray)
            + ray * 0.89
            + frame
            + reticule(d, ang, 235, 121)
        )
        mask *= 1 - smooth(x, 898, 922)
        q = sample(X0 + dy * 0.91, Y0 - dx * 0.91)
        c = ink(q, "ink", 0.93)
        c = light(c, (214, 247, 255), ray + frame)
        c = light(c, (246, 63, 66), box(d - 216, 3) * box(dx, 110))
    elif style == "bath":
        # A contact negative at the incoming water surface. The two rings and
        # the diagonal trace follow the outgoing vault, not a white strobe.
        d,an=around(x-854,y-362)
        drift=np.floor((y+0.17*x)/23)
        vec=9*np.sin(4*drift)*(1+1.7*box(y-414,84))
        q=sample(x+vec,y-0.11*vec)
        lum=luma(q)
        grain=rng.normal(0,.022,sh).astype(np.float32)
        etched=sat((1-lum)*1.24-.08+grain)
        c=path_ink(.08+.84*etched,'ink')
        edge=cv.magnitude(cv.Sobel(lum,cv.CV_32F,1,0),cv.Sobel(lum,cv.CV_32F,0,1))
        corona=reticule(d,an,456,120)+ring(d,421,3)+ring(d,298,1.6)
        c=light(c,(114,248,255),edge*.54+corona)
        c=light(c,(250,51,104),box(y-582+.212*(x-221),2.7)+ring(d,455,1.25))
        # A second overlaid exposure in a narrow crescent.
        mask=sat(.88*box(d,512,7)+.75*band(d,554,589,3)+.21+corona)
    elif style == "column":
        # A finite shutter entering from right exposes one scan column. The sharp edge never enters the eye.
        edge = 812 + window(g.f)
        dx = edge - x
        y0 = y - 534
        col = edge + 34 + 6 * np.sin(y / 5) + 4 * np.cos(y / 2.79)
        raw = sample(col, y)
        c = ink(raw, "aqua", 0.07)
        grid = band(dx, 27, 820) * box(y0, 154)
        mask = grid * (0.61 + 0.18 * np.cos(y / 4)) * smooth(x, 576, 1332) + box(
            dx, 3
        ) * box(y0, 164)
        c = light(c, (253, 245, 228), box(dx, 2.8) * box(y0, 164))
        mask += box(y0 - 109, 2.41) * band(dx, 0, 804)
    elif style == "noise":
        # A single reset line rather than an extra bright frame.
        x0 = x - 963
        y0 = y - 534
        seed = rng.random((42, 288), dtype=np.float32)
        e = cv.resize(seed, (w, h), interpolation=cv.INTER_NEAREST)
        z = abs(x0) * 0.031
        line = box(y0, 1.75, 1.85)
        rail = band(abs(y0), 87, 113)
        ry = rng.random((h, 1), dtype=np.float32)
        mask = sat(
            line
            + (0.35 + 0.49 * e) * rail
            + box(y0, 28) * smooth(ry, 0.70, 0.91) * (0.4 + 0.6 * e)
            + 0.57 * box(abs(x0) - 248, 2) * box(y0, 104)
        )
        c = path_ink(sat(0.17 + 0.47 * e + 0.28 * line + 0.16 * ry), "aqua")
        c = light(c, (252, 242, 230), line)
    elif style == "mirror":
        ret = g.E("linger", t - 387, 8, 117)
        w0 = 1920 * (
            1.015 + 0.92 * (1 - g.E("dolly", t - 387, -2, 110)) + 0.046 * (1 - ret)
        )
        hh = max(1081 - 0.1915 * w0, 719 - 71 * ret)
        ch = max(1920 - 0.31 * w0, 1310 - 48 * ret)
        dx = x - ch
        dy = y - hh
        q = sample(ch - dx + 46 + 7 * np.floor(dy / 18), hh - dy)
        c = ink(q, "aqua", 0.64)
        d, an = around(dx, dy * 4.3)
        mask = sat(
            box(dx, 392)
            * band(dy, 14, 232)
            * (0.18 + 0.72 * box((dy % 39) - 19.5, 9, 1))
            + reticule(d, an, 322, 63) * band(dy, 1, 232)
        )
        c = light(c, (241, 251, 246), ring(d, 322, 3))
    elif style == "slot":
        # Contact print. The narrow horizontal gate anticipates the shape of the next scene.
        dx = abs(x - 960)
        dy = abs(y - 540)

        from depthstage import photo
        import skia as sk

        srcim = photo("blue").toarray(colorType=sk.kBGRA_8888_ColorType)
        q = cv.remap(
            srcim,
            X(1113 + 0.52 * (x - 1122)),
            X(523 + 0.51 * (y - 526)),
            cv.INTER_LINEAR,
        )[:, :, :3]
        l = luma(q)
        half = np.cos((x + y) * 0.65) * np.sin((y - x) * 0.65)
        v = np.clip((l - 0.38) * 1.51 + 0.32 + 0.051 * half, 0, 1)
        c = path_ink(v, "ink")
        px = x - 1122
        py = y - 526
        d, an = around(px, py)
        scan = box((y % 15) - 8, 2)
        rail = box(dy - 180, 26) * box(dx, 582)
        p = box((dx + 9) % 51 - 31, 8.4) * box(dy - 181, 10.5)
        mid = box(dy, 147) * box(dx, 571)
        a = box(dy, 208) * box(dx - 584, 3.7)
        dashes = box((x % 117) - 29, 27) * box(dy - 205, 1.7) * box(dx, 585)
        edge = reticule(d, an, 131, 37) + ring(d, 140, 1.8)
        mask = sat(
            rail * (0.175 + 0.72 * p)
            + a * 0.98
            + mid * (0.88 - 0.26 * scan)
            + box(dy - 145, 1.2) * box(dx, 766)
            + edge
            + dashes
        )
        c = light(c, (151, 223, 255), p * 0.82 + a * 0.85 + edge + dashes)
        c = light(c, (251, 115, 91), box(py, 1.7) * box(dx, 541))
        c = light(
            c, (247, 254, 250), box(px, 2) * box(py, 114) + box(py, 1.8) * box(px, 95)
        )
    elif style == "gate":
        dx = x - g.X
        dy = y - g.Y
        d, an = around(dx, dy)
        z = dx * 0.812 - dy * 0.584
        g1 = (
            box(z, 32)
            + box(z + 82, 16)
            + box(z - 124, 49)
            + 0.71 * box((z % 36) - 18, 3) * box(z, 231)
        )
        mask = sat(g1 * box(d, 464) + reticule(d, an, 315, 88)) * (
            1 - smooth(x, 792, 891)
        )
        c = ink(sample(g.X + dy * 0.75, g.Y - dx * 0.75), "silver", 0.97)
        # One round counter reassigned to the next lens at the same instant.
        iris=band(d,89,131)*seg(an,37,279)+box(z,2.6)*box(d,340)
        mask=sat(mask+.81*iris)
        c = light(c,(0,79,245),sat(box(z+83,17)+.55*iris))
    elif style == "plates":
        dx = x - g.X
        dy = y - g.Y
        d, an = around(dx, dy)
        j = np.floor(d / 44).astype("int32") % 2
        s = 1 - 2 * j.astype("float32")
        q = sample(g.X + dx * 0.893 - s * dy * 0.18, g.Y + dy * 0.893 + s * dx * 0.18)
        c = ink(q, "ink", 0.95)
        mark = reticule(d, an, 415, 128)
        mask = sat(
            0.875 * band(d, 81, 399) * box((d % 44) - 19.5, 15)
            + mark
            + box(d - 289, 4.3)
            + box(dy, 2) * box(dx, 482)
        )
        # Use the next wing's projected angle for a single broken fan.
        from motions import pin
        ex,ey,_=pin(t+1,35)
        theta=math.degrees(math.atan2(ey-g.Y,ex-g.X))
        spokes=band((an-theta+12)%45,6,12)*band(d,223,406)
        mask=sat(mask+.76*spokes)
        mask *= 1 - smooth(x, 1065, 1240)
        c = light(c, (254, 239, 204), mark)
    elif style == "facet":
        # A last memory of the butterfly wing converges on the *future position* of the upturned hand.
        from depthstage import final_rig

        a = final_rig(0)
        px = a["bx"]
        py = a["by"]
        dx = x - px
        dy = y - py
        d, an = around(dx, dy)
        # Re-project the actual wing. Remove the cut's white plate from the colour source.
        import ice, skia as sk

        pr = ice.render(
            w,
            h,
            2,
            px * r,
            py * r,
            286 * r,
            0.12,
            -0.36,
            -0.18,
            t / 30,
            0.245,
            0,
            0.035,
            -1,
            0.75,
        )
        mat = pr.toarray(
            colorType=sk.kBGRA_8888_ColorType,
            alphaType=sk.AlphaType.kUnpremul_AlphaType,
        )
        wing = mat[:, :, 3].astype(np.float32) / 255.0
        q = mat[:, :, :3]
        marks = reticule(d, an, 274, 73)
        faint = ring(d, 316, 2.4) * smooth(abs(dx), 92, 135)
        a2 = abs(((an + 0.18 + PI / 5) % (PI / 2)) - PI / 4)
        petals = (
            box(a2 - 0.17, 0.031, 0.011) * band(d, 226, 374) * box((d % 11) - 5, 3, 1)
        )
        silk = box(dy - 82 * np.sin(dx / 151), 1.8) * box(dx, 594)
        hit = box(d, 95) * box((dx % 11) - 2, 2) * 0.43
        edge = cv.morphologyEx(wing, cv.MORPH_GRADIENT, np.ones((3, 3), np.uint8))
        mask = sat(
            wing
            + marks * 0.61
            + faint * 0.51
            + petals * 0.73
            + silk
            + edge * 0.88
            + hit
        )
        c = path_ink(0.075 + 0.76 * wing * (1 - luma(q)), "ink")
        c = light(c, (225, 37, 91), silk * (1 - wing))
        c = light(c, (155, 220, 255), edge * 0.68)
        sx=x-a['ex']; sy=y-a['ey']
        twinkle=box(np.sqrt(sx*sx+sy*sy),117,26)*np.maximum(box(sx+.157*sy,2.2),box(sy-.157*sx,1.85))
        mask=sat(mask+.76*twinkle)
        c=light(c,(122,190,253),.90*twinkle)
    else:
        raise ValueError(style)
    mask = sat(X(mask) * amp * strength)
    if matte_only:
        return np.round(mask * 255).astype("uint8")
    result = src.copy()
    result[:, :, :3] = np.clip(
        mix(mask, src[:, :, :3].astype(np.float32), c) + 0.5, 0, 255
    ).astype(np.uint8)
    return result
