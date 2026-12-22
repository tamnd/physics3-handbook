"""Q1, Chapter 3, fig:bbr-misc-glow. The visible part of the exitance of a black body, the power per area between
400 and 700 nm, against temperature, on a logarithmic axis. A black body at room temperature sends out almost no
visible light; at 800 K the glow is dim red, and a lamp at 2700 K and the Sun at 5772 K are bright.

The program checks the numbers of the misconception: 4.7e-4 W/m^2 at 800 K, 1.5e5 W/m^2 at 2700 K (5.0 percent of
the whole), 2.31e7 W/m^2 at 5772 K (36.6 percent of the whole).
"""

import math

from _q1_03 import SIGMA, T_SUN, b_lambda

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph


def m_vis(t: float, n: int = 300) -> float:
    """pi times the integral of B_lambda from 400 to 700 nm, by Simpson's rule (W/m^2)."""
    h = 300e-9 / n
    s = sum((1 if k in (0, n) else 4 if k % 2 else 2) * b_lambda(400e-9 + k * h, t) for k in range(n + 1))
    return math.pi * s * h / 3


assert f"{m_vis(800):.1e}" == "4.7e-04" and f"{m_vis(2700):.2e}" == "1.51e+05" and f"{m_vis(T_SUN):.2e}" == "2.31e+07"
assert f"{m_vis(2700) / (SIGMA * 2700 ** 4):.3f}" == "0.050" and f"{m_vis(T_SUN) / (SIGMA * T_SUN ** 4):.3f}" == "0.366"

MARKS = [(800, "800 K, dim red", "below right"), (2700, "lamp, 2700 K", "below right"),
         (T_SUN, "Sun, 5772 K", "below left")]

ALT = ("A plot of the visible exitance in watts per square metre, from 10 to the minus 8 to 10 to the 8 on a "
       "logarithmic axis, against temperature from 600 to 6000 K. One curve rises steeply from 10 to the minus 7 at "
       "600 K, then less steeply, to 3 times 10 to the 7 at 6000 K. Three dots on it are labelled 800 K dim red, near "
       "5 times 10 to the minus 4, lamp 2700 K, near 10 to the 5, and Sun 5772 K, near 10 to the 7.")


@figure("q1-03-misc-glow", size=(FULL, 2.5), alt=ALT)
def misc_glow(c):
    g = ph.Frame(c, (600, 6000), (-8, 8), box=(0, 0, 8.0, 3.4))
    g.axes("T", r"M_\mathrm{vis}", "K", r"W/m^2", xticks=[1000, 2000, 3000, 4000, 5000, 6000],
           yticks=[-8, -4, 0, 4, 8], yticklabels=[r"10^{-8}", r"10^{-4}", "1", r"10^{4}", r"10^{8}"])
    g.curve(lambda t: math.log10(m_vis(t, 60)), 600, 6000, color="series1", width=style.VECTOR)
    for t, words, pos in MARKS:
        y = math.log10(m_vis(t))
        g.point(t, y, color="ink", r=1.9)
        c.text(g(t, y), words, pos=pos, size="footnotesize")
