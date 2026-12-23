"""S14, Chapter 11, fig:drg-mis-linear (mis:drg-linear). The drag of the air on each stack at its terminal speed,
equal to its weight n m g (4.905, 9.81, 14.715 and 19.62 mN, DRAG_MN of _s14_11b), against the mean terminal speed
of the lab (SIMULATED, MEAN_P), with half the range as horizontal error bars. The solid curve is F_D = b v^2 with the
fitted b (B_FIT, 0.0050 kg/m); the dashed line goes through the origin and the point of one case (F_D proportional
to v, LINE_MN = 4.925 mN per m/s): at the speed of four cases it gives about 9.7 mN, half the weight.
"""

from _s14_11b import B_FIT, DRAG_MN, HALF, LINE_MN, MEAN_P

from phb.figlib import figure, style
from phb.figlib import physics as ph

ALT = ("A graph of the drag F D in millinewtons, from 0 to 24, against the speed v in metres per second, from 0 to "
       "2.2. Four dots with short sideways error bars, near 1.0, 1.4, 1.7 and 2.0 m/s, at 4.9, 9.8, 14.7 and "
       "19.6 mN. A solid curve from the origin, bending upward, passes through all four, marked F D equals b v "
       "squared. A dashed straight line from the origin through the first dot passes below the other three, "
       "marked F D proportional to v.")


@figure("s14-11-mis-linear", size=(4.6, 2.4), aspect="auto", alt=ALT)
def mis_linear(c):
    f = ph.Frame(c, (0, 2.2), (0, 24))
    xt = [0, 0.5, 1.0, 1.5, 2.0]
    f.axes("v", "F_D", "m/s", "mN", xticks=xt, yticks=[0, 5, 10, 15, 20],
           xticklabels=[f"{x:.1f}" if x else "0" for x in xt], over=(0.1, 0.06))
    f.curve(lambda v: LINE_MN * v, 0, 2.2, color="ink", width=style.CTRL, dash="dashed")
    f.curve(lambda v: B_FIT * 1e3 * v * v, 0, 2.19, color="accent")
    f.errorbars(MEAN_P, DRAG_MN, xerr=HALF, r=1.8, color="accent")
    c.label(f(2.1, B_FIT * 1e3 * 2.1 ** 2), "F_D = b v^2", pos="left", gap=6, color="accent")
    c.label(f(2.1, LINE_MN * 2.1), r"F_D \propto v", pos="below", gap=5)
