"""A1, Chapter 5, fig:spc-sun-makeup. The make-up of the Sun by mass today, from Asplund, Amarsi and Grevesse (2021),
the present-day photosphere: hydrogen X = 0.7438 +- 0.0054 and helium Y = 0.2423 +- 0.0054 from their Table 4, and
for the other elements the mass fraction X 10^(A - 12) m/m_H from the abundance A of their Table 2 (A(H) = 12), with
the error bar from the uncertainty of A alone, a factor 10^(+-sigma_A). Neon has no lines in the photosphere; its
value comes from the corona and the solar wind. The ten elements together hold 99.97 percent of the mass.

The horizontal axis is logarithmic, from 10^-4 to 1.
"""

import math

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

X, SX, Y, SY = 0.7438, 0.0054, 0.2423, 0.0054
# element: (A, sigma_A, atomic mass in u)
TABLE = {"oxygen": (8.69, 0.04, 15.999), "carbon": (8.46, 0.04, 12.011), "neon": (8.06, 0.05, 20.180),
         "iron": (7.46, 0.04, 55.845), "nitrogen": (7.83, 0.07, 14.007), "silicon": (7.51, 0.03, 28.085),
         "magnesium": (7.55, 0.03, 24.305), "sulfur": (7.12, 0.03, 32.06)}
M_H = 1.008
BARS = [("hydrogen", X, X - SX, X + SX), ("helium", Y, Y - SY, Y + SY)]
for name, (a, s, m) in TABLE.items():
    f = X * 10 ** (a - 12) * m / M_H
    BARS.append((name, f, f * 10 ** -s, f * 10 ** s))
assert f"{BARS[2][1]:.4f}" == "0.0058" and f"{BARS[3][1]:.4f}" == "0.0026"
assert abs(X * 10 ** (10.914 - 12) * 4.0026 / M_H - Y) < 0.001
assert abs(sum(b[1] for b in BARS) - 1) < 0.001

ALT = ("A bar chart of the mass fractions of ten elements in the Sun on a log scale from 0.0001 to 1. Hydrogen 0.744 "
       "and helium 0.242 have long bars. Then come oxygen at about 0.006, carbon 0.003, neon 0.002, iron 0.001, and "
       "nitrogen, silicon, magnesium and sulfur below 0.001. Each bar has an error bar.")


@figure("a1-05-sun-makeup", size=(WIDE, 2.7), aspect="auto", alt=ALT)
def sun_makeup(c):
    g = ph.Frame(c, (-4, 0), (0, len(BARS)), box=(1.9, 0, 8.0, 4.4))
    for e in range(-4, 1):
        c.path([g(e, 0), g(e, len(BARS))], color="light", width=style.GRID)
        c.tick(g(e, 0), (0, 1))
        c.label(g(e, 0), rf"10^{{{e}}}" if e < 0 else "1", pos="below", size="footnotesize", gap=2.6, tick=True)
    c.path([g(-4, 0), g(0, 0) + (0.25, 0)], color="ink", width=style.AXIS, arrow="->")
    c.text(g(-2, 0) + (0, -0.55), "fraction of the mass of the Sun", pos="below", gap=2)
    for k, (name, f, lo, hi) in enumerate(BARS):
        y = len(BARS) - k - 0.5
        lf = math.log10(f)
        c.region([g(-4, y - 0.3), g(lf, y - 0.3), g(lf, y + 0.3), g(-4, y + 0.3)], color="accent", k=0.6,
                 edge="accent", width=style.CTRL)
        c.segment(g(math.log10(lo), y), g(math.log10(hi), y), color="ink", width=style.CTRL)
        for v in (lo, hi):
            c.tick(g(math.log10(v), y), (1, 0), length=3.0, color="ink", width=style.CTRL)
        c.text(g(-4, y), name, pos="left", gap=4)
    c.text(g(math.log10(X), len(BARS) - 0.5), "0.744", pos="left", gap=8)
    c.text(g(math.log10(Y), len(BARS) - 1.5), "0.242", pos="right", gap=8)
