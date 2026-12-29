"""B2, Chapter 4, fig:pwp-ex-best-ratio, exr:pwp-best-ratio. The net work of each kilogram of the ideal Brayton
cycle in units of c_p T1, w/(c_p T1) = tau (1 - 1/k) - (k - 1) with tau = T3/T1 and k = r_p^((gamma - 1)/gamma),
against the pressure ratio, for air at T1 = 288.15 K and gas at 1200 K, 1373 K and 1644 K out of the burner. The dots
mark the largest work, (sqrt(tau) - 1)^2 at k = sqrt(tau), that is at the best ratios 12.1, 15.4 and 21.1 of
eq:pwp-best-ratio. The asserts check those ratios."""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _b2_04 import EXP  # noqa: E402

from phb.figlib import figure, style  # noqa: E402
from phb.figlib import physics as ph  # noqa: E402

T1 = 288.15
HOT = [(1200, "series1"), (1373, "series2"), (1644, "series3")]


def work(r, t3):
    k, tau = r ** EXP, t3 / T1
    return tau * (1 - 1 / k) - (k - 1)


def best(t3):
    return (t3 / T1) ** (1 / (2 * EXP))


assert [round(best(t), 1) for t, _ in HOT] == [12.1, 15.4, 21.1]
assert all(abs(work(best(t), t) - (math.sqrt(t / T1) - 1) ** 2) < 1e-9 for t, _ in HOT)

ALT = ("A graph of the net work in units of c p T 1, from 0 to 2, against the pressure ratio, from 0 to 40. Three "
       "curves start at 0 at a ratio of 1, rise to a broad peak and fall slowly. The curve for 1200 K peaks near a "
       "ratio of 12 at about 1.1, the curve for 1373 K near 15 at about 1.4, and the curve for 1644 K near 21 at "
       "about 1.9. A dot marks each peak.")


@figure("b2-04-ex-best-ratio", size=(4.5, 3.0), aspect="auto", alt=ALT)
def ex_best_ratio(c):
    ph.plot_frame(c, 0, 40, 0, 2.2, x="r_p", y=r"w/(c_p T_1)", xticks=[0, 10, 20, 30, 40],
                  yticks=[0, 0.5, 1, 1.5, 2], grid=False)
    rs = [1 + 0.25 * k for k in range(157)]
    for t3, col in HOT:
        c.curve([(r, work(r, t3)) for r in rs], color=col, width=style.CURVE)
        c.point((best(t3), work(best(t3), t3)), color=col)
        c.text((40, work(40, t3)), rf"{t3}\,K", pos="right")
