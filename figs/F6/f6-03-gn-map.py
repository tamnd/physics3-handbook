"""F6, Chapter 3, fig:nlf-gn-map. The paths of Gauss-Newton and of Levenberg-Marquardt on the chi-square of the
simulated decay, both from the guess A = 0.5, tau = 2 s.

The curves are the levels chi-square = 40, 100, 300, 1000 and 3000 over A and tau; the minimum, chi-square = 33.45,
is at A = 0.9996, tau = 0.8003 s. (a) The first step of Gauss-Newton goes to A = 0.893, tau = -0.727 s, off the map,
and the method never comes back. (b) LM refuses three steps, then takes seven, and stops at the minimum.
"""
from _f6_03 import DECAY_GN, DECAY_LM, DECAY_Y, PD, T, U, chi2, decay

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

LEVELS = [40, 100, 300, 1000, 3000]
BOX = (0.4, 1.2, 0.2, 2.2)
assert round(DECAY_GN[1][1], 3) == -0.727 and len(DECAY_LM) == 8


def c2(a, tau):
    return chi2(decay, T, DECAY_Y, U, [a, tau])


ALT = ("Two maps with the amplitude A from 0.4 to 1.2 across and tau from 0.2 to 2.2 s up, each with five nested "
       "closed or open level curves around a minimum near A = 1, tau = 0.8 s. (a) From a dot at A = 0.5, tau = 2 "
       "s an arrow runs down and right and leaves the map at the bottom edge, toward tau below zero. (b) From the "
       "same dot a path of short straight steps runs down to A = 0.59, tau = 1.48, then to A = 0.85, tau = 0.60, "
       "then up to the minimum, where the last steps are too short to see.")


def mapframe(c):
    f = ph.Frame(c, BOX[:2], BOX[2:], box=(0, 0, 2.3, 1.7))
    f.axes("A", "\\tau", "", "s", xticks=[0.4, 0.6, 0.8, 1.0, 1.2], yticks=[0.2, 0.6, 1.0, 1.4, 1.8, 2.2],
           grid=False, over=0.1)
    for lev in LEVELS:
        for pts in ph.contour(c2, BOX, lev, n=140):
            if len(pts) > 1:
                c.path(f.pts(pts[:, 0], pts[:, 1]), color="light", width=style.VECTOR)
    f.point(PD[0], PD[1], r=1.8, color="ink")
    f.point(0.5, 2.0, r=1.8, color="accent")
    return f


@figure("f6-03-gn-map", size=(FULL, 2.1), panels=2, share=False, alt=ALT)
def gnmap(a, b):
    f = mapframe(a)
    (a0, t0), (a1, t1) = DECAY_GN[0], DECAY_GN[1]
    s = (BOX[2] - t0) / (t1 - t0)
    a.arrow(f(a0, t0), f(a0 + s * (a1 - a0), BOX[2]), color="accent", width=style.VECTOR)
    a.caption = "Gauss-Newton"
    g = mapframe(b)
    b.path(g.pts([p[0] for p in DECAY_LM], [p[1] for p in DECAY_LM]), color="accent", width=style.VECTOR)
    for p in DECAY_LM[1:4]:
        g.point(p[0], p[1], r=1.3, color="accent")
    b.caption = "Levenberg-Marquardt"
