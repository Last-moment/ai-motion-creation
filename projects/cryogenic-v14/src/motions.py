"""Draw time is independent from shot time."""

from curves import lut
from math import exp, floor
import json
from score import P
from functools import lru_cache
from camera import norm, smooth

profiles = {

    "matrix": (0.001, 0, 0, 1),

    "tile": (0.124809, 0.773695, 0.473155, 0.906733),

    "trim": (0.0890411, 0.8835617, 0.0171233, 0.9623288),
    "rotate": (0.100402, 0.438408, 0.0302596, 0.9774677),
    "pressure": (0.260274, 0.0447153, 0.8333333, 1),

    "hair": (0.001, 0.0175439, 0.005848, 0.9853801),
    "space": (0.04, 0.92, 0.07, 0.96),
    "linear": (1 / 3, 1 / 3, 2 / 3, 2 / 3),
    "return": (0.66, 0.015, 0.92, 0.41),
    "knot": (0.17, 0.86, 0.22, 1.055),
    "focus": (0.31, 0, 0.18, 1),
}
T = {k: lut(v) for k, v in profiles.items()}


def travel(curve, t, start=0, span=1):
    if t <= start:
        return 0.0
    if t >= start + span:
        return 1.0
    a = (t - start) * 4096 / span
    j = int(a)
    v = T[curve]
    return v[j] + (a - j) * (v[j + 1] - v[j])


def tick(t, rate=14):
    return floor(t * rate / 30 + 1e-8) * 30 / rate


def echo(t, frames, attack=1.1, decay=5.0):
    """Local notes, kept asymmetric to avoid anticipation ahead of the vocal."""
    return max(
        (exp(-(((t - q) / attack) ** 2)) if t < q else exp(-(t - q) / decay))
        for q in frames
    )


# Valid inside the excerpt only. Each value is a temporally smoothed per-band percentile.
SPEC = json.loads((P / "edit/spectrum.json").read_text())["values"]
VERT = {
    int(k): v for k, v in json.loads((P / "edit/vertices.json").read_text()).items()
}


def level(t, i, rate=0):
    q = max(0, min(899, tick(t, rate) if rate else t))
    j = max(0, min(31, i))
    return SPEC[int(q)][int(j)] * 0.01


def pin(t, idx):
    return VERT[t][idx]


def sweep(ch, start=0, finish=1, t=0, lo=0, hi=1):
    return lo + (hi - lo) * travel(ch, t, start, finish - start)
