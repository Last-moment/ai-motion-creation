"""Three repeated forms. A divided aperture, folded-wing seal and moving sound staff.
All plate geometry in 1920x1080 pixels. Clocks use integer edit frames including cuts.
"""

from math import *
from contextlib import contextmanager
import skia as sk
from motions import travel as K, echo, tick, VERT, pin, SPEC, level, norm, smooth
from lettering import polygon, rect, cut


class Instrument:
    def __init__(self, scene, shop):
        self.g = scene
        self.type = shop

    @contextmanager
    def at(self, x, y, angle=0, s=1):
        c = self.g.c
        c.save()
        c.translate(x, y)
        if angle:
            c.rotate(angle)
        if s != 1:
            c.scale(s, s)
        try:
            yield c
        finally:
            c.restore()

    def wing(self, x, y, r, col, progress=1, alpha=1, angle=0, hollow=False):
        """A folded emblem. Each wing tip shares the slope of the split O."""
        g = self.g
        if not g.FUI or r < 1 or alpha < 0.01 or progress < 0.001:
            return
        with self.at(x, y, angle, r / 100) as c:
            q = norm(progress)
            for side in (-1, 1):
                c.save()
                c.scale(side, 1)
                c.scale(0.14 + 0.86 * q, 1)
                blade = polygon(
                    [(4, -5), (34, -45), (98, -78), (89, -34), (59, -2), (15, 4)]
                )
                inner = polygon([(15, -6), (78, -55), (38, -9)])
                low = polygon(
                    [(7, 11), (60, 6), (78, 21), (67, 50), (55, 48), (29, 76), (31, 50)]
                )
                hole = polygon([(26, 18), (59, 14), (34, 44)])
                # Small version has a single solid silhouette.
                paint = g.paint(col, alpha, (4.1 if hollow else 0))
                c.drawPath(cut(blade, inner) if r > 27 else blade, paint)
                c.drawPath(cut(low, hole) if r > 27 else low, paint)
                c.restore()
            g.line(0, -20, 0, 31, col, alpha, 4.9)
            g.circle(0, -29, 4, col, alpha)
            g.starlet(0, -6, 14, col, alpha)

    def route(
        self,
        points,
        t,
        duration,
        ink,
        a=1,
        weight=1.8,
        tail=0,
        curve="hair",
        dot=0,
        front=None,
    ):
        g = self.g
        if not g.FUI or a < 0.005 or t <= 0:
            return
        path = sk.Path().moveTo(*points[0])
        for pt in points[1:]:
            if len(pt) == 6:
                path.cubicTo(*pt)
            elif len(pt) == 4:
                path.quadTo(*pt)
            else:
                path.lineTo(*pt)
        v = K(curve, t, 0, duration)
        if v <= tail or v < 0.001:
            return
        m = sk.PathMeasure(path, False, 2.0)
        p = sk.Path()
        l = m.getLength()
        if l <= 0.3:
            return
        m.getSegment(l * tail, l * v, p, True)
        g.c.drawPath(p, g.paint(ink, a, weight))
        if dot > 0:
            pt, tn = m.getPosTan(l * v)
            g.circle(pt.x(), pt.y(), dot, front or ink, a)

    def knot(self, x, y, r, ink, q=1, a=1, angle=0, mode=0):
        g = self.g
        if not g.FUI or q < 0.008 or a < 0.01:
            return
        with self.at(x, y, angle) as c:
            r = r * (0.63 + 0.37 * q)
            if mode == 0:
                for j in range(4):
                    g.path2([(-r, -r * 0.48), (-r, -r), (-0.45 * r, -r)], ink, a, 1.85)
                    c.rotate(90)
                g.circle(0, 0, 3.65, ink, a)
            elif mode == 1:
                for i in range(4):
                    g.path2(
                        [(-r * 0.56, -r * 0.44), (0, -r), (r * 0.56, -r * 0.44)],
                        ink,
                        a,
                        1.7,
                    )
                    c.rotate(90)
                g.circle(0, 0, r * 0.39, ink, a, 1.8)
            elif mode == 2:
                g.circle(0, 0, r * 0.8, ink, a, 2.3)
                g.line(-r, 0, r, 0, ink, a, 1.4)
                g.line(0, -r, 0, r, ink, a, 1.4)
            else:
                g.c.drawRect(
                    sk.Rect.MakeXYWH(-r, -r, 2 * r, 2 * r), g.paint(ink, a, 1.45)
                )
                g.line(-r, -r, r, r, ink, a, 1.4)
                g.line(r, -r, -r, r, ink, a, 1.4)

    def thermograph(
        self, x, y, w, h, t, ink, a=1, align=0, accent=None, ref=0, sign=-1
    ):
        g = self.g
        if not g.FUI or a < 0.005 or t <= 0:
            return
        k = K("trim", t, 0, 16)
        with self.at(x, y, align) as c:
            for j in range(32):
                x1 = w * j / 32
                v = norm((k * 34 - j) / 3)
                if v <= 0.001:
                    continue
                p = level(g.n - ref, j, 14)
                col = accent if accent and p > 0.83 else ink
                wd = max(1.8, 0.68 * w / 32)
                h1 = h * (0.078 + 0.92 * p**1.62) * v
                g.box(x1, -h1 if sign < 0 else 0, wd, h1, col, a)
                if h > 32:
                    peak = max(level(g.n - ref - u, j, 14) for u in [0, 2, 4, 6, 8])
                    g.box(
                        x1,
                        (4 + h * max(0.12, peak**1.62)) * sign,
                        wd,
                        2.1,
                        ink,
                        0.69 * a,
                    )
            g.line(0, sign * (-4), w * k, sign * (-4), ink, a * 0.74, 1.5)

    def roll(self, x, y, rad, t, co, a=1, rotation=0, mix=1, thick=13, span=300, out=0):
        """Trim, angle, then pressure. Two opposing blades share only the end point."""
        g = self.g
        if not g.FUI or t <= 0 or a < 0.003 or rad < 1:
            return
        a *= 1 - out * 0.82
        head = K("trim", t, 0, 18)
        spin = K("rotate", t, 0, 15)
        press = K("pressure", t, 18, 9)
        # Deliberate capped width. Never close the negative space in the aperture.
        wt = (
            1.94
            + thick * mix * (0.54 * head + 0.46 * press)
            + out * min(26, thick * 0.58)
        )
        phase = rotation + (1 - spin) * -306 + out * 112
        extent = span * head * (1 - 0.82 * out)
        with self.at(x, y, phase) as c:
            g.ring(0, 0, rad + 2, rad + 2, 0, co, a * 0.81, 1.56, extent, 0)
            for j in range(2):
                # Short white cap & fine secondary return arc.
                sweep = (26 + extent * 0.23) * (1 - 0.46 * press)
                g.ring(0, 0, rad, rad, 0, co, a, wt, sweep, j * 180 + 40 * (1 - spin))
                g.ring(
                    0,
                    0,
                    rad + 5 + wt * 0.65,
                    rad + 5 + wt * 0.65,
                    0,
                    co,
                    a * 0.68,
                    1.65,
                    3 + max(0, extent * 0.38),
                    j * 180 + 12,
                )
                angle = radians(sweep + j * 180 + 40 * (1 - spin))
                xp, yp = rad * cos(angle), rad * sin(angle)
                g.circle(xp, yp, wt * 0.47 + 1, co, a)
                g.ring(
                    0,
                    0,
                    rad + 14,
                    rad + 14,
                    0,
                    co,
                    a * 0.71,
                    3.5,
                    8,
                    j * 180 + sweep + 9,
                )
        if head > 0.04:
            for j in range(12):
                q = norm((head - j / 12) * 12)
                ang = radians(rotation + j * 30 + (1 - head) * -156)
                rr = rad - 16
                dl = 14 if j % 3 == 0 else 6
                g.line(
                    cos(ang) * rr + x,
                    sin(ang) * rr + y,
                    cos(ang) * (rr + dl * q) + x,
                    sin(ang) * (rr + dl * q) + y,
                    co,
                    a * 0.89,
                    2.1,
                )

    def reticle(self, x, y, r, t, co, a=1, angle=0):
        if not self.g.FUI or a < 0.01 or t <= 0:
            return
        g = self.g
        q = K("rotate", t, 0, 15)
        with self.at(x, y, angle + (1 - q) * -73) as c:
            g.ring(0, 0, r, r, 0, co, 0.75 * a, 1.7, 296 * q, 42)
            for i in range(4):
                g.line(0, -r - 13 * q, 0, -r + 19 * q, co, a, 1.94)
                g.box(-3, -r - 14, 6, 6, co, a)
                c.rotate(90)
            g.ring(0, 0, r * 0.84, r * 0.84, 0, co, a, 3, 58 * q, 84)
            self.knot(0, 0, r * 0.35, co, q, a, -angle, 0)

    def stalk(self, slot, x1, y1, x2, t, co, a=1, tag="", accent=None, hold=70):
        """Screen-fixed caption, animated elbow, projected glass vertex. Off-frame pins are silenced."""
        g = self.g
        if not g.FUI or t <= 0 or a <= 0.008 or g.n not in VERT:
            return
        x, y, z = pin(g.n, slot)
        a *= smooth(min(x, y, 1920 - x, 1080 - y), 7, 60)
        if a <= 0.01:
            return
        a *= 1 - K("return", t, hold + 2, 9)
        head = K("trim", t, 0, 14.1)
        s = 1 if x < x1 else -1
        elbow = x1 - 58 * s
        pts = [(x, y), (elbow, y1), (x1, y1), (x2, y1)]
        self.route(
            pts, t, 18, co, a, 1.6, K("return", t, hold, 9), "rotate", 3.4, accent
        )
        self.knot(x, y, 16 + 3 * sin(0.18 * t), co, head, a, 17 * (1 - head), 0)
        if tag and t > 3:
            side = x2 > x1
            self.type.sub(
                tag,
                x2,
                y1 - 19,
                abs(x2 - x1),
                15.1,
                co,
                t,
                a,
                3,
                8,
                align=1 if side else 0,
            )
        if t > 6:
            m = K("space", t, 6, 9)
            g.circle(x2, y1, 6, accent or co, a * m)
            g.circle(x2, y1, 13 * m, co, a * (1 - m * 0.77), 1.46)

    def staff(
        self,
        x,
        y,
        w,
        pitch,
        t,
        co,
        a=1,
        exit=0,
        sign=1,
        accent=None,
        notes=True,
        seed=0,
        slant=0,
    ):
        """The staff grows through the intervals of the word. Marks sample the recorded high/mid balance."""
        g = self.g
        if not g.FUI or a < 0.01 or t <= 0:
            return
        with self.at(x, y, slant) as c:
            if sign < 0:
                c.translate(w, 0)
                c.scale(-1, 1)
            for j in range(-2, 3):
                end = K("hair", t, (j + 2) * 0.94, 19)
                start = exit ** (1 - 0.09 * j)
                if end > start:
                    g.line(
                        w * start,
                        pitch * j,
                        w * end,
                        pitch * j,
                        co,
                        a * (0.93 if j == 0 else 0.72),
                        1.37 if j else 1.74,
                    )
            for j in range(2):
                depth = K("trim", t, 6.7 * j, 9) * (1 - exit)
                if depth > 0:
                    X = w * K("hair", t, 0, 19) * j
                    for dx, th in ((0, 2.65), (6, 1.35)):
                        g.line(
                            X + dx,
                            -pitch * 2.25 * depth,
                            X + dx,
                            pitch * 2.25 * depth,
                            co,
                            a,
                            th,
                        )
            if not notes:
                return
            # Notes stay locked to local cells. The next event changes size, never the line height.
            for j in range(7):
                q = K("pressure", t, j * 1.67 + 2, 5) * (1 - exit)
                if q <= 0.001:
                    continue
                X = w * (0.09 + 0.138 * j)
                Y = (
                    round(3.4 * (level(g.n - int(t) + j * 5 + seed, 18 + j) - 0.5))
                    * pitch
                    * 0.85
                )
                Y = max(-1.75 * pitch, min(1.75 * pitch, Y))
                v = level(g.n, j * 4 + 2, 14)
                if j in (1, 4):
                    g.starlet(X, Y, q * (10 + 6 * v), accent or co, a)
                elif j in (0, 5, 6):
                    size = q * (5.7 + 1.6 * v)
                    g.ring(X, Y, size, size * 0.69, -28, co, a, 2.1)
                    g.line(
                        X + size * 0.9,
                        Y - 2,
                        X + size * 0.9,
                        Y - pitch * (1.8 + v * 0.85) * q,
                        co,
                        a,
                        1.76,
                    )
                else:
                    g.circle(X, Y, (2.7 + 1.7 * v) * q, co, a)

    def folio(self, x, y, w, name, index, t, co, a=1, accent=None, angle=0):
        """A typographic signature for the near rail. No opaque panel underneath."""
        g = self.g
        if not g.FUI or a <= 0.002:
            return
        with self.at(x, y, angle, w / 360) as c:
            accent = accent or co
            d = K("rotate", t, -1, 15)
            self.wing(30, 0, 33, co, d, a, -8 + 8 * d)
            g.line(77, -26 * d, 77, 26 * d, co, a, 1.66)
            self.type.sub(
                name, 96, -13, 165, 19, co, t, a, 0, 10, face="P", tracking=-20
            )
            self.type.sub(
                "CRYOGENIC",
                96,
                16,
                130,
                11.4,
                co,
                t,
                a * 0.89,
                2,
                8,
                face="W",
                tracking=64,
            )
            self.route(
                [(242, 15), (275, 15), (306, -26)], t - 3, 12, accent, a, 2.1, dot=3.65
            )
            g.text(index, 339, 0, 42, "H", co, 49, a * d, -61)
            g.circle(252, 15, 2.3, co, a * d)

    def calendar(self, x, y, w, ink, t, q=0, accent=None, a=1):
        """Two states of the three seals visible during the cuts and the refrain."""
        g = self.g
        if not g.FUI or a <= 0.005:
            return
        accent = accent or ink
        with self.at(x, y, 0, w / 310) as c:
            for j in range(3):
                bx = 122 * j + 27
                v = K("trim", t, j * 1.5 - 0.8, 11)
                if v < 0.005:
                    continue
                chosen = q == j
                cc = accent if chosen else ink
                y0 = (1 - v) * -27
                if j == 0:
                    self.knot(bx, y0, 25, cc, v, a * v, 0, 0)
                    g.ring(bx, y0, 22, 12.7, 0, cc, a * v, 2.3)
                    g.circle(bx, y0, 6.2, cc, a * v)
                if j == 1:
                    self.wing(bx, y0, 29, cc, v, a, 0, not chosen)
                if j == 2:
                    self.type.fit("0", bx - 10, y0, 39, 24, cc, a * v, align=0.5)
                    self.type.fit("K", bx + 14, y0 + 5, 29, 26, cc, a * v, align=0.5)
                if j < 2:
                    g.line(bx + 39, 0, bx + 39 + 39 * v, 0, ink, a * v * 0.63, 1.65)
                    g.circle(bx + 59, 0, 3.55, ink, a * v)
                if chosen:
                    g.ring(bx, y0, 36, 36, 0, cc, a * v, 2.5, 303 * v, 25 + 4 * t)
                    g.ring(
                        bx, y0, 42, 42, 0, cc, a * v * 0.7, 1.55, 164 * v, 82 - 3 * t
                    )

    def cell(
        self, ch, x, y, r0, t, co, paper, number, rev=0, over=0, label="", angle=0
    ):
        g = self.g
        if t < -2:
            return
        q = K("rotate", t, -1.3, 11.7)
        r = 1 if not rev else -1
        width = r0
        side = 1 if x > 960 else -1
        outer = x < 310 or x > 1580
        slide = K("tile", t, 0, 13)
        drift = side * ((161 if outer else 233) * (1 - slide))
        # Outer frames land from the trim edge. Inner frames run in on a second tempo.
        with self.at(x + drift, y - (1 - q) * r * 47, angle + (1 - q) * r * 4) as c:
            if g.FUI:
                # A primitive is first a wire cage, then an inked cell.
                bg, fg = (co, paper) if rev else (paper, co)
                self.route(
                    [
                        (-width * 0.5, 0),
                        (-width * 0.5, -width * 0.5),
                        (width * 0.5, -width * 0.5),
                        (width * 0.5, width * 0.5),
                        (-width * 0.5, width * 0.5),
                        (-width * 0.5, 0),
                    ],
                    t + 2,
                    10,
                    co,
                    0.9,
                    2,
                    curve="trim",
                )
                g.box(-width * 0.5, -width * 0.5, width, width, bg, q)
                g.c.drawRect(
                    sk.Rect.MakeXYWH(-width * 0.5, -width * 0.5, width, width),
                    g.paint(co, q, 2.3),
                )
                g.text(
                    number, 0, width * 0.429, width * 0.047, "W", fg, width * 0.136, q
                )
                for a1 in (-1, 1):
                    g.line(
                        a1 * width * 0.13,
                        width * 0.426,
                        a1 * width * 0.38,
                        width * 0.426,
                        fg,
                        0.67 * q,
                        1.26,
                    )
                    g.circle(a1 * width * 0.381, width * 0.426, 2.3, fg, 0.91 * q)
            else:
                fg = co
            self.type.kanji(
                ch,
                0,
                -width * 0.048,
                width * 0.75,
                width * 0.761,
                fg,
                t,
                0,
                "U" if rev == 0 else "J",
                q,
                r,
            )
            if label:
                self.type.sub(
                    label,
                    0,
                    -width * 0.603,
                    width * 0.65,
                    14,
                    co,
                    t,
                    q,
                    4,
                    10,
                    align=0.5,
                )
            if g.FUI and over > 0:
                # Blades fold into the cell at the exit, leaving the backdrop clear.
                g.box(-width * 0.5, -width * 0.5, over * width, width, fg, 0.93)

    def courier(self, points, t, dur, co, accent, a=1, flip=1, scale=1):
        """A bright fragment runs on the actual bezier, then releases as an open diamond."""
        g = self.g
        if not g.FUI or t < 0 or t > dur + 9 or a <= 0.005:
            return
        path = sk.Path().moveTo(*points[0])
        for v in points[1:]:
            if len(v) == 2:
                path.lineTo(*v)
            if len(v) == 6:
                path.cubicTo(*v)
        meas = sk.PathMeasure(path, False, 2)
        length = meas.getLength()
        if length < 0.2:
            return
        # Keep the legible word completely still. The impact lives at the arrow's destination.
        d = K("linear", t, 0, dur)
        r = K("rotate", t, dur, 9)
        u = d if flip > 0 else 1 - d
        pt, tan = meas.getPosTan(u * length)
        xx, yy = pt.x(), pt.y()
        a = a * (1 - smooth(t, dur + 1, dur + 9))
        tail = K("linear", t, 2.2, dur)
        lo, hi = (tail, d) if flip > 0 else (1 - d, 1 - tail)
        if hi > lo:
            part = sk.Path()
            meas.getSegment(length * lo, length * hi, part, True)
            g.c.drawPath(part, g.paint(accent, 0.95 * a, 3.26 * scale))
        with self.at(
            xx, yy, degrees(atan2(tan.y(), tan.x())) + (180 if flip < 0 else 0), scale
        ):
            if t < dur:
                for k in range(3):
                    x = -k * 16
                    g.path2(
                        [(x - 10, -9), (x, 0), (x - 10, 9)], co, a * (1 - k * 0.24), 2.6
                    )
            else:
                self.knot(0, 0, 9 + 26 * r, co, 1, a, 45 + 45 * r, 1)
                g.starlet(0, 0, 22 * (1 - r), accent, a, 24 * r)
            g.circle(0, 0, 4.8, accent, a)

    def baseline(self, x, y, w, t, co, a=1, accent=None, tail=0, edge=0):
        g = self.g
        if not g.FUI or a <= 0.003 or t <= 0:
            return
        v = K("trim", t, 0, 16)
        if v <= tail:
            return
        x0 = x + w * v
        g.line(x + w * tail, y, x0, y, co, a * 0.9, 1.64)
        g.line(x + w * tail, y - 6, x + w * tail, y + 6, co, a, 1.74)
        if edge == 0:
            g.starlet(x0, y, 17, accent or co, a)
            g.circle(x0, y, 18 + 8 * (1 - v), co, a * 0.68, 1.38)
        if edge == 1:
            self.knot(x0, y, 13, co, v, a, 0, 1)
        if edge == 2:
            g.box(x0 - 7, y - 7, 14, 14, accent or co, a)
            g.c.drawRect(
                sk.Rect.MakeXYWH(x0 - 13, y - 13, 26, 26), g.paint(co, a, 1.52)
            )

    def ladder(
        self, x, y, w, h, t, ink, a=1, phase=0, count=60, angle=0, accent=None, leave=0
    ):
        if not self.g.FUI or t <= 0 or a <= 0.01:
            return
        g = self.g
        with self.at(x, y, angle) as c:
            q = K("rotate", t, 0, 19)
            sweep = phase * count
            for j in range(count + 1):
                X = j * w / count
                height = (0.26 if j % 3 else 0.48) if j % 6 else 1.0
                if abs(sweep - j) < 4:
                    height += 0.45 * (1 - abs(sweep - j) / 4)
                a1 = (
                    a
                    * norm((q * count - j + 3) / 3)
                    * norm((j + 3 - leave * count) / 3)
                )
                g.line(X, 0, X, -h * height, ink, a1, 2.4 if j % 6 == 0 else 1.56)
            if phase > 0 and leave <= phase <= q:
                X = phase * w
                co = accent or ink
                g.line(X, 6, X, -h * 1.42, co, a, 2.8)
                c.drawPath(polygon([(X - 7, 14), (X, 5), (X + 7, 14)]), g.paint(co, a))

    def orbitfield(self, x, y, rx, ry, t, co, a, angle=0, amount=12, spin=0):
        if not self.g.FUI or t <= 0 or a < 0.01:
            return
        g = self.g
        with self.at(x, y, angle) as c:
            for j in range(amount):
                d = j / max(1, (amount - 1))
                v = K("hair", t, 3.7 * d, 24)
                if v <= 0.01:
                    continue
                r1 = rx * (0.26 + 0.74 * d)
                r2 = ry * (0.25 + 0.75 * d)
                g.ring(
                    0,
                    0,
                    r1,
                    r2,
                    0,
                    co,
                    a * (0.6 + 0.4 * d),
                    1.22 if j % 4 else 1.8,
                    v * 344,
                    spin + 17 * j,
                )
                if j % 5 == 1:
                    phi = radians(spin + 17 * j + v * 344)
                    g.circle(cos(phi) * r1, sin(phi) * r2, 3.65, co, a)

    def cage(self, x, y, r, t, col, a, turn=0, escape=0):
        """Orbit map on a tilted projection plane. Reproject the ellipse in depth."""
        if not self.g.FUI or t <= 0 or a < 0.01:
            return
        g = self.g
        with self.at(x, y, turn) as c:
            spin = K("rotate", t, 0, 31) * 32 - 12 + t * 0.21
            for j in range(4):
                q = K("hair", t, j * 2.1, 25)
                if q <= 0.004:
                    continue
                c.save()
                c.rotate(j * 37 + spin + escape * j * 28)
                w = r * (0.82 + j * 0.072)
                h = r * (0.11 + j * 0.046)
                start = 180 * (j % 2) + spin * 2.25
                g.ring(0, 0, w, h, 0, col, a * 0.77, 1.62, 342 * q, start)
                angle = radians(start + 342 * q)
                g.circle(cos(angle) * w, sin(angle) * h, 5.6, col, a)
                if j % 2 == 0:
                    for k in (0, 1):
                        g.ring(
                            0,
                            0,
                            w + k * 11 + 8,
                            h + 12,
                            0,
                            col,
                            a * 0.48,
                            1.33,
                            91 * q,
                            start,
                        )
                c.restore()
            j = K("rotate", t, 1, 20)
            for side in (-1, 1):
                self.route(
                    [(0, -r * 0.92), (side * r * 0.94, -r * 0.24), (0, r * 0.92)],
                    t - 1.9,
                    22,
                    col,
                    0.71 * a,
                    1.32,
                    curve="trim",
                )
                self.knot(side * r * 0.94, -r * 0.24, 15, col, j, a, 0, 1)
            g.line(0, -r * j, 0, r * j, col, a * 0.66, 1.49)

    def depth_strip(self, x, y, h, t, progress, co, alpha=1, accent=None, flip=1):
        """Hydrostatic depth. Main stem lives on the body path, the small levels on the mixed track."""
        if not self.g.FUI or t <= 0 or alpha < 0.004:
            return
        g = self.g
        accent = accent or co
        with self.at(x, y) as c:
            d = K("trim", t, 0, 19)
            a = norm(alpha)
            g.line(0, 0, 0, h * d, co, a, 1.82)
            for j in range(81):
                v = norm((82 * d - j) * 0.35)
                if v < 0.001:
                    continue
                yy = h * j / 80
                wid = 22 if j % 10 == 0 else 12 if j % 5 == 0 else 6
                g.line(
                    0,
                    yy,
                    flip * wid * v,
                    yy,
                    co,
                    a * 0.91,
                    1.95 if j % 5 == 0 else 1.53,
                )
                if j % 20 == 0:
                    g.text(
                        "%02d" % (j * 100 / 80),
                        flip * 32,
                        yy,
                        14.3,
                        "M",
                        co,
                        33 if j == 80 else 21,
                        a * v,
                        10,
                        0 if flip == 1 else 1,
                    )
            yy = h * min(progress, d)
            g.c.drawPath(
                polygon(
                    [(-flip * 18, yy - 12), (-flip * 2, yy), (-flip * 18, yy + 12)]
                ),
                g.paint(accent, a),
            )
            g.line(-flip * 32, yy, flip * 24, yy, accent, a, 3.7)
            g.line(-flip * 27, yy - 28, -flip * 27, yy + 28, co, a, 1.54)
            g.circle(-flip * 27, yy, 6.1, accent, a)
            for j in range(7):
                p = level(g.n, j + 2, 14)
                length = 2.8 + p * 22
                yb = yy - 27 + 9 * j
                g.box(
                    -flip * 35 - (length if flip == 1 else 0),
                    yb,
                    length,
                    3.65,
                    co,
                    a * 0.95,
                )

    def feather(self, x, y, length, t, co, a=1, retract=0):
        # From a single curved stroke, echo fine parallel strands converging at the baseline.
        if not self.g.FUI or t <= 0 or a <= 0.01:
            return
        g = self.g
        with self.at(x, y, 0, length / 560) as c:
            for j in range(6):
                w = 22 * j
                self.route(
                    [
                        (0, 0),
                        (
                            136 + w * 0.22,
                            5 - w * 0.05,
                            219,
                            -173 + w * 0.3,
                            113,
                            -121 + w * 0.25,
                        ),
                        (27, -82 + w * 0.32, 136, 58 - w * 0.18, 307, -5),
                        (452, -55 + w * 0.48, 547, -26 - w * 0.08, 560, 0),
                    ],
                    t - j * 0.73,
                    24,
                    co,
                    a * (0.86 if j == 0 else 0.53 - j * 0.044),
                    1.98 if j == 0 else 1.45,
                    retract,
                    "hair",
                    4 if j == 0 else 0,
                )

    def ribbon_path(self, points, t, co, a=1, uturn=0):
        if not self.g.FUI or t <= 0 or a <= 0.003:
            return
        g = self.g
        # Closely related trajectories. Adjacent curves differ only in time and depth.
        for i in range(3):
            with self.at(0, 0, 0) as c:
                c.translate(0, 2.25 * i)
                self.route(
                    points,
                    t - i * 1.44,
                    29,
                    co,
                    a * (1 if not i else 0.54 / i),
                    1.4 if i else 2.34,
                    uturn,
                    "hair" if not i else "rotate",
                    5.3 if i == 0 else 0,
                )
        if t < 5:
            return
        path = sk.Path().moveTo(*points[0])
        for p in points[1:]:
            path.cubicTo(*p)
        meas = sk.PathMeasure(path, False, 2)
        l = meas.getLength()
        for i in range(12):
            p0 = 0.24 + i * 0.062
            q = K("rotate", t, 4.6 + i * 1.25, 9.6)
            if q < 0.01 or p0 <= uturn:
                continue
            pt, tan = meas.getPosTan(l * p0)
            if i % 4 == 1:
                g.starlet(pt.x(), pt.y(), (8 + 6 * level(g.n, i + 10)) * q, co, a)
            else:
                g.circle(pt.x(), pt.y(), 3 * q, co, a)
