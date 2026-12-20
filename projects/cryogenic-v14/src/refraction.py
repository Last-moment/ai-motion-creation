"""An ink-only facsimile of the single-frame cuts found in the text comps.
Uses original shapes. There are no external shader presets, plug-in calls or scans in this pass.
"""

import skia as sk
from math import sin, cos, pi, exp
from motions import travel as K, echo, smooth, level
import os

ACTIVE = os.environ.get("CRYO_REFRACT", "1") != "0"
# Inputs: spike frame, a local y position in full-frame px, split angle slope, direction, strength.
WEDGES = {
    "fracture": [(121, 612, .192, -1, .61)],
    # Optical insertions now follow shot cuts. The ordinary glyph animations stay.
    "silent": [], "noise": [], "banish": []
}


def fracture(g, im, bounds, scale, tag):
    """Buffer coordinates are converted once to the same print units as the masthead."""
    if not ACTIVE or not tag:
        return im
    x, y, w, h = bounds
    t = g.n
    for spike, cy, slope, sign, mag in WEDGES[tag]:
        age = t - spike
        if not 0 <= age <= (0 if tag == 'fracture' else 3):
            continue
        # One-frame squeeze followed by three frames of much fainter, short residual ink.
        q = [1, 0.40, 0.15, 0.045][age] * mag
        dest = sk.Surface(im.width(), im.height())
        c = dest.getCanvas()
        c.clear(0)
        c.scale(scale, scale)
        cx = 0.50 * w
        cy = cy - y
        opt = g.opts6
        rect = sk.Rect.MakeWH(im.width() / scale, im.height() / scale)
        for side in (-1, 1):
            c.save()
            path = (
                sk.Path()
                .moveTo(-1, cy - slope * cx)
                .lineTo(w + 1, cy + slope * (w - cx))
                .lineTo(w + 1, cy + side * h)
                .lineTo(-1, cy + side * h)
                .close()
            )
            c.clipPath(path, doAntiAlias=True)
            c.translate(side * sign * 14 * q, side * 5 * q)
            c.drawImageRect(im, rect, opt)
            c.restore()
        # Stretch a one-pixel scan from the glyph alpha, never the underlying image.
        # Sampling positions are stable across all four frames.
        probe = im.toarray(alphaType=sk.AlphaType.kPremul_AlphaType)
        for j in range(9):
            a = level(spike, (j * 3 + 4) % 32)
            dy = (j - 4) * 11 + (9 if j % 2 == 0 else -5)
            y0 = cy + dy
            if y0 < 1 or y0 >= h - 4:
                continue
            px = round(scale * y0)
            dx = sign * (1 if j % 2 else -1)
            amp = int(1.6 + a * 4)
            # A sheaf of fine streaks from the boundary or counter of the actual letter.
            for side in [0, 1]:
                offset = (side - 0.5) * 0.55
                values = probe[min(px + side * 3, len(probe) - 1), :, 3] > 0.75 * 255
                indexes = values.nonzero()[0]
                if not indexes.size:
                    continue
                limit = indexes[-1] if dx > 0 else indexes[0]
                wx = limit / scale
                length = (38 + 139 * a) * q * (1 if not side else 0.64)
                if length <= 0.2:
                    continue
                dest1 = sk.Rect.MakeXYWH(
                    wx if dx > 0 else wx - length,
                    y0 + offset * 8,
                    length,
                    amp if not side else 1.7,
                )
                sample = sk.Rect.MakeXYWH(int(limit), px + side * 3, 1, 1)
                alpha = 0.79 if side else 0.61
                pa = sk.Paint(
                    Alphaf=alpha * (1 - 0.19 * age),
                    ColorFilter=sk.ColorFilters.Blend(
                        g.C(g.aqua if dx > 0 else g.ruby), sk.BlendMode.kSrcIn
                    ),
                )
                c.drawImageRect(im, sample, dest1, sk.SamplingOptions(), pa)
        return dest.makeImageSnapshot()
    return im
