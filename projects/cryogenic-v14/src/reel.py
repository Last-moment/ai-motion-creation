"""V11. Coordinates are HD. f is continuous, relative to each composition."""
from math import exp, sqrt, sin, pi
from nulls import _ease, _DOLLY, _REACH, _run

def pull(f):

    # Start upstream of the matte. Ease the clock *into* the ramp, no hard hold.
    s = _run(f - 15, 16) / 22.
    return s*s*(.64 + .36*_ease(_REACH,.78*s)/_ease(_REACH,.78))

def landing(f):

    return _ease(_DOLLY,(f+1.35)/48.) / _ease(_DOLLY,46.35/48.)

def butterfly(f):
    d = landing(f)
    return (1596 - 230*d - 1.9*f + 409*pull(f+.65),
            738 - 183*d - 1.47*f - 230*pull(f-.80),
            853 - 410*d + 0.46*f + 371*pull(f-1.15))
