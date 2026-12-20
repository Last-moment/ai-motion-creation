"""Filmic colour and support buffers, separate from the one-frame branch and from timing."""

from pathlib import Path
import movement, photometry
import ctypes as ct, subprocess, os
import cv2 as cv, numpy as np, skia as sk
from stock import build, choice, LOOKS

cv.setNumThreads(1)
root = Path(__file__).resolve().parent
lib = root / "libprint.so"
src = root / "print.cpp"
if not lib.exists() or lib.stat().st_mtime < src.stat().st_mtime:
    subprocess.run(
        [
            "g++",
            "-std=c++17",
            "-O3",
            "-march=native",
            "-ffast-math",
            "-shared",
            "-fPIC",
            str(src),
            "-o",
            str(lib),
        ],
        check=True,
    )
paint = ct.CDLL(str(lib)).printfilm
paint.argtypes = [ct.c_void_p] * 6 + [ct.c_int] * 3 + [ct.c_float] * 14 + [ct.c_int]
paint.restype = None
FINISH = float(os.environ.get("CRYO_FINISH", "1.0"))


def img(a):
    return sk.Image.fromarray(
        a, colorType=sk.kBGRA_8888_ColorType, alphaType=sk.kOpaque_AlphaType
    )


def matrix(im):
    return np.frombuffer(im.tobytes(), np.uint8).reshape(im.height(), im.width(), 4)


def apply(
    a,
    n,
    center=None,
    profile=None,
    params=None,
    pulse=0.0,
    iris=0.0,
    strength=1.0,
    shot=0,
):
    name = profile or choice(n)
    d = {**LOOKS[name], **dict(diffusion=0.0, edge_defocus=0.0, burst=0.0)}
    if photometry.ENABLED:
        optical = photometry.params(n, name)
        for kk, amount in optical.items():
            d[kk] += photometry.STRENGTH * (amount - d[kk])
    d.update(params or {})
    h, w = a.shape[:2]
    a = np.ascontiguousarray(a)
    out = np.empty_like(a)
    # Separate positive light in quarter resolution. Keep average brightness in alpha for local contrast.
    tiny = cv.resize(a, (max(1, w // 4), max(1, h // 4)), interpolation=cv.INTER_AREA)
    y = cv.cvtColor(tiny, cv.COLOR_BGRA2GRAY)
    yb = np.clip((y.astype(np.float32) - 144) * 0.01125, 0, 1)
    cut = tiny[:, :, :3].astype(np.float32) * yb[:, :, None] ** 2
    base = np.minimum(cut * 0.52, 128.0).astype("uint8")
    tiny[:, :, :3] = base
    tiny[:, :, 3] = y
    gs = max(0.3, w / 1920.0)
    near = cv.GaussianBlur(
        a, (0, 0), 1.06 * gs, 1.06 * gs, borderType=cv.BORDER_REPLICATE
    )
    wide = cv.GaussianBlur(tiny, (0, 0), 2.39 * gs)
    cloud = cv.resize(
        tiny, (max(w // 12, 1), max(h // 12, 1)), interpolation=cv.INTER_AREA
    )
    cloud = cv.GaussianBlur(
        cloud, (0, 0), 4.46 * gs, 2.82 * gs, borderType=cv.BORDER_REPLICATE
    )
    wide = cv.resize(wide, (w, h), interpolation=cv.INTER_LINEAR)
    cloud = cv.resize(cloud, (w, h), interpolation=cv.INTER_LINEAR)
    cube = build(name)
    x, y = center or (960, 540)
    paint(
        *(im.ctypes.data for im in [a, out, near, wide, cloud, cube]),
        w,
        h,
        n,
        x,
        y,
        n / 30,
        strength,
        d["chrome"],
        d["grain"],
        d["halo"],
        d["paper"],
        pulse,
        iris,
        d["diffusion"],
        d["edge_defocus"],
        d["burst"],
        FINISH,
        shot,
    )
    return out


def anchor(g):
    n = g.n
    if n < 29:
        return (1180, 374)
    if 29 <= n < 76:
        return (960, 540)
    if 76 <= n < 188 or 585 <= n < 779 or n >= 857:
        return (g.X, g.Y)
    if n < 276:
        return (1040, 468)
    if n < 325:
        return (max(0,min(1920,movement.pupil(g.f))), 534 + movement.iris(g.f)[2])
    if n < 387:
        return (
            986 - 59 * g.E("slide", g.f, 0, 58),
            479 + 35 * g.E("slide", g.f, 0, 59),
        )
    if n < 512:
        return (1266, 507)
    if n < 585:
        w,x,y,_=movement.title(g.f)
        return (x+.58*w, y+.25*w)
    f = photometry.final_rig(g.f)
    return (f["ex"], f["ey"])


import transport, os
LIGHT = float(os.environ.get("CRYO_LIGHT", "1"))

def grade(a, g):
    iris = 1.0 if 276 <= g.n < 387 else 0.22 if g.r in [1, 2, 3, 10, 11] else 0.0
    out = apply(
        a,
        g.n,
        anchor(g),
        pulse=0.51 if 543 <= g.n < 585 else 0.54 * g.HI[g.n] + 0.46 * g.LO[g.n],
        iris=iris,
        shot=g.r,
    )
    if LIGHT <= 0:
        return out
    hot = .54*g.HI[g.n] + .46*g.LO[g.n]
    lit = transport.light(out, g.n, g.r, g.f, hot, anchor(g))
    return lit if LIGHT == 1 else cv.addWeighted(out, 1.-LIGHT, lit, LIGHT, 0.)
