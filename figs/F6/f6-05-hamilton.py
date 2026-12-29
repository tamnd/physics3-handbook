"""F6, Chapter 5, fig:mcm-hamilton. Hamiltonian Monte Carlo on a Gaussian target.

The target has the standard deviations 1 and the correlation 0.9. (a) Four trajectories of 15 leapfrog steps of 0.2,
each from the end of the one before, from (-1.5, -1.2), with the contours at 1, 2 and 3 standard deviations. (b) The
fraction of trajectories accepted (dots) and the mean of |Delta H| (open circles, on the logarithmic axis at the
right) against the step epsilon, with L epsilon close to 3, and the limit of stability 2 sigma_min = 0.632 (dashed).
All from sims/F6/mcmc/out.
"""
import math

import numpy as np

from _f6_05 import SUMMARY, table

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

PATH = table("hmc-path.csv")
EPS = table("hmc-eps.csv")
R = 0.9
LIMIT = 2 * math.sqrt(1 - R)
assert len(PATH["x"]) == 64 and PATH["step"].max() == 15
assert abs(PATH["x"][0] + 1.5) < 1e-9 and abs(PATH["y"][0] + 1.2) < 1e-9
assert abs(LIMIT - 0.632) < 5e-4
assert np.all(np.abs(EPS["eps"] * EPS["l"] - 3) < 0.3)
_I3 = int(np.argmin(np.abs(EPS["eps"] - 0.3)))
assert EPS["rate"][_I3] == SUMMARY["hmc"]["rate_0.3"] and abs(SUMMARY["hmc"]["rate_0.3"] - 0.965) < 5e-4
assert np.all(EPS["rate"][EPS["eps"] > LIMIT] < 0.1) and np.all(EPS["rate"][EPS["eps"] < 0.35] > 0.95)

ALT = ("Two graphs. (a) A map of x1 against x0, both from -3.3 to 3.3: three nested ellipses tilted along the "
       "diagonal, and a coloured path of four smooth arcs that runs from the lower left end of the ellipses to the "
       "upper right end and back. (b) The acceptance rate, from 0 to 1, and the mean of the change of energy on a "
       "logarithmic axis from 0.001 to 10000, against the step from 0 to 0.75: the rate stays near 1 up to 0.3 and "
       "falls to 0.6 at 0.55, with one dot back at 0.93 at the step 0.6; near a dashed line at 0.632 the rate drops "
       "below 0.15 and the change of energy rises above 30.")


def ellipse(k, n=120):
    """The contour at k standard deviations of the target, as data points."""
    t = np.linspace(0, 2 * math.pi, n + 1)
    u, v = k * math.sqrt(1 + R) * np.cos(t), k * math.sqrt(1 - R) * np.sin(t)
    return (u + v) / math.sqrt(2), (u - v) / math.sqrt(2)


def logy(v):
    """The place of |Delta H| on the right axis: 0.001 at the bottom, 10000 at the top."""
    return (math.log10(v) + 3) / 7


@figure("f6-05-hamilton", size=(FULL, 2.3), panels=2, share=False, alt=ALT)
def hamilton(a, b):
    f = ph.Frame(a, (-3.3, 3.3), (-3.3, 3.3), box=(0, 0, 1.9, 1.9))
    f.axes("x_0", "x_1", "", "", xticks=[-3, 0, 3], yticks=[-3, 0, 3], grid=False, over=0.1)
    for k in (1, 2, 3):
        a.path(f.pts(*ellipse(k)), color="muted", width=style.GRID)
    for j in range(1, 5):
        m = PATH["trajectory"] == j
        a.path(f.pts(PATH["x"][m], PATH["y"][m]), color="accent", width=style.VECTOR)
        f.point(float(PATH["x"][m][0]), float(PATH["y"][m][0]), r=1.6, color="ink")
    a.caption = "four trajectories"
    g = ph.Frame(b, (0, 0.75), (0, 1), box=(0, 0, 2.3, 1.9))
    g.axes("\\epsilon", "\\text{accepted}", "", "", xticks=[0, 0.2, 0.4, 0.6], yticks=[0, 0.5, 1], grid=False,
           over=0.1)
    b.segment(g(0.75, 0), g(0.75, 1) + (0, 0.1), color="accent", width=style.AXIS)
    for v, lab in ((0.01, "0.01"), (1, "1"), (100, "100")):
        b.tick(g(0.75, logy(v)), (1, 0))
        b.label(g(0.75, logy(v)), lab, pos="right", size="footnotesize", gap=2.6, tick=True)
    b.segment(g(LIMIT, 0), g(LIMIT, 1), color="muted", width=style.CTRL, dash="dashed")
    for e, r, h in zip(EPS["eps"], EPS["rate"], EPS["mean_abs_dH"]):
        g.point(float(e), float(r), r=1.6, color="ink")
        g.point(float(e), logy(float(h)), r=1.6, color="accent", hollow=True)
    b.label(g(0.75, 1) + (0, 0.1), "\\lvert \\Delta H \\rvert", pos="above", color="accent")
    b.caption = "acceptance and energy error"
