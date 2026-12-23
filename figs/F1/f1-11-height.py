"""F1, Chapter 11, fig:phe-height. The height h of a drop of water on wax (contact angle 105 degrees) against its
widest half width a, on log axes, from the solutions of Young and Laplace (_f1_11.CURVE_A, CURVE_H). The dashed line
is a cap of a sphere, h = a (1 - cos theta); the dotted line is the thickness 2 l_c sin(theta / 2) of a wide puddle;
the vertical line is the capillary length. The four dots are the drops of fig:phe-drops.
"""

from phb.figlib import WIDE, figure

from _f1_01 import Frame
from _f1_11 import CAP, CURVE_A, CURVE_H, DROP_A, DROP_H, LC_W, PUDDLE

ALT = ("A graph on log axes of the height h of a drop of water on wax, in millimetres, from 0.05 to 10 up, against "
       "its half width a, in millimetres, from 0.05 to 100 across. A curve in the accent rises along a dashed "
       "straight line of slope 1, marked part of a sphere, bends near a vertical line at 2.7 mm marked l_c, and "
       "levels off near a dotted horizontal line at 4.3 mm, marked wide puddle. It goes a little above the dotted "
       "line near 15 mm and comes back down to it. Four dots on the curve, at 0.5, 2, 5 and 20 mm, are the drops of "
       "the figure before.")


@figure("f1-11-height", size=(WIDE, 3.0), alt=ALT)
def height_curve(c):
    f = Frame(c, (0.05, 100.0), (0.05, 10.0), (0.45, 0.35, 3.85, 2.65), logx=True, logy=True)
    f.axes(xlabel=r"$a$ (mm)", ylabel=r"$h$ (mm)", xticks=[0.1, 1, 10, 100], yticks=[0.1, 1, 10],
           xticklabels=["0.1", "1", "10", "100"], yticklabels=["0.1", "1", "10"])
    c.path([f(0.05, 0.05 * CAP), f(10 / CAP, 10)], color="muted", width=0.8, dash="dashed")
    f.hline(PUDDLE * 1e3, color="muted", width=0.8, dash="dotted")
    f.vline(LC_W * 1e3, color="muted", width=0.6)
    c.curve(f.pts([a * 1e3 for a in CURVE_A], [h * 1e3 for h in CURVE_H]))
    for a, h in zip(DROP_A, DROP_H):
        f.mark(a * 1e3, h * 1e3, r=2.0)
    c.text(f(0.12, 0.12 * CAP), "part of a sphere", pos="above left", gap=4)
    c.text(f(60, PUDDLE * 1e3), "wide puddle", pos="below", gap=4)
    c.label(f(LC_W * 1e3, 0.07), r"\ell_\mathrm{c}", pos="right", gap=3)
