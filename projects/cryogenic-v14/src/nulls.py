from math import cos, pi, sin, sqrt



_DOLLY = (0.1387, 0.8467, 0.6987, 0.9321)
_REACH = (0.6200, 0.1285, 0.9650, 0.3197)
_LINGER = (0.3650, 0.4546, 0.5647, 0.5908)


def _ease(curve, x):
    # Invert the normalized cubic's time projection with analytic dx/du.
    # No endpoint clamp: shutter samples can travel across the cut.
    x1, y1, x2, y2 = curve
    a = 1.0 - 3.0 * x2 + 3.0 * x1
    b = 3.0 * x2 - 6.0 * x1
    c = 3.0 * x1
    u = x
    for _ in range(9):
        err = ((a * u + b) * u + c) * u - x
        slope = (3.0 * a * u + 2.0 * b) * u + c
        u -= err / slope
    v = 1.0 - u
    return u * (3.0 * v * (v * y1 + u * y2) + u * u)


def _run(x, length):
    # Integral of a raised-cosine velocity ramp.
    # C2 joins to stationary and constant-speed parent motion.
    if x <= 0.0:
        return 0.0
    if x >= length:
        return x - 0.5 * length
    return 0.5 * (x - length * sin(pi * x / length) / pi)


_REACH_END = _ease(_REACH, 0.85)


def gravity(f):
    # C05 F162-249. Retain the dolly entry, feather its clock rather
    # than stopping the entire rig. Parent and child overlap by 7f.
    clock = f + 2.0 - _run(f - 38.0, 30.0)
    t = clock / 55.0
    d = 0.955 * _ease(_DOLLY, t) + 0.045 * t

    # One accelerating reach. Its virtual endpoint lies beyond the cut.
    # Use the first 85% of the fitted reach to avoid its steep terminal hook.
    u = max(0.0, (f - 61.0) / 27.0)
    reach = _ease(_REACH, 0.85 * u) / _REACH_END
    p = u ** 3 * (0.72 + 0.28 * reach)

    # Independent lateral null: about 1.14 px/f through the scale waist.
    # Rational compression limits excursion without hitting a hard rail.
    # Stagger the vertical null so neither axis reverses at minimum scale.
    r = 62.0 - f
    panx = 0.16 * r + 0.98 * r / sqrt(1.0 + (r / 32.0) ** 2)
    pany = 0.16 * (f - 57.0)

    # Existing water_rig projection remains unchanged:
    # w = 1920 * (1.027 + 0.79 * (1 - d) + 0.349 * p)
    # Minimum background half-bleed is 80px; top bleed is at least 20px.
    return d, p, panx, pany


def carry(f):
    # Analytic release. Maximum speed occurs at the first exposure.
    # Integrate a single exponential with a small floor, then normalize.
    # The floor retains parallax at the cut without creating a second lobe.
    from math import expm1
    return (690.*expm1(-f/6.48)/expm1(-48./6.48) + 3.35*f)/850.8


def iris(f):
    q=carry(f)
    return 536.-850.8*q,3478.-422.*q,22.-37.*q


def iris_sky(ax,ay,w,f):
    # Register the daybreak directly to the same carrier with 21% parallax.
    bw=2920.+.32*(w-3100.)
    return 960.+.21*(ax-955.)-.5*bw,540.+.24*(ay-534.)-.291*bw,bw


def strip_x(j,f,d=None):
    return j*(47.-22.*carry(f))


def _dusk_width(f):
    # Exact V09 dusk_rig width, including its original stopped clocks.
    # These clamps reconstruct the source, not the new camera trajectory.
    a = _ease(_DOLLY, min(1.0, max(0.0, (f + 2.0) / 112.0)))
    b = _ease(_LINGER, min(1.0, max(0.0, (f - 8.0) / 109.0)))
    return 2021.0 + 618.0 * (1.0 - a) + 97.0 * (1.0 - b)


def ice(f):
    # C08+09 F361-485. Background-only correction; leave the actor,
    # contact rings and all dusk_rig world coordinates untouched.
    if f <= 78.0:
        return 0.0, 0.0, 0.0

    # Transfer the fitted parent to a linear child over 24 frames.
    # By f102 the parent samples source f90, before either old stop.
    carry = _run(f - 78.0, 24.0)
    base = _dusk_width(f)
    guide = _dusk_width(f - carry)

    # Right-edge registration: x + w = 1920 exactly.
    # A point at x1450 has a 470px lever arm from that edge.
    # Solve the scale loss for +0.25 px/f at that point, rather than
    # prescribing an arbitrary width animation.
    loss = guide * (0.25 * carry / 470.0)
    dw = guide - loss - base
    dx = -dw

    # Downward carry complements the receding scale. Last 22 frames
    # travel at sqrt(.25^2 + 1.07^2) ~= 1.10 px/f at the lake anchor.
    # At f124 the original -50 top becomes -13.62, still inside bleed.
    dy = 1.07 * carry
    return dx, dy, dw


def title(q):

    # Attenuate the residual distance progressively, retaining a finite
    # terminal derivative instead of the previous 31-frame stop.
    t = q / 72.0
    e = _ease(_DOLLY, t)
    projected = e + 0.75 * t * (1.0 - e)
    d = 0.93 * projected + 0.07 * t
    w = 3390.0 - 1326.0 * d

    # Independent eye null inherits the lake's direction and speed.

    # Keep type motion independent from drift.
    drift = 0.12 * q + 0.88 * _run(q - 28.0, 24.0) - 18.4
    eye_x = 1122.0 + 0.25 * drift
    eye_y = 313.0 + 1.07 * drift

    # Terminal width 2064 preserves the right-side registration margin:
    # eye_x = 1126.6 < 0.54 * 1.025 * 2064 - 9.
    left = eye_x - 0.58 * w
    top = eye_y - 0.25 * w
    return w, left, top, d
