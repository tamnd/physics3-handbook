"""F2, Chapter 8, fig:cmb-lab-results. The simulated readings and the result of the free-fall lab (_f2_08,
lab:cmb-free-fall).

(a) The ten simulated times of fall, FF_T, as dots in ms against the number of the drop, with a dashed line at their
mean FF_TBAR. (b) The two contributions to u(g) as horizontal bars, in m/s^2: the height, FF_UGH, and the time, FF_UGT.
(c) The falling ball, G_F +- U_F, beside the phone pendulum, G_A +- U_A, each a dot with a bar of one standard
uncertainty. The asserts check the numbers of the caption and that the two bars do not meet.
"""

import math

from _f2_08 import FF_T, FF_TBAR, FF_UGH, FF_UGT, G_A, G_F, U_A, U_F

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

MS = [1000 * t for t in FF_T]
assert len(MS) == 10 and f"{1000 * FF_TBAR:.1f}" == "454.3"
assert (f"{FF_UGH:.4f}", f"{FF_UGT:.4f}") == ("0.0122", "0.0263") and abs(math.hypot(FF_UGH, FF_UGT) - U_F) < 1e-12
assert (f"{G_F:.4f}", f"{U_F:.4f}", f"{G_A:.4f}", f"{U_A:.4f}") == ("9.6905", "0.0290", "9.8085", "0.0193")
assert G_F + U_F < G_A - U_A and 449 < min(MS) and max(MS) < 458

ALT = ("Three panels. (a) Ten dots of the time of fall t in ms against the drop from 1 to 10, on an "
       "axis from 449 to 458, about a dashed line at 454.3; the dots lie between 450 and 457. The word simulated "
       "stands in its lower right corner. (b) Two horizontal bars of the contributions to u(g) in m/s^2 on an axis "
       "from 0 to 0.03: H, 0.0122, and t, 0.0263. (c) An axis of g in m/s^2 from 9.65 to 9.85 and two dots with "
       "vertical error bars: the ball at 9.6905 and the pendulum at 9.8085, each named below "
       "the axis. The top of the lower bar stays well below the bottom of the upper one.")


def readings(c):
    f = ph.Frame(c, (0, 11), (449, 458), box=(0, 0, 2.0, 2.0))
    f.axes(r"\text{drop}", "t", "", "ms", xticks=(1, 5, 10), yticks=(450, 452, 454, 456, 458), grid=False,
           over=0.12)
    c.segment(f(0.3, 1000 * FF_TBAR), f(10.7, 1000 * FF_TBAR), color="muted", width=style.CTRL, dash="dashed")
    c.label(f(11, 1000 * FF_TBAR), f"{1000 * FF_TBAR:.1f}", pos="right", gap=3)
    for k, t in enumerate(MS):
        f.point(k + 1, t, color="accent", r=1.8)
    c.label(f(10.7, 450), r"\text{simulated}", pos="left", gap=0, color="muted")


def terms(c):
    f = ph.Frame(c, (0, 0.03), (0, 2.4), box=(0, 0, 2.0, 1.6))
    f.axes("u", "", r"m/s^2", "", xticks=(0, 0.01, 0.02, 0.03), yticks=[], grid=False, over=(0.12, 0.0))
    for k, (lab, v) in enumerate((("H", FF_UGH), ("t", FF_UGT))):
        y = 1.7 - k
        c.polygon([f(0, y - 0.3), f(v, y - 0.3), f(v, y + 0.3), f(0, y + 0.3)], color="accent", width=style.CTRL,
                  fill="light")
        c.label(f(0, y), lab, pos="left", gap=4)
        c.label(f(v, y), f"{v:.4f}", pos="right", gap=3, size="footnotesize")


def results(c):
    f = ph.Frame(c, (0, 4), (9.64, 9.86), box=(0, 0, 2.4, 2.0))
    f.axes("", "g", "", r"m/s^2", xticks=(1, 3), xticklabels=[r"\text{ball}", r"\text{pendulum}"],
           yticks=(9.65, 9.70, 9.75, 9.80, 9.85), grid=False, over=(0.0, 0.12))
    for x, g, u in ((1, G_F, U_F), (3, G_A, U_A)):
        f.errorbars([x], [g], yerr=[u], color="accent", r=1.8, cap=3.0)
        c.label(f(x, g), f"{g:.4f}", pos="right", gap=5, size="footnotesize")


@figure("f2-08-lab-results", size=(FULL, 2.5), panels=3, share=False, ratios=(1.05, 1.05, 1.0), alt=ALT)
def lab_results(a, b, c):
    readings(a)
    terms(b)
    results(c)
