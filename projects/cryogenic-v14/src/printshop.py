"""Optical spacing, alternate characters and kinetic type. Coordinates local to each printed plate."""

from math import *
from functools import lru_cache
import skia as sk
import lettering as L
from motions import travel as K, echo, tick, norm, smooth


class Print:
    def __init__(self, scene):
        self.g = scene

    @property
    def c(self):
        return self.g.c

    def fit(
        self, word, x, y, height, width, ink, alpha=1, tracking=5.5, stroke=0, align=0
    ):
        """Unanimated setting of the bespoke face, using actual paths and explicit kerning."""
        if alpha < 0.002:
            return
        g = self.g
        c = g.c
        letters, length = L.layout(word, tracking)
        sx = width / length if width else height / 100
        c.save()
        c.translate(x - align * sx * length, y - height / 2)
        c.scale(sx, height / 100)
        p = g.paint(ink, alpha, stroke / (height / 100))
        for ch, pos, w0 in letters:
            c.save()
            c.translate(pos, 0)
            c.drawPath(L.glyph(ch), p)
            c.restore()
        c.restore()

    def sub(
        self,
        word,
        x,
        y,
        width,
        height,
        ink,
        t,
        alpha=1,
        lo=0,
        span=10,
        tilt=0,
        align=0,
        face="M",
        tracking=30,
    ):
        """An advancing selector for microtype. Only two speculative characters at its front."""
        g = self.g
        if not g.FUI or alpha < 0.01 or t < lo:
            return
        # Cap expansion by optical width and open the tracking before stretching stems.
        font = g.ft(face, 96)
        r = sk.Rect()
        font.measureText(word, bounds=r)
        if r.height() > 0:
            n = len(word) - 1
            free = (width * r.height() / height - r.width()) * 1000 / 96
            limit = 174 if face == "M" else (92 if face in ("W", "P") else 36)
            if n > 0:
                tracking = max(tracking, min(limit, free / n))
            width = min(
                width, (r.width() + n * tracking * 0.096) * height / r.height() * 1.155
            )
        v = K("linear", t, lo, span)
        if v == 1:
            g.text(
                word, x, y, height, face, ink, width, alpha, tracking, align, tilt=tilt
            )
            return
        pos = int(v * (len(word) + 1))
        # Non-lexical marks are deliberately distinct from the final word.
        s = "".join(
            x
            if i < pos or x.isspace()
            else ("/+:.–"[(i + int(t)) % 5] if i <= pos + 1 else x)
            for i, x in enumerate(word)
        )
        g.text(
            word,
            x,
            y,
            height,
            face,
            ink,
            width,
            alpha,
            tracking,
            align,
            tilt=tilt,
            design=s,
            dance=lambda i: (0, 1 if i < pos else 0.7 if i <= pos + 1 else 0),
        )

    def trace(self, path, w, co, a, u, lo=0):
        if u <= lo or a < 0.003:
            return
        meas = sk.PathMeasure(path, False, 2)
        partial = sk.Path()
        while True:
            length = meas.getLength()
            if length > 0:
                meas.getSegment(length * lo, length * u, partial, True)
            if not meas.nextContour():
                break
        self.c.drawPath(partial, self.g.paint(co, a, w))

    def cypher(
        self,
        word,
        x,
        y,
        h,
        w,
        co,
        t,
        initial=0,
        release=None,
        style="plate",
        track=5,
        alpha=1,
        attack=8,
    ):
        """Two opposing shutters enter along a 19 degree cut. An etched contour runs ahead.
        The display O is an aperture. The word follows its own clock even as the lens turns.
        """
        if t < initial - 4 or alpha < 0.004:
            return
        g = self.g
        c = g.c
        letters, m = L.layout(word, track)
        b = h / 100
        sx = w / m
        count = len(letters)
        for i, (ch, base, ex) in enumerate(letters):
            if ch == " ":
                continue
            j = i / max(1, count - 1)
            if style == "title":
                delay = abs(i - 3) * 1.27
            elif style == "zip":
                delay = (i % 2) * 1.25 + 2.5 * j
            elif style == "fall":
                delay = (1 - j) * 5.1
            else:
                delay = j * (attack - 2)
            q = t - initial - delay
            if q < -3.4:
                continue
            # The leading character and final character share a half-beat of tracking.
            q0 = K("space", t, initial - 1, 8.57)
            phase = K("rotate", q, -0.75, 8.1)
            reveal = K("focus", q, -1.25, 4.7)
            drop = (
                0 if release == None else K("return", t, release + (1 - j) * 3.3, 7.05)
            )
            if drop >= 0.998:
                continue
            s = 1 if (i + int(style == "title")) % 2 == 0 else -1
            width = sx * ex
            u = 1 - phase
            center = x + (base + 0.5 * ex) * sx
            # Keep anticipation inside the local pre-comp, with modest ghost slices.
            drift = (j - 0.5) * w * (0.125 * (1 - q0) + 0.178 * drop)
            dx = (
                0.29 * s * u if style != "title" else (j - 0.42) * -0.83 * u
            ) * h + drift
            dy = h * (s * 0.39 * drop + (s * 0.36 if style != "fall" else 0.65) * u)
            c.save()
            c.translate(center + dx, y + dy)
            c.rotate((s * 11.7 if style != "title" else s * 5.1) * (u + drop * 0.83))
            c.scale(sx * (1 - 0.13 * u), b * (1 + 0.12 * u))
            c.translate(-ex * 0.5, -50)
            path = L.glyph(ch)
            edge = K("hair", q, -3.25, 7.7)
            if q < 6:
                self.trace(
                    path, 2.6 / b, co, alpha * 0.78 * (1 - smooth(q, 0.7, 5.5)), edge
                )
            a = alpha * (1 - drop**1.9)
            if reveal > 0:
                # A triangular seam stays open at rest only in O and E.
                mag = (1 - reveal) * 39 + drop * 36
                if style == "shatter" and ch in "KIN" and q < 10:
                    mag += 5.5 * (1 - smooth(q, 1, 9))
                if style == "zip" and ch in "RZ" and q < 8:
                    mag += 4.5 * (1 - smooth(q, 2, 8))
                if ch == "O":
                    self.iris(co, a * reveal, phase, t, style, mag)
                elif style == "signal" and mag < 0.05 and g.FUI and ch in "EINS":
                    # Horizontal signal crosses only the word's waist. Static type above/below.
                    v = echo(g.n, [343, 355, 358, 368, 371], 1, 4.6)
                    band = 3.0 + 1.6 * v
                    for lo, hi, shift in (
                        (-6, 50 - band, 0),
                        (50 - band, 50 + band, (6 + 6 * v) * (1 if ch in "SE" else -1)),
                        (50 + band, 108, 0),
                    ):
                        c.save()
                        c.clipRect(sk.Rect.MakeXYWH(-24, lo, ex + 48, hi - lo))
                        c.translate(shift, 0)
                        c.drawPath(path, g.paint(co, a * (1 if not shift else 0.91)))
                        c.restore()
                    if ch == "I":
                        g.line(11, -7, 11, -2, co, a, 1.3)
                    if ch == "E":
                        for jj in (-1, 1):
                            g.line(
                                77,
                                50 + jj * (8 + v),
                                89 + 4 * v,
                                50 + jj * (8 + v),
                                co,
                                a,
                                1.58,
                            )
                elif ch == "A" and style in ("zip", "shatter"):
                    # A cut-out, diamond counter and sliding transverse arm.
                    p = L.polygon(
                        [
                            (0, 100),
                            (40, 0),
                            (60, 0),
                            (99, 100),
                            (76, 100),
                            (49, 24),
                            (22, 100),
                        ]
                    )
                    c.drawPath(p, g.paint(co, a * reveal))
                    g.starlet(49, 71, 17 * reveal, co, a, 38 * (1 - reveal))
                elif mag > 0.05:
                    # Local clips follow the same slanted edge as the cut O.
                    for sign in (-1, 1):
                        mask = L.polygon(
                            [
                                (-96, 95),
                                (ex + 96, 95 - (ex + 192) * 0.32),
                                (ex + 96, 50 + 160 * sign),
                                (-96, 50 + 160 * sign),
                            ]
                        )
                        c.save()
                        c.clipPath(mask, doAntiAlias=True)
                        c.translate(mag * sign * s, 0)
                        c.drawPath(path, g.paint(co, a * min(1, reveal * 1.45)))
                        c.restore()
                else:
                    c.drawPath(path, g.paint(co, a))
            c.restore()

    def iris(self, co, a, u, t, style, gap):
        g = self.g
        c = self.c
        if style in ("title", "fall"):
            # The orbital offset becomes the sliced zero on all covers.
            st = -18 + 95 * (1 - u)
            for j in range(2):
                g.ring(
                    52,
                    50,
                    45,
                    44,
                    -10,
                    co,
                    a,
                    12 if style == "title" else 10,
                    166 * u,
                    st + 180 * j,
                )
            g.ring(52, 50, 60, 20, -19, co, a * 0.86, 1.25, 323 * u, 5 + t * 1.06)
            g.ring(52, 50, 57, 27, -19, co, a * 0.65, 0.86, 198 * u, 195 - t * 0.71)
            g.starlet(52, 50, 26.5 + 2.2 * g.p, co, a, t * 0.38)
            if style == "title":
                g.ring(52, 50, 29, 29, 0, co, a * 0.58, 0.8, 280, 9 + t * 1.18)
                for j in range(4):
                    v = (t * 0.9 + 90 * j) * pi / 180
                    g.circle(52 + 29 * cos(v), 50 + 29 * sin(v), 1.7, co, a)
        else:
            c.save()
            c.translate(52, 50)
            c.rotate(63 * (1 - u) + gap * 0.46)
            c.translate(-52, -50)
            c.drawPath(L.glyph("O"), g.paint(co, a))
            c.restore()
            if style == "signal":
                o = echo(g.n, [343, 355, 358, 368], 1, 6)
                g.ring(52, 50, 24, 24, 0, co, 0.72 * a, 1.37, 295 * u, -19 + t * 1.9)
                for j in range(-2, 3):
                    h = [10, 21, 36, 19, 8][j + 2] * (0.42 + 0.58 * o)
                    g.line(
                        52 + 7 * j,
                        50 - h * 0.5,
                        52 + 7 * j,
                        50 + h * 0.5,
                        co,
                        0.97 * a,
                        3.64,
                    )
            if style in ("zip", "shatter", "voice"):
                q = norm(1 - gap * 0.03)
                g.ring(52, 50, 25, 27, 0, co, 0.36 * a, 1.11, 266 * u, t * 4)
                g.starlet(52, 50, 14.3 * q, co, a, t * 0.53)
                g.line(27, 58, 76, 42, co, 0.68 * a, 1.1)

    @lru_cache(160)
    def outline(self, ch, face):
        font = self.g.ft(face, 640)
        gid = font.unicharToGlyph(ord(ch))
        assert gid
        path = font.getPath(gid)
        rect = path.computeTightBounds()
        path.transform(
            sk.Matrix.MakeAll(
                1 / rect.width(),
                0,
                -rect.centerX() / rect.width(),
                0,
                1 / rect.height(),
                -rect.centerY() / rect.height(),
                0,
                0,
                1,
            )
        )
        return path

    def kanji(
        self,
        ch,
        x,
        y,
        h,
        w,
        col,
        t,
        delay=0,
        face="J",
        a=1,
        axis=1,
        vanish=0,
        outline=0.0,
    ):
        """Stagger actual glyph contours & the inking of five bands. No false stroke-order data."""
        g = self.g
        c = self.c
        q = t - delay
        if q < -3 or a <= 0.01:
            return
        e = K("rotate", q, -0.1, 12)
        q1 = K("hair", q, -2.8, 9.5)
        c.save()
        c.translate(x, y)
        c.scale(w, h)
        path = self.outline(ch, face)
        if q < 14 or outline > 0.001 or vanish > 0:
            if q1 < 0.999:
                self.trace(
                    path,
                    (2.25 if h > 155 else 1.34) / h,
                    col,
                    a * max(outline, 0.85 * (1 - smooth(q, 2, 12))),
                    q1,
                )
            else:
                weight = (2.55 if h > 155 else 1.34) / h
                # Closed contours stay complete once drawn, including small counters.
                c.drawPath(
                    path,
                    g.paint(
                        col,
                        a
                        * max(
                            outline,
                            0.85 * (1 - smooth(q, 2, 12)),
                            smooth(vanish, 0, 0.42),
                        ),
                        weight,
                    ),
                )
        color = g.paint(col, a)
        if q >= 12 and vanish <= 0:
            c.drawPath(path, color)
        else:
            for j in range(5):
                r = K("focus", q, 0.82 * j - 0.65, 5.6)
                if r <= 0:
                    continue
                sign = (-1 if j % 2 else 1) * axis
                # bands end on the glyph's own outline. No spacing change at a held pose.
                lo = -0.5 + j * 0.2
                rem = 1 - (1 - r) * 1.1 - vanish * 1.08 + 0.08
                if rem <= 0:
                    continue
                c.save()
                x0 = -0.504 if sign > 0 else 0.504 - rem
                c.clipRect(sk.Rect.MakeXYWH(x0, lo - 0.003, rem, 0.206))
                c.translate((1 - r) * 0.16 * sign, 0.13 * axis * (1 - e))
                c.drawPath(path, color)
                c.restore()
        c.restore()

    def duo(
        self,
        word,
        x,
        y,
        h,
        total,
        co,
        t,
        delay=0,
        gap=0.06,
        face="J",
        a=1,
        sign=1,
        exit=0,
    ):
        w = total / (len(word) + gap * (len(word) - 1))
        for j, ch in enumerate(word):
            self.kanji(
                ch,
                x + (j * (1 + gap) + 0.5) * w,
                y,
                h,
                w,
                co,
                t,
                delay + 1.94 * j,
                face,
                a,
                sign,
                exit,
            )
