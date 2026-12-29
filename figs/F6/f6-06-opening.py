"""F6, Chapter 6, fig:mce-opening. Two chains with the same mean and errors that differ by ten.

Two Metropolis chains of a million steps on the posterior of a Poisson mean from 12 counts with a flat prior, whose
exact mean is 13, from sims/F6/bootstrap/out. (a) The first 2000 steps: the step 8 (accepts 45.7 percent) and the
step 0.35 (accepts 96.8 percent). (b) The running means of the two chains for n from 100 to a million, on a log
scale of n, with bands of one error on each side, 0.0079 sqrt(10^6/n) and 0.079 sqrt(10^6/n), cut at the frame.
"""
import math

import numpy as np

from _f6_06 import TIMID, TUNED, table

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

O = table("opening.csv")
R = table("running.csv")
N = np.append(R["n"], 1e6)
MT, MS = np.append(R["mean_tuned"], TUNED["mean"]), np.append(R["mean_timid"], TIMID["mean"])
assert len(O["step"]) == 2000 and N[0] == 100
assert abs(MT[-1] - 13) < TUNED["error"] and abs(MS[-1] - 13) < TIMID["error"]
_I = int(np.argmax(MS))
assert N[_I] == 7961 and round(MS[_I], 2) == 15.42 and 2.7 < (MS[_I] - 13) / (TIMID["error"] * math.sqrt(1e6 / N[_I])) < 2.8
LO, HI = 9.0, 17.0

ALT = ("Two graphs. (a) Two traces of the Poisson mean, from 0 to 30, against the step from 0 to 2000. The upper "
       "one, step 8, is a dense jagged band between about 6 and 25. The lower one, step 0.35, is a slow smooth "
       "wander that drifts between about 8 and 20 over hundreds of steps. (b) The running mean of each chain, "
       "from 9 to 17, against the number of steps on a log scale from 100 to a million. A narrow band around 13 "
       "holds the first chain, which settles near 13 early. A band ten times wider holds the second, which "
       "dips to 11.3, climbs to 15.4 near step 8000 and comes back to 13 by the end.")


def band(f, err, n):
    """The band 13 +- err sqrt(10^6/n), cut at the frame, as a polygon in the drawing."""
    lx = np.log10(n)
    up = np.minimum(13 + err * np.sqrt(1e6 / n), HI)
    dn = np.maximum(13 - err * np.sqrt(1e6 / n), LO)
    return np.concatenate([f.pts(lx, up), f.pts(lx[::-1], dn[::-1])])


@figure("f6-06-opening", size=(FULL, 2.5), panels=2, share=False, alt=ALT)
def opening(a, b):
    for k, (key, words) in enumerate((("tuned", "step 8: 45.7\\% accepted"), ("timid", "step 0.35: 96.8\\% accepted"))):
        y0 = 1.15 - 1.15 * k
        f = ph.Frame(a, (0, 2000), (0, 30), box=(0, y0, 2.3, y0 + 0.8))
        f.axes("\\text{step}" if k == 1 else "", "\\mu", "", "", xticks=[0, 1000, 2000],
               xticklabels=None if k == 1 else ["", "", ""], yticks=[0, 13, 30], grid=False, over=0.05)
        a.segment(f(0, 13), f(2000, 13), color="muted", width=style.GRID, dash="dashed")
        a.path(f.pts(O["step"], O[key]), color="accent" if key == "tuned" else "ink", width=0.3)
        a.text(f(2000, 30), words, pos="above left", size="footnotesize")
    a.caption = "the first 2000 steps"
    n = np.logspace(2, 6, 120)
    g = ph.Frame(b, (2, 6), (LO, HI), box=(0, 0, 2.3, 1.8))
    g.axes("n", "\\text{mean}", "", "", xticks=[2, 3, 4, 5, 6], xticklabels=["100", "1000", "10^4", "10^5", "10^6"],
           yticks=[9, 11, 13, 15, 17], grid=False, over=0.1)
    b.region(band(g, TIMID["error"], n), color="ink", k=0.9)
    b.region(band(g, TUNED["error"], n), color="accent", k=0.75)
    b.segment(g(2, 13), g(6, 13), color="muted", width=style.GRID, dash="dashed")
    b.path(g.pts(np.log10(N), np.clip(MS, LO, HI)), color="ink", width=style.VECTOR)
    b.path(g.pts(np.log10(N), np.clip(MT, LO, HI)), color="accent", width=style.VECTOR)
    b.caption = "the running means"
