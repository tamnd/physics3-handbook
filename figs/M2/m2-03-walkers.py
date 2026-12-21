"""M2, Chapter 3, fig:rsn-walkers. The phases of the sideways steps of a crowd on a circle, after the model of
Strogatz and coworkers [@strogatz2005].

Each dot is one walker at the phase of its sideways push. The arrow from the centre is the mean of the unit vectors
of the dots, so its length R is 1 when all push in step and of order 1/sqrt(N) when the phases are random. (a) Below
the critical crowd: 40 random phases (seed 2026), R = 0.21. (b) Above it: 40 phases drawn from a narrow spread about
the phase of the deck (standard deviation 0.6 rad), R = 0.79. The numbers only illustrate the idea.
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

N = 40
_rng = np.random.default_rng(2026)
PH_OUT = _rng.uniform(0, 2 * math.pi, N)
PH_IN = 0.6 * _rng.standard_normal(N) + math.radians(60)


def mean_vector(ph_):
    return float(np.mean(np.cos(ph_))), float(np.mean(np.sin(ph_)))


R_OUT = math.hypot(*mean_vector(PH_OUT))
R_IN = math.hypot(*mean_vector(PH_IN))
assert R_OUT < 0.25 and R_IN > 0.7

ALT = ("Two circles with forty dots on each, one dot for each walker at the phase of its sideways push. (a) Below "
       "the critical crowd, the dots are spread all round the circle, and the arrow of their mean from the centre "
       "is short. (b) Above the critical crowd, the dots bunch on one side of the circle, and the arrow of their "
       "mean is long and points toward them.")


def draw(c, phases, r_mean):
    c.view(-1.45, 1.45, -1.35, 1.35)
    c.circle((0, 0), 1.0, color="muted", width=style.CTRL)
    for p in phases:
        c.point((math.cos(p), math.sin(p)), color="ink", r=1.9)
    mx, my = mean_vector(phases)
    c.point((0, 0), r=1.4)
    c.arrow((0, 0), (mx, my), color="accent", width=style.VECTOR)
    # Below the centre, clear of the arrow in both panels and of the centre dot.
    c.label((0, -0.08), rf"R = {r_mean:.2f}", pos="below", color="accent")


@figure("m2-03-walkers", size=(FULL, 2.4), panels=2, share=True, ratios=(1.0, 1.0), alt=ALT)
def walkers(a, b):
    draw(a, PH_OUT, R_OUT)
    a.caption = "a small crowd: out of step"
    draw(b, PH_IN, R_IN)
    b.caption = "a large crowd: in step"
