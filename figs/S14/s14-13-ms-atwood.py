"""S14, Chapter 13, fig:nla-ms-atwood (06-nla-milestone, ex:nla-ms-atwood). Problem 2 of the milestone (AT_* of
_s14_13b.py): the heaviest pair of lab:nla-atwood-bottles, m1 = 0.750 kg and m2 = 1.250 kg, with the friction 0.196 N
at the pulleys. (a) The two bottles with their forces, to one scale, K units for each newton: bottle 1, its weight
7.358 N down and the pull 9.123 N of the string up; bottle 2, its weight 12.263 N down and the pull 9.320 N up. Open
arrows show the accelerations, up for bottle 1 and down for bottle 2. (b) The check on one axis of a (simulated
readings): the prediction without friction 2.4525 +- 0.0098 and with friction 2.354 +- 0.034 m/s^2 (hollow), and the
measured mean 2.360 +- 0.020 m/s^2 (filled).
"""

from _s14_02a import open_arrow
from _s14_13b import (AT_A, AT_A0, AT_DA, AT_DA0, AT_DMEAS, AT_M1, AT_M2, AT_MEAS, AT_T1, AT_T2, G, check_rows,
                      weight_block)

from phb.figlib import figure
from phb.figlib import physics as ph

ALT = ("Two panels. (a) Two hanging bottles drawn as blocks, the light one m 1 on the left and the heavy one m 2 on "
       "the right. On each, an arrow from the top face points up, F T 1 and F T 2, about the same length. From the "
       "middle of each an arrow points down: m 1 g is shorter than F T 1, and m 2 g is longer than F T 2. An open "
       "arrow beside the light bottle points up and one beside the heavy bottle points down. (b) An axis of a from "
       "2.25 to 2.50 metres per second squared, with three points and their error bars. At the top a hollow point "
       "at 2.45, marked no friction, with a short bar. In the middle a hollow point at 2.35, marked with friction, "
       "with a wider bar. At the bottom a filled point at 2.36, marked measured. Its bar overlaps the bar with "
       "friction and misses the bar without friction.")

K = 0.035                # units of the drawing for each newton
S1, S2 = 0.18, 0.22      # the sides of the two blocks


@figure("s14-13-ms-atwood", size=(5.0, 2.3), panels=2, ratios=(0.8, 1.2), share=False, alt=ALT)
def ms_atwood(a, b):
    a.caption = "the forces"
    for x, side, m, t, name, up in ((-0.3, S1, AT_M1, AT_T1, "1", True), (0.3, S2, AT_M2, AT_T2, "2", False)):
        hb = weight_block(a, (x, 1.0 + side / 2), side, side)
        a.label((x - side / 2, 1.0 + side / 2), f"m_{name}", pos="above left", gap=2)
        tw = ph.force(a, hb.center, (0.0, -K * m * G), kind="weight")
        a.point(tuple(hb.center), r=1.6)
        a.label(tuple(tw), f"m_{name} g", pos="right", gap=3, color="series1")
        tt = ph.force(a, hb.side("top"), (0.0, K * t), kind="tension")
        a.label(tuple(tt), f"F_{{T{name}}}", pos="right", gap=3, color="series4")
        y0, y1 = (0.85, 1.15) if up else (1.15, 0.85)
        open_arrow(a, (x + side / 2 + 0.12, y0), (x + side / 2 + 0.12, y1), color="ink", w=0.018, head=0.09)
    a.view(-0.55, 0.7, 0.4, 1.55)

    b.caption = "the check"
    f = ph.Frame(b, (2.25, 2.50), (0.0, 4.0), box=(0.0, 0.0, 2.9, 1.5))
    xt = (2.25, 2.30, 2.35, 2.40, 2.45, 2.50)
    f.axes("a", "", "m/s^2", "", xticks=xt, xticklabels=[f"{t:.2f}" for t in xt], yticks=[], over=(0.05, 0.0))
    rows = [(3.0, AT_A0, AT_DA0, "no friction", False, "left"), (2.0, AT_A, AT_DA, "with friction", False, "right"),
            (1.0, AT_MEAS, AT_DMEAS, "measured", True, "right")]
    check_rows(b, f, [(y, v, (v - u, v + u), t, m, side) for y, v, u, t, m, side in rows])
