"""Motion controls in continuous, untrimmed frames, sampled at 30 Hz.
Name f means local shot frame, n means source frame (song 67s = 0).
Keep master key positions at subpixel precision through to the final raster."""

from math import radians, cos, sin
from curves import ease_at as E
from camera import norm, smooth


def shutter_left(n, center=1285):
    # Project screen corners into the tilted frame. +52 is the leading etched edge.
    a = radians(11)
    tangency = center * cos(a) + 540 * sin(a)
    first = tangency + 54.0
    # A zero initial velocity, with an accelerating arc into the next shot.
    from reel import pull
    # Synchronize the leading edge to the projected carrier, then stagger by 2f.
    progress = pull(n-76-2.0)/pull(43.0)
    return first - (first - 465) * progress, smooth(n, 103.5, 108.5)


# The crop aperture is in output space and never inherits the print's motion.
from nulls import gravity as water, iris, ice, title, strip_x, iris_sky
EYE_RECT = (0, 347, 1920, 374)


def window(f):
    return iris(f)[0]


def pupil(f):
    return 955.0 + window(f)


def dive(f):
    d, push, pan_x, pan_y = water(f)
    w = 1920 * (1.027 + 0.79 * (1-d) + .349 * push)
    return d, push, 960 - 0.5*w + pan_x, -0.25*(w - 1920) - 10 + pan_y, w
