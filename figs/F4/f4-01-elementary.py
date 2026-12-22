"""F4, Chapter 1, fig:anf-elementary. The three elementary flows of the plane.

Each panel is the square -2 <= x, y <= 2 in units of a length L, with U = 1, m = 2 pi and Gamma = 2 pi in matching
units. Streamlines psi = const in ink, with arrows in the direction of the velocity v_x - i v_y = Phi'; the level
curves of phi dashed. (a) The uniform flow Phi = U z: the streamlines y = -1.5 to 1.5 in steps of 0.5 and the lines of
phi, x = -1.5 to 1.5. (b) The source Phi = (m/2 pi) ln z: twelve rays 30 degrees apart, arrows outward, and the
circles r = 0.4, 0.8 and 1.6 (equal steps ln 2 of phi). (c) The counterclockwise vortex Phi = -(i Gamma/2 pi) ln z:
the circles r = 0.4, 0.8 and 1.6 (equal steps of psi), arrows counterclockwise, and the twelve rays dashed. The
directions of the arrows are asserted from Phi'.
"""

import cmath
import math

import numpy as np

from phb.figlib import FULL, figure, style

R = (0.4, 0.8, 1.6)
BOX = (-2.1, 2.1, -2.1, 2.1)


def vel(dphi, z):
    """The velocity (v_x, v_y) from the derivative of the complex potential."""
    w = dphi(z)
    return np.array([w.real, -w.imag])


def uniform(z):
    return 1.0 + 0j


def source(z):
    return 1.0 / z


def vortex(z):
    return -1j / z


P1 = 1.0 + 0.5j
assert vel(uniform, P1)[0] > 0 and abs(vel(uniform, P1)[1]) < 1e-12
assert np.dot(vel(source, P1), [P1.real, P1.imag]) > 0
V1 = vel(vortex, P1)
assert P1.real * V1[1] - P1.imag * V1[0] > 0 and abs(np.dot(V1, [P1.real, P1.imag])) < 1e-12

ALT = ("Three square panels. (a) Horizontal straight lines with arrows pointing to the right, crossed by dashed "
       "vertical lines: a uniform stream. (b) Twelve straight rays leave a dot at the centre, with arrows pointing "
       "outward, and three dashed circles round the dot, each twice the radius of the one before: a source. "
       "(c) Three circles round a dot at the centre, each twice the radius of the one before, with arrows going "
       "counterclockwise, and twelve dashed rays: a vortex.")


def ray(c, ang, dash, arrow):
    p, q = 0.18 * np.array([math.cos(ang), math.sin(ang)]), 2.0 * np.array([math.cos(ang), math.sin(ang)])
    if dash:
        c.segment(p, q, color="muted", width=style.CTRL, dash="dashed")
    else:
        c.segment(p, q, color="ink", width=style.VECTOR)
    if arrow:
        m = 1.15 * np.array([math.cos(ang), math.sin(ang)])
        c.arrow(m, m + 0.05 * np.array([math.cos(ang), math.sin(ang)]), color="ink", width=style.VECTOR)


@figure("f4-01-elementary", size=(FULL, 1.85), panels=3, alt=ALT)
def elementary(a, b, c):
    a.view(*BOX)
    for k in range(-3, 4):
        a.segment((-2.0, 0.5 * k), (2.0, 0.5 * k), color="ink", width=style.VECTOR)
        a.arrow((-0.05 + 0.6 * (k % 2), 0.5 * k), (0.0 + 0.6 * (k % 2), 0.5 * k), color="ink", width=style.VECTOR)
        a.segment((0.5 * k, -2.0), (0.5 * k, 2.0), color="muted", width=style.CTRL, dash="dashed")
    a.caption = "uniform flow"

    b.view(*BOX)
    for r in R:
        b.circle((0.0, 0.0), r, color="muted", width=style.CTRL, dash="dashed")
    for k in range(12):
        ray(b, k * math.pi / 6, False, True)
    b.point((0.0, 0.0), r=2.2)
    b.caption = "source"

    c.view(*BOX)
    for k in range(12):
        ray(c, k * math.pi / 6, True, False)
    for i, r in enumerate(R):
        c.circle((0.0, 0.0), r, color="ink", width=style.VECTOR)
        for k in range(3):
            t = 2 * math.pi * k / 3 + 0.5 * i
            z0 = cmath.rect(r, t)
            v = vel(vortex, z0)
            p = np.array([z0.real, z0.imag])
            c.arrow(p, p + 0.04 * v / np.hypot(*v), color="ink", width=style.VECTOR)
    c.point((0.0, 0.0), r=2.2)
    c.caption = "vortex"
