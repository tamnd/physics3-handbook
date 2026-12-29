"""R1, Chapter 10, fig:dop-jet and ex:dop-jet. A jet that seems faster than light.

(a) A blob moves at 0.95c from A to B, at 18 degrees to the line toward the observer, who is far to the right. The
dashed arrows split its motion into the part toward the observer, beta c cos(theta), and the part across, beta c
sin(theta). (b) The apparent speed beta_app = beta sin(theta) / (1 - beta cos(theta)), eq:dop-apparent, against theta
in degrees from 0 to 90, for beta = 0.7 (dashed), 0.95 (accent) and 0.99. Each curve peaks at cos(theta) = beta at
the height gamma beta, eq:dop-apparent-max: 0.98 at 45.6 degrees, 3.04 at 18.2 degrees and 7.02 at 8.1 degrees. The
dotted line marks beta_app = 1.
"""

import math

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph


def apparent(beta: float, deg: float) -> float:
    t = math.radians(deg)
    return beta * math.sin(t) / (1 - beta * math.cos(t))


for beta, peak, at in ((0.7, 0.98, 45.6), (0.95, 3.04, 18.2), (0.99, 7.02, 8.1)):
    th = math.degrees(math.acos(beta))
    assert abs(th - at) < 0.05 and abs(apparent(beta, th) - beta / math.sqrt(1 - beta ** 2)) < 1e-12
    assert abs(apparent(beta, th) - peak) < 0.005
assert abs(apparent(0.95, 18.0) - 3.04) < 0.005

TH = math.radians(18.0)
L = 1.7
B = (L * math.cos(TH), L * math.sin(TH))
ALT = ("Two drawings side by side. In the first, an accent arrow runs from a point A at the left to a point B up "
       "and to the right, at 18 degrees to the horizontal, and is labelled 0.95 c. Two dashed arrows split it: one "
       "along the horizontal from A to below B, the part toward the observer, and one straight up to B, the part "
       "across. An arrow at the bottom right points to the observer, who is far to the right. The second is a graph "
       "of the apparent speed beta app against the angle theta in degrees, from 0 to 90 across and 0 to 8 up. Three "
       "curves start at 0, rise to a peak and fall: for beta 0.99 to 7.0 at 8 degrees, for 0.95, in the accent "
       "colour, to 3.0 at 18 degrees, and for 0.7, dashed, to 0.98 at 46 degrees. A dotted horizontal line marks "
       "the apparent speed 1.")


@figure("r1-10-jet", size=(FULL, 2.4), panels=2, share=False, aspect="auto", alt=ALT)
def jet(a, b):
    a.view(-0.35, 2.35, -0.55, 1.0)
    a.path([(0.0, 0.0), (B[0], 0.0)], color="ink", width=style.VECTOR, dash="dashed", arrow="->")
    a.path([(B[0], 0.0), B], color="ink", width=style.VECTOR, dash="dashed", arrow="->")
    a.path([(0.0, 0.0), B], color="accent", width=style.VECTOR, arrow="->")
    a.arc((0.0, 0.0), 0.55, 0, 18, color="ink", width=style.CTRL)
    a.text((0.55 * math.cos(math.radians(9)), 0.55 * math.sin(math.radians(9))), "18°", pos="right", gap=3)
    a.text((0.0, 0.0), "$A$", pos="left", gap=4)
    a.text(B, "$B$", pos="above", gap=4)
    a.text((0.5 * B[0], 0.5 * B[1]), "$0.95c$", pos="above left", gap=3, color="accent")
    a.path([(1.25, -0.38), (2.05, -0.38)], color="ink", width=style.VECTOR, arrow="->")
    a.text((1.25, -0.38), "to the observer", pos="left", gap=4)
    a.caption = "the geometry"
    f = ph.Frame(b, (0, 90), (0, 8), box=(0, 0, 1.9, 1.75))
    f.axes(r"\theta", r"\beta_\mathrm{app}", xunit=r"^\circ", xticks=[0, 30, 60, 90], yticks=[0, 2, 4, 6, 8], grid=False)
    b.path([f(0, 1.0), f(90, 1.0)], color="ink", width=style.GRID, dash="dotted")
    n = 360
    ds = [90.0 * i / n for i in range(n + 1)]
    for beta, col, dash in ((0.7, "ink", "dashed"), (0.95, "accent", "solid"), (0.99, "ink", "solid")):
        f.curve((ds, [apparent(beta, d) for d in ds]), color=col, width=style.VECTOR, dash=dash)
    b.text(f(20, apparent(0.99, 20)), "0.99", pos="above right", gap=3)
    b.text(f(45, apparent(0.95, 45)), "0.95", pos="above right", gap=3, color="accent")
    b.text(f(45, apparent(0.7, 45)), "0.7", pos="below", gap=6)
    b.caption = "the apparent speed"
