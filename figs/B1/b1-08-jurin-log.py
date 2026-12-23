"""B1, Chapter 8, fig:srf-jurin-log, Section 3 (Jurin's law). The height of the capillary rise of water at 20 °C in a
clean glass tube, h = 2 l_c^2 / r (eq:srf-jurin with theta_c = 0, _b1_08.jurin), against the inner radius r from
0.1 um to 1 cm, on log axes: the plot is of log10 h against log10 r. The marks are the tube of 0.5 mm (2.97 cm), a
vessel of a tree of 25 um (0.59 m) and the radius that lifts water 112.7 m, the tallest tree, 0.13 um. The band from
1 mm to 1 cm, near l_c = 2.72 mm, is where the law stops holding; the line is dashed there."""

import math

from phb.figlib import figure
from phb.figlib import physics as ph

from _b1_08 import LC, LC2, jurin

ALT = ("A graph on log axes of the height of capillary rise, from 1 mm to 1 km, against the radius of the tube, from "
       "0.1 µm to 1 cm. A straight line falls from the upper left to the lower right, one step in height for each "
       "step in radius. Three dots on it are labelled: the tallest tree near 0.13 µm and 112.7 m, a tree vessel at "
       "25 µm and 0.59 m, and a tube at 0.5 mm and 3 cm. A shaded band covers the radii from 1 mm to 1 cm, a "
       "dotted vertical line in it is labelled l_c, and the line is dashed inside the band.")

R_TREE = LC2 / 112.7
assert round(R_TREE * 1e6, 2) == 0.13
MARKS = [(R_TREE, "tallest tree", "above right"), (25e-6, "tree vessel", "above right"), (5e-4, "tube", "above right")]
X0, X1, Y0, Y1 = -7, -2, -3, 3
XT = ["0.1\\,\\mu\\mathrm{m}", "1\\,\\mu\\mathrm{m}", "10\\,\\mu\\mathrm{m}", "0.1\\,\\mathrm{mm}", "1\\,\\mathrm{mm}",
      "1\\,\\mathrm{cm}"]
YT = ["1\\,\\mathrm{mm}", "1\\,\\mathrm{cm}", "10\\,\\mathrm{cm}", "1\\,\\mathrm{m}", "10\\,\\mathrm{m}",
      "100\\,\\mathrm{m}", "1\\,\\mathrm{km}"]


def lg(r):
    return (math.log10(r), math.log10(jurin(r)))


@figure("b1-08-jurin-log", size=(4.4, 2.7), aspect="auto", alt=ALT)
def jurin_log(c):
    c.region([(-3, Y0), (X1, Y0), (X1, Y1), (-3, Y1)], color="accent", k=0.9)
    ph.plot_frame(c, X0, X1, Y0, Y1, x="r", y="h", xticks=range(X0, X1 + 1), yticks=range(Y0, Y1 + 1),
                  xticklabels=XT, yticklabels=YT, grid=True)
    lx = math.log10(LC)
    c.segment((lx, Y0), (lx, Y1), color="muted", width=0.6, dash="dotted")
    c.label((lx, 2.2), r"\ell_\mathrm{c}", pos="right", halo=True)
    c.curve([lg(10 ** (X0 + k * 4 / 80)) for k in range(81)], color="accent", width=1.3)
    c.curve([lg(10 ** (-3 + k / 40)) for k in range(41)], color="accent", width=1.3, dash="dashed")
    for r, name, pos in MARKS:
        c.point(lg(r), color="ink", r=1.9)
        c.text(lg(r), name, pos=pos, halo=True)
