"""Original Rec.709 code-value creative looks. RGB axes, spline master, split tones and angular hue masks.
Grade an SDR image already in display space. Do not apply a second log transform.
"""

from pathlib import Path
import numpy as np, json, functools
from scipy.interpolate import CubicSpline

P = Path(__file__).resolve().parents[1]
# Tone targets, spatial optical design, and palette written as explicit creative choices.
LOOKS = {
    "pearl": dict(
        label="霜白",
        points=[
            [0, 3],
            [16, 12],
            [50, 40],
            [108, 103],
            [173, 182],
            [218, 221],
            [247, 245],
            [255, 250],
        ],
        shadow=[3, 3, 8],
        mid=[-3, 0, 4],
        light=[3, 1, -2],
        silver=0.078,
        blue=0.90,
        chrome=0.33,
        grain=1.76,
        halo=0.27,
        paper=0.78,
    ),
    "brine": dict(
        label="冰下",
        points=[
            [0, 3],
            [14, 10],
            [49, 35],
            [105, 103],
            [163, 181],
            [213, 223],
            [245, 244],
            [255, 250],
        ],
        shadow=[1, 1, 7],
        mid=[-4, 4, 6],
        light=[0, 3, 3],
        silver=0.099,
        blue=0.86,
        chrome=1.15,
        grain=1.78,
        halo=0.36,
        paper=0.16,
    ),
    "indigo": dict(
        label="靛影",
        points=[
            [0, 2],
            [12, 9],
            [41, 36],
            [78, 72],
            [134, 145],
            [192, 207],
            [232, 237],
            [255, 250],
        ],
        shadow=[3, 1, 6],
        mid=[-2, 1, 6],
        light=[0, 1, 3],
        silver=0.085,
        blue=0.64,
        chrome=0.94,
        grain=1.58,
        halo=0.38,
        paper=0.12,
    ),
    "iris": dict(
        label="虹膜",
        points=[
            [0, 3],
            [12, 9],
            [50, 37],
            [112, 104],
            [161, 175],
            [209, 216],
            [244, 243],
            [255, 249],
        ],
        shadow=[4, 1, 7],
        mid=[0, 1, 5],
        light=[4, 1, 0],
        silver=0.071,
        blue=0.67,
        chrome=0.74,
        grain=1.69,
        halo=0.36,
        paper=0.06,
    ),
    "dawn": dict(
        label="天光",
        points=[
            [0, 4],
            [25, 19],
            [70, 61],
            [114, 114],
            [164, 173],
            [203, 208],
            [242, 241],
            [255, 250],
        ],
        shadow=[6, 1, 6],
        mid=[4, 1, 2],
        light=[5, 2, 0],
        silver=0.053,
        blue=0.49,
        chrome=0.47,
        grain=1.50,
        halo=0.26,
        paper=0.13,
    ),
}


def choice(t):
    if t < 35:
        return "iris"
    if t < 47:
        return "indigo"
    if t < 121:
        return "pearl"
    if t < 188:
        return "indigo"
    if t < 276:
        return "brine"
    if t < 325:
        return "iris"
    if t < 387:
        return "indigo"
    if t < 512:
        return "brine"
    if t < 585:
        return "iris"
    if t < 684:
        return "pearl"
    if t < 779:
        return "indigo"
    if t < 857:
        return "dawn"
    return "indigo"


def s(x, a, b):
    d = np.clip((x - a) / (b - a), 0.0, 1.0)
    return d * d * (3 - 2 * d)


def tone(rgb, name):
    d = LOOKS[name]
    r, g, b = np.moveaxis(rgb, -1, 0)
    y = 0.2126 * r + 0.7152 * g + 0.0722 * b
    p = np.array(d["points"]) / 255.0
    T = CubicSpline(*p.T, bc_type="natural")
    # Separate luminance from channel curves so brush-black strokes retain colour in the toe.
    Y = T(y)
    M = T(rgb)
    weight = 0.40 if name == "pearl" else 0.34
    z = M * weight + (1 - weight) * (rgb + (Y - y)[..., None])
    warm = s(r - b, -0.02, 0.13) * s(r - g, -0.02, 0.12) * s(y, 0.15, 0.37)
    human = (
        s(r - g, 0.002, 0.093)
        * s(y, 0.35, 0.74)
        * (1 - s(y, 0.82, 0.99))
        * (1 - s(r - b, 0.18, 0.45))
    )
    water = s(b - r, 0.035, 0.32) * s(b - g, 0.012, 0.20)
    ice = s(b - r, 0.06, 0.27) * s(g - r, 0.00, 0.18)
    red = s(r - g, 0.12, 0.45) * s(r - b, 0.06, 0.45)
    # Toe dyes and warm shoulder interact only in the middle.
    sh = 1 - s(y, 0.03, 0.42)
    mh = 4 * y * (1 - y)
    hi = s(y, 0.47, 0.94)
    for v, k in [(sh, "shadow"), (mh, "mid"), (hi, "light")]:
        z += v[..., None] * np.array(d[k]) / 255.0
    # Different hue bends at the water line and in high-key paper.
    w = d["blue"] * water * mh
    z += w[..., None] * np.array([-0.012, -0.054, 0.058])
    z += (ice * (0.8 * d["blue"]) * s(y, 0.28, 0.74))[..., None] * np.array(
        [-0.031, 0.046, 0.017]
    )
    if name == "brine":
        z += (water * s(y, 0.04, 0.33) * (1 - s(y, 0.42, 0.68)))[..., None] * np.array(
            [-0.025, 0.056, -0.029]
        )
    if name == "iris":
        z += (s(y, 0.14, 0.62) * (1 - s(y, 0.64, 0.95)) * s(b - r, 0.004, 0.16))[
            ..., None
        ] * np.array([0.017, -0.027, 0.010])
    if name == "pearl":
        z += (water * (1 - ice))[..., None] * np.array([0.005, -0.027, 0.035])
    # A warm, low-area line should remain recognisable across a cold page.
    z += red[..., None] * np.array([0.092, 0.026, 0.023])
    z += human[..., None] * np.array([0.025, 0.006, -0.012])
    silv = d["silver"] * (1 - 0.76 * warm - 0.14 * human)
    silv = np.maximum(0.0, silv)
    z += silv[..., None] * (s(Y, 0.035, 0.987)[..., None] - z) * 0.68
    z += ((0.075 * water + 0.084 * ice + 0.024 * red) * mh)[..., None] * (
        rgb - y[..., None]
    )

    # luminance only. Maintain a soft toe on saturated blue and preserve skin.
    piv = np.array([0,42,98,154,214,255])/255.
    bends = np.array([0,31,48,211,234,255])/255.
    shoulder = CubicSpline(piv,bends,bc_type="natural")(y) - y
    k = dict(pearl=.125,dawn=.155,brine=.195,iris=.17,indigo=.17)[name]
    z += (k*shoulder*(1-.77*human)*(1-.45*red))[...,None]
    z += (mh*sh*(1-warm))[...,None]*np.array([.027,-.009,.058])
    z += (ice*mh*(1-human))[...,None]*np.array([-.016,.021,.013])
    z += (hi*mh*(1-ice))[...,None]*np.array([.025,.009,-.012])
    # Hue-preserving compression towards the local luma for dangerous colours.
    m = np.clip((z * np.array([0.2126, 0.7152, 0.0722])).sum(-1), 0.012, 0.984)
    low = (m - 0.008) / np.maximum(1e-6, m - z.min(-1))
    high = (0.994 - m) / np.maximum(1e-6, z.max(-1) - m)
    factor = np.maximum(0.0, np.minimum(np.minimum(high, low), 1.0))
    z = m[..., None] + (z - m[..., None]) * factor[..., None]
    return np.clip(z, 0, 1)


@functools.lru_cache(12)
def build(name, n=33):
    # .cube conventional red-fastest, BGR storage order in flat list.
    b, g, r = np.mgrid[0:n, 0:n, 0:n] / (n - 1.0)
    return np.ascontiguousarray(tone(np.stack([r, g, b], -1), name) * 255.0, np.float32)


def export(p):
    p.mkdir(exist_ok=True, parents=True)
    for name in LOOKS:
        lut = build(name)
        f = p / f"Cryogenic_{name}.cube"
        with open(f, "w") as o:
            o.write(
                'TITLE "Cryogenic / '
                + name
                + ' / Rec 709 creative"\nLUT_3D_SIZE 33\nDOMAIN_MIN 0 0 0\nDOMAIN_MAX 1 1 1\n'
            )
            np.savetxt(o, lut.reshape(-1, 3) / 255.0, fmt="%.7f")
        print(
            f.name,
            np.round(lut[[0, 4, 16, 24, 32], [0, 4, 16, 24, 32], [0, 4, 16, 24, 32]])
            .astype(int)
            .tolist(),
        )
    (p / "settings.json").write_text(
        json.dumps(LOOKS, ensure_ascii=False, indent=2) + "\n"
    )


if __name__ == "__main__":
    export(P / "output" / "Looks")
