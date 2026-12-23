"""F2, Chapter 10, fig:gof-opening. Two simulated sets of ten lengths with one least-squares line (opening).

(a) The lengths OP_Y1 of the steel spring (dots) and OP_Y2 of the rubber cord (hollow squares) against the load OP_M,
with the weighted least-squares line, which is the same for both sets. (b) The residuals of the two fits in units of
OP_U, with a grey band from -1 to +1. The asserts check the numbers of the caption.
"""

from _f2_10 import OP_F1, OP_F2, OP_M, OP_U, OP_Y1, OP_Y2

from phb.figlib import figure, style, tint
from phb.figlib import physics as ph

assert len(OP_M) == len(OP_Y1) == len(OP_Y2) == 10 and OP_U == 1.0
assert (f"{OP_F1.A:.1f}", f"{OP_F1.B:.1f}") == (f"{OP_F2.A:.1f}", f"{OP_F2.B:.1f}") == ("200.0", "401.7")
assert abs(OP_F1.A - OP_F2.A) < 1e-9 and abs(OP_F1.B - OP_F2.B) < 1e-9
Z1, Z2 = OP_F1.nres, OP_F2.nres
assert (f"{min(Z1):.1f}", f"{max(Z1):.1f}") == ("-1.5", "1.3")
assert (f"{Z2[0]:.1f}", f"{max(Z2):.1f}", f"{Z2[-1]:.1f}") == ("-4.3", "2.6", "-3.8")
assert Z2[0] < 0 < max(Z2) and Z2[-1] < 0 and min(Z2) == Z2[0]
Y = OP_Y1 + OP_Y2
assert (f"{min(Y):.0f}", f"{max(Y):.0f}", f"{OP_M[6]:.2f}") == ("216", "400", "0.35")
assert max(Z2) == Z2[6] and 180 < min(Y) and max(Y) < 420 and -5 < min(Z2) and max(Z1 + Z2) < 3.2

ALT = ("Two panels. (a) A plot of the length L in mm, from 180 to 420, against the load m in kg, from 0 to 0.55: ten "
       "dots for the spring and ten hollow squares for the cord at m = 0.05 to 0.50 kg, from about 216 mm to about "
       "400 mm, and one straight line through both sets; each square sits on or next to its dot. (b) The residuals "
       "d/u, from -5 to 4, against m, with a grey band from -1 to +1: the ten dots of the spring lie between -1.5 and "
       "+1.3, and the ten squares of the cord form an arch, -4.3 at the first, up to +2.6 at m = 0.35 kg and down "
       "to -3.8 at the last.")

H = 0.032       # half the side of a square marker, in units of the drawing


def square(c, p):
    x, y = p
    c.polygon([(x - H, y - H), (x + H, y - H), (x + H, y + H), (x - H, y + H)], color="ink", width=style.VECTOR)


@figure("f2-10-opening", size=(5.3, 2.4), panels=2, share=False, ratios=(1, 1), alt=ALT)
def opening(a, b):
    f = ph.Frame(a, (0, 0.55), (180, 420), box=(0, 0, 2.0, 1.75))
    f.axes("m", "L", "kg", "mm", xticks=(0, 0.25, 0.5), yticks=(200, 300, 400), grid=False, over=0.1)
    f.curve(OP_F1.at, 0, 0.55, color="muted", width=style.VECTOR)
    for m, y1, y2 in zip(OP_M, OP_Y1, OP_Y2):
        square(a, f(m, y2))
        f.point(m, y1, color="accent", r=1.8)
    a.point(f(0.04, 397), color="accent", r=1.8)
    a.label(f(0.04, 397), r"\text{spring}", pos="right", gap=5)
    square(a, f(0.04, 370))
    a.label(f(0.04, 370), r"\text{cord}", pos="right", gap=5)

    g = ph.Frame(b, (0, 0.55), (-5, 4), box=(0, 0, 2.0, 1.75))
    g.axes("m", "d/u", "kg", "", xticks=(0, 0.25, 0.5), yticks=(-4, -2, 0, 2, 4), grid=False, over=0.1)
    b.polygon([g(0, -1), g(0.55, -1), g(0.55, 1), g(0, 1)], color="muted", width=style.CONSTR,
              fill=tint("muted", 0.6))
    b.segment(g(0, 0), g(0.55, 0), color="muted", width=style.CONSTR)
    for m, z1, z2 in zip(OP_M, Z1, Z2):
        square(b, g(m, z2))
        g.point(m, z1, color="accent", r=1.8)
