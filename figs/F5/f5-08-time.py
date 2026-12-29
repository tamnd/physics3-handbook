"""F5, Chapter 8, fig:lin-time. The time of Solve against the size N, and the rate of operations.

The times are those of TestTime of linsolve_test.go (TIMES of _f5_08): random dense matrices from N = 25 to 3200,
one core of a virtual server with an AMD EPYC processor, 29 December 2026, Go 1.27, the best of five runs. (a) The
time against N, both axes base-10 logarithmic, with the least squares line through the points with N >= 400 only,
of slope 3.12; the points for small N lie near the line but are left out of the fit, as fixed costs and the cache
change them. (b) The rate (2N^3/3)/t in billions of operations a second, against N on a logarithmic axis: 1.22 at
N = 25, highest at N = 200 with 1.44, and falling to 0.90 at N = 3200.
"""

import math

from _f5_08 import TIMES, fit_loglog

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

SLOPE, ICPT = fit_loglog([p for p in TIMES if p[0] >= 400])
assert f"{SLOPE:.2f}" == "3.12"
RATE = [(n, 2 * n ** 3 / 3 / t / 1e9) for n, t in TIMES]
assert [f"{r:.2f}" for _, r in RATE] == ["1.22", "1.21", "1.37", "1.44", "1.14", "1.08", "0.95", "0.90"]
XT = [math.log10(n) for n in (25, 100, 400, 1600)]
XL = ["25", "100", "400", "1600"]

ALT = ("Two panels, both with N across on a logarithmic scale from about 20 to 4000. Left: the time in seconds on a "
       "logarithmic scale from 10 to the -6 to 100. Eight dots rise along a straight line from about 10 to the -5 "
       "seconds at N = 25 to about 24 seconds at N = 3200. An accent line runs through the four dots on the right "
       "and is labelled slope 3.1. Right: the rate in billions of operations a second, from 0.8 to 1.5. Eight dots "
       "joined by a thin line stay near 1.2 for the first two sizes, rise to about 1.44 at N = 200, then fall step "
       "by step to 0.9 at N = 3200.")


@figure("f5-08-time", size=(FULL, 2.4), panels=2, share=False, alt=ALT)
def time_fig(a, b):
    g = ph.Frame(a, (1.25, 3.65), (-6, 2), box=(0, 0, 2.2, 1.8))
    g.axes("N", "t", "", "s", xticks=XT, xticklabels=XL, yticks=[-6, -4, -2, 0, 2],
           yticklabels=["10^{-6}", "10^{-4}", "10^{-2}", "1", "10^2"], grid=False)
    x0, x1 = math.log10(300), math.log10(4000)
    g.curve(([x0, x1], [SLOPE * x0 + ICPT, SLOPE * x1 + ICPT]), color="accent", width=style.CURVE)
    for n, t in TIMES:
        g.point(math.log10(n), math.log10(t), r=1.9)
    a.text(g(math.log10(500), SLOPE * math.log10(1000) + ICPT), "slope 3.1", pos="above left", color="accent")
    a.caption = "the time of a solve"
    h = ph.Frame(b, (1.25, 3.65), (0.8, 1.5), box=(0, 0, 2.2, 1.8))
    h.axes("N", "\\text{rate}", "", "10^9/\\mathrm{s}", xticks=XT, xticklabels=XL, yticks=[0.8, 1.0, 1.2, 1.4],
           grid=False)
    h.curve(([math.log10(n) for n, _ in RATE], [r for _, r in RATE]), color="muted", width=style.CONSTR)
    for n, r in RATE:
        h.point(math.log10(n), r, r=1.9)
    b.caption = "operations a second"
