"""F4, Chapter 10, fig:bsl-exr-press. The press of exr:bsl-head-press, in a cut through the centre.

a = 18 cm, F = 15 N, coin radius 1 cm. With S = 2.02e3 N/m from the difference of the two readings, the dip is
u = (F/2 pi S) ln(a/r) outside the coin and flat under it: 2.11 mm at 3 cm and 1.11 mm at 7 cm (asserted), 3.41 mm
under the coin. Drawn with r in cm and u in mm, so the dip looks far deeper than it is. A coin with the force arrow
on it, short walls of the shell at the rim, a dashed level line, and the two readings as double arrows from the level
line down to the head: the distance from the centre above the line, the dip below right of the head, in the empty
space under the curve. The force label sits left of the arrow under the level line; a is marked on the right half.
"""

import math

import numpy as np

from phb.figlib import WIDE, figure, style, tint
from phb.figlib import physics as ph

A, F, R0 = 18.0, 15.0, 1.0
S = F * math.log(7 / 3) / (2 * math.pi * 1.0e-3)
assert round(S, -1) == 2020


def dip(r):
    r = np.maximum(np.abs(np.asarray(r, float)), R0)
    return 1e3 * F / (2 * math.pi * S) * np.log(A / r)


assert [round(float(dip(3)), 2), round(float(dip(7)), 2), round(float(dip(0)), 2)] == [2.11, 1.11, 3.41]
R = np.linspace(-A, A, 1441)

ALT = ("A cut through a drum head 36 centimetres across, pressed down at its centre by a coin. The head is level "
       "at the rim and sinks toward the middle along a curve that steepens near the coin, flat under the coin itself. "
       "An arrow marks the force of 15 newtons on the coin. Two marks on the right half give the dips read by a "
       "dial gauge: 2.1 millimetres at 3 centimetres from the centre and 1.1 millimetres at 7 centimetres.")


@figure("f4-10-exr-press", size=(WIDE, 1.7), alt=ALT)
def press(c):
    f = ph.Frame(c, (-A, A), (-4.2, 1.4), box=(0, 0, 4.0, 1.5))
    c.path([f(-A, 0), f(A, 0)], color="muted", width=style.CONSTR, dash="dashed")
    for s in (-1, 1):
        c.path([f(s * A, 0), f(s * A, -4.2)], color="ink", width=style.CURVE)
    c.path([f(x, -float(dip(x))) for x in R], color="accent", width=style.CURVE)
    d = float(dip(0))
    c.path([f(-R0, -d), f(R0, -d), f(R0, -d + 0.35), f(-R0, -d + 0.35)], color="ink", width=style.CTRL, closed=True,
           fill=tint("ink", 0.7))
    c.arrow(f(0, 1.3), f(0, -d + 0.4), color="ink", width=style.VECTOR)
    c.label(f(0, -0.7), "F = 15\\,\\mathrm{N}", pos="left", size="small", gap=4)
    for r in (3, 7):
        u = float(dip(r))
        c.path([f(r, 0), f(r, -u)], color="muted", width=style.CONSTR, arrow="<->")
        c.label(f(r, 0), f"{r}\\,\\mathrm{{cm}}", pos="above", size="small", gap=2.5)
        c.label(f(r, -u), f"{u:.1f}\\,\\mathrm{{mm}}", pos="below right", size="small", gap=2.5)
    ph.dimension(c, f(0, 1.0), f(A, 1.0), "a = 18\\,\\mathrm{cm}", offset=0.0)
