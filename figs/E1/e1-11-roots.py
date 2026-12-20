"""E1, Chapter 11, fig:lac-roots. The two rates s = -gamma +- sqrt(gamma^2 - w0^2) of a series RLC circuit in the
complex plane, in units of w0, as R (and so gamma) grows from zero. For gamma < w0 they are a pair -gamma +- i w_d on
the circle of radius w0 (|s|^2 = gamma^2 + w_d^2 = w0^2). At gamma = w0 they meet at -w0. For gamma > w0 they split
along the real axis: one goes toward 0 (the slow creep) and one toward minus infinity. The dots are gamma/w0 = 0.1,
0.5, 1 and 2."""

import cmath
import math

from phb.figlib import WIDE, figure, style

G = [0.1, 0.5, 1.0, 2.0]


def roots(g):
    d = cmath.sqrt(g * g - 1)
    return -g + d, -g - d


assert all(abs(abs(s) - 1) < 1e-12 for g in G[:2] for s in roots(g))
assert all(abs(s.real + 1) < 1e-6 for s in roots(1.0))
r2 = roots(2.0)
assert round(r2[0].real, 3) == -0.268 and round(r2[1].real, 3) == -3.732

ALT = ("The complex plane with the real part of s across and the imaginary part up, in units of omega 0. A half "
       "circle of radius 1 on the left side shows where the pair of rates lies for light damping. Dots mark the pair "
       "for gamma over omega 0 equal to 0.1 near the top and bottom of the circle, and for 0.5 further round. The pair "
       "meets at minus 1 for critical damping. For gamma equal to 2 the two rates lie on the real axis at minus 0.27 "
       "and minus 3.73.")


@figure("e1-11-roots", size=(WIDE, 2.5), alt=ALT)
def roots_fig(c):
    c.arrow((-4.2, 0), (0.9, 0), color="ink", width=style.AXIS)
    c.arrow((0, -1.4), (0, 1.5), color="ink", width=style.AXIS)
    c.label((0.9, 0), r"\mathrm{Re}\,s/\omega_0", pos="below")
    c.label((0, 1.5), r"\mathrm{Im}\,s/\omega_0", pos="right")
    c.arc((0, 0), 1.0, 90, 270, color="accent", width=style.VECTOR, dash="dashed")
    c.segment((-4.0, 0), (0, 0), color="accent", width=style.VECTOR, dash="dashed")
    for x in (-4, -3, -2, -1):
        c.tick((x, 0), (0, 1))
        c.label((x, 0), str(x), pos="below", size="footnotesize", tick=True)
    for y in (-1, 1):
        c.tick((0, y), (1, 0))
        c.label((0, y), str(y), pos="right", size="footnotesize", tick=True)
    for g in G:
        for s in roots(g):
            c.point((s.real, s.imag), color="accent", r=2.2)
    c.label((-0.1, 0.995), r"\gamma = 0.1\,\omega_0", pos="above left")
    c.label((-0.5, 0.866), r"0.5\,\omega_0", pos="left")
    c.label((-1.0, 0), r"\omega_0", pos="above left")
    c.label((r2[1].real, 0), r"2\,\omega_0", pos="above")
    c.label((r2[0].real, 0), r"2\,\omega_0", pos="above left")
