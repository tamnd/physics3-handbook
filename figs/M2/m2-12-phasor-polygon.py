"""M2, Chapter 12, fig:itf-phasor-polygon. The waves of N = 5 sources at one far point, as arrows of the same length
(one amplitude) put head to tail, each turned by the phase step phi from the one before. (a) phi = 0: the arrows lie on
one line, the sum is 5 times one arrow (a main peak). (b) phi = 36 degrees: the chain bends; the five chords lie on a
half circle, and the sum is its diameter, sin(5 phi/2)/sin(phi/2) = 1/sin(18 deg) = 3.24 arrows. (c) phi = 72 degrees
= 2 pi/5: the chain closes into a regular pentagon and the sum is zero (the first zero). The moving figure
itf-phasor-polygon turns phi with a slider."""

import math

import numpy as np

from phb.figlib import FULL, figure, style

ALT = ("Three panels of five equal arrows placed head to tail, with the sum in red from the tail of the first to the "
       "head of the last. Left, for a phase step of zero: the five arrows lie on one straight line and the sum is "
       "five arrows long. Middle, for a step of 36 degrees: the chain bends round half a circle and the sum is its "
       "diameter, about 3.2 arrows long. Right, for a step of 72 degrees: the chain closes into a regular pentagon "
       "and the sum is zero.")

N = 5


def chain(phi, turn=0.0):
    """The points of the head-to-tail chain of N unit arrows with the step phi (radians), the first at angle turn."""
    pts = [np.zeros(2)]
    for j in range(N):
        a = turn + j * phi
        pts.append(pts[-1] + np.array([math.cos(a), math.sin(a)]))
    return np.array(pts)


def size(phi):
    return N if abs(math.sin(phi / 2)) < 1e-12 else abs(math.sin(N * phi / 2) / math.sin(phi / 2))


assert abs(size(math.radians(36)) - 3.236) < 1e-3 and size(math.radians(72)) < 1e-12


def draw(c, phi, turn, cap, mark=None):
    pts = chain(phi, turn)
    for j in range(N):
        c.arrow(pts[j], pts[j + 1], color="ink", width=style.VECTOR)
    if np.linalg.norm(pts[-1] - pts[0]) > 1e-6:
        c.arrow(pts[0], pts[-1], color="accent", width=style.CURVE)
    if mark is not None:            # the angle phi between arrow `mark` and the next, with a dotted continuation
        p, q = pts[mark], pts[mark + 1]
        u = (q - p) / np.linalg.norm(q - p)
        c.path([q, q + 0.55 * u], color="muted", width=style.CONSTR, dash="dotted")
        c.angle(q, q + u, pts[mark + 2], label="\\phi", r=13)
    c.caption = cap
    return pts


@figure("m2-12-phasor-polygon", size=(FULL, 1.75), panels=3, ratios=(5.2, 3.6, 2.4), alt=ALT)
def polygon(a, b, c):
    p = draw(a, 0.0, 0.0, "$\\phi = 0$")
    a.text((2.5, 0.0), "sum", pos="below", color="accent", gap=5)
    ph = math.radians(36)
    p = draw(b, ph, -2 * ph, "$\\phi = 36^\\circ$", mark=2)
    b.text((p[0] + p[-1]) / 2, "sum", pos="above", color="accent", gap=4)
    ph = math.radians(72)
    p = draw(c, ph, 0.0, "$\\phi = 72^\\circ$", mark=1)
    c.point(p[0], color="accent", r=2.2)
    c.text(p[0], "sum = 0", pos="below", color="accent", gap=5)
