"""Camera path in pixel coordinates, 30 fps. Interpolate positions, zoom, angles and rig independently per cut."""

import math, os, sys, zlib, pathlib, time, numpy as np
from score import T0, END, FPS, rows, P
import ice, rotor, reel
from math import sin, cos, exp, pi
import skia as sk
import hashlib

cache_digest = hashlib.sha256()
for source in (
    P / "src/ice.cpp",
    P / "src/rotor.py",
    P / "src/sphere.h",
    P / "src/vault.h",
    P / "src/curves.py",
    P / "src/butterfly.h",
    P / "src/flight.py",
    P / "edit/response.json",
    P / "src/reel.py",
    P / "src/nulls.py",
    P / "src/camera.py",
    P / "src/ice.py",
    P / "edit/cues.json",
):
    cache_digest.update(source.read_bytes())
CACHE = pathlib.Path(os.environ.get("ICECACHE", P / ".cache" / cache_digest.hexdigest()[:12]))
CACHE.mkdir(exist_ok=True, parents=True)
shots = rows()


def norm(t):
    return min(1.0, max(0.0, t))


def ease(x):
    u = norm(x)
    return u * u * (3 - 2 * u)


def smooth(t, a, b):
    return ease((t - a) / (b - a))


def move(t, a, b):
    x = norm((t - a) / (b - a))
    return 1 - (1 - x) ** 4


def lerp(a, b, x):
    return a + (b - a) * x


def where(n):
    r = next(i for i, r in enumerate(shots) if n < r["out"])
    s = shots[r]
    f = n - s["in"]
    length = s["out"] - s["in"]
    anticipation = shots[r + 1]["anticipate"] if r < 12 else 900
    k = smooth(n, anticipation, s["out"]) if r < 12 else 0.0
    return r, f, f / length, k


from flight import pulse, LO, MID, HI, LV


from curves import ease_at as E


def path(n):
    t = n / 30
    r, f, u, k = where(n)
    p = pulse(n)

    def fly(x, y, rad, rx, ry, rz, fold, split=0, motes=0.72, kind=-1):
        return (
            x,
            y,
            rad * (1 + 0.008 * p),
            rx,
            ry,
            rz,
            t,
            fold,
            split,
            motes,
            kind,
            0.22 + 0.51 * HI[n] + 0.16 * p,
        )

    if 41 <= n < 47:
        return rotor.edgeon(n, p, HI[n])
    if r == 1:
        d = E("dolly", f, 1.85, 22)
        v = E("bank", f, 0, 24)
        return fly(
            940 + 32 * d + 94 * k,
            617 - 64 * d - 90 * k,
            760 - 445 * d + 45 * u + 405 * k,
            0.26 - 0.27 * d,
            0.48 - 0.62 * d + 0.44 * k,
            -0.66 + 0.82 * v - 0.17 * k,
            0.50 - 0.30 * d + 0.39 * E("thread", f, 13, 24) - 0.37 * k,
            0,
            0.86,
        )
    if r == 2:
        d = reel.landing(f)
        x, y, radius = reel.butterfly(f)
        return fly(
            x, y, radius/(1 + .008*p),
            0.4 - 0.56 * u,
            -0.79 + 0.89 * d + 0.41 * u,
            1.25 - 0.98 * d - 0.73 * u - .32*reel.pull(f-2),
            0.45 - 0.36 * cos(10 * u + 0.28) + 0.06 * sin(t * 4),
            0.04 * (1 - d),
            0.53,
        )
    if r == 3:
        d = E("lift", f, -1, 38)
        bank = rotor.turn(r, f)
        v = E("rise", f, 21, 67)
        return fly(
            630 - 190 * d + 230 * v,
            610 - 78 * d - 24 * u,
            910 - 430 * d + 18 * u + 483 * v,
            -0.86 + 0.61 * d - 0.3 * v,
            -1.42 + 1.46 * d - 0.1 * u,
            1.03 - 0.65 * d - 1.91 * bank,
            0.36 + 0.88 * d + 1.69 * bank,
            0.021 + 0.066 * u + 0.87 * v,
            1.1 + v,
            -2,
        )
    if r == 6:
        recoil = E("depth", f, -1, 34)
        roll = E("clock", f, -2, 47)
        motion = E("slide", f, 1, 56)
        drift = E("linger", f, 1, 60)
        surge = E("reach", f, 37, 62)
        return fly(
            1010 - 113 * recoil + 32 * drift,
            471 + 57 * motion,
            685 - 283 * recoil + 511 * surge,
            0.10 - 0.22 * drift,
            0.27 - 0.54 * recoil + 0.14 * surge,
            -0.89 + 0.92 * roll - 0.40 * surge,
            1.4 - 2.07 * recoil - 0.29 * drift + 2.04 * surge,
            0.057 + 0.16 * drift + 0.38 * surge,
            0.62,
            -3,
        )
    if r == 10:
        v = E("dolly", f, -2, 36)
        w = E("reach", f, 45, 100)
        z = rotor.turn(r, f)
        return fly(
            268 + 215 * v - 88 * u + 490 * w,
            675 - 134 * v - 44 * u,
            978 - 522 * v + 77 * u + 1150 * w,
            -0.91 + 0.69 * v + 0.11 * u,
            1.43 - 1.31 * v - 0.67 * u,
            1.35 - 1.97 * z,
            -0.36 + 2.18 * z,
            0.042 + 0.084 * u + 0.284 * w,
            0.84 + 0.44 * u,
            -2,
        )
    if r == 11:
        z = E("dolly", f, -2, 42)
        a = E("lift", f, 12, 53)
        v = E("fall", f, 32, 95)
        return fly(
            1773 - 398 * z - 71 * u,
            338 + 201 * z + 57 * u - 146 * v,
            1081 - 604 * z + 69 * u,
            -0.75 + 0.55 * a,
            0.88 - 1.1 * z - 0.23 * u,
            1.23 - 1.22 * z - 0.62 * u,
            0.66 - 0.42 * cos(7.62 * u + 0.43) + 0.07 * p,
            0.09 * (1 - z) + 0.14 * a + 0.93 * v,
            0.85 + 0.94 * u,
        )
    if n >= 857:
        d = E("dolly", n, 860, 899)
        return fly(
            505 + 3 * u,
            544 - 24 * d,
            307 + 36 * d,
            0.04,
            -0.17 + 0.24 * d,
            -0.3 + 0.32 * d,
            0.43 + 0.15 * sin(4 * t),
            0,
            0.49,
        )
    return fly(0, 0, 0, 0, 0, 0, 0)


def frame(n, w=1920, aa=2, cache=True):
    scale = w / 1920.0
    h = round(w * 9 / 16)
    file = CACHE / f"{w}_{aa}_{n:04}.deflate"
    if cache and file.exists():
        return sk.Image.fromarray(
            np.frombuffer(zlib.decompress(file.read_bytes()), np.uint8).reshape(
                h, w, 4
            ),
            colorType=sk.kRGBA_8888_ColorType,
            alphaType=sk.kPremul_AlphaType,
        )
    x, y, rad, *args = path(n)
    if rad == 0:
        return None
    img = ice.render(w, h, aa, x * scale, y * scale, rad * scale, *args)
    if cache:
        dest = file.with_suffix(".tmp")
        dest.write_bytes(zlib.compress(img.tobytes(), 1))
        dest.replace(file)
    return img


def store(n):
    frame(n)
    return n


if __name__ == "__main__":
    from multiprocessing import Pool

    CACHE.mkdir(exist_ok=True, parents=True)
    with Pool(int(os.environ.get("WORKERS", 3))) as pool:
        start = time.perf_counter()
        for i, n in enumerate(
            pool.imap(
                store,
                (
                    f
                    for f in range(900)
                    if not (CACHE / f"1920_2_{f:04}.deflate").exists()
                ),
            )
        ):
            if i % 50 == 0:
                print(i, round(time.perf_counter() - start, 1), flush=True)
