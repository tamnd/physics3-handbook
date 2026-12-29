"""E4, Chapter 3, fig:fim-water. The static permittivity of water from 0 to 100 C, a fit a + b/T, and eps_r T.

Data: data/E4/malmberg-water/extract/water.csv, the column eps_obs, the 21 measured values from 0.1 C to 99 C (every
5 C between) [@malmberg1956]. T = t + 273.15. (a) The points and the least-squares fit eps_r = a + b/T (accent):
a = -31.57, b = 32716 K, printed in the text as -31.6 and 32700 K. Below, in a strip on a scale ten times that of the
plot above, the misfit eps_obs - (a + b/T), at most 0.468 in size (at 0.1 C, below the curve); the strip's ticks give
the misfit itself. (b) The product eps_r T of the same points: from 23963 K at 0.1 C to 20835 K at 99 C, a fall of
13.1 %; a dotted line holds the first value. The caption gives the last value as 20840 K; the data round to 20830 K
(or 20835 K to five figures). Asserted: 21 rows, a, b, the largest misfit, the first and last eps_r T, and the fall.
"""

import csv
import os

import numpy as np

from phb.figlib import FULL, figure, physics as ph, style

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "..", "..", "data", "E4", "malmberg-water", "extract", "water.csv")
with open(DATA, encoding="utf-8") as fh:
    ROWS = [r for r in csv.DictReader(fh) if r["eps_obs"]]
T_C = np.array([float(r["t_C"]) for r in ROWS])
EPS = np.array([float(r["eps_obs"]) for r in ROWS])
T_K = T_C + 273.15
assert len(ROWS) == 21 and T_C[0] == 0.1 and T_C[-1] == 99.0

A_, B_ = np.linalg.lstsq(np.stack([np.ones_like(T_K), 1 / T_K], axis=1), EPS, rcond=None)[0]
MISFIT = EPS - (A_ + B_ / T_K)
assert round(A_, 1) == -31.6 and round(B_, -2) == 32700
assert round(float(np.abs(MISFIT).max()), 2) == 0.47 and np.argmax(np.abs(MISFIT)) == 0
assert round(EPS[0], 1) == 87.7 and abs(EPS[-1] - 55.99) < 0.01
ET = EPS * T_K
assert round(ET[0], -1) == 23960 and abs(ET[-1] - 20835) < 1 and round(100 * (1 - ET[-1] / ET[0])) == 13

ALT = ("Two plots against the temperature t from 0 to 100 degrees Celsius. (a) The permittivity of water, falling "
       "from 87.7 at 0 degrees to 56 at 99 degrees, as 21 dots on a smooth accent curve, the fit a + b over T. "
       "Below, a narrow strip shows the misfit of each dot from the curve, ten times larger than on the plot "
       "above: about minus 0.5 at the left end, rising to about plus 0.25 in the middle and back to minus 0.4 at "
       "the right end, a smooth arch. (b) The product epsilon r times T of the same points, falling steadily from "
       "about 23960 K at 0 degrees to about 20835 K at 99 degrees, well below a dotted level line at its first "
       "value.")


@figure("e4-03-water", size=(FULL, 2.6), panels=2, share=False, alt=ALT)
def water(a, b):
    # (a) the points, the fit, and the misfit ten times larger
    f = ph.Frame(a, (0, 100), (50, 90), box=(0, 0.92, 2.6, 2.72))
    f.axes("", "\\varepsilon_\\mathrm{r}", xticks=range(0, 101, 20), yticks=range(50, 91, 10),
           xticklabels=[""] * 6, over=0.15)
    f.curve(lambda t: A_ + B_ / (t + 273.15), color="accent")
    for t, e in zip(T_C, EPS, strict=True):
        f.point(t, e, color="ink", r=1.6)
    g = ph.Frame(a, (0, 100), (-0.6, 0.6), box=(0, 0, 2.6, 0.54))
    assert abs(g.ky - 10 * f.ky) < 1e-12
    g.axes("t", "", "^\\circ C", xticks=range(0, 101, 20), yticks=(-0.5, 0, 0.5), grid=False, over=0.15)
    a.segment(g(0, 0), g(100, 0), color="muted", width=style.CONSTR)
    for t, m in zip(T_C, MISFIT, strict=True):
        a.segment(g(t, 0), g(t, m), color="ink", width=style.CONSTR)
        g.point(t, m, color="ink", r=1.4)
    a.text(g(50, 0.6), "misfit", pos="above", gap=1)
    a.caption = "the fit $a + b/T$"

    # (b) eps_r T
    h = ph.Frame(b, (0, 100), (20500, 24500), box=(0, 0, 2.6, 2.6))
    h.axes("t", "\\varepsilon_\\mathrm{r} T", "^\\circ C", "K", xticks=range(0, 101, 20),
           yticks=range(21000, 24001, 1000), grid=False, over=0.15)
    b.segment(h(0, ET[0]), h(100, ET[0]), color="muted", width=style.CONSTR, dash="dotted")
    for t, e in zip(T_C, ET, strict=True):
        h.point(t, e, color="ink", r=1.6)
    b.caption = "the product $\\varepsilon_\\mathrm{r} T$"
