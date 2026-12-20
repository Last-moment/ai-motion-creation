"""A spatial array experiment for the outer iris. Shared convergence in projection space.
Generated at render time.
"""

from math import radians as rad, sin, cos
from motions import travel as K, level
from curves import lut

ICE = 0x9FEAFF
SNOW = 0xF8FAF3
BLUE = 0x143ECC
CARMINE = 0xDF2047
NAVY = 0x031330
# Scalar zero-speed timing estimate based on 16.67% outgoing and 100% incoming influence.
ramp = lut((1 / 6, 0, 0, 1))


def flow(x):
    x = max(0, min(1, x)) * 4096
    i = min(4095, int(x))
    return ramp[i] + (x - i) * (ramp[i + 1] - ramp[i])


def project(angle, r, fold, bend, fly):
    # Tangent t, radial d and normal w of the slat after two independent rotations.
    ang = rad(angle)
    a, b = rad(fold), rad(bend)
    ex, ey = cos(ang), sin(ang)
    cx, cy = ex * r, ey * r

    def pt(u, v, z=0):
        t = u * cos(b) + z * sin(b)
        w = -u * sin(b) + z * cos(b)
        d = v * cos(a) - w * sin(a)
        w = w * cos(a) + v * sin(a) + fly
        q = 1480 / (1480 - w)
        return (cx + q * (d * ex - t * ey), cy + q * (d * ey + t * ex))

    return pt


def blades(h, x, y, r, t, a, s, co=ICE, version=4):
    if version == 0:
        return
    g = h.g
    if not h.ok(t, a):
        return
    d = K("rotate", t, 0, 18)
    spin = K("pressure", t, 0, 43)
    alpha = K("focus", t, 1, 6) * (1 - K("pressure", t, 43, 16)) * a
    if alpha < 0.003:
        return
    # Top-left and bottom-right avoid the lyric, meeting at mirrored 28 degree bearings.
    with h.at(x, y, -34 + spin * 12 - (1 - d) * 42):
        for side in [-1, 1]:
            for i in range(8):
                j = 7 - i if side == 1 else i
                first = 1.6 + 1.25 * j
                enter = K("rotate", t, first, 8)
                approach = flow((t - first) / 28.75)
                env = level(g.n, j * 4, 14)
                cut = K("pressure", t, 40 + (0.45 * (7 - j)), 12)
                if enter < 0.008:
                    continue
                fill = alpha * enter * (1 - cut)
                n = side * (-59 + spin * 39) + 16.6 * i - 6.3 * i * i
                tilt = (-1 if i % 3 else 1) * (46 + i * 3)
                fold = (-22 + 3 * s) + (1 - approach) * tilt - 15 * cut
                bend = (1 - approach) * n

                sweep = 90 * side + 22 + 6.90 * i + 1.4 * spin
                rise = (1 - approach) * (63 + 5 * i)
                if version == 1:
                    radius = r + 22 + rise + 13 * env
                    wid = 21 + 22 * env
                elif version in (2, 4):
                    radius = r + 15 + rise * 0.58 + 5 * env
                    wid = 9 + 12 * env
                else:
                    radius = r + 15 + rise * 0.52 + 7 * env
                    wid = 12 + 13 * env
                if version == 4:
                    # Clear the central tick and both lyric lines in projection.
                    wid = 10 + 12 * env
                    radius = r + 17 + rise * 0.54 + 5 * env
                    yr = y + radius * sin(rad(sweep - 34 + spin * 12 - (1 - d) * 42))
                    clearance = K("focus", yr, 79, 53) * (1 - K("focus", yr, 756, 41))
                    fill *= clearance
                    if fill < 0.002:
                        continue
                arc = sin(rad(2.95)) * radius
                pt = project(sweep, radius, fold, bend, (1 - approach) * 208)
                # The bevel and dark thickness remain visible edge-on. Glass and metal share geometry.
                thick = 3.5 if version == 1 else 2.5
                corners = [
                    (-arc, -wid * 0.53),
                    (arc, -wid * 0.53),
                    (arc, wid * 0.37),
                    (arc - 3, wid * 0.51),
                    (-arc, wid * 0.51),
                ]
                front = [pt(*p) for p in corners]
                back = [pt(*p, -thick) for p in corners]
                h.fill(back, NAVY, fill * 0.96)
                h.fill([front[0], front[1], back[1], back[0]], BLUE, fill)
                h.fill([front[1], front[2], back[2], back[1]], ICE, fill * 0.78)
                h.fill(front, 0x102345, fill * 0.58)
                # Counterphase of the two rows runs in opposite directions.
                v = 0.5 + 0.5 * cos(rad(t * 11 + side * 43 + 47 * j))
                th = 0.39 if version == 4 else 0.29 if version == 2 else 0.49
                q = (0.15 + 0.55 * v + 0.3 * env) * fill
                h.fill(front, ICE if j % 3 else SNOW, q * th)
                g.line(*front[0], *front[1], ICE, fill * (0.51 + v * 0.35), 1.36)
                g.line(*front[4], *front[3], SNOW, fill * (0.62 + v * 0.37), 1.54)
                if i in (0, 3, 6):
                    g.line(
                        *pt(-arc + 2, -wid * 0.43),
                        *pt(-arc + 2, wid * 0.31),
                        SNOW,
                        fill,
                        1.53,
                    )
                if i in (0, 7):
                    g.line(*pt(-3, 0), *pt(3, 0), CARMINE, fill, 3.1)
                if (version not in (2, 4) or i % 3 == 1) and enter > 0.9:
                    for m in range(3):
                        k = -arc + 4 + m * 3.9
                        g.line(
                            *pt(k, wid * 0.21),
                            *pt(k, wid * 0.44),
                            SNOW,
                            fill * 0.8,
                            1.43,
                        )
