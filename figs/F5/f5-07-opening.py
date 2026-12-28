"""F5, Chapter 7, fig:ham-opening. The Earth about a fixed Sun for ten thousand years, by RK4 and by the leapfrog.

The Earth starts at perihelion, 0.9833 au, with the eccentricity 0.0167, and both methods take 32 steps a year, as in
ExampleRun_earth (earth of _f5_07). (a) The semi-major axis -GM/(2E) at the end of each year against the years, on a
base-10 logarithmic scale from 1 to 10^4: RK4 (ink) falls from 0.999948 au after 1 year to 0.932764 after 1000 and
0.415 in year 2146, where its curve ends; in the next year its orbit is thrown out to a = 7.5 au. The leapfrog
(accent) stays between 1.000000 and 1.000982. (b) The largest size of E/E0 - 1 in each year, both axes logarithmic:
RK4 grows from 5.2e-5 in the first year in proportion to time, to 1.41 in year 2146; the leapfrog stays at 9.8e-4.
"""

import math

from _f5_07 import earth, leapfrog, rk4

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

RK = earth(rk4, 2300)
LF = earth(leapfrog, 10000)
END = min(y for y in range(1, len(RK) + 1) if RK[y - 1][0] > 1.5) - 1
assert len(RK) == 2169 and END == 2146
assert [f"{RK[y - 1][0]:.6f}" for y in (1, 1000, 2000)] == ["0.999948", "0.932764", "0.743303"]
assert f"{RK[END - 1][0]:.3f}" == "0.415" and f"{RK[END][0]:.1f}" == "7.5"
assert f"{RK[0][1]:.1e}" == "5.2e-05" and f"{RK[END - 1][1]:.2f}" == "1.41"
assert 1 <= min(a for a, _ in LF) and max(a for a, _ in LF) < 1.001 and max(w for _, w in LF) < 1e-3
YEARS = sorted({int(round(10 ** (k / 60))) for k in range(241)} | set(range(2100, END + 1)))


def series(run, last):
    ys = [y for y in YEARS if y <= last]
    return ys, [math.log10(y) for y in ys]


ALT = ("Two panels, both with the years across on a logarithmic scale from 1 to 10 thousand. Left: the semi-major "
       "axis a in au, from 0.3 to 1.1. An accent line labelled leapfrog runs flat at 1 across the whole width. A "
       "black line labelled RK4 starts on it, bends down slowly after about a hundred years, falls to about 0.93 at "
       "a thousand years and 0.74 at two thousand, then drops steeply and ends near 0.42 at a little over two "
       "thousand. Right: the largest error of the energy in each year, from 10 to the -5 to 10, on a logarithmic "
       "scale. A black line labelled RK4 rises straight from about 5 times 10 to the -5 at one year to about 1 near "
       "two thousand years and ends there. An accent line labelled leapfrog runs flat just below 10 to the -3 across "
       "the whole width.")


@figure("f5-07-opening", size=(FULL, 2.4), panels=2, share=False, alt=ALT)
def opening_fig(a, b):
    xt = [0, 1, 2, 3, 4]
    xl = ["1", "10", "10^2", "10^3", "10^4"]
    g = ph.Frame(a, (0, 4), (0.3, 1.1), box=(0, 0, 2.2, 1.8))
    g.axes("t", "a", "yr", "au", xticks=xt, xticklabels=xl, yticks=[0.4, 0.6, 0.8, 1.0], grid=False)
    ys, xs = series(LF, len(LF))
    g.curve((xs, [LF[y - 1][0] for y in ys]), color="accent", width=style.CURVE)
    ys, xs = series(RK, END)
    g.curve((xs, [RK[y - 1][0] for y in ys]), color="ink", width=style.VECTOR)
    a.text(g(3.4, 1.0), "leapfrog", pos="above", color="accent")
    a.text(g(2.75, RK[562 - 1][0]), "RK4", pos="below left")
    a.caption = "the size of the orbit"
    h = ph.Frame(b, (0, 4), (-5, 1), box=(0, 0, 2.2, 1.8))
    h.axes("t", "|E/E_0 - 1|", "yr", "", xticks=xt, xticklabels=xl, yticks=[-4, -2, 0],
           yticklabels=["10^{-4}", "10^{-2}", "1"], grid=False)
    ys, xs = series(LF, len(LF))
    h.curve((xs, [math.log10(LF[y - 1][1]) for y in ys]), color="accent", width=style.CURVE)
    ys, xs = series(RK, END)
    h.curve((xs, [math.log10(RK[y - 1][1]) for y in ys]), color="ink", width=style.VECTOR)
    b.text(h(3.4, -3.0), "leapfrog", pos="below", color="accent")
    b.text(h(math.log10(400), math.log10(RK[400 - 1][1])), "RK4", pos="above left")
    b.caption = "the error of the energy"
