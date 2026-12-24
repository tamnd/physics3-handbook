"""S15, Chapter 4, fig:cen-lab-plot (lab:cen-track, sec:cen-track-lab). The simulated readings of the pendulum lab
(LAB_* of _s15_04b.py): K, U_g and their sum E against the time for the marks from 0.1 s to 4.0 s, two full swings.
K (rose dots) peaks each time the bob passes the bottom, U_g (blue dots) at each turning point, and the sum (black
squares) stays near the dashed line at the energy at release, 88.7 mJ, with a small dip at each bottom (the step of
0.2 s makes K low there). The error bars on the sum are m v dv + m g L sin(theta) dtheta, with dv = 0.011 m/s and
dtheta = 0.09 degrees, the uncertainties of the text. A key above the graph names the three kinds of mark.
"""

import math

from _s15_03a import COL_K, COL_UG
from _s15_04b import G, LAB_DTH, LAB_DV, LAB_E0, LAB_EM, LAB_FPS, LAB_KM, LAB_L, LAB_M, LAB_TM, LAB_UM, LAB_VM, \
    lab_angle

from phb.figlib import figure, style
from phb.figlib import physics as ph

ROWS = [i for i, t in enumerate(LAB_TM) if t <= 4.01]
assert len(ROWS) == 40 and f"{1000 * LAB_E0:.1f}" == "88.7"
E0 = 1000 * LAB_E0

ALT = ("A graph of energy in millijoules, from 0 to 120, against the time t in seconds, from 0 to 4. Dots of K rise "
       "and fall between 0 and about 88 millijoules, with peaks at about 0.5, 1.5, 2.5 and 3.5 seconds. Dots of U_g "
       "rise and fall between 0 and about 88 millijoules, with peaks at about 0, 1, 2, 3 and 4 seconds. Squares of "
       "K + U_g, with error bars, stay between about 82 and 89 millijoules, close to a dashed line at 88.7 "
       "millijoules, and dip a little near each peak of K. A key above the graph names the dots and the squares.")


def square(c, p, s=0.028):
    x, y = p
    c.path([(x - s, y - s), (x + s, y - s), (x + s, y + s), (x - s, y + s)], color="ink", width=style.CTRL,
           closed=True, fill="white")


def err(i):
    """The uncertainty of the sum of row i, in mJ."""
    th = math.radians(lab_angle(round(LAB_TM[i] * LAB_FPS)))
    return 1000 * (LAB_M * LAB_VM[i] * LAB_DV + LAB_M * G * LAB_L * abs(math.sin(th)) * math.radians(LAB_DTH))


@figure("s15-04-lab-plot", size=(5.0, 2.9), alt=ALT)
def lab_plot(c):
    f = ph.Frame(c, (0, 4), (0, 120), box=(0, 0, 6.0, 3.4))
    f.axes("t", r"\text{energy}", "s", "mJ", xticks=[0, 0.5, 1, 1.5, 2, 2.5, 3, 3.5, 4],
           yticks=[0, 20, 40, 60, 80, 100, 120], over=(0.3, 0.3))
    c.path([f(0, E0), f(4, E0)], color="muted", width=style.CTRL, dash="dashed")
    c.label(f(4, E0), r"88.7\,\mathrm{mJ}", pos="right", gap=3, color="muted")
    ts = [LAB_TM[i] for i in ROWS]
    f.errorbars(ts, [1000 * LAB_EM[i] for i in ROWS], yerr=[err(i) for i in ROWS], color="ink", r=0.01)
    for i in ROWS:
        f.point(LAB_TM[i], 1000 * LAB_KM[i], color=COL_K, r=1.8)
        f.point(LAB_TM[i], 1000 * LAB_UM[i], color=COL_UG, r=1.8)
        square(c, f(LAB_TM[i], 1000 * LAB_EM[i]), s=0.022)
    # the key, above the marks
    yk = 110
    f.point(0.25, yk, color=COL_K, r=1.8)
    c.label(f(0.25, yk), "K", pos="right", gap=3, color=COL_K)
    f.point(1.0, yk, color=COL_UG, r=1.8)
    c.label(f(1.0, yk), "U_g", pos="right", gap=3, color=COL_UG)
    square(c, f(1.85, yk), s=0.022)
    c.label(f(1.85, yk), "K + U_g", pos="right", gap=3)
