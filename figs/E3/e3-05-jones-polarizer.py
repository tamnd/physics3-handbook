"""E3, Chapter 5, fig:pol-jones-polarizer. A polarizer as a projection: the axis of the polarizer is the unit vector
u = (cos theta, sin theta) with theta = 30 degrees; linear light J_in = (cos phi, sin phi) with phi = 75 degrees leaves
as J_out = u cos(theta - phi) = 0.707 u, the projection of J_in on the axis (asserted against the matrix
P = u u^T of the text). The dashed line from the tip of J_in to the tip of J_out is at a right angle to the axis
(asserted), with the square mark there; the arcs mark theta and phi from the x axis.
"""

import math

import numpy as np

from _e3_05 import W, unit
from phb.figlib import figure, style

THETA, PHI = 30.0, 75.0
U = unit(THETA)
J_IN = unit(PHI)
J_OUT = U * math.cos(math.radians(THETA - PHI))
assert np.allclose(np.outer(U, U) @ J_IN, J_OUT)
assert abs(np.dot(J_IN - J_OUT, U)) < 1e-12
assert abs(np.hypot(*J_OUT) - math.cos(math.radians(45))) < 1e-12

ALT = ("An x axis to the right and a y axis up. A line through the origin at 30 degrees, the angle theta, is the "
       "axis of the polarizer, with the unit vector u along it. A unit arrow J in at 75 degrees, the angle phi, is "
       "the light that falls on the polarizer. A shorter arrow J out lies along the axis, 0.71 as long as u. A dashed "
       "line from the tip of J in meets the tip of J out at a right angle to the axis.")


@figure("e3-05-jones-polarizer", size=(W(0.7), 2.3), alt=ALT)
def jones(c):
    o = np.zeros(2)
    c.arrow((-0.3, 0), (1.35, 0), color="ink", width=style.AXIS)
    c.arrow((0, -0.3), (0, 1.2), color="ink", width=style.AXIS)
    c.label((1.35, 0), "x", pos="above", gap=2.0)
    c.label((0, 1.2), "y", pos="right", gap=2.5)
    # the axis of the polarizer, and u along it
    c.segment(-0.42 * U, 1.45 * U, color="muted", width=style.CTRL)
    c.arrow(o, U, color="ink", width=style.VECTOR)
    c.label(U, r"\mathbf{u}", pos=THETA - 90, gap=3.0)
    # J_in and its projection J_out
    c.arrow(o, J_IN, color="ink", width=style.VECTOR)
    c.label(J_IN, r"\mathbf{J}_\mathrm{in}", pos="right", gap=3.0)
    c.segment(J_IN, J_OUT, color="muted", width=style.CTRL, dash="dashed")
    c.right_angle(J_OUT, o, J_IN)
    c.arrow(o, J_OUT, color="accent", width=style.CURVE)
    c.label(0.75 * J_OUT, r"\mathbf{J}_\mathrm{out}", pos=THETA - 90, color="accent", gap=3.0)
    # the angles from x
    c.arc(o, 0.26, 0, THETA, color="ink", width=style.CTRL)
    c.label(0.26 * unit(THETA / 2), r"\theta", pos=THETA / 2, gap=2.5)
    c.arc(o, 0.36, 0, PHI, color="ink", width=style.CTRL)
    c.label(0.36 * unit(55), r"\varphi", pos=55, gap=2.5)
