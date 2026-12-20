"""F3, Chapter 1, fig:vec-work. A pull F on a sledge at the angle theta to its displacement d.

The numbers of ex:vec-work-sledge: F = 50 N at theta = 30 degrees above the snow, so F cos(theta) = 43.3 N along the
path and F sin(theta) = 25.0 N at a right angle to it (asserted). F is drawn 1.6 units long. The component along the
path is the main object, in the accent; the rope goes on past the tip of F to the hand that pulls.
"""

import math

import numpy as np
from _f3_01 import BODY

from phb.figlib import figure, style
from phb.figlib import physics as ph

TH = 30.0
F = 50.0
FX, FY = F * math.cos(math.radians(TH)), F * math.sin(math.radians(TH))
assert abs(FX - 43.3) < 0.05 and abs(FY - 25.0) < 1e-9
S = 1.6 / F                                     # units of the drawing per newton
U = np.array([math.cos(math.radians(TH)), math.sin(math.radians(TH))])

ALT = ("A sledge on level snow, seen from the side. A rope goes from the front of the sledge up to the right at the "
       "angle theta above the snow, and an arrow F lies along it. From the front of the sledge, a thick shaded arrow F "
       "cos theta points along the snow to below the tip of F, and a thin arrow F sin theta goes from there straight "
       "up to the tip of F. Under the snow, an arrow d points to the right, along the path of the sledge.")


@figure("f3-01-work", size=(4.6, 1.9), alt=ALT)
def work(c):
    ph.ground(c, -0.2, 4.4, 0.0)
    # the sledge: a box on two struts, and a runner that curls up at the front
    c.polygon([(0.2, 0.22), (1.6, 0.22), (1.6, 0.6), (0.2, 0.6)], fill=BODY)
    for x in (0.45, 1.35):
        c.segment((x, 0.06), (x, 0.22), width=style.CTRL)
    t = np.radians(np.linspace(-90, 80, 24))
    curl = [(1.62 + 0.16 * math.cos(a), 0.22 + 0.16 * math.sin(a)) for a in t]
    c.path([(0.1, 0.06)] + curl, width=style.VECTOR)
    p = np.array([1.6, 0.5])
    tip = p + S * F * U
    q = p + (S * FX, 0.0)
    c.segment(tip, p + 2.45 * U, color="muted", width=style.CTRL)            # the rope beyond F
    c.arrow(p, q, color="accent", width=3.2, label="F\\cos\\theta", at=0.55, pos="below")
    c.arrow(q, tip, width=style.CTRL, label="F\\sin\\theta", at=0.5, pos="right")
    c.right_angle(q, p, tip)
    c.arrow(p, tip, width=style.CURVE, label="\\mathbf{F}", at=0.55, pos="above left")
    c.angle(p, p + (1, 0), tip, label="\\theta", r=30)
    c.arrow((0.2, -0.42), (3.0, -0.42), label="\\mathbf{d}", at=0.5, pos="below")
