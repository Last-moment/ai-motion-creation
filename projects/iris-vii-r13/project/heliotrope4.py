"""IRIS VII R4, 168–220. Two plates, one clockwise iris.

Use DRAW before film.dress(). The existing painters keep their local print
time, anchors, masks and depth clears. Only the mechanical iris uses e.f,
the uncropped exposure time shared by *both* sides of a moving gate.
"""
from math import erf, exp, pi, sqrt


# Positive angular velocity in degrees per 30p exposure. Integrate the
# shoulders analytically so order of evaluation and shutter samples do not
# affect the angle. The hard thrust is centred inside the page change.
_PULSES = (
    # centre, sigma in frames, added deg/frame
    (178.4, 3.40, 4.05),
    (192.0, 4.60, 5.75),
    (207.9, 4.45, 0.60),
    (220.5, 3.35, 4.25),
)
_NORMAL = sqrt(2.0 * pi)


def _rise(f, centre, sigma):
    return 0.5 * (1.0 + erf((f - centre) / (sqrt(2.0) * sigma)))


def _release(f, start, end):
    u = max(0.0, min(1.0, (f - start) / (end - start)))
    return u**3 * (10.0 + u * (6.0 * u - 15.0))


def roll(f):
    """Outermost petal spindle before the shared tilt and yaw, unwrapped."""
    delta = f - 173.0
    sigma = 1.49
    # Integral of a smooth change of cruising speed from 1.4 to 3.6.
    advance = delta * _rise(f, 173.0, sigma)
    advance += sigma * exp(-0.5 * (delta / sigma)**2) / _NORMAL
    a = 32.8 + 1.4 * (f - 169.0) + 2.2 * advance
    return a + sum(speed * spread * _NORMAL * _rise(f, centre, spread)
                   for centre, spread, speed in _PULSES)


def opening(f):
    # Length and rotation have different clocks. The raised petals keep
    # unfolding after the silhouette is close to its final span.
    return (0.599 + 0.175 * _rise(f, 177.45, 3.25)
            + 0.284 * _rise(f, 189.5, 3.25)
            + 0.073 * _rise(f, 201.0, 5.0))


# Spin delay and opening delay in frames. All parts share an actual axis.
# Each filament and its anther must have exactly the same two delays.
_LAGS = {
    'falls': (0.0, 0.0),
    'standards': (0.62, 1.75),
    'styles': (0.95, 2.60),
    'pupil': (1.12, 3.60),
    'filament': (1.12, 3.60),
    'anther': (1.12, 3.60),
}


def pose(f, part='falls'):
    """The target joint pose. Only the entry blends from the D exposure."""
    lag, delay = _LAGS[part]
    takeup = _release(f, 169.5, 178.0)
    return dict(
        roll=roll(f - lag * takeup),
        bloom=opening(f - delay * takeup),
        tilt=(8.35 + 5.85 * _rise(f, 179.0, 4.3) + 9.4 * _rise(f, 191.6, 4.0)
              + 8.8 * _rise(f, 214.5, 5.1)),
        yaw=(22.7 - 14.7 * _rise(f, 178.7, 4.55) - 9.4 * _rise(f, 194.0, 4.55)
             - 20.5 * _rise(f, 214.0, 4.2)),
        turn=-9.0 + 5.9 * _rise(f, 185.0, 5.8) + 4.5 * _rise(f, 210.0, 7.5),
    )


def _lead(f):
    # Without this lead, the far tip of the folded iris appears to back up
    # by half a degree as the yaw changes. Register precisely at the ember.
    return 0.59 * (f - 169.0) * (1.0 - _release(f, 171.0, 180.0))


def joint(f, part, original):
    """Keep the D pose at F169. Engage the new drive after its shutter."""
    weight = _release(f, 169.5, 173.5)
    at = pose(f, part)
    if weight < 1.0:
        at = {k: original[k] + weight * (v - original[k]) for k, v in at.items()}
    at['roll'] += _lead(f)
    return at


class _IrisPlate:
    """Forward the original drawing and state writes to the real easel.

    Only the four silver() calls are adapted. They share one depth buffer.
    No global replacement of wings7.floret, no edits to the other 42 shots.
    """
    __slots__ = ('_e',)

    def __init__(self, e):
        object.__setattr__(self, '_e', e)

    def __getattr__(self, name):
        return getattr(self._e, name)

    def __setattr__(self, name, value):
        setattr(self._e, name, value)

    def flower(self, **kw):
        e = self._e
        f = e.f
        requested = kw.get('part')
        if requested not in ('flower', 'pupil', 'filament', 'anther'):
            return e.flower(**kw)
        if f <= 169.5:
            kw['roll'] += _lead(f)
            return e.flower(**kw)

        # Geometry, highlights and the small identification mark are
        # independent of the local print warp, including in the overlap.
        light, pitch = kw['light']
        base = light + _release(f, 169.5, 173.5) * (0.12 + 0.32 * (f * 0.013 % 1.0) - light)
        kw.update(light=(base, pitch), t=f / 30.0)
        parts = ('falls', 'standards', 'styles') if requested == 'flower' else (requested,)
        for part in parts:
            params = dict(kw, part=part, **joint(f, part, kw))
            e.flower(**params)

        if requested == 'anther':
            # f=0 in form.vert has a0=j=0 for any count. A single shallow
            # gold sheath therefore follows that same anther in perspective
            # and is hidden by nearer petals. It echoes the departing ember.
            reveal = _release(f, 174.0, 180.0)
            if reveal > 0.001:
                params.update(count=1, width=1.49 * kw['width'], rgbx='ffce47',
                              start=0.5 - 0.44 * reveal, end=0.5 + 0.44 * reveal)
                e.flower(**params)


def lamp(e, t):
    import wings7
    return wings7.lamp(_IrisPlate(e), t)


def light(e, t):
    import wings7
    return wings7.light(_IrisPlate(e), t)


DRAW = {'lamps': lamp, 'blaze': light}
