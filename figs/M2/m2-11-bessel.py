"""M2, Chapter 11, fig:wsp-bessel. The Bessel functions J_0, J_1 and J_2 for 0 <= x <= 10 from the power series
(_m2_11d.bessel_j), with their zeros j_mn marked: j_01 = 2.405, j_02 = 5.520, j_03 = 8.654, j_11 = 3.832,
j_12 = 7.016, j_21 = 5.136, j_22 = 8.417. A mode (m, n) of a drum has J_m(k R) = 0 at the rim, so k R = j_mn."""

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

from _m2_11d import ZEROS, bessel_j

COLORS = ("series1", "series2", "series3")
DASH = ("solid", "dashed", "dotted")

ALT = ("Three wavy curves against x from 0 to 10. J0 starts at 1, J1 and J2 start at 0. Each oscillates with a "
       "slowly shrinking height and crosses zero at points that are not evenly spaced at first. The zeros are "
       "marked: J0 at 2.405, 5.520 and 8.654; J1 at 3.832 and 7.016; J2 at 5.136 and 8.417.")


@figure("m2-11-bessel", size=(FULL, 2.3), alt=ALT)
def bessel(c):
    f = ph.Frame(c, (0, 10), (-0.45, 1.0), box=(0, 0, 5.4, 2.6))
    f.axes("x", "J_m(x)", xticks=range(0, 11, 2), yticks=(-0.4, 0, 0.5, 1.0), xat=-0.45)
    c.path([f(0, 0), f(10, 0)], color="ink", width=0.6)          # the line J = 0, clear of the tick labels
    for m in range(3):
        f.curve(lambda x, m=m: float(bessel_j(m, x)), 0, 10, color=COLORS[m], width=style.CURVE, dash=DASH[m])
    c.label(f(0.35, 0.97), "J_0", pos="right", color=COLORS[0], gap=4)
    c.label(f(1.84, 0.58), "J_1", pos="above", color=COLORS[1], gap=3)
    c.label(f(3.05, 0.49), "J_2", pos="above right", color=COLORS[2], gap=2)
    for (m, n), pos, gap in (((0, 1), "below left", 3), ((0, 2), "below right", 3), ((0, 3), "above", 8),
                             ((1, 1), "above right", 3), ((1, 2), "above left", 3), ((2, 1), "below left", 3),
                             ((2, 2), "below", 10)):
        x = ZEROS[(m, n)]
        f.point(x, 0, color=COLORS[m], r=1.9)
        c.label(f(x, 0), f"j_{{{m}{n}}}", pos=pos, color=COLORS[m], gap=gap)
