"""E3, Chapter 10, fig:dif-lab-gaps. The width of a hair from simulated readings (tbl:dif-lab-gaps).

(a) The pattern of a hair a = 74 um thick on a wall L = 2.00 m away, lambda = 650 nm, computed: outside the direct
beam it is the pattern of a slit of the same width (Babinet), I = sinc^2(pi a sin(theta) / lambda) with
tan(theta) = y / L, drawn as a horizontal band from y = -190 to 190 mm in cells of 0.5 mm, shaded on a logarithmic
scale from 1e-5 (black) to 1 (white), so the central band is saturated and the outer bands show. A black block
covers the middle, the beam stop. The gaps lie at y_m = L tan(asin(m lambda / a)), m = 1 to 10 (17.6 to 176.4 mm),
marked by ticks and numbered on both sides.

(b) D_m against m from the table: the hair 35, 72, 105, 142, 176, 211, 248, 282, 317, 353 mm (dots, accent), the
slit 25, 51, 79, 102, 130, 154, 183, 208, 236, 260 mm (squares, ink), with least-squares lines.

Asserted: the gaps of order 10 lie at 176.4 mm (the text: 176 mm); the hair line has the slope 35.24 mm, error
0.09 mm, and meets m = 0 at 0.3 mm; the slit line has the slope 26.19 mm, error 0.14 mm; and the widths 2 lambda L / s
are 73.8 and 99.3 um. The readings are simulated (the alt text says so).
"""

import math

import numpy as np

from _e3_10b import W, band, logshade, sinc2
from phb.figlib import figure, style
from phb.figlib import physics as ph

LAM, L, A = 650e-6, 2000.0, 0.074      # mm
YM = 190.0
GAPS = [L * math.tan(math.asin(m * LAM / A)) for m in range(1, 11)]
assert round(GAPS[0], 1) == 17.6 and round(GAPS[-1], 1) == 176.4
MS = np.arange(1, 11)
HAIR = np.array([35, 72, 105, 142, 176, 211, 248, 282, 317, 353], float)
SLIT = np.array([25, 51, 79, 102, 130, 154, 183, 208, 236, 260], float)


def fit(y):
    mx, my = MS.mean(), y.mean()
    sxx = float(np.sum((MS - mx) ** 2))
    s = float(np.sum((MS - mx) * (y - my))) / sxx
    b = my - s * mx
    err = math.sqrt(float(np.sum((y - s * MS - b) ** 2)) / (len(MS) - 2) / sxx)
    return s, b, err


FH, FS = fit(HAIR), fit(SLIT)
assert (round(FH[0], 2), round(FH[1], 1), round(FH[2], 2)) == (35.24, 0.3, 0.09)
assert (round(FS[0], 2), round(FS[2], 2)) == (26.19, 0.14)
assert round(2 * LAM * L / FH[0] * 1000, 1) == 73.8 and round(2 * LAM * L / FS[0] * 1000, 1) == 99.3

YS = np.arange(-YM + 0.25, YM, 0.5)
IS = sinc2(math.pi * A * np.sin(np.arctan(YS / L)) / LAM)

ALT = ("Two panels, from the model and the simulated readings of the table, not a measurement. (a) The pattern of a "
       "hair on the wall, a horizontal band from minus 190 to 190 millimetres: bright bands that grow fainter "
       "outwards, separated by dark gaps, numbered 1 to 10 on each side; the middle is covered by a black beam stop. "
       "(b) The distance D m between the gaps of order m on the two sides against m from 1 to 10: the dots of the "
       "hair rise along a straight fitted line from near the origin to 353 millimetres, and the squares of the slit "
       "along a less steep line to 260 millimetres.")


@figure("e3-10-lab-gaps", size=(W(1.0), 3.3), panels=2, cols=1, share=False, alt=ALT)
def lab_gaps(a, b):
    f = ph.Frame(a, (-YM, YM), (0.0, 1.0), box=(0, 0, 4.8, 0.75))
    yb0, yb1 = 0.45, 0.95
    band(a, f, YS, IS, yb0, yb1, lambda v: logshade(v, 1e-5))
    a.polygon([f(-8, yb0 - 0.12), f(8, yb0 - 0.12), f(8, yb1 + 0.12), f(-8, yb1 + 0.12)], fill="#000000",
              color="ink", width=style.CONSTR)                          # over the band, not under it
    a.text(f(0, yb0 - 0.12), "beam stop", pos="below", gap=2)
    for m, y in enumerate(GAPS, start=1):
        for s in (1, -1):
            a.segment(f(s * y, yb1), f(s * y, yb1 + 0.1), color="ink", width=style.CONSTR)
            a.label(f(s * y, yb1 + 0.1), f"{m}", pos="above", size="scriptsize", gap=1)
    a.segment(f(-YM, 0.0), f(YM, 0.0), color="ink", width=style.AXIS)
    for t in range(-150, 151, 50):
        a.tick(f(t, 0.0), (0, 1))
        a.label(f(t, 0.0), f"{t}", pos="below", size="footnotesize", gap=2.6, tick=True)
    a.label(f(YM, 0.0), r"y\;(\mathrm{mm})", pos="right", gap=3)
    a.caption = "the pattern of the hair"
    g = ph.Frame(b, (0.0, 10.8), (0.0, 380.0), box=(0, 0, 5.6, 1.7))
    g.axes("m", "D_m", yunit="mm", xticks=[0, 2, 4, 6, 8, 10], yticks=[0, 100, 200, 300], grid=False, over=0.12)
    for (s, c0, _), col in ((FH, "accent"), (FS, "ink")):
        g.curve(([0.0, 10.6], [c0, c0 + 10.6 * s]), color=col, width=style.CTRL)
    for m, y in zip(MS, HAIR, strict=True):
        g.point(m, y, color="accent", r=1.8)
    for m, y in zip(MS, SLIT, strict=True):
        p = g(m, y)
        h = 0.045
        b.polygon([(p[0] - h, p[1] - h), (p[0] + h, p[1] - h), (p[0] + h, p[1] + h), (p[0] - h, p[1] + h)],
                  fill="white", color="ink", width=style.CTRL)
    b.text(g(10.6, FH[1] + 10.6 * FH[0]), "hair", pos="right", gap=3, color="accent")
    b.text(g(10.6, FS[1] + 10.6 * FS[0]), "slit", pos="right", gap=3)
    b.caption = "simulated readings"
