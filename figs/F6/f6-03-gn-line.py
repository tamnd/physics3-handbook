"""F6, Chapter 3, fig:nlf-gn-line. One step of Gauss-Newton on tau alone for the simulated decay, A held at 0.9996.

The solid curve is the chi-square against tau. At the start tau0 the model is replaced by its tangent in tau,
f + J (tau - tau0); the chi-square of that straight-line model is the dashed parabola, which touches the solid curve at
tau0 with the same slope. The step goes to the bottom of the parabola. (a) From tau0 = 2 s the parabola bottoms out
at 0.34 s, far past the minimum at 0.80 s. (b) From tau0 = 1 s it bottoms out at 0.79 s, close to it.
"""
import numpy as np

from _f6_03 import DECAY_Y, PD, T, U, chi2, decay

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph


def c2(tau):
    return chi2(decay, T, DECAY_Y, U, [PD[0], tau])


def lin(t0):
    """The chi-square of the linearised model about t0, and the bottom of it."""
    r = (DECAY_Y - decay(T, [PD[0], t0])) / U
    J = PD[0] * T / t0**2 * np.exp(-T / t0) / U
    t1 = t0 + float(J @ r) / float(J @ J)
    return (lambda tau: float(np.sum((r - J * (tau - t0)) ** 2))), t1


L2, T2 = lin(2.0)
L1, T1 = lin(1.0)
assert round(T2, 2) == 0.34 and round(T1, 2) == 0.79

ALT = ("Two graphs of the chi-square against tau. (a) From 0 to 2.5 s: a solid curve with a dip at 0.8 s, and a "
       "dashed parabola that touches it at 2 s and has its bottom at about 0.34 s, left of the dip; a dot marks "
       "the start at 2 s and an arrow runs along the axis from 2 s to 0.34 s. (b) From 0.6 to 1.1 s: the solid "
       "dip and a dashed parabola that touches it at 1 s and bottoms out at 0.79 s, near the bottom of the dip.")


def panel(c, x0, x1, ymax, yt, xt, L, t0, t1):
    f = ph.Frame(c, (x0, x1), (0, ymax), box=(0, 0, 2.3, 1.7))
    f.axes("\\tau", "\\chi^2", "s", "", xticks=xt, yticks=yt, grid=False, over=0.1)
    f.curve(c2, x0 + 1e-3, x1, color="ink", width=style.VECTOR, n=500)
    xs = np.linspace(x0, x1, 400)
    keep = [x for x in xs if L(x) <= ymax]
    f.curve((keep, [L(x) for x in keep]), color="accent", dash="dashed")
    f.point(t0, c2(t0), r=1.8, color="accent")
    c.arrow(f(t0, 0.06 * ymax), f(t1, 0.06 * ymax), color="accent", width=style.VECTOR)
    c.segment(f(t1, 0), f(t1, L(t1)), color="ink", width=style.CTRL, dash="dotted")


@figure("f6-03-gn-line", size=(FULL, 2.1), panels=2, share=False, alt=ALT)
def gnline(a, b):
    panel(a, 0, 2.5, 10000, [0, 5000, 10000], [0, 0.5, 1, 1.5, 2, 2.5], L2, 2.0, T2)
    a.caption = "start at 2 s"
    panel(b, 0.6, 1.1, 600, [0, 200, 400, 600], [0.6, 0.8, 1.0], L1, 1.0, T1)
    b.caption = "start at 1 s"
