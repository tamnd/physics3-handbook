"""S14, Chapter 6, fig:fst-lab-decel. The size of the mean acceleration of the coasting cart of lab:fst-coasting-cart
on the three surfaces, in the order from rough to smooth (SIMULATED readings, LAB_MEAN of _s14_06b: 0.811, 0.251 and
0.097 m/s^2), with error bars of LAB_UNC = 0.012 m/s^2. An open circle at zero in a fourth place marks the prediction
of the first law for a surface with no friction. A dashed line joins the points only to show the direction of the
trend: the places on the x axis are an order, not a measured number.
"""

from _s14_06b import LAB_MEAN, LAB_UNC

from phb.figlib import figure, style
from phb.figlib import physics as ph

assert [f"{m:.3f}" for m in LAB_MEAN] == ["0.811", "0.251", "0.097"] and f"{LAB_UNC:.3f}" == "0.012"
NAMES = ["carpet", "wooden floor", "smooth table", "no friction"]

ALT = ("A graph of the size of the acceleration, in m/s squared, from 0 to 1.0, at four places along the "
       "horizontal axis, named carpet, wooden floor, smooth table and no friction. Dots with short error bars sit "
       "near 0.81 for the carpet, 0.25 for the wooden floor and 0.10 for the smooth table. An open circle sits at "
       "zero for no friction. A dashed line joins the three dots and the open circle.")


@figure("s14-06-lab-decel", size=(4.6, 2.3), aspect="auto", alt=ALT)
def lab_decel(c):
    f = ph.Frame(c, (0.4, 4.6), (0, 1.0), box=(0.0, 0.0, 3.6, 1.8))
    f.axes("", "|a|", "", "m/s^2", xticks=[1, 2, 3, 4], yticks=[0, 0.2, 0.4, 0.6, 0.8, 1.0],
           xticklabels=["", "", "", ""], over=(0.1, 0.08))
    for k, name in enumerate(NAMES):
        c.text(f(k + 1, 0), name, pos="below", gap=5)
    c.path([f(k + 1, m) for k, m in enumerate(LAB_MEAN)] + [f(4, 0)], color="muted", width=style.CONSTR,
           dash="dashed")
    f.errorbars([1, 2, 3], LAB_MEAN, yerr=LAB_UNC, r=2.2)
    c.point(f(4, 0), hollow=True, r=2.6)
