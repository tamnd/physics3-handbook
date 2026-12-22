"""Q1, Chapter 5, fig:xry-duane-hunt. The six points of Duane and Hunt (1915), data/Q1/duane-hunt1915: the shortest
wavelength (their calcite angle with the correction of 2.5 minutes of arc, d = 304 pm) against 1/V0. The solid line
through the origin has the mean slope V0 lambda0 = 1220 kV pm of the six points; the dashed line has the slope
hc/e = 1239.84 kV pm of the exact constants, eq:xry-lmin-pm."""

import sys

sys.path.insert(0, "figs/Q1")

from _q1_05 import DH, DH_SLOPE, HC  # noqa: E402

from phb.figlib import FULL, figure, style  # noqa: E402
from phb.figlib import physics as ph  # noqa: E402

ALT = ("A plot of the shortest wavelength lambda min in picometres, from 0 to 55, against one over the voltage, "
       "from 0 to 0.045 per kilovolt. Six dots lie close to a straight line from the origin; the highest is at "
       "0.040 per kilovolt and 49.2 picometres. A solid line through the origin, labelled 1220 kV pm, passes "
       "through the dots. A dashed line through the origin, labelled hc over e equal to 1240 kV pm, lies a little "
       "above it.")

assert f"{DH_SLOPE:.0f}" == "1220" and f"{HC:.0f}" == "1240"
assert f"{1 / DH[-1][0]:.3f}" == "0.040" and f"{DH[-1][1]:.1f}" == "49.2"


@figure("q1-05-duane-hunt", size=(FULL, 2.5), alt=ALT)
def duane_hunt(c):
    g = ph.Frame(c, (0, 0.045), (0, 55), box=(0, 0, 7.0, 3.0))
    g.axes(r"1/V", r"\lambda_\mathrm{min}", r"kV^{-1}", "pm", xticks=[0, 0.01, 0.02, 0.03, 0.04],
           yticks=[0, 10, 20, 30, 40, 50])
    g.curve(lambda x: DH_SLOPE * x, 0, 0.045, color="accent", n=2)
    g.curve(lambda x: HC * x, 0, 0.044, color="ink", width=style.VECTOR, dash="dashed", n=2)
    for v, lam, _ in DH:
        g.point(1 / v, lam, color="ink", r=2.0)
    c.label(g(0.045, DH_SLOPE * 0.045), r"1220\ \mathrm{kV\,pm}", pos="below right", color="accent")
    c.label(g(0.044, HC * 0.044), r"hc/e = 1240\ \mathrm{kV\,pm}", pos="above left", gap=4)
