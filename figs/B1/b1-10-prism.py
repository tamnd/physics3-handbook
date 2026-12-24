"""B1, Chapter 10, fig:col-prism, Section 3 (each colour bends differently). A prism of BK7 with a 60 degree top,
a narrow beam of white light entering the left face at the angle of least turning for yellow (n = 1.5168). Three
colours are traced through both faces by the law of refraction. To make the fan visible the spread of the index is
drawn eight times larger than for BK7: n = 1.5168 + 8 (n_BK7(lambda) - 1.5168). The true least turnings, 38.3
degrees for red at 700 nm and 39.8 degrees for violet at 404.7 nm (_b1_10.least_turn), are written on the rays."""

import math

import numpy as np

from phb.figlib import figure

from _b1_10 import least_turn, n_bk7

ALT = ("A triangle with its point up, a glass prism. A single line labelled white light comes from the lower left "
       "and enters the left face. Inside the prism it splits into three lines that leave the right face as a fan "
       "spreading down to the right. The top line is labelled red, 38.3°, and the bottom line is labelled violet, "
       "39.8°; a middle line is labelled green.")

NY = 1.5168
H3 = math.sqrt(3)
A, B, TOP = np.array([-1.0, 0.0]), np.array([1.0, 0.0]), np.array([0.0, H3])
assert round(least_turn(n_bk7(700)), 1) == 38.3 and round(least_turn(n_bk7(404.7)), 1) == 39.8


def refract(d, nrm, eta):
    """The direction after a surface; nrm is the unit normal on the side the light comes from."""
    ci = -np.dot(nrm, d)
    k = 1 - eta * eta * (1 - ci * ci)
    t = eta * d + (eta * ci - math.sqrt(k)) * nrm
    return t / np.linalg.norm(t)


def hit(p, d, a, b):
    m = np.array([d, a - b]).T
    s, _ = np.linalg.solve(m, a - p)
    return p + s * d


N_LEFT = np.array([-H3 / 2, 0.5])       # outward normals
N_RIGHT = np.array([H3 / 2, 0.5])
T1 = math.degrees(math.asin(NY / 2))
D_IN = np.array([math.cos(math.radians(T1 - 30)), math.sin(math.radians(T1 - 30))])
P_IN = (A + TOP) / 2


def trace(n):
    d1 = refract(D_IN, N_LEFT, 1 / n)
    q = hit(P_IN, d1, B, TOP)
    d2 = refract(d1, -N_RIGHT, n)
    return q, d2


@figure("b1-10-prism", size=(4.6, 2.6), alt=ALT)
def prism(c):
    c.region([tuple(A), tuple(B), tuple(TOP)], color="muted", k=0.85, edge="ink", width=1.0)
    start = P_IN - 1.6 * D_IN
    c.segment(tuple(start), tuple(P_IN), color="ink", width=1.6)
    c.text(tuple(start), "white light", pos="below")
    for lam, word, pos in ((700, "red, 38.3°", "above right"), (546.1, "green", "right"),
                           (404.7, "violet, 39.8°", "below right")):
        n = NY + 8 * (n_bk7(lam) - NY)
        q, d2 = trace(n)
        end = q + 2.0 * d2
        c.segment(tuple(P_IN), tuple(q), color="accent", width=0.8)
        c.arrow(tuple(q), tuple(end), color="accent", width=0.9)
        c.text(tuple(end), word, pos=pos)
    c.view(-2.6, 4.4, -0.9, 2.0)
