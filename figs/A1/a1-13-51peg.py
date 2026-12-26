"""A1, Chapter 13, fig:exo-51peg. The radial velocity of 51 Pegasi against the phase of the orbit of its planet,
with the fitted sine.

Data: data/A1/51peg-rv, the 354 velocities of 51 Pegasi measured at Lick Observatory from 1995 to 2011, Table 2 of
Fischer, Marcy and Spronck 2014 (fischer2014). The velocities are measured against a cell of iodine, so each of the
three dewars of the camera (6, 8 and 13) has its own zero. lick_fit of _a1_13.py fits K sin(2 pi (t - t0) / P)
plus one zero for each dewar by weighted least squares at P = 4.23080 days (the best period of the fetch.py of the
data set) and takes the zeros away. The phase is counted from t0, where the star crosses its mean velocity on the
way out (eq:exo-velocity-curve).

Numbers checked below: 354 points; K from 55 to 57 m/s (the caption: 56 m/s); the rms of the residuals 7 to 8 m/s,
larger than the median error of 2.5 m/s, as the star's surface adds its own jitter; the point furthest from
zero lies at 111 m/s, so the frame runs to 140 m/s, which leaves room for its error bar and the labels.
"""

import math

import numpy as np
from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

import _a1_13 as s

FIT = s.lick_fit()
assert FIT["n"] == 354 and 55 < FIT["K"] < 57 and 7 < FIT["rms"] < 8, (FIT["K"], FIT["rms"])
assert sorted(FIT["zeros"]) == [6, 8, 13]
assert abs(s.P51 - 4.2308) < 1e-9
assert 110 < np.max(np.abs(FIT["v"])) < 112

ALT = ("A graph of the radial velocity of the star 51 Pegasi, from minus 140 to 140 metres per second, against the "
       "phase of the orbit, from 0 to 1. About 350 dots with error bars of a few metres per second follow a sine "
       "that rises from 0 at phase 0 to 56 metres per second at phase 0.25, falls to minus 56 at 0.75 and returns "
       "to 0 at phase 1. The dots scatter about the curve by about 8 metres per second; one lies 111 metres "
       "per second from zero.")


@figure("a1-13-51peg", size=(FULL, 2.6), aspect="auto", alt=ALT)
def peg51(c):
    f = ph.Frame(c, (0.0, 1.0), (-140.0, 140.0), box=(0, 0, 10.0, 3.8))
    f.axes(r"\text{phase}", r"v_\mathrm{r}", "", r"m/s", xticks=[0, 0.25, 0.5, 0.75, 1], yticks=[-100, -50, 0, 50, 100],
           grid=False)
    c.path([f(0, 0), f(1, 0)], color="muted", width=style.CONSTR, dash="dashed")
    f.errorbars(FIT["phase"], FIT["v"], FIT["e"], color="ink", r=0.9, cap=0.0)
    f.curve(lambda p: FIT["K"] * math.sin(2 * math.pi * p), 0, 1, color="accent", n=300)
    c.label(f(0.02, 122), r"K = 56\ \mathrm{m/s}", pos="right", size="footnotesize")
    c.text(f(0.62, 122), "Lick, 1995 to 2011, 354 spectra", pos="right", size="footnotesize")
