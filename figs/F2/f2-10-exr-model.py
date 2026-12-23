"""F2, Chapter 10, fig:gof-exr-model. Eight simulated points, a line and a parabola (exr:gof-model).

(a) The points MO_X, MO_Y of _f2_10 with bars of MO_U, the weighted line MO_LIN and the weighted parabola MO_QUAD
(dashed), from x = 1 to 8. (b) The normalized residuals MO_LIN.nres of the line against x, with a grey band from -1
to +1. The asserts check the numbers of the caption.
"""

from _f2_10 import MO_LIN, MO_QUAD, MO_U, MO_X, MO_Y

from phb.figlib import figure, style, tint
from phb.figlib import physics as ph

assert MO_X == [1.0, 2.0, 3.0, 4.0, 5.0, 6.0, 7.0, 8.0] and len(MO_Y) == 8 and MO_U == [0.30] * 8
GAP = max(abs(MO_LIN.at(x) - MO_QUAD.at(x)) for x in [1 + 7 * k / 700 for k in range(701)])
assert 0.3 < GAP < 0.4                                     # the line and the parabola differ by less than 0.4
R = MO_LIN.nres
assert (f"{min(R):+.2f}", f"{max(R):+.2f}") == ("-1.92", "+1.36")
assert sorted(R)[:2] == sorted([R[0], R[-1]])              # lowest at both ends
assert MO_QUAD.p[2] < 0 and (f"{min(R[1:-1]):+.2f}", f"{max(R[1:-1]):+.2f}") == ("-0.55", "+1.36")
assert (f"{MO_Y[0]:.2f}", f"{MO_Y[-1]:.2f}") == ("2.92", "12.91")

ALT = ("Two panels. (a) A plot of y, from 0 to 14, against x, from 0 to 9: eight dots at x = 1 to 8, rising from "
       "2.92 to 12.91, each with a short error bar, a straight line and a dashed curve that bends a little "
       "downward; the two lie close together over the whole range. The word simulated stands in the upper left. "
       "(b) The normalized residuals d/u of the line, from -3 to 3, against x, with a grey band from -1 to +1: "
       "eight dots from -1.92 to +1.36; the first and the last lie below the band, the six between them from -0.55 "
       "to +1.36.")


def data(c):
    f = ph.Frame(c, (0, 9), (0, 14), box=(0, 0, 1.75, 1.8))
    f.axes("x", "y", "", "", xticks=(0, 2, 4, 6, 8), yticks=(0, 5, 10), grid=False, over=0.12)
    f.curve(MO_LIN.at, 1, 8, color="accent", width=style.VECTOR)
    f.curve(MO_QUAD.at, 1, 8, color="ink", width=style.CTRL, dash="dashed")
    f.errorbars(MO_X, MO_Y, yerr=MO_U, color="ink", r=1.6)
    c.label(f(0.3, 14), r"\text{simulated}", pos="below right", gap=2, color="muted")


def residuals(c):
    f = ph.Frame(c, (0, 9), (-3, 3), box=(0, 0, 1.75, 1.8))
    f.axes("x", "d/u", "", "", xticks=(0, 2, 4, 6, 8), yticks=(-3, -2, -1, 0, 1, 2, 3), grid=False, over=0.12)
    c.polygon([f(0, -1), f(9, -1), f(9, 1), f(0, 1)], color="muted", width=style.CONSTR, fill=tint("muted", 0.6))
    c.segment(f(0, 0), f(9, 0), color="muted", width=style.CONSTR)
    for x, v in zip(MO_X, R):
        f.point(x, v, color="accent", r=2.0)


@figure("f2-10-exr-model", size=(4.2, 2.2), panels=2, share=False, ratios=(1, 1), alt=ALT)
def exr_model(a, b):
    data(a)
    residuals(b)
