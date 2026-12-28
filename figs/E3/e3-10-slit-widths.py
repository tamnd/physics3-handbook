"""E3, Chapter 10, fig:dif-slit-widths. The pattern on a wall L = 2.0 m behind a slit, in red light, LAM = 650 nm,
for slits a = 0.20, 0.10 and 0.05 mm wide: I(y) = (a / 0.20 mm)^2 sinc^2(pi a y / (lambda L)) against y (mm) from
-60 to 60, in units of the irradiance at the centre of the widest slit (the field straight ahead is C a, so the
centre goes as a^2): the centres are 1, 0.25 and 0.0625, a quarter each time the slit is halved (asserted). Each
curve carries its slit width. The central bands, between the first zeros y = +-lambda L / a, are
2 lambda L / a = 13.0, 26.0 and 52.0 mm wide (asserted), marked by dimension lines under the axis.
"""

import math

import numpy as np

from _e3_10 import LAM, W, sinc2
from phb.figlib import figure, style
from phb.figlib import physics as ph

L_WALL = 2.0
SLITS = [(0.20e-3, "0.20"), (0.10e-3, "0.10"), (0.05e-3, "0.05")]
BANDS = [2 * LAM * L_WALL / a * 1e3 for a, _ in SLITS]
assert [round(w, 1) for w in BANDS] == [13.0, 26.0, 52.0]
CENTRES = [(a / 0.20e-3) ** 2 for a, _ in SLITS]
assert [round(c, 4) for c in CENTRES] == [1.0, 0.25, 0.0625]
YR = 60.0
BOX = (0.0, 0.0, 4.3, 1.5)
STYLE = [("accent", style.CURVE, "solid"), ("ink", style.VECTOR, "solid"), ("ink", style.VECTOR, "dashed")]
# where each slit width is written: a point on its curve (y in mm), for the two lower curves the end of a short
# leader (y in mm, I), clear of the other curves, and the side of the label
LABEL_AT = [(2.6, None, "right"), (-5.5, (-16.0, 0.30), "left"), (12.0, (24.0, 0.12), "right")]

ALT = ("A graph of the irradiance on a wall 2.0 m behind a slit, against the distance y from the middle, from minus "
       "60 to 60 mm, for three slits. The slit 0.20 mm wide gives a tall narrow peak of height 1; the slit 0.10 mm "
       "wide a peak a quarter as high and twice as wide; the slit 0.05 mm wide a low wide hump a sixteenth as "
       "high. Dimension lines under the axis mark the widths of the central bands between the first zeros: 13, 26 "
       "and 52 mm.")


def irr(k, y):
    a = SLITS[k][0]
    return CENTRES[k] * sinc2(math.pi * a * np.asarray(y, float) * 1e-3 / (LAM * L_WALL))


@figure("e3-10-slit-widths", size=(W(1.0), 2.85), alt=ALT)
def slit_widths(c):
    f = ph.Frame(c, (-YR, YR), (0, 1.05), box=BOX)
    f.axes("y", r"I", "mm", xticks=[-60, -40, -20, 0, 20, 40, 60], yticks=[0, 0.25, 0.5, 0.75, 1],
           yticklabels=["0", "0.25", "0.5", "0.75", "1"], grid=False, over=(0.25, 0.12))
    ys = np.linspace(-YR, YR, 2401)
    for k in (2, 1, 0):
        col, wid, dash = STYLE[k]
        f.curve((ys, irr(k, ys)), color=col, width=wid, dash=dash)
    for k, (y, lead, side) in enumerate(LABEL_AT):
        p = f(y, float(irr(k, y)))
        if lead:
            c.segment(p, f(*lead), color="ink", width=style.CONSTR)
            p = f(*lead)
        c.label(p, rf"{SLITS[k][1]}\ \mathrm{{mm}}", pos=side, gap=3 if lead is None else 1.5)
    # the central bands, under the axis
    for k, w in enumerate(BANDS):
        yb = -0.4 - 0.27 * k
        p, q = f(w / 2, 0), f(-w / 2, 0)
        c.segment(p, p + (0, yb - 0.06), color="muted", width=style.CONSTR, dash="dotted")
        c.segment(q, q + (0, yb - 0.06), color="muted", width=style.CONSTR, dash="dotted")
        ph.dimension(c, p + (0, yb), q + (0, yb), rf"{w:.0f}\ \mathrm{{mm}}")
