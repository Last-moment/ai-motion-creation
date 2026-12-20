"""Absolute-frame controls shared by the camera, the glass, its fiducials and the speed monitor."""

from curves import ease_at as E
from math import cos, sin


def turn(shot, f):
    if shot == 3:
        # Re-time the accelerating roll into the out point itself.

        return E("orbit", f, 0, 70) + 0.156 * (max(0, (f - 35) / 32) ** 2)
    if shot == 10:
        # Ramp torque up from the middle. No hold or zero-tangent finish on the last few frames.
        return E("bank", f, 0, 104) + 0.491 * (max(0, (f - 40) / 59) ** 2)
    raise ValueError(shot)


def edgeon(n, p, hi):
    q = E("press", n, 40.6, 48.5)
    return (
        957 + 19 * (1 - q),
        546 + 12 * (1 - q),
        653 - 224 * q,
        0.14 - 0.28 * q,
        1.47 - 0.53 * q,
        -0.63 + 0.31 * q,
        n / 30,
        0.98 - 0.49 * q,
        0.011,
        0.43,
        -1,
        0.45 + 0.25 * hi + 0.2 * p,
    )
