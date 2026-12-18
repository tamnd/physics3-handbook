"""E1, Chapter 2, fig:efl-news. The news of a move travels at the speed of light. A charge sits at rest at A until
t = 0; in a short time tau it speeds up to v = c/4 and then moves on. At the time T, with cT = 4 units and
c tau = 0.25, the field outside the circle of radius cT about A is still the field of a charge at rest at A: the news
has not arrived. Inside the circle of radius c(T - tau) about the point where the speed-up ended, the field is that
of the moving charge, which for v much less than c is close to the field of a charge at its present place B = A + vT.
In the thin shell between them, the lines join with a kink. Each line keeps its angle (v << c), as in Purcell and
Morin, Chapter 5 [@purcell2013]."""

import math

import numpy as np

from _e1_02 import charge

from phb.figlib import FULL, figure

CT, CTAU, BETA = 4.0, 0.25, 0.25
A = np.array([0.0, 0.0])
B = np.array([BETA * CT, 0.0])                # present place of the charge
C_IN = np.array([BETA * CTAU / 2, 0.0])      # where the speed-up ended (constant acceleration over tau)
R_IN = CT - CTAU
N = 16

ALT = ("A charge that was at rest at a point A now moves to the right and is at B. A dashed circle of radius c t "
       "about A marks how far the news of the start has gone. Outside the circle, the field lines are straight and "
       "point away from A. Inside a slightly smaller circle, they point away from B. In the thin shell between the "
       "two circles, each line bends sharply to join its two parts.")


def hit(center, radius, origin, d):
    """The distance s > 0 along origin + s d to the circle (center, radius)."""
    w = origin - center
    b = float(np.dot(w, d))
    disc = b * b - (float(np.dot(w, w)) - radius**2)
    return -b + math.sqrt(disc)


@figure("e1-02-news", size=(FULL, 2.9), alt=ALT)
def news(c):
    c.view(-6.4, 6.6, -3.1, 3.1)
    c.circle(A, CT, color="muted", width=0.5, dash="dashed")
    c.circle(C_IN, R_IN, color="light", width=0.5, dash="dashed")
    for k in range(N):
        t = 2 * math.pi * (k + 0.5) / N
        d = np.array([math.cos(t), math.sin(t)])
        s_in = hit(C_IN, R_IN, B, d)
        p_in = B + s_in * d
        p_out = A + CT * d
        c.path([B + 0.2 * d, p_in, p_out, A + 9 * d], color="ink", width=0.6)
        m = B + 0.5 * s_in * d
        c.arrow(m - 0.08 * d, m + 0.08 * d, width=0.6)
        m = A + (CT + 1.6) * d
        if abs(m[0]) < 6.2 and abs(m[1]) < 2.9:
            c.arrow(m - 0.08 * d, m + 0.08 * d, width=0.6)
    c.point(A, color="ink", hollow=True, r=2.2)
    c.label(A, "A", pos="below left", gap=4)
    charge(c, B, 1, r=0.16)
    c.label(B, "B", pos="below right", gap=6)
    c.arrow(B + np.array([0.25, 0.35]), B + np.array([0.95, 0.35]), label=r"\mathbf{v}", pos="above")
    q = A + CT * np.array([math.cos(2.6), math.sin(2.6)])
    c.arrow(A, q, color="muted", width=0.5, label=r"ct", pos="above", at=0.55)
