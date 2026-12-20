"""Optical etchings for Cryogenic. Plates in film space. Each plate has its own clock.
All meter values are projected distances in design pixels, or relative audio envelopes.
"""

from math import sin, cos, radians, pi, atan2, hypot, degrees, sqrt
import skia as sk
from instruments import Instrument
from motions import travel as K, echo, VERT, pin, level, norm
import json
from score import P

BANDS = json.loads((P / "edit/spectrum.json").read_text())["centres"]
ICE = 0x9FEAFF
SNOW = 0xF8FAF3
BLUE = 0x143ECC
CARMINE = 0xDF2047
CITRUS = 0xFFB370
NAVY = 0x031330


def polar(rad, phase):
    w = radians(phase)
    return rad * cos(w), rad * sin(w)


def voice(n, j, ref=0):
    return (
        0.48 * level(n - ref, j)
        + 0.29 * level(n - ref - 1, j)
        + 0.15 * level(n - ref - 2, j)
        + 0.08 * level(n - ref - 3, j)
    )


def winglength(n):
    return hypot(*(a - b for a, b in zip(pin(n, 5)[:2], pin(n, 35)[:2])))


class Printer(Instrument):
    from vanes import blades as vanes

    def ok(self, t, a):
        return self.g.FUI and a > 0.005 and t > 0

    def fill(self, verts, col, a=1, stroke=0):
        if a <= 0.002:
            return
        g = self.g
        p = sk.Path().moveTo(*verts[0])
        for v in verts[1:]:
            if len(v) == 2:
                p.lineTo(*v)
            elif len(v) == 4:
                p.quadTo(*v)
            else:
                p.cubicTo(*v)
        g.c.drawPath(p.close(), g.paint(col, a, stroke))

    def iris_mark(self, x, y, h, ink, a, t, w=0, foil=None):
        g = self.g
        # A negative pupil cut across a two-leaf aperture. Sorted bodies never share a baseline.
        q = K("matrix", t, 0, 14)
        if q * a < 0.002:
            return
        with self.at(x, y, (-46 * (1 - q)), h / 60):
            for i in range(2):
                with self.at(0, (1 - q) * (-13 if i == 0 else 13), 180 * i) as c:
                    self.fill(
                        [
                            (-31, -31),
                            (-4, -21),
                            (7, -17, 8, -7),
                            (4, -9),
                            (-3, -14, -13, -13, -16, -5),
                            (-21, -10),
                        ],
                        ink,
                        a * q,
                        w,
                    )
                    self.fill(
                        [
                            (-31, -22),
                            (-17, -1),
                            (-11, 9, -3, 9),
                            (1, 8),
                            (-13, 22),
                            (-21, 21, -29, 14, -30, 7),
                        ],
                        ink,
                        a * q,
                        w,
                    )
            g.ring(0, 0, 13.5, 13.5, 0, ink, a * q, 2.0, 127 * q, 109 - t * 0.41)
            g.ring(0, 0, 13.5, 13.5, 0, ink, a * q, 2.0, 127 * q, -71 - t * 0.41)
            g.circle(0, 0, 6.7 * q, foil or ink, a)
            for i in (-1, 1):
                g.line(0, 25 * i, 0, 31 * i, ink, a * q, 1.8)
                g.box(i * 26 - 2, -i * 28 - 2, 5, 5, ink, a * q)

    def grid(
        self,
        x,
        y,
        step,
        ink,
        t,
        a=1,
        accent=None,
        ref=0,
        mode=0,
        delay=0.74,
        rows=4,
        cols=6,
    ):
        """Meter cells in shot time.
        Square = measured, hairline = empty. The outline is the 6 frame peak hold."""
        g = self.g
        if not self.ok(t, a):
            return
        for j in range(cols):
            v = voice(g.n, int(31 * j / (cols - 1)), ref)
            peak = max(
                level(g.n - ref - u, int(31 * j / (cols - 1))) for u in [0, 2, 4, 6]
            )
            for i in range(rows):
                ix = j + i * cols
                k = K("matrix", t, ix * delay, 16)
                if k < 0.002:
                    continue
                px = x + j * step
                py = y + i * step + step * 1.91 * (1 - k)
                sw = step * 0.77 * k
                hot = (rows - i - 0.48) / rows
                on = v >= hot
                if mode == 1:
                    on = (i + j + int(g.n / 5)) % 6 == 0 or j == round((cols - 1) * v)
                if mode == 2:
                    on = (i + j) % 2 == 0
                if on:
                    color = (
                        accent if accent and (i == 0 or (ix + 13) % 17 == 1) else ink
                    )
                    g.box(px - sw / 2, py - sw / 2, sw, sw, color, a * k)
                elif peak >= hot and not mode:
                    g.c.drawRect(
                        sk.Rect.MakeXYWH(px - sw / 2, py - sw / 2, sw, sw),
                        g.paint(ink, a * 0.70 * k, 1.25),
                    )
                elif mode == 2:
                    g.line(
                        px - sw * 0.32, py, px + sw * 0.32, py, ink, a * k * 0.85, 1.52
                    )
                else:
                    g.circle(px, py, 1.29 * k, ink, a * 0.64)

    def folio(self, x, y, w, name, index, t, co, a=1, accent=None, angle=0):
        if not self.ok(t, a):
            return
        g = self.g
        ac = accent or co
        d = K("matrix", t, 0, 15)
        lt = K("trim", t, 1, 14)
        with self.at(x, y, angle, w / 360):
            self.iris_mark(29, -1, 55, co, a, t, foil=ac)
            g.line(76, -29 * d, 76, 29 * d, co, a * 0.69, 1.46)
            self.type.sub(
                name, 96, -11, 170, 21, co, t, a, 0, 9, face="P", tracking=-32
            )
            self.type.sub(
                "CRYOGENIC",
                96,
                17,
                112,
                11.8,
                co,
                t,
                a * 0.94,
                1,
                9,
                face="M",
                tracking=84,
            )
            for j in range(4):
                q = K("matrix", t, j + 2, 9)
                if q > 0:
                    g.line(
                        224 + j * 11,
                        24,
                        224 + j * 11 + 9 * q,
                        24 - 15 * q,
                        co if j == 0 else ac,
                        a * q,
                        (1.8, 3, 6, 1.7)[j],
                    )
            g.text(str(index), 326, -3 + 22 * (1 - d), 49, "H", co, 61, a * d, -48)
            g.line(289, 29, 289 + 68 * lt, 29, co, 0.77 * a, 1.38)
            g.box(279, -27, 5 * lt, 5 * lt, ac, a)
            g.line(278, -16, 278, 20 * lt - 15, co, 0.7 * a, 1.34)

    def calendar(self, x, y, w, ink, t, q=0, accent=None, a=1):
        if not self.ok(t, a):
            return
        g = self.g
        n = g.n
        ac = accent or ink
        v = K("matrix", t, 0, 17)
        reveal = K("trim", t, 2, 13)
        with self.at(x, y, 0, w / 310):
            self.grid(4, -20, 13.5, ink, t + 1, a, ac, delay=0.56)
            g.line(92, -27 * v, 92, 27 * v, ink, a * 0.64, 1.6)
            if n in VERT:
                label = "SPAN"
                unit = "PX"
                readout = round(winglength(n))
                phase = min(1, readout / 1290)
            else:
                # Dominant 1/3-octave-like band. Read quantised for 5 Hz display stability.
                entry = (n // 6) * 6
                ch = max(
                    range(32), key=lambda j: sum(level(entry - u, j) for u in range(7))
                )
                label = "BAND"
                unit = "HZ"
                readout = round(BANDS[ch])
                phase = ch / 31
            g.text(label, 111, -14, 14.5, "P", ink, 68, a * v, -16, 0)
            g.text(f"{readout:04d}", 109, 14, 22.4, "M", ink, 74, a * reveal, 0, 0)
            g.text(unit, 191, 14, 14.2, "M", ink, 26, a * reveal, 30, 0)
            self.route(
                [(195, -14), (219, -14), (228, -23), (241, -23)],
                t - 2,
                10,
                ink,
                a * 0.92,
                1.67,
                dot=2.85,
                front=ac,
            )
            with self.at(274, 1, -82):
                g.ring(0, 0, 28, 28, 0, ink, a * v * 0.76, 1.65, 317 * v, -28)
                g.ring(0, 0, 27, 27, 0, ac, 0.94 * a, 6.1, (62 + 204 * phase) * v, -12)
                for i in range(12):
                    g.line(
                        *polar(32, i * 30),
                        *polar(39 if i % 3 == 0 else 35, i * 30),
                        ink,
                        0.87 * a * v,
                        1.7,
                    )
                self.iris_mark(0, 0, 29, ink, a, t + 2, foil=ac)

    def thermograph(
        self, x, y, w, h, t, ink, a=1, align=0, accent=None, ref=0, sign=-1
    ):
        if not self.ok(t, a):
            return
        g = self.g
        ac = accent or ink
        k = K("rotate", t, 0, 16)
        with self.at(x, y, align):
            # Alternate micro / full exposure to allow titles to breathe.
            if w <= 130:
                self.grid(
                    4,
                    sign * h * 0.89 if sign < 0 else 3,
                    min((w - 7) / 8, h / 4),
                    ink,
                    t,
                    a,
                    ac,
                    ref,
                    0,
                    0.36,
                    4,
                    9,
                )
                return
            steps = 32 if w >= 275 else 21
            step = w / (steps - 1)
            ends = []
            for j in range(steps):
                b = round(j * 31 / (steps - 1))
                f = norm((steps + 2) * k - j)
                if f <= 0:
                    continue
                vol = voice(g.n, b, ref)
                m = 2 + max(h - 3, 1) * vol**1.49
                peak = (
                    2
                    + max(h - 3, 1)
                    * max(level(g.n - ref - u, b, 15) for u in [0, 2, 4, 6]) ** 1.42
                )
                px = step * j
                py = m * sign * f
                ends.append((px, py))
                color = ac if vol >= 0.72 else ink
                g.line(px, 0, px, py, color, a * 0.52 * f, 1.57)
                g.box(px - step * 0.29, py - 1.9, step * 0.58, 3.8, color, a * f)
                if j % 4 == 0 and w >= 180:
                    g.line(px, -sign * 3, px, -sign * 7, ink, 0.89 * a * f, 1.65)
                if peak > m + 6:
                    g.circle(px, (peak + 1) * sign * f, 1.68, ac, 0.89 * a * f)
            if len(ends) > 1:
                g.path2(ends, ink, 0.81 * a, 1.55)
            g.line(-1, 0, w * k, 0, ink, 0.84 * a, 1.49)
            if w > 300:
                pos = w * (0.5 - 0.46 * cos(t * 0.077)) * k
                g.line(pos, sign * (h + 5), pos, -6 * sign, ac, a * 0.85, 2.08)
                g.box(pos - 3.5, sign * (h + 7) - 3.5, 7, 7, ac, a)

    def sector(self, r0, r1, start, extent, ink, a=1, hi=0, fall=1):
        """Directional silver deposited only between two concentric arcs."""
        if extent < 0.08 or r1 < 1 or a < 0.003:
            return
        g = self.g
        r0 = max(0.1, r0)
        p = sk.Path().arcTo(sk.Rect.MakeLTRB(-r1, -r1, r1, r1), start, extent, True)
        p.arcTo(
            sk.Rect.MakeLTRB(-r0, -r0, r0, r0), start + extent, -extent, False
        ).close()
        x1 = polar(r1, start)
        x2 = polar(r1, start + extent)
        if fall < 0:
            x1, x2 = x2, x1
        if abs(x1[0] - x2[0]) + abs(x1[1] - x2[1]) < 0.05:
            return
        paint = sk.Paint(
            AntiAlias=True,
            Shader=sk.GradientShader.MakeLinear(
                [x1, x2],
                [
                    g.C(ink, 0.007 * a),
                    g.C(ink, 0.18 * a),
                    g.C(hi or ink, 0.97 * a),
                    g.C(hi or ink, a),
                ],
                [0, 0.53, 0.988, 1],
            ),
        )
        g.c.drawPath(p, paint)

    def registration(self, x, y, r, ink, a, t, accent=None, angle=0, frame=True):
        if not self.ok(t, a):
            return
        g = self.g
        ac = accent or ink
        p = K("matrix", t, 0, 14)
        with self.at(x, y, angle + (1 - p) * -47) as c:
            if frame:
                for j in range(4):
                    g.path2([(-r, r * 0.31), (-r, r), (-r * 0.31, r)], ink, a * p, 1.62)
                    c.rotate(90)
            for j in range(4):
                g.line(0.62 * r, 0, r * 1.44, 0, ink, 0.87 * a * p, 1.35)
                c.rotate(90)
            g.box(-r * 0.22, -r * 0.22, 0.44 * r, 0.44 * r, ac, a * p)
            if r > 18:
                g.ring(0, 0, r * 0.64, r * 0.64, 0, ink, 0.68 * a, 1.45, 234 * p, t * 3)

    def roll(self, x, y, rad, t, co, a=1, rotation=0, mix=1, thick=13, span=300, out=0):
        if not self.ok(t, a) or rad < 6:
            return
        g = self.g
        head = K("trim", t, 0, 19)
        spin = K("rotate", t, 0, 17)
        press = K("pressure", t, 8, 14)
        out = norm(out)
        start = rotation - 233 * (1 - spin) + out * 98
        extent = min(span * head * (1 - out * 0.79), 357)
        a *= 1 - 0.84 * out
        wt = (
            1.5
            + thick * mix * (0.66 * head + 0.34 * press)
            + out * min(11, 0.45 * thick)
        )
        # A foil line registers 2f behind the front blade.
        with self.at(x, y, start) as c:
            g.ring(0, 0, rad, rad, 0, co, 0.75 * a, 1.53, extent)
            g.ring(
                0,
                0,
                rad - wt - 4,
                rad - wt - 4,
                0,
                co,
                0.53 * a,
                1.53,
                extent * 0.82,
                extent * 0.15,
            )
            for j, (s, v, rate) in enumerate(
                [(0, 0.31, 1), (0.35, 0.13, -1), (0.635, 0.307, 1)]
            ):
                size = wt * (1 if j == 0 else 0.67 if j == 1 else 0.49)
                self.sector(
                    rad - size - 1, rad - 1, extent * s, extent * v, co, a, fall=rate
                )
                g.ring(
                    0,
                    0,
                    rad - 0.5 * size,
                    rad - 0.5 * size,
                    0,
                    co,
                    a,
                    size,
                    min(12, extent * 0.057),
                    extent * (s + 0.63 * v),
                )
            for z in range(11):
                j = 13 - z
                e = (extent * 0.611) - j * min(1.45, extent * 0.014)
                g.ring(
                    0,
                    0,
                    rad - wt * 0.45,
                    rad - wt * 0.45,
                    0,
                    co,
                    a * (0.56 + 0.044 * z),
                    max(2, wt * 0.73),
                    min(1.05, extent * 0.0073),
                    e,
                )
            for z in [0, extent * 0.337, extent * 0.654, extent]:
                g.line(*polar(rad - wt - 6, z), *polar(rad + 8, z), co, a, 2.3)
                g.circle(*polar(rad + 8, z), 2.64, co, a)
            loc = extent * 0.41 + (0.092 * extent) * K("pressure", t, 7, 55)
            self.fill(
                [
                    polar(rad + 3, loc),
                    polar(rad + 15, loc - 1.67),
                    polar(rad + 15, loc + 1.67),
                ],
                co,
                a,
            )
            if thick > 8 and rad > 150:
                self.sector(
                    rad + 4,
                    rad + wt * 0.58 + 7,
                    extent * 0.68,
                    extent * 0.254,
                    co,
                    a * 0.34,
                )
                for i in range(19):
                    theta = extent * 0.73 + i * extent * 0.011
                    g.line(
                        *polar(rad + 3, theta),
                        *polar(rad + (14 if i % 6 == 0 else 8), theta),
                        co,
                        a * 0.8,
                        1.55,
                    )
            if rad > 78:
                self.registration(*polar(rad, extent), 10, co, a, t + 1, angle=extent)

    def cage(self, x, y, r, t, col, a, turn=0, escape=0):
        """A dial reduced to an armillary projection. Sparse pole, sampled orbit and a split shadow."""
        if not self.ok(t, a):
            return
        g = self.g
        d = K("rotate", t, 0, 22)
        u = K("pressure", t, 5, 54)
        out = norm(escape)
        r = r * (0.92 + 0.08 * d)
        a *= 1 - out * 0.88
        with self.at(x, y, turn + (1 - d) * -63) as c:
            # Each arc actually approaches the projection axis. Keep the centre quiet.
            for j in range(2):
                ph = 15 + j * 166 + 13 * u
                self.sector(
                    r * 0.795, r * 0.978, ph, 91 * d, col, a * 0.3, fall=(-1) ** j
                )
                g.ring(
                    0, 0, 0.978 * r, 0.978 * r, 0, col, a * 0.61, 1.44, 130 * d, ph - 27
                )
                g.ring(0, 0, 0.795 * r, 0.795 * r, 0, col, a * 0.58, 1.41, 89 * d, ph)
                for i in [0, 1, 2, 3]:
                    ax = ph + i * 30 * d
                    g.line(
                        *polar(r * 0.7, ax), *polar(r * 1.04, ax), col, a * 0.8, 1.31
                    )
                    g.circle(*polar(r * 0.79, ax), 2.64, col, a * 0.82)
            for j in range(5):
                theta = 17 + u * 34 + 30 * j
                rr = (0.8 + 0.051 * j) * r
                g.ring(
                    0,
                    0,
                    rr,
                    rr * (0.25 + 0.08 * j + 0.13 * u),
                    theta,
                    col,
                    0.56 * a,
                    1.56,
                    207 * d,
                    6 * j + 19,
                )
            for j in range(8):
                phase = j * 45 + 3 * (1 - u)
                ax, ay = polar(r, phase)
                if j % 2:
                    self.registration(
                        ax, ay, 11, col, a * 0.97, t - j * 0.55, angle=-turn
                    )
                else:
                    g.circle(ax, ay, 5, col, a * d)
                if j in (0, 2, 5):
                    g.line(ax, ay, *polar(r * 0.76, phase + 38), col, a * 0.72, 1.32)
                    g.circle(*polar(r * 0.76, phase + 38), 4, col, a * d)
            c.rotate(-turn)
            # Fine sparse, fixed-orientation latitudes. Dissolve into single dots before exit.
            for i in range(2):
                cx, cy = polar(0.965 * r, 147 + 180 * i + turn)
                g.line(cx - 29, cy, cx + 29, cy, col, a * 0.85, 1.41)
                g.line(cx, cy - 12, cx, cy + 12, col, a * 0.85, 1.41)

    def orbitfield(self, x, y, rx, ry, t, co, a, angle=0, amount=12, spin=0):
        if not self.ok(t, a) or rx < 12:
            return
        g = self.g
        q = K("matrix", t, 0, 19)
        with self.at(x, y, angle):
            # Multiple dephased water-line ellipses as intaglio. No random orientation per frame.
            for j in range(amount):
                v = K("rotate", t, j * 1.18, 18)
                if v <= 0.002:
                    continue
                phase = j / (amount - 1)
                rt = 0.48 + 0.5 * phase
                r1 = rx * rt
                r2 = ry * (0.42 + 0.49 * phase)
                cy = ry * 0.18 * cos(3 * phase + spin * 0.017)
                g.ring(
                    0,
                    cy,
                    r1,
                    r2,
                    0,
                    co,
                    a * (1 - 0.42 * phase),
                    1.51,
                    359 * v,
                    spin + 13 * j,
                )
            # One material line with a braided edge; phase stays tied to the camera.
            for off in (-1, 1):
                points = []
                for i in range(int(176 * q) + 1):
                    ph = i * 2 * pi / 176
                    corr = sin(5 * ph + spin * 0.021) * (0.043 + 0.015 * cos(17 * ph))
                    sx = rx * 0.78 * (1 + corr * off) * cos(ph)
                    sy = (
                        ry * 0.73 * (1 + corr * off) * sin(ph)
                        + ry * 0.27 * cos(3 * ph + spin * 0.036) * off
                    )
                    points.append((sx, sy))
                if len(points) > 3:
                    g.path2(points, co, 0.78 * a, 1.42)
            for j in [0, 1, 2]:
                phase = radians(spin + 120 * j)
                px = rx * 0.98 * cos(phase)
                py = ry * 0.91 * sin(phase)
                g.circle(px, py, 3.46 * q, co, a)
                if rx > 350:
                    self.registration(px, py, 9, co, 0.91 * a, t - 4)

    def wingplan(self, x, y, t, a):
        """Measure the actual two landmarks from the projected ice pass."""
        g = self.g
        if g.n not in VERT or not self.ok(t, a):
            return
        q = K("rotate", t, 0, 21)
        with self.at(x, y):
            s1 = pin(g.n, 5)
            s2 = pin(g.n, 35)
            angle = degrees(atan2(s2[1] - s1[1], s2[0] - s1[0]))
            self.orbitfield(0, 41, 212, 22, t - 1, BLUE, a * 0.65, 0, 4, 4 * t)
            g.ring(0, 0, 96, 96, 0, BLUE, a * 0.61, 1.46, 155 * q, 193)
            g.ring(0, 0, 112, 112, 0, BLUE, a * 0.67, 1.53, 140 * q, 203)
            self.sector(96, 112, 185, 131 * q, BLUE, a * 0.58)
            self.wing(0, -10, 69, BLUE, q, a, angle * 0.91)
            with self.at(0, -12, angle * 0.91):
                hw = min(188, max(25, winglength(g.n) * 0.22)) * q
                for sign in (-1, 1):
                    v = hw * sign
                    g.line(sign * 69 * q, 0, v, 0, BLUE, a * 0.9, 1.67)
                    g.line(v, -29 * q, v, 26 * q, NAVY, 0.86 * a, 1.44)
                    g.box(v - 4, -4, 8, 8, CARMINE, a * q)
                    g.text(
                        "L" if sign < 0 else "R",
                        v + sign * 21,
                        1,
                        14,
                        "M",
                        NAVY,
                        11,
                        a * q,
                    )
            g.line(-260, 52 * q, -210, 52 * q, NAVY, 0.76 * a * q, 1.43)
            g.line(260, 52 * q, 210, 52 * q, NAVY, 0.76 * a * q, 1.43)
            g.text("WINGSPAN", 0, 86, 15.4, "P", NAVY, 159, a * q, 128)
            for i in range(3):
                theta = 218 + 42 * i
                g.line(*polar(95, theta), *polar(117, theta), NAVY, a * q, 1.83)

    def probe(self, x, y, t, a, s, hot):
        """Filter nodes attached to the two traces in SILENT NOISE. x,y is the optical centre."""
        if not self.ok(t, a):
            return
        g = self.g
        q = K("rotate", t, 0, 15)
        u = K("pressure", t, 0, 31)
        with self.at(x, y):
            g.grad(0, 0, 218, NAVY, 0.85 * a * q, 154)
            with self.at(0, 0, 0, q * 0.92 + 0.08):
                for i in (-1, 1):
                    self.sector(
                        46,
                        68,
                        36 + 90 * i - 36 * s * u,
                        108,
                        ICE,
                        0.91 * a,
                        hi=SNOW,
                        fall=i,
                    )
                g.ring(0, 0, 67, 67, 0, SNOW, a * 0.77, 1.8, 300 * q, 42 - 28 * u)
                g.ring(0, 0, 44, 44, 0, SNOW, 0.77 * a * q, 1.51)
                for j in range(24):
                    g.line(
                        *polar(72, 15 * j),
                        *polar(79 if j % 3 == 0 else 75, 15 * j),
                        ICE,
                        a * q,
                        1.53,
                    )
                self.registration(
                    0, 0, 29, SNOW, a * q, t, CARMINE, angle=45 * s * (1 - u)
                )
                angle = (-209 + 147 * u) * s + 19 * hot
                ax, ay = polar(65, angle)
                g.line(0, 0, ax, ay, SNOW, a * 0.97, 1.55)
                g.box(ax - 6, ay - 6, 12, 12, CARMINE, a)
                g.circle(ax, ay, 11, SNOW, a, 1.41)
                g.grad(0, 0, 28 + 27 * hot, 0x9666FF, 0.64 * a, blend=True)
                g.starlet(0, 0, 16 + 12 * hot, SNOW, a * q, 3)
            with self.at(136 * s, 0):
                self.grid(
                    -25,
                    -29,
                    10.2,
                    SNOW,
                    t - 3,
                    a,
                    CARMINE,
                    7 if s < 0 else 0,
                    0,
                    0.52,
                    4,
                    6,
                )
                g.text("HI" if s > 0 else "LO", -21, 30, 13.4, "M", ICE, 22, a * q)
                g.text("02" if s > 0 else "01", 17, 30, 14.6, "P", SNOW, 22, a * q)
            g.line(-91, 94, (-91 + 182 * q), 94, SNOW, 0.79 * a, 1.34)
            g.line(0, 89, 0, 100, SNOW, a * q, 1.4)
            if s > 0:
                seq = range(16, 32)
            else:
                seq = range(16)
            for i, j in enumerate(seq):
                v = voice(g.n, j)
                py = 94 + v**1.48 * 21
                g.line(
                    -83 + 11 * i,
                    94,
                    -83 + 11 * i,
                    py,
                    ICE if v < 0.82 else CARMINE,
                    a * q,
                    3.21,
                )
            for i in (-1, 1):
                g.circle(94 * i, 94, 3.5 * q, SNOW, a)

    def irisgate(self, s, eye, h, t, a, hit):
        """Optical shutters. Mounted in the portrait slit, before its clipping surface is restored."""
        if not self.ok(t, a):
            return
        g = self.g
        q = K("matrix", t, 0, 18)
        v = K("pressure", t, 4, 31)
        with self.at(960 + s * 837, 534):
            g.grad(0, 0, 199, NAVY, 0.71 * a * q, h * 1.74)
            for i in range(2):
                j = i * 2 - 1
                g.path2(
                    [
                        (s * 49, j * (h - 26)),
                        (s * 49, j * (h - 13)),
                        (-s * 16, j * (h - 13)),
                    ],
                    SNOW,
                    a * q,
                    2.26,
                )
                g.line(-s * 37, 82 * j, s * 26, 82 * j, SNOW, 0.73 * a * q, 1.41)
            for i in range(14):
                m = voice(g.n, 2 * i)
                sz = 9 + m**1.32 * 47
                y = (i - 6.5) * 10.7
                if i % 3 == 1:
                    g.line(-s * 41, y, -s * 44, y, ICE, a * q, 1.6)
                g.line(
                    -s * 31,
                    y,
                    -s * 31 + sz * s * q,
                    y,
                    SNOW,
                    a * (0.45 + 0.55 * m),
                    3.2,
                )
                g.box((sz - 31) * s * q - 2.47, y - 2.48, 4.94, 4.94, CARMINE, a * q)
            mark = (-1 if s < 0 else 1) * (-58 + 111 * v + 18 * hit)
            g.line(41 * s, -81, 41 * s, 81, ICE, a * q, 1.52)
            self.fill(
                [(s * 41, mark), (s * 57, mark - 9), (s * 57, mark + 9)], CARMINE, a * q
            )
            g.text("R" if s > 0 else "L", 0, -105, 14.5, "P", SNOW, 12, a * q, 73)
            self.grid(-22, 94, 8.7, SNOW, t, a, ICE, 3 if s < 0 else 0, 0, 0.37, 4, 6)

    def fall(self, cx, cy, xc, yc, w, t, opacity):
        """The refractive caustic is the vanishing point. Coordinates derived from the original plate."""
        if not self.ok(t, opacity):
            return
        g = self.g
        q = K("rotate", t, 0, 28)
        v = K("pressure", t, 8, 53)
        a = opacity * q
        # Meridians resolve through the perspective field, then retract before the lyric rails close.
        g.c.save()
        g.c.clipRect(sk.Rect.MakeLTRB(442, 0, 1492, 1022), True)
        for sign in (-1, 1):
            for j in range(3):
                r0 = 410 + j * 68
                y1 = yc + (-4 + j * 6)
                x1 = xc + r0 * sign
                tm = t - 5 - j * 2.34
                tail = K("return", t, 62, 17)
                pts = [
                    (cx, cy),
                    (cx + 90 * sign, cy + 222, xc + sign * r0 * 0.88, yc - 266, x1, y1),
                ]
                self.route(
                    pts,
                    tm,
                    31,
                    ICE,
                    a * (0.54 if j == 2 else 0.27),
                    1.32,
                    tail,
                    "focus",
                    2.91 if j == 2 else 0,
                    SNOW,
                )
                if j == 2 and v > 0.016:
                    # Follow the same cubic across breaths; never use an independent random walk.
                    for z in range(3):
                        h = (z + 0.29 + 0.62 * v) / 3
                        x0 = (
                            cx * (1 - h) ** 3
                            + 3 * (cx + 90 * sign) * h * (1 - h) ** 2
                            + 3 * (xc + sign * r0 * 0.88) * h * h * (1 - h)
                            + x1 * h**3
                        )
                        y0 = (
                            cy * (1 - h) ** 3
                            + 3 * (cy + 222) * h * (1 - h) ** 2
                            + 3 * (yc - 266) * h * h * (1 - h)
                            + y1 * h**3
                        )
                        if sign < 0 or z != 0:
                            self.registration(
                                x0,
                                y0,
                                8 + 4 * z,
                                SNOW,
                                a * v * (1 - tail),
                                tm - 12,
                                ICE,
                                frame=(z != 1),
                            )
            g.circle(xc + 420 * sign, yc, 4, SNOW, 0.85 * a)
        g.c.restore()

    def thread(self, t, lx, ly, a):
        """Seven- and nine-tenth-depth lines split at the crest then touch the water."""
        if not self.ok(t, a):
            return
        g = self.g
        u = K("pressure", t, 1, 14)
        q = K("rotate", t, 0, 9)
        hot = echo(g.n, [383, 387], 1.68, 4.1)
        # Branch, refractive scar and reflected third point.
        with self.at(lx, ly):
            for s in (-1, 1):
                g.line(0, 0, 639 * s * q, 0, SNOW, 0.89 * a, 1.88 + hot * 1.8)
                g.line(88 * s, -4, 377 * s * q, -4, ICE, 0.56 * a, 1.6)
                for j in range(3):
                    d = K("matrix", t, 1 + j, 17)
                    py = -(46 + 24 * j) * (1 - 0.69 * u)
                    self.route(
                        [(0, 0), (s * (116 + 23 * j), py), (s * (224 + j * 16), py)],
                        t - j * 1.5 - 1,
                        10,
                        ICE,
                        a * (1 - 0.2 * j),
                        1.46,
                        0,
                        "matrix",
                        3,
                        SNOW,
                    )
                g.line(s * 107 * q, 7, s * 107 * q, 27, ICE, a * 0.51 * q, 1.43)
                g.circle(s * 107 * q, 27, 2.35, SNOW, 0.91 * a * q)
            g.grad(0, 0, 421, 0x007AFF, 0.35 * a, 44, True)
            g.grad(0, 0, 189 + 114 * hot, SNOW, 0.76 * a, 9 + 9 * hot, True)
            self.registration(0, 0, 22, SNOW, a, t, ICE, 45 * (1 - u))
            g.starlet(0, 0, 47 + 32 * hot, SNOW, a * q)

    def cell(
        self, ch, x, y, r0, t, co, paper, number, rev=0, over=0, label="", angle=0
    ):
        """Foil type slug: slight mechanical misregister, a split rail and two opposing register cuts."""
        g = self.g
        if t < -2:
            return
        q = K("rotate", t, -1.3, 11.7)
        side = 1 if x > 960 else -1
        outer = x < 310 or x > 1580
        drift = side * (161 if outer else 233) * (1 - K("tile", t, 0, 13))
        r = 1 if not rev else -1
        shade, fg = (co, paper) if rev else (paper, co)
        with self.at(
            x + drift, y - (1 - q) * r * 47, angle + (1 - q) * r * 4, r0 / 236
        ) as c:
            if not g.FUI:
                fg = co
            else:
                # Upper edge opens as an engraved, reversed two-point fold.
                u = K("matrix", t, 1, 13)
                rot = K("rotate", t, 1, 11)
                pts = [
                    (-118, -118),
                    (97, -118),
                    (118, -97),
                    (118, 118),
                    (-99, 118),
                    (-118, 99),
                ]
                shadow = co if rev == 0 else BLUE
                with self.at((7 + 9 * (1 - rot)) * side, 9 + 12 * (1 - rot)):
                    self.fill(pts, shadow, 0.62 * q, 1.72)
                self.fill(pts, shade, q)
                self.route(pts + [pts[0]], t + 2, 14, co, q, 2.65, curve="trim")
                self.fill([(97, -118), (118, -97), (97, -97)], fg, 0.96 * u)
                for j in range(3):
                    d = K("matrix", t, j + 2, 9)
                    g.line(
                        -106 + j * 8,
                        -97,
                        -100 + j * 8,
                        -109,
                        fg,
                        q * d,
                        (1.66, 3.72, 1.72)[j],
                    )
                g.line(-75, -103, 73 * rot, -103, fg, q * 0.56, 1.21)
                g.text(number, 0, 98, 13.4, "M", fg, 25, q, 38)
                for i in (-1, 1):
                    g.line(i * 21, 98, i * (21 + 65 * u), 98, fg, q * 0.82, 1.5)
                    g.box(i * 92 - 3, 94.5, 6.3, 6.3, fg, q)
                    g.line(i * 109, -51 * rot, i * 109, -35 * rot, fg, 0.74 * q, 1.55)
                    g.line(i * 109, 29 * rot, i * 109, 45 * rot, fg, 0.74 * q, 1.55)
            self.type.kanji(
                ch, 0, -4.3, 167, 175, fg, t, 0, "U" if not rev else "J", q, r
            )
            if label:
                self.type.sub(label, 0, -142, 154, 14, co, t, q, 4, 10, align=0.5)
            if g.FUI and over > 0:
                for j in range(4):
                    v = K("matrix", over, j * 0.11, 0.67)
                    g.box(-118, j * 59 - 118, 236 * v, 59, fg, 0.97)

    def limbus(self, x, y, rad, t, a, s, co=ICE):
        """A graduated limbus with a suspended catacaustic. Leave a left-centre zone free of marks."""
        g = self.g
        if not self.ok(t, a):
            return
        d = K("rotate", t, 0, 18)
        spin = K("pressure", t, 0, 43)
        with self.at(x, y, -34 + spin * 12 + (1 - d) * -42) as c:
            for j in [-1, 1]:
                g.ring(
                    0, 0, rad + 7, rad + 7, 0, co, a * 0.49, 1.51, 126 * d, 18 + 90 * j
                )
                self.sector(
                    rad - 38,
                    rad,
                    90 * j - 18,
                    121 * d,
                    co,
                    0.71 * a,
                    SNOW,
                    fall=-1 if j < 0 else 1,
                )
                self.sector(rad - 42, rad - 39, 90 * j + 13, 65 * d, SNOW, a, fall=j)
                for m in range(24):
                    v = K("matrix", t, (23 - m) * 0.27, 14)
                    th = 90 * j + 19 + m * 2.21
                    z = m % 5 == 0
                    r0 = rad + 2
                    col = SNOW if z else co
                    g.line(
                        *polar(r0, th),
                        *polar(r0 - 21 * v if z else r0 - 10 * v, th),
                        col,
                        a * v * (1 if z else 0.79),
                        1.72 if z else 1.33,
                    )
                k = rad - 19
                l = 90 * j + 39 + spin * 33
                g.line(*polar(rad - 51, l), *polar(rad + 18, l), SNOW, a * d, 1.89)
                g.circle(*polar(k, l), 5.93, SNOW, a * d)
                ax, ay = polar(rad + 16, l)
                self.registration(ax, ay, 8.31, SNOW, a, t + 2, CARMINE, angle=l + 45)
            # An aperture mark pulses just ahead of the score line.
            for j in range(3):
                ax, ay = polar(rad + 43, -17 + 32 * j)
                m = K("matrix", t, 4 + j * 1.2, 14)
                g.circle(ax, ay, 2.41 * m, co, a)
                if j == 1:
                    g.ring(ax, ay, 9, 9, 0, co, a, 1.45, 278 * m, -14 + s * 19)

    def margin(self, x, y, sgn, t, a, u):
        if not self.ok(t, a):
            return
        g = self.g
        k = K("rotate", t, 0, 19)
        with self.at(x, y, 90 * sgn):
            # Gate, orientation and two row labels. No second copy of the title.
            self.iris_mark(-424, 0, 46, SNOW, a, t + 7, foil=CARMINE)
            g.text("IN" if sgn > 0 else "OUT", -345, 0, 15, "W", SNOW, 54, a * k, 120)
            g.line(-289, 0, -289 + 149 * k, 0, ICE, 0.71 * a, 1.4)
            g.circle(-140, 0, 3.6 * k, SNOW, a)
            for j in range(35):
                px = 104 + j * 9
                sp = K("matrix", t, j * 0.23, 13)
                on = abs(j / 34 - u) < 0.044
                col = CARMINE if on else SNOW
                size = 17 if j % 5 == 0 or on else 7
                g.line(px, -6, px, size * sp - 6, col, a * sp, 2.15 if on else 1.51)
            self.registration(448, 0, 13, SNOW, a, t + 5, angle=45)
            g.line(-87, -12, -87, 12, ICE, a * k, 1.38)
            g.line(85, -12, 85, 12, ICE, a * k, 1.38)

    def captiontrack(self, x, y, t, a):
        """Split digital scale on actual wing span. Lower ledge tied to each projected CG vertex."""
        g = self.g
        if not self.ok(t, a) or g.n not in VERT:
            return
        balance = K("pressure", t, 4, 68)
        q = K("rotate", t, 0, 17)
        steps = 16
        with self.at(x, y):
            g.text("Δ", 1, 0, 19, "L", SNOW, 20, a * q)
            px = winglength(g.n)
            value = min(1, px / 1650)
            g.text(f"{round(px):04d}", 73, -1, 23, "M", SNOW, 80, a * q, 0)
            g.text("PX", 146, -1, 13.4, "M", ICE, 26, a * q, 12)
            g.line(0, 20, 323 * q, 20, ICE, 0.72 * a, 1.36)
            for j in range(steps):
                v = K("matrix", t, j * 0.66, 15)
                active = (j + 0.61) / steps < value
                u = (j + 0.5) / steps
                g.box(
                    182 + j * 9.25,
                    8 - 20 * v,
                    6,
                    20 * v,
                    SNOW if active else ICE,
                    a * (0.95 if active else 0.31),
                )
            self.registration(324 * balance, 20, 8.5, SNOW, a, t, ICE)

    def sweepglass(self, tx, ty, f, a):
        """Split three optical groups from the fixed line, then drift between glass and ribbon."""
        if not self.ok(f, a):
            return
        g = self.g
        t = f
        with self.at(tx, ty):
            for s in (-1, 1):
                for i in range(3):
                    u = K("matrix", t, 9 + i * 1.45 + s, 14)
                    y = s * (4 + i * 6) * u
                    self.route(
                        [
                            (0, y),
                            (s * (71 + 24 * i), y),
                            (s * (118 + 24 * i), 0),
                            (s * 216, 0),
                        ],
                        t - i * 1.45 - s - 8,
                        20,
                        ICE,
                        a * (0.84 - i * 0.13),
                        1.54,
                        0,
                        "rotate",
                        3.45,
                        SNOW,
                    )
                self.registration(s * 227, 0, 11, SNOW, a, t - 11, ICE, angle=45)

    def caustic(self, x, y, w, h, t, a, ink=SNOW, accent=ICE):
        """A restrained Doppler-like envelope swept by the treble band, from slit to open water."""
        if not self.ok(t, a):
            return
        g = self.g
        q = K("trim", t, 0, 23)
        time = t * 0.032
        rx = w * 0.5
        with self.at(x, y):
            for j in range(-3, 4):
                p = sk.Path()
                for i in range(145):
                    k = i / 144
                    dx = (k - 0.5) * w
                    hp = 1 - (2 * k - 1) ** 2
                    v = voice(g.n, max(0, min(31, int((k * 18 + 8)))), 2)
                    dy = (
                        h
                        * 0.36
                        * hp
                        * (
                            sin(k * 13.2 - time + j * 0.073)
                            + j * (0.27 + 0.29 * v) * sin(k * 8.42 + time)
                        )
                    )
                    if i == 0:
                        p.moveTo(dx, dy)
                    elif i / 144 <= q:
                        p.lineTo(dx, dy)
                g.c.drawPath(
                    p,
                    g.paint(
                        ink if j == 0 else accent,
                        a * (0.94 if j == 0 else 0.45),
                        1.83 if j == 0 else 1.32,
                    ),
                )
            for s in (-1, 1):
                self.registration(s * rx, 0, 9, ink, a, t - 1, accent, angle=45)
                g.circle(s * rx, 0, 3.31 * sqrt(q), ink, a * q)

    def ripples(self, ch, ground, t, hush, ribbon=0):
        g = self.g
        if not self.ok(t, 1 - hush):
            return
        # Timings taken from the audio onset table, including the slight pickup on the first character.
        for i, at in enumerate((442, 449, 455, 461, 466)):
            age = g.n - at
            if age <= 0 or age >= 31:
                continue
            q = K("rotate", age, 0, 24)
            b = K("focus", age, 0, 6) * (1 - K("pressure", age, 6, 24)) * (1 - hush)
            px = 466 + 213 * hush + (-282 + 141 * i) * (1 - 0.29 * hush)
            # A reflected point is pulled toward the character's foot with the perspective.
            cx = px + (ch - px) * 0.081 * q
            cy = ground + 19 + (4 - i) * 19 + 16 * q
            rx = (99 + 11 * i) * q
            ry = rx * 0.139
            g.grad(cx, cy, rx * 1.3, 0x43BBFF, 0.54 * b, max(2, ry * 1.47), True)
            for j in range(3):
                w = 1 - 0.23 * j
                g.ring(
                    cx,
                    cy + 2 * j,
                    rx * w,
                    ry * w,
                    -2.1,
                    ICE,
                    b * (1 - j * 0.17),
                    1.71,
                    287 * q,
                    -23 + i * 39 + j * 94,
                )
            g.line(cx - 48 * q, cy, cx + 42 * q, cy, SNOW, b, 1.74)
            g.starlet(cx, cy, (19 + 4 * int(i == 4)) * b, SNOW, b, i * 17)
            for j in range(3):
                y = cy - 23 - 14 * j
                g.box(cx - 1.33, y, 2.67, 4 + j, SNOW, 0.79 * b)
            g.line(cx, cy - 82 * q, cx, cy - 67 * q, SNOW, 0.49 * b, 1.5)
        tail = K("pressure", g.n, 469, 16)
        ax = 735 + (ch - 735) * tail
        q = K("focus", g.n, 466, 5) * (1 - K("pressure", g.n, 474, 14)) * (1 - hush)
        g.grad(ax, ground, 119, ICE, q * 0.62, 13, True)
        g.starlet(ax, ground, 31 * q, SNOW, 0.93 * q)

    def tearline(self, x, y, ex, ey, t, a):
        """The droplet of the final close-up is the last sampled point."""
        if not self.ok(t, a):
            return
        g = self.g
        q = K("matrix", t, 0, 23)
        out = K("pressure", t, 18, 21)
        lift = K("focus", t, 1, 8)
        # Broken line and reflected bezel. Subtract an opening over the chin.
        self.route(
            [(x, y), (x - 67, y + 79), (x - 67, y + 144)],
            t,
            16,
            SNOW,
            0.77 * a,
            1.38,
            out,
            "focus",
            2.85,
        )
        for i in range(2):
            self.route(
                [
                    (x - 67, y + 144 + i * 7),
                    (x - 67, ey + 19 + i * 8),
                    (ex, ey + 19 + i * 8),
                ],
                t - 6,
                22,
                SNOW,
                0.91 * a * (1 - 0.3 * i),
                1.72,
                out,
                "matrix",
                3,
                ICE,
            )
        g.ring(
            x,
            y,
            43,
            43,
            0,
            SNOW,
            0.86 * a * (1 - out),
            1.61,
            228 * lift,
            17 + lift * 51,
        )
        for j in range(3):
            g.ring(
                x,
                y,
                51 + 4 * j,
                51 + 4 * j,
                0,
                SNOW,
                0.82 * a * (1 - out),
                1.64,
                49 * lift,
                201 + j * 11 - 32 * q,
            )
        g.starlet(x, y, 11 * lift, SNOW, a * (1 - out))
