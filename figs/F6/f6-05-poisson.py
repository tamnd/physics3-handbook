"""F6, Chapter 5, fig:mcm-poisson. A chain on the posterior of a Poisson mean from 12 counts.

The prior is flat, so the posterior is the gamma density mu^12 e^-mu / 12!, of mean 13 and standard deviation 3.61.
The Metropolis chain starts at mu = 12 with the step 4, from sims/F6/mcmc/out. (a) The first 200 steps; a flat run is
a row of refused steps, 70 of the 200. (b) The histogram of the 100 000 steps in bins of 0.5, scaled to a density
(bars), and the exact posterior (curve). The chain gives the mean 12.93 and the standard deviation 3.56, and accepts 66.7 percent of
the proposals.
"""
import numpy as np

from _f6_05 import SUMMARY, gamma_pdf, table

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

TR = table("poisson-trace.csv")
H = table("poisson.csv")
N = H["metropolis"].sum()
assert N == 100000 and abs(SUMMARY["poisson"]["sd"] - 3.557) < 5e-4
assert int(np.count_nonzero(np.diff(np.r_[12, TR["mu"]]) == 0)) == 70

ALT = ("Two graphs. (a) The mean mu, from 0 to 30, against the step from 0 to 200: a jagged line that wanders "
       "between about 6 and 22, with short flat stretches. (b) A histogram of mu from 0 to 30 whose bars follow a "
       "smooth skewed curve that peaks at 12 with a height near 0.11 and has a longer tail to the right.")


@figure("f6-05-poisson", size=(FULL, 2.1), panels=2, share=False, alt=ALT)
def poisson(a, b):
    f = ph.Frame(a, (0, 200), (0, 30), box=(0, 0, 2.3, 1.7))
    f.axes("\\text{step}", "\\mu", "", "", xticks=[0, 100, 200], yticks=[0, 10, 20, 30], grid=False, over=0.1)
    xs = np.repeat(np.arange(1, 201), 2)[1:]
    ys = np.repeat(TR["mu"], 2)[:-1]
    a.path(f.pts(np.r_[0, xs], np.r_[12, ys]), color="accent", width=style.CTRL)
    a.caption = "the first 200 steps"
    g = ph.Frame(b, (0, 30), (0, 0.13), box=(0, 0, 2.3, 1.7))
    g.axes("\\mu", "\\text{density}", "", "", xticks=[0, 10, 20, 30], yticks=[0, 0.05, 0.1], grid=False, over=0.1)
    for lo, k in zip(H["mu_lo"], H["metropolis"]):
        if lo < 30 and k > 0:
            d = k / N / 0.5
            b.polygon([g(lo, 0), g(lo + 0.5, 0), g(lo + 0.5, d), g(lo, d)], color="muted", width=style.GRID,
                      fill="light")
    g.curve(lambda m: float(gamma_pdf(m, 13)), 0.05, 30, color="accent")
    b.caption = "100 000 steps"
