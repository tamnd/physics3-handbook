"""T1, Chapter 14, fig:stt-selector. The drum of Miller and Kusch in a sketch, and one groove laid out flat.

(a) From the side: an oven with a slit, a second slit, a drum with grooves that wind around it, and a detector. The
grooves are drawn on the near side of the drum as (x, R sin(a + turn x/L)), with 40 degrees of winding so that the eye
sees it. (b) A groove in the frame that turns with the drum, with x along the drum and the angle upwards. An atom of
speed v has the angle phi (v0/v) x/L. With the half-width 0.2 phi, an atom of 0.6 v0 hits the wall at x/L = 0.3 and
one of 1.8 v0 at 0.45, asserted here.
"""

import math

from phb.figlib import FULL, figure, style, tint

HALF = 0.2


def stop(ratio):
    """Where an atom of the speed ratio * v0 meets a wall, as a part of the drum."""
    return HALF / abs(1 / ratio - 1)


assert round(stop(0.6), 2) == 0.30 and round(stop(1.8), 2) == 0.45

ALT = ("(a) From left to right: a box, the oven, with an opening in its right wall, a plate with a slit, a drum on an "
       "axle with slanted lines on its side, and a detector. A dashed line, the beam, runs from the oven through "
       "the slit and along the top of the drum to the detector. A curved arrow shows that the drum turns, and "
       "its length is marked L. (b) A slanted band between two walls. A solid line runs up its middle to the far "
       "end and is marked v zero. A steeper dashed line, marked slower, ends at the upper wall after a third of the "
       "way. A flatter dashed line, marked faster, ends at the lower wall before the middle.")


@figure("t1-14-selector", size=(FULL, 2.6), panels=2, ratios=(1.5, 1), share=False, alt=ALT)
def selector(a, b):
    top, r, x0, x1 = 0.92, 0.85, 1.75, 4.15
    # the oven and the slit
    a.path([(-0.55, top + 0.06), (-0.55, top + 0.35), (-1.45, top + 0.35), (-1.45, top - 0.35), (-0.55, top - 0.35),
            (-0.55, top - 0.06)], color="ink", width=2.0)
    for x, y in ((-1.25, 0.1), (-1.05, -0.2), (-0.8, 0.18), (-0.95, 0.02), (-1.3, -0.12), (-0.72, -0.17), (-1.1, 0.24)):
        a.point((x, top + y), color="series1", r=1.3)
    a.text((-1.0, top + 0.35), "oven", pos="above", gap=4)
    for s in (-1, 1):
        a.path([(0.55, top + 0.05 * s), (0.55, top + 0.5 * s)], color="ink", width=2.0)
    a.text((0.55, top + 0.5), "slit", pos="above", gap=4)
    # the drum
    ell = [(0.22 * math.cos(t), r * math.sin(t)) for t in [2 * math.pi * k / 60 for k in range(61)]]
    a.path([(x1, 0), (x1 + 0.55, 0)], color="ink", width=2.0)
    left = [(x0 - 0.22 * math.cos(t), r * math.sin(t)) for t in [-math.pi / 2 + math.pi * k / 30 for k in range(31)]]
    right = [(x1 + 0.22 * math.cos(t), r * math.sin(t)) for t in [math.pi / 2 - math.pi * k / 30 for k in range(31)]]
    a.polygon(left + right, fill=tint("muted", 0.75), color="ink", width=style.VECTOR)
    wind = math.radians(40)
    for k in range(-5, 4):
        pts = []
        for j in range(25):
            s, t = j / 24, math.radians(20 * k + 10) + wind * j / 24
            if abs(t) <= math.pi / 2:
                pts.append((x0 + (x1 - x0) * s + 0.22 * math.cos(t), r * math.sin(t)))
        if len(pts) > 1:
            a.path(pts, color="series2", width=1.3)
    a.path([(x0 + x, y) for x, y in ell], color="ink", width=style.VECTOR, fill=tint("muted", 0.55), closed=True)
    a.path([(x0 - 0.75, 0), (x0, 0)], color="ink", width=2.0)
    a.path([(x0 - 0.5 + 0.1 * math.cos(t), 0.27 * math.sin(t)) for t in
            [math.radians(-150 + 300 * k / 30) for k in range(31)]], color="series5", width=style.VECTOR, arrow="->")
    a.label((x0 - 0.55, -0.27), r"\omega", pos="below", gap=3, color="series5")
    a.text((x1 + 0.1, -r), "drum", pos="below right", gap=3)
    a.path([(x0, -r - 0.25), (x1, -r - 0.25)], color="ink", width=style.CTRL, arrow="<->")
    a.label(((x0 + x1) / 2, -r - 0.25), "L", pos="below", gap=3)
    # the beam and the detector
    a.path([(-0.55, top), (5.15, top)], color="series1", width=style.VECTOR, dash="dashed", arrow="->")
    a.rounded_rect(5.2, top - 0.25, 5.6, top + 0.25, 0.05, fill=tint("series3", 0.6), color="ink", width=style.VECTOR)
    a.text((5.4, top + 0.25), "detector", pos="above", gap=4)
    a.caption = "the oven, the drum and the detector"
    # (b) the groove
    w, h = 3.0, 1.7
    lo, hi = [(0, -HALF * h), (w, h * (1 - HALF))], [(0, HALF * h), (w, h * (1 + HALF))]
    b.polygon(lo + hi[::-1], fill=tint("series2", 0.75), color=None)
    b.path(lo, color="series2", width=1.8)
    b.path(hi, color="series2", width=1.8)
    b.arrow((0, 0), (w, h), color="series1", width=style.VECTOR)
    b.label((w, h), "v_0", pos="right", gap=3, color="series1")
    for ratio, col, words, pos in ((0.6, "series5", "slower", "above left"), (1.8, "series3", "faster", "below right")):
        x = stop(ratio)
        b.path([(0, 0), (w * x, h * x / ratio)], color=col, width=style.VECTOR, dash="dashed")
        b.point((w * x, h * x / ratio), color=col, r=2)
        b.text((w * x, h * x / ratio), words, pos=pos, gap=4, color=col)
    b.caption = "one groove, laid out flat"
