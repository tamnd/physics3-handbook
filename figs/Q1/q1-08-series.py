"""Q1, Chapter 8, fig:bhr-series. The five series of hydrogen with m = 1 to 5 from the Rydberg formula eq:bhr-rydberg,
with n from m + 1 to 30 and R_H = 36/(5 x 656.460 nm) from H-alpha in vacuum (Section 1), on one logarithmic axis of
the wavelength in vacuum from 80 nm to 10000 nm. The limit m^2/R_H of each series is a dashed mark; the visible band
380 nm to 750 nm is shaded. The program checks the first lines and the limits that the alt text names.
"""

import math

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("Five horizontal rows of short vertical ticks above a logarithmic wavelength axis from 80 nm to 10000 nm. The"
       " rows are labelled Lyman, Balmer, Paschen, Brackett and Pfund from top to bottom. In each row the ticks start"
       " at a long-wave first line and crowd to the left towards a dashed mark, the limit of the series. The Lyman row"
       " lies between 91 and 122 nm, the Balmer row between 365 and 656 nm, the Paschen row between 821 and 1876 nm,"
       " the Brackett row between 1459 and 4052 nm and the Pfund row between 2279 and 7460 nm. A shaded band from 380"
       " to 750 nm is labelled visible.")

R_H = 36 / (5 * 656.460e-9)                 # 1/m
NAMES = ["Lyman", "Balmer", "Paschen", "Brackett", "Pfund"]


def lam(m: int, n: float) -> float:
    """The wavelength in vacuum (nm) of the line from n to m; n = inf gives the limit."""
    return 1e9 / (R_H * (1 / m ** 2 - (0 if n == math.inf else 1 / n ** 2)))


SPAN = [(round(lam(m, math.inf)), round(lam(m, m + 1))) for m in range(1, 6)]
assert SPAN == [(91, 122), (365, 656), (821, 1876), (1459, 4052), (2279, 7460)], SPAN


@figure("q1-08-series", size=(FULL, 2.3), alt=ALT)
def series(c):
    x0, x1 = math.log10(80), 4.0
    g = ph.Frame(c, (x0, x1), (0, 5.4), box=(0, 0, 10.5, 3.2))
    c.region([g(math.log10(380), 0), g(math.log10(750), 0), g(math.log10(750), 5.4), g(math.log10(380), 5.4)],
             color="muted", k=0.85)
    c.text(g(math.log10(530), 5.4), "visible", pos="above", size="footnotesize")
    for i, name in enumerate(NAMES):
        m, y = i + 1, 4.7 - i
        for n in range(m + 1, 31):
            c.segment(g(math.log10(lam(m, n)), y - 0.28), g(math.log10(lam(m, n)), y + 0.28), color="accent",
                      width=style.VECTOR if n > m + 1 else style.CURVE)
        lim = math.log10(lam(m, math.inf))
        c.segment(g(lim, y - 0.42), g(lim, y + 0.42), color="ink", width=style.CTRL, dash="dashed")
        c.text(g(x0, y), name, pos="left", size="footnotesize")
    c.path([g(x0, 0), g(x1, 0) + (0.3, 0)], color="ink", width=style.AXIS, arrow="->")
    for k in (2, 3, 4):
        c.tick(g(k, 0), (0, 1), length=3.0)
        c.label(g(k, 0), str(10 ** k), pos="below", size="footnotesize", gap=2.6, tick=True)
    for k in (1, 2, 3):
        for d in range(2, 10):
            if x0 <= k + math.log10(d) <= x1:
                c.tick(g(k + math.log10(d), 0), (0, 1), length=1.6)
    c.label(g(x1, 0) + (0.3, 0), r"\lambda\ (\mathrm{nm})", pos="right", gap=3)
