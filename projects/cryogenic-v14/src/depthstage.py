"""Multi-plane animation. Each of the four character plates is lit against a different world.
Distances, aperture and motion are in display coordinates. Crystal and ribbon are actual 3-D projections.
The delivery contains no pixels from the earlier proxy portraits in these four scenes.
"""

from math import pi, sin, cos, exp, sqrt, atan2
import os
from functools import lru_cache
import skia as sk
import ice
from score import P
from camera import norm, smooth
from curves import ease_at as E
from motions import travel as K, echo
from movement import dive, title, ice as ice_carry, water

ACTIVE = os.environ.get("CRYO_PLANES", "1") != "0"
FINAL = os.environ.get("CRYO_FINAL", "cathedral")
AA = sk.SamplingOptions(sk.FilterMode.kLinear)
AREA = sk.SamplingOptions(sk.FilterMode.kLinear, sk.MipmapMode.kLinear)
CAT = sk.SamplingOptions(sk.CubicResampler.Mitchell())
CELS = ("blue", "stride", "actress", "plunge")


@lru_cache(16)
def photo(key):
    return sk.Image.open(
        str(P / "art" / ("layers" if key in CELS else "") / (key + ".png"))
    ).makeRasterImage()


@lru_cache(14)
def plane(key, soft):
    im = photo(key)
    if soft <= 0:
        return im.withDefaultMipmaps() if key in CELS or key == "iris" else im
    # Prefilter in source space. Clamp the environment, leave neighbouring air clear around cels.
    down = 2 if soft >= 3 else 1
    w, h = im.width() // down, im.height() // down
    b = sk.Surface(w, h)
    c = b.getCanvas()
    c.clear(0)
    c.drawImageRect(im, sk.Rect.MakeWH(w, h), AA)
    s = sk.Surface(w, h)
    c = s.getCanvas()
    c.clear(0)
    p = sk.Paint(
        ImageFilter=sk.ImageFilters.Blur(
            soft / down,
            soft / down,
            sk.TileMode.kDecal if key in CELS or key == "iris" else sk.TileMode.kClamp,
        )
    )
    c.drawImage(b.makeImageSnapshot(), 0, 0, AA, p)
    return s.makeImageSnapshot()


def render(g, key, x, y, w, a=1, b=0, tint=None, lit=False):
    if a <= 0.001 or w < 0.01:
        return
    obj = plane(key, b if g.LENS else 0)
    dst = sk.Rect.MakeXYWH(x, y, w, w * obj.height() / obj.width())
    p = sk.Paint(AntiAlias=True, Alphaf=norm(a))
    if tint:
        r, v, z, *other = tint
        p.setColorFilter(
            sk.ColorFilters.Matrix(
                [r, 0, 0, 0, 0, 0, v, 0, 0, 0, 0, 0, z, 0, 0, 0, 0, 0, 1, 0]
            )
        )
    if lit:
        p.setBlendMode(sk.BlendMode.kScreen)
    sampling = (
        AREA
        if obj.hasMipmaps() and w * g.ratio < 0.86 * obj.width()
        else CAT
        if w > obj.width() * 1.04 and b == 0
        else AA
    )
    g.c.drawImageRect(obj, dst, sampling, p)


def focus(g, key, x, y, w, mix, blur=4, tint=None):
    mix = norm(mix) if g.LENS else 0
    if mix < 0.005:
        return render(g, key, x, y, w, tint=tint)
    if key in CELS:
        g.c.saveLayer(None, None)
        render(g, key, x, y, w, 1 - mix, tint=tint)
        obj = plane(key, blur)
        q = sk.Paint(Alphaf=mix, BlendMode=sk.BlendMode.kPlus)
        if tint:
            r, v, z = tint
            q.setColorFilter(
                sk.ColorFilters.Matrix(
                    [r, 0, 0, 0, 0, 0, v, 0, 0, 0, 0, 0, z, 0, 0, 0, 0, 0, 1, 0]
                )
            )
        g.c.drawImageRect(
            obj, sk.Rect.MakeXYWH(x, y, w, w * obj.height() / obj.width()), AA, q
        )
        g.c.restore()
    else:
        render(g, key, x, y, w, tint=tint)
        render(g, key, x, y, w, mix, blur, tint)


def lepidopteron(g, x, y, rad, roll, tilt, fold, alpha=1, drift=0, breakup=0):
    """The wing is rasterised at each pose with new occlusion, reflection and silhouette."""
    if alpha < 0.001 or rad < 1:
        return
    s = round(min(2.2, max(1, g.ratio * 1.5)) * rad * 3.67)
    s = max(192, min(1600, s + s % 2))
    a = s / 3.67
    wing = ice.render(
        s,
        s,
        2,
        s / 2,
        s / 2,
        a,
        0.12 + drift,
        tilt,
        roll,
        g.n / 30,
        fold,
        breakup,
        0.035,
        -1,
        0.53 + 0.19 * g.HI[g.n],
    )
    r = rad * 1.835
    g.grad(x, y, 1.41 * rad, 0xB9F8FF, alpha * 0.38, rad, True)
    g.c.drawImageRect(
        wing, sk.Rect.MakeXYWH(x - r, y - r, 2 * r, 2 * r), AA, sk.Paint(Alphaf=alpha)
    )
    g.flare(x, y, rad * 0.32, g.white, 0.84 * alpha)


def butterfly_xy(x, y, w):
    return x + 0.264 * w, y + 0.249 * w


def title_sky(x, y, w):
    # Reframe continuously from eye to wing. A hard frame-edge clamp on
    # the butterfly would reverse the horizontal track in the slow part.
    bx, by = butterfly_xy(x, y, w)
    bw = 2175 + .46 * (w - 1920)
    return bx - .192*bw - 74*(3390-w)/1326, by - .332*bw, bw


def close(g, x, y, w, alpha):
    # Anchor to the original eye registration. The source eye is at (.543, .256).
    t = g.n
    ax = x + 0.58 * w
    ay = y + 0.25 * w
    cc = g.c
    if alpha < 0.997:
        cc.saveLayer(None, sk.Paint(Alphaf=alpha))
    # Keep the far light at a different optical distance. Carry it through the title cut independently of glyph animation.
    v = norm((t - 26) / 14.0) if t < 41 else 0.0
    if 276 <= t < 325:
        v = 0.69 * g.E("brake", t, 276, 293)
    k = 1 if t < 41 or 512 <= t < 585 else 0.45
    bx, by = butterfly_xy(x, y, w)
    bgw = 1840 + 0.46 * (w - 1920) + 335
    bgx = bx - 0.192 * bgw - 61 * v
    bgy = by - 0.332 * bgw + 43 * v
    # Large moving strips are clipped by a finite aperture at entry and exit. Fill their own local bounds.
    if 276 <= t < 325:
        from nulls import iris_sky
        bgx, bgy, bgw = iris_sky(ax,ay,w,t-276.)
    if 512 <= t < 585:
        bgx, bgy, bgw = title_sky(x, y, w)
    elif t < 29:
        bgx = min(-0.9, max(1921 - bgw, bgx))
    elif 35 <= t < 41:
        bgx = min(bgx, 391)
    focus(g, "daybreak", bgx, bgy, bgw, 0.55 + 0.19 * v, 7, (0.92, 1.015, 1.1))
    g.grad(bx, by, 0.205 * w, 0xA0FAFF, 0.26 * k, 0.166 * w, True)
    wf = w * (1.002 if t < 41 else 1.025)
    fx = ax - 0.5435 * wf
    fy = ay - 0.256 * wf
    if 35 <= t < 41:
        # For this insert the butterfly and fingertip, not the pupil, are the registration.
        fx = bx - 0.248 * wf
        fy = by - 0.245 * wf
    if t < 29 or 512 <= t < 585:
        wf = max(wf, (ax + 8) / 0.5435)
        fx = ax - 0.5435 * wf
        fy = ay - 0.256 * wf
    blur = 0.095
    if t < 35:
        blur += 0.50 * (1 - K("pressure", t, 29, 4))
    elif t < 41:
        blur = 0.91
    elif 276 <= t < 325:
        blur = 0.03 + 0.49 * exp(-(t-276.)/6.48)
    elif 325 <= t < 387:
        blur = 0.12 + 0.7 * smooth(t, 367, 387)
    else:
        blur = 0.48 * (1 - smooth(t, 514, 534)) + 0.087
    focus(g, "blue", fx, fy, wf, blur, 3.85, (1.018, 1.015, 1.04))
    # The eye glint and the pupil are separate optical cues.
    g.grad(ax - 16, ay - 5, 82, 0x57DFFF, 0.11 + 0.07 * g.HI[t], 49, True)
    if t < 29 or 35 <= t < 41 or 512 <= t < 585:
        rad = w * (0.078 if t >= 41 else (0.085 if t < 29 else 0.107))
        th = t / 30
        roll = -0.59 + 0.14 * sin(th * 3.55)
        tilt = -0.53 + 0.14 * cos(th * 4.12)
        beat = 0.51 + 0.35 * cos(th * 13.7 - 0.35)
        lepidopteron(g, bx, by, rad, roll, tilt, beat, 1)
        g.grad(bx - 61, by - 22, 47, 0x61BDFF, 0.32, 29, True)
    if alpha < 0.997:
        cc.restore()


def final_rig(f):
    # Camera tracks across, backs off. The subject and the front bouquet separate at unequal rates.
    v = E("linger", f, 3, 79)
    d = E("dolly", f, -3, 69)
    dist = 1.0 + 0.205 * d
    w = 1404 / dist
    ax = 578 - 76 * v + 38 * (1 - d)
    ay = 339 + 23 * d - 14 * v
    x = ax - 0.548 * w
    y = ay - 0.340 * w
    bgw = 2230 - 80 * d
    bgx = -87 + 36 * v
    bgy = -99 + 22 * d + 23 * v
    # Facial and glove anchor points belong to the near plane. Background drift is deliberately smaller.
    a = K("pressure", f, 3, 56)
    handx = x + 0.757 * w
    handy = y + 0.547 * w
    fly = K("pressure", f, 14, 51)
    bx = handx + 49 + 70 * fly + 12 * sin(f * 0.087)
    by = handy - 94 - 233 * fly - 10 * sin(f * 0.172)
    return dict(
        x=x,
        y=y,
        w=w,
        bx=bx,
        by=by,
        hx=handx,
        hy=handy,
        ex=x + 0.551 * w,
        ey=y + 0.364 * w,
        fx=-9 - 227 * v,
        fy=773 - 154 * d + 142 * v,
        fw=939 - 129 * d,
        bgx=bgx,
        bgy=bgy,
        bgw=bgw,
    )


def coda(g, part="full"):
    f = g.f
    d = E("dolly", f, -2, 69)
    a = final_rig(f)
    c = g.c
    w = a["w"]
    v = E("linger", f, 2, 74)
    g.c.clear(g.C(g.bone))
    if part in ("full", "background", "stage"):
        focus(
            g,
            FINAL,
            a["bgx"],
            a["bgy"],
            a["bgw"],
            0.76 - 0.31 * d,
            7.7,
            (0.995, 1, 1.026),
        )
        g.veil((895, 0), (1660, 0), 0xFBF8F2, 0.69)
        g.grad(1462, 560, 732, 0xFBFBF8, 0.42, 681)
        g.grad(736, 418, 687, 0xFFE9CD, 0.19, 521, True)
    if part == "background":
        return a
    if part in ("full", "stage", "human"):
        focus(
            g,
            "actress",
            a["x"],
            a["y"],
            w,
            0.47 * (1 - smooth(f, 0, 11)) + 0.04 + 0.25 * smooth(f, 63, 78),
            2.67,
            (1.028, 1.024, 1.037),
        )
        g.grad(a["ex"] - 106, a["ey"] - 191, 261, 0xAEE8FF, 0.10, 139, True)
        g.grad(a["hx"] - 21, a["hy"] - 47, 212, 0x8EE9FF, 0.16, 176, True)
    if part == "human":
        return a
    if part in ("full", "stage", "wing"):
        e = K("pressure", f, 19, 49)
        fade = 1 - smooth(f, 60, 75)
        rad = 76 + 25 * e + 12 * (1 - d)
        lepidopteron(
            g,
            a["bx"],
            a["by"],
            rad,
            -0.18 + 0.5 * e + 0.135 * sin(f * 0.13),
            -0.36 - 0.27 * sin(f * 0.076),
            0.52 + 0.39 * sin(f * 0.344 - 0.78),
            fade,
        )
        g.flare(
            a["ex"], a["ey"], 20 + 64 * exp(-(((f - 44) / 2.55) ** 2)), g.white, 0.72
        )
        g.grad(
            a["x"] + 0.29 * w,
            a["y"] + 0.47 * w,
            0.22 * w,
            0x85CFFF,
            0.17,
            w * 0.18,
            True,
        )
    if part in ("stage", "wing"):
        return a
    if part in ("full", "front"):
        # A luminous iris enters over her shoulder. It never crosses the eye or the lettering.
        render(g, "iris", a["fx"], a["fy"], a["fw"], 0.84, 8.15)
        render(g, "iris", a["fx"] - 90, a["fy"] + 249, a["fw"] * 1.63, 0.68, 26)
        g.grad(107, 847, 388, 0xA9D2FF, 0.22, 362, True)
        g.grad(111, 1029, 647, 0xB0E6FF, 0.24, 373, True)
    return a


def water_rig(f):
    d, push, x, y, w = dive(f)
    # Camera parent rides through the scale minimum. Distant planes lag the actor.
    _, _, pan_x, pan_y = water(f)
    z = 1 + 0.45 * (1 - d) + 0.18 * push
    bw = 2080 * z
    bx = 960 - 0.50 * bw + 0.63 * pan_x
    by = -20 - (bw - 2080) * 0.10 + 0.63 * pan_y
    pw = w * (0.982 + 0.056 * (1 - d))
    px = 960 - 0.497 * pw + pan_x
    py = 29 - 19 * (1 - d) - 0.128 * (pw - 1940) + pan_y
    return (bx, by, bw, px, py, pw)


def below(g, underwater=None):
    f = g.f
    bx, by, bw, x, y, w = water_rig(f)
    ax = bx + 0.494 * bw
    ay = by + 0.082 * bw
    d, p, _, _, _ = dive(f)
    focus(g, "abyss", bx, by, bw, 0.54 - 0.32 * d + 0.38 * p, 5.8, (0.85, 0.99, 1.06))
    g.grad(ax - 34, ay + 216, 644, 0x007BC4, 0.31, 582, True)
    g.grad(1025, 905, 608, 0x002888, 0.33, 232, True)
    g.grad(x + .721*w, y + .348*w, .081*w, 0x49BFFF, .24, .057*w, True)
    # The current, ticks and depth meridians are all on the water plane.
    # Draw them before the original transparent cel, including its hair and ribbon.
    if underwater is not None:
        underwater(ax,ay)
    focus(
        g,
        "plunge",
        x,
        y,
        w,
        0.52 * (1 - d) + 0.06 + 0.24 * p,
        3.15,
        (0.80, 0.996, 1.118),
    )
    # Light over the hand, a narrow pool of caustics over the lower silhouette.
    g.grad(x + 0.595 * w, y + 0.183 * w, w * 0.145, 0x82DFFF, 0.14, 0.082 * w, True)
    g.grad(ax, ay, 0.156 * bw, 0x5CC8FF, 0.095, 0.206 * bw, True)
    g.grad(967, 907, 0.29 * w, 0x127DFF, 0.24, 0.107 * w, True)
    g.veil((966, 740), (966, 1080), 0x020F32, 0.49)
    g.flare(ax - 61, ay, 169, 0xCFF5FF, 0.54)
    return ax, ay


def dusk_rig(t, ch, ground):
    a = E("dolly", t, -2, 110)
    b = E("linger", t, 8, 117)
    w = 2021 + 618 * (1 - a) + 97 * (1 - b)
    dx, dy, dw = ice_carry(t)
    x = 1920 - w
    # Guide both axes from the same parent time, with a soft edge constraint.
    guide = (w + dw) / (1 - .25 * (dy/1.07) / 470.)
    edge, horizon = 1081 - guide*(1600/2848), ground - .375*guide - 31
    y = .5*(edge + horizon + sqrt((edge-horizon)**2 + 81.0))
    # Plant the toe at the leading edge of the contact rings.
    h = 423 + 250 * (1 - a) + 32 * (1 - b)
    tx = ch + 25 * (1 - a) - 66 * (1 - b)
    ty = ground
    return x + dx, y + dy, w + dw, tx - 0.723 * h, ty - 0.975 * h, h


def silk(g, x, y, w, t, u):
    # Independent red silk projected along a transverse wave attached to the brooch.
    ar = []
    for i in range(110):
        s = i / 109
        phi = 2.35 * pi * s - 0.053 * t
        depth = 1 + 0.171 * s * sin(0.13 * t - 7.23 * s)
        q = 0.5 + 0.5 * cos(phi)
        dx = w * 1.72 * s
        dy = w * s * (0.066 * sin(phi * 1.32) + 0.113 * cos(2.17 * phi - 2) - 0.05)
        r = (
            (1.3 + 3.7 * q + 0.0019 * w)
            * (0.4 + 0.6 * min(1, s / 0.15))
            * (1 - 0.94 * s**2.89)
        )
        ar.append((x - dx * depth, y + dy * depth, r, q))
    for i in range(1, len(ar)):
        a, b, r, q = ar[i - 1]
        p, z, wid, m = ar[i]
        g.inst.fill(
            [(a + 1, b - r), (p - 1, z - wid), (p - 1, z + wid), (a + 1, b + r)],
            0xDC0A39 if q > 0.28 else 0x971A46,
            u,
        )
        g.line(a, b - r, p, z - wid, 0xFF7696, u * (q * q) * 0.81, 1.36)


def lake(g, t, ch, ground):
    bx, by, bw, x, y, w = dusk_rig(t, ch, ground)
    d = E("dolly", t, -2, 110)
    focus(
        g,
        "firmament",
        bx,
        by,
        bw,
        0.68 - 0.44 * d + 0.48 * smooth(t, 99, 121),
        5.15,
        (0.966, 1.06, 1.133),
    )
    g.grad(ch - 11, ground - 145, 614, 0x00AFFF, 0.27, 491, True)
    g.grad(ch + 40, ground - 28, 520, 0x72C8FF, 0.34, 120, True)
    g.grad(ch + 58, ground - 225, 172, 0x76EEFF, 0.39, 177, True)
    c = g.c
    # Reflect precisely at the boot. Wavefronts live on the water, not the camera plane.
    c.save()
    c.translate(0, 2 * ground)
    c.scale(1, -1)
    render(g, "stride", x, y, w, 0.74, 3.45, (0.44, 0.68, 1.0))
    c.restore()
    g.grad(x + 0.59 * w, ground + 1, 122, 0x0A2162, 0.58, 13)
    for i in range(21):
        a = i / 21
        yy = ground + 9 + 320 * a**1.55
        l = (27 + 92 * a) * (0.5 + abs(sin(t * 0.055 + i * 3.29)) * 0.58)
        xx = ch + 151 * sin(i * 12.282 + t * 0.011)
        g.line(xx - l, yy, xx + l, yy, 0x68C9FF, 0.35 * (1 - a), 1 + a)
    silk(g, x + 0.527 * w, y + 0.089 * w, w, t, 1.0)
    focus(
        g,
        "stride",
        x,
        y,
        w,
        0.19 * (1 - d) + 0.24 * smooth(t, 108, 124),
        3.35,
        (0.88, 0.972, 1.06),
    )
    g.grad(x + 0.533 * w, y + 0.094 * w, 0.143 * w, 0xBAF6FF, 0.13, w * 0.08, True)
    g.flare(
        x + 0.76 * w,
        ground,
        55 + 67 * echo(g.n, [442, 449, 455, 461, 466]),
        g.white,
        0.54,
    )
    g.grad(x + 0.618 * w, ground - 7, 0.31 * w, 0x1090FF, 0.29, 0.20 * w, True)
    g.line(0, ground + 3, 1920, ground + 3, 0xA5ECFF, 0.47, 1.3)
