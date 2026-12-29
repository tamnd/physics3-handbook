"""F6, Chapter 5, fig:mcm-hastings. The Hastings factor of a proposal that is not symmetric.

The posterior of a Poisson mean from 12 counts with a flat prior, sampled with the proposal y = mu exp(0.5 N(0, 1)),
100 000 steps from mu = 12 (sims/F6/mcmc/out/poisson.csv). With the factor y/mu (accent) the histogram follows the
posterior mu^12 e^-mu / 12!, of mean 13. Without it (black) the chain follows mu^11 e^-mu / 11!, of mean 12: the
posterior of the prior flat in ln mu. The two curves are the exact densities.
"""
import numpy as np

from _f6_05 import SUMMARY, gamma_pdf, table

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

H = table("poisson.csv")
assert abs(SUMMARY["poisson"]["mean_hastings"] - 13.0046) < 1e-4
assert abs(SUMMARY["poisson"]["mean_no_hastings"] - 12.0305) < 1e-4

ALT = ("A graph of density from 0 to 0.13 against mu from 0 to 30. Two step outlines of histograms, each with a "
       "smooth curve on it. The coloured one, with the Hastings factor, peaks at 12; the black one, without it, "
       "peaks at 11 and sits a little to the left of the coloured one.")


def steps(f, lo, k, n):
    xs, ys = [lo[0]], [0.0]
    for x, c in zip(lo, k):
        xs += [x, x + 0.5]
        ys += [c / n / 0.5] * 2
    xs.append(lo[-1] + 0.5)
    ys.append(0.0)
    return f.pts(xs, ys)


@figure("f6-05-hastings", size=(WIDE, 2.0), aspect="auto", alt=ALT)
def hastings(c):
    f = ph.Frame(c, (0, 30), (0, 0.13), box=(0, 0, 3.4, 1.7))
    f.axes("\\mu", "\\text{density}", "", "", xticks=[0, 10, 20, 30], yticks=[0, 0.05, 0.1], grid=False, over=0.1)
    sel = H["mu_lo"] < 30
    for key, color in (("no_hastings", "ink"), ("hastings", "accent")):
        c.path(steps(f, H["mu_lo"][sel], H[key][sel], H[key].sum()), color=color, width=style.GRID)
    f.curve(lambda m: float(gamma_pdf(m, 13)), 0.05, 30, color="accent", width=style.VECTOR)
    f.curve(lambda m: float(gamma_pdf(m, 12)), 0.05, 30, color="ink", width=style.VECTOR, dash="dashed")
    c.text(f(17, 0.105), "with $y/\\mu$: mean 13", pos="right", color="accent")
    c.text(f(17, 0.09), "without: mean 12", pos="right")
