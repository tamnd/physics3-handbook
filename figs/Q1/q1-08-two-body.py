"""Q1, Chapter 8, fig:bhr-two-body. Two bodies bound by the Coulomb force circle their common centre of mass with
one period, at the same separation r in both panels. (a) Hydrogen: the electron circles at r M/(m_e + M) and the
proton at r m_e/(m_e + M) = r/1837 from the centre, with m_p/m_e = 1836.152673426 (CODATA 2022); the circle of the
proton is drawn 100 times larger than to scale. (b) Positronium: equal masses share one circle of radius r/2, on
opposite ends of a diameter.
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style

ALT = ("Two panels. Panel (a): a large circle and a tiny circle around a cross marked centre of mass. A small dot "
       "labelled e on the large circle and a larger dot labelled p on the tiny circle sit on opposite sides of the "
       "cross, joined by a dashed line labelled r. Panel (b): one circle around a cross, which a thin line joins to "
       "the words centre of mass below the circle. A dot labelled e and a dot labelled e plus sit on opposite ends "
       "of a diameter, joined by a dashed line labelled r.")

MP = 1836.152673426             # m_p/m_e, CODATA 2022
SEP = 2.4                       # the separation r in the drawing
ZOOM = 100                      # the circle of the proton is drawn ZOOM times larger than to scale
R_E = SEP * MP / (1 + MP)
R_P = SEP / (1 + MP)
assert round(1 / R_P * SEP) == 1837 and 0.1 < ZOOM * R_P < 0.2
ANG = math.radians(35)
U = (math.cos(ANG), math.sin(ANG))


def cross(c, p):
    c.segment(p + (-0.1, -0.1), p + (0.1, 0.1), color="ink", width=style.CTRL)
    c.segment(p + (-0.1, 0.1), p + (0.1, -0.1), color="ink", width=style.CTRL)


@figure("q1-08-two-body", size=(FULL, 2.6), alt=ALT)
def two_body(c):
    o = np.array((2.6, 2.6))
    c.circle(o, R_E, color="muted", width=style.CONSTR)
    c.circle(o, ZOOM * R_P, color="muted", width=style.CONSTR)
    cross(c, o)
    pe = o + R_E * np.array(U)
    pp = o - ZOOM * R_P * np.array(U)
    c.segment(pp, pe, color="ink", width=style.CTRL, dash="dashed")
    c.label((pp + pe) / 2, "r", pos="above left")
    c.point(pe, color="series1", r=2.0)
    c.label(pe, "e", pos="above right")
    c.point(pp, color="series2", r=3.2)
    c.label(pp, "p", pos="below left", gap=3.5)
    c.text(o + (0, -0.35), "centre of mass", pos="below", size="footnotesize")
    c.text((0.0, 5.3), "(a)", pos="right")
    q = np.array((8.6, 2.6))
    c.circle(q, SEP / 2, color="muted", width=style.CONSTR)
    cross(c, q)
    a = q + SEP / 2 * np.array(U)
    b = q - SEP / 2 * np.array(U)
    c.segment(b, a, color="ink", width=style.CTRL, dash="dashed")
    c.label((a + q) / 2, "r", pos="above left")
    c.point(a, color="series1", r=2.0)
    c.label(a, "e", pos="above right")
    c.point(b, color="series3", r=2.0)
    c.label(b, "e^+", pos="below left")
    c.segment(q + (0, -0.2), q + (0, -SEP / 2 - 0.25), color="muted", width=style.CONSTR)
    c.text(q + (0, -SEP / 2 - 0.25), "centre of mass", pos="below", size="footnotesize", gap=2)
    c.text((6.0, 5.3), "(b)", pos="right")
