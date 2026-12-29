"""F6, Chapter 5, fig:mcm-path. A Metropolis chain on the posterior of the supernovae.

The posterior of the offset delta and the deceleration q0 from the 955 supernovae below z = 0.5, its 68 and 95 percent
curves from the grid of Chapter 4. (a) The first 40 steps of the chain from the mean (0.0317, -0.449), with the step
2.38/sqrt 2 times the standard deviation of each parameter. Each dot is a point of the chain; a refused step adds no
new dot, and 33 of the 40 proposals were refused. (b) Every twentieth point of the 100 000 steps, 5000 dots, from
sims/F6/mcmc/out: the cloud fills the curves of the grid.
"""
import numpy as np

from _f6_05 import L68, L95, dens, table

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

T = table("traces.csv")
PTS = table("sn-points.csv")
VIEW = (0.0, 0.064, -0.56, -0.34)
X, Y = T["delta_1"][:40], T["q0_1"][:40]
MOVES = int(np.count_nonzero((np.diff(np.r_[0.0317, X]) != 0) | (np.diff(np.r_[-0.449, Y]) != 0)))
assert MOVES == 7 and len(PTS["delta"]) == 5000

ALT = ("Two maps of q0, from -0.56 to -0.34, against delta, from 0 to 0.064, each with two nested tilted ovals "
       "around delta = 0.032, q0 = -0.45. (a) A path of short straight steps joins eight dots that wander inside the "
       "ovals from the centre. (b) A dense cloud of 5000 small dots fills the ovals and thins out beyond them.")


def ovals(c, f):
    for lev, color in ((L95, "ink"), (L68, "accent")):
        for pts in ph.contour(dens, VIEW, lev, n=120):
            if len(pts) > 1:
                c.path(f.pts(pts[:, 0], pts[:, 1]), color=color, width=style.VECTOR)


@figure("f6-05-path", size=(FULL, 2.2), panels=2, share=False, alt=ALT)
def path(a, b):
    f = ph.Frame(a, VIEW[:2], VIEW[2:], box=(0, 0, 2.3, 1.8))
    f.axes("\\Delta", "q_0", "", "", xticks=[0, 0.032, 0.064], yticks=[-0.5, -0.45, -0.4], grid=False, over=0.1)
    ovals(a, f)
    a.path(f.pts(np.r_[0.0317, X], np.r_[-0.449, Y]), color="ink", width=style.CTRL)
    for x, y in zip(X, Y):
        f.point(float(x), float(y), r=1.6, color="ink")
    f.point(0.0317, -0.449, r=2.0, color="accent")
    a.caption = "the first 40 steps"
    g = ph.Frame(b, VIEW[:2], VIEW[2:], box=(0, 0, 2.3, 1.8))
    g.axes("\\Delta", "q_0", "", "", xticks=[0, 0.032, 0.064], yticks=[-0.5, -0.45, -0.4], grid=False, over=0.1)
    for x, y in zip(PTS["delta"], PTS["q0"]):
        if VIEW[0] < x < VIEW[1] and VIEW[2] < y < VIEW[3]:
            g.point(float(x), float(y), r=0.35, color="muted")
    ovals(b, g)
    b.caption = "every twentieth of 100 000 steps"
