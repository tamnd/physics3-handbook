"""S15, Chapter 3, fig:kpe-lab-plot (lab:kpe-fall, sec:kpe-fall-lab). The simulated readings of the lab (LAB_* of
_s15_03b.py): K, U_g and their sum against the time for the 11 marks that have a speed, t = 0.05 to 0.55 s. K
(rose dots) grows, U_g (blue dots) falls, and the sum (black squares) stays near the dashed line at U_g at release,
1.128 J. The error bars on the sum are the uncertainties of the text, m v dv + m g dh with dh = 5 mm and
dv = 0.071 m/s.
"""

from _s15_03a import COL_K, COL_UG
from _s15_03b import LAB_DSUM, LAB_TAB, LAB_U0R

from phb.figlib import figure, style
from phb.figlib import physics as ph

assert f"{LAB_U0R:.3f}" == "1.128" and len(LAB_TAB) == 11

ALT = ("A graph of energy in joules, from 0 to 1.25, against the time t in seconds, from 0 to 0.6. Eleven dots of K "
       "rise along a curve from near 0 at 0.05 seconds to about 0.84 joules at 0.55 seconds. Eleven dots of U_g fall "
       "from about 1.12 to 0.30 joules. Eleven squares of K + U_g lie along a dashed horizontal line at 1.128 "
       "joules, with error bars that grow from about 0.005 to 0.025 joules; every error bar reaches the dashed "
       "line.")


def square(c, p, s=0.028):
    x, y = p
    c.path([(x - s, y - s), (x + s, y - s), (x + s, y + s), (x - s, y + s)], color="ink", width=style.CTRL,
           closed=True, fill="white")


@figure("s15-03-lab-plot", size=(5.0, 2.9), alt=ALT)
def lab_plot(c):
    f = ph.Frame(c, (0, 0.6), (0, 1.25), box=(0, 0, 6.0, 3.4))
    f.axes("t", r"\text{energy}", "s", "J", xticks=[0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6],
           yticks=[0, 0.25, 0.5, 0.75, 1.0, 1.25], over=(0.3, 0.3))
    c.path([f(0, LAB_U0R), f(0.6, LAB_U0R)], color="muted", width=style.CTRL, dash="dashed")
    ts = [r[0] for r in LAB_TAB]
    f.errorbars(ts, [r[5] for r in LAB_TAB], yerr=list(LAB_DSUM), color="ink", r=0.01)
    for r in LAB_TAB:
        f.point(r[0], r[3], color=COL_K, r=2.2)
        f.point(r[0], r[4], color=COL_UG, r=2.2)
        square(c, f(r[0], r[5]))
    c.label(f(0.52, 0.55), "K", pos="right", color=COL_K)
    c.label(f(0.075, 0.93), "U_g", pos="center", color=COL_UG)
    c.label(f(0.25, 1.2), "K + U_g", pos="center")
