"""Cubic easing in normalized screen space."""

import numpy as np
from math import floor

fits = {
    "brake": (0.1214, 0.8852, 0.38, 0.8086),
    "dolly": (0.1387, 0.8467, 0.6987, 0.9321),
    "lift": (0.2461, 0.8093, 0.7115, 0.9278),
    "fall": (0.62, 0.0528, 0.9097, 0.3611),
    "press": (0.0396, 0.6138, 0.38, 0.7983),
    "reach": (0.62, 0.1285, 0.965, 0.3197),
    "whip": (0.62, 0.0294, 0.5873, 0.08),
    "bank": (0.2407, 0.5446, 0.5447, 0.821),
    "rise": (0.62, 0.2315, 0.848, 0.3493),
    "orbit": (0.035, -0.0979, 0.9334, 0.6089),
    "linger": (0.365, 0.4546, 0.5647, 0.5908),
    "iris": (0.1862, 0.4909, 0.38, 0.7731),
    "clock": (0.2695, 0.6735, 0.38, 0.743),
    "depth": (0.0909, 0.305, 0.965, 0.9667),
    "slide": (0.62, 0.8511, 0.7368, 0.8111),
    "thread": (0.3, -0.06, 0.28, 1.09),  # original elastic textile
    "open": (0.68, 0.01, 0.14, 1.0),  # original shutter
}


def lut(b):
    z = np.linspace(0, 1, 4097)
    a = 3 * (1 - z) ** 2 * z
    c = 3 * (1 - z) * z**2
    return np.interp(z, a * b[0] + c * b[2] + z**3, a * b[1] + c * b[3] + z**3).tolist()


table = {k: lut(b) for k, b in fits.items()}


def ease_at(style, f, start=0, end=1):
    u = (f - start) / (end - start)
    if u <= 0:
        return 0.0
    if u >= 1:
        return 1.0
    x = u * 4096
    i = int(x)
    v = table[style]
    return v[i] + (v[i + 1] - v[i]) * (x - i)
