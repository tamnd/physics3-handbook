"""M1, Chapter 12, fig:orbital-elements. The angles of the orbital elements, in space.

The reference plane (grey; the equator for a satellite) is z = 0, with the fixed direction x in it. An orbit with
a = 1.6, e = 0.4 (G M = 1, in the units of the drawing) lies in a plane (coloured) tilted by the inclination i = 40
degrees about the line of nodes. The ascending node N, where the body crosses z = 0 going north, is at the angle
Omega = 100 degrees from x in the reference plane; the periapsis P is at the angle omega = 60 degrees from N in the
plane of the orbit, along the motion. The angle between the axis z and the angular momentum L is i. The dot m is the
body at the epoch. The program computes the position and the velocity of the body, finds the elements again from
them (i and Omega from the direction of L = r x v, omega from the eccentricity vector, a from the energy, e from the
size of the eccentricity vector), and checks that they agree with the drawn ones.
"""

import math

import numpy as np

from phb.figlib import figure, style

A, E = 1.6, 0.4
INC, NODE, PERI = math.radians(40), math.radians(100), math.radians(60)
P_ = A * (1 - E * E)
NU_M = math.radians(110)                    # the true anomaly of the body at the epoch

Z = np.array([0.0, 0.0, 1.0])
N_HAT = np.array([math.cos(NODE), math.sin(NODE), 0.0])
M_HAT = np.array([-math.cos(INC) * math.sin(NODE), math.cos(INC) * math.cos(NODE), math.sin(INC)])
L_HAT = np.cross(N_HAT, M_HAT)


def at(u, r=None):
    """The point of the orbit at the angle u from the ascending node, in the plane of the orbit."""
    if r is None:
        r = P_ / (1 + E * math.cos(u - PERI))
    return r * (math.cos(u) * N_HAT + math.sin(u) * M_HAT)


def state(nu):
    u = PERI + nu
    r = at(u)
    vr = math.sqrt(1 / P_) * E * math.sin(nu)
    vt = math.sqrt(1 / P_) * (1 + E * math.cos(nu))
    t = -math.sin(u) * N_HAT + math.cos(u) * M_HAT
    return r, vr * r / np.linalg.norm(r) + vt * t


R, V = state(NU_M)
L = np.cross(R, V)
EV = np.cross(V, L) - R / np.linalg.norm(R)
NV = np.cross(Z, L)
assert abs(math.acos(L[2] / np.linalg.norm(L)) - INC) < 1e-12
assert abs(math.atan2(NV[1], NV[0]) - NODE) < 1e-12
assert abs(math.acos(NV @ EV / np.linalg.norm(NV) / np.linalg.norm(EV)) - PERI) < 1e-12
assert abs(np.linalg.norm(EV) - E) < 1e-12
assert abs(-1 / (2 * (V @ V / 2 - 1 / np.linalg.norm(R))) - A) < 1e-12
assert state(-PERI)[1][2] > 0 and abs(state(-PERI)[0][2]) < 1e-12        # N is the ascending node

ALT = ("A grey round reference plane seen from above at a slant, with an axis x in it and an axis z standing up from "
       "the centre O. A coloured ellipse, the orbit, lies in a plane tilted to it, half above it and half below. The "
       "two planes meet in a dashed line through O, the line of nodes, which reaches the orbit at the ascending node "
       "N. Arcs mark the angle Omega from x to N in the grey plane, the angle omega from N to the periapsis P in the "
       "plane of the orbit, and the angle i between z and the arrow L, which stands at right angles to the orbit.")


def arc3(c, u0, u1, r, e1, e2, color="ink", lift=0.0):
    us = np.linspace(u0, u1, 30)
    pts = [r * (math.cos(u) * e1 + math.sin(u) * e2) + lift * Z for u in us]
    for p, q in zip(pts[:-1], pts[1:]):
        c.segment3(p, q, color=color, width=style.CTRL)
    return pts[len(pts) // 2]


@figure("m1-12-orbital-elements", size=(3.7, 2.9), view=(45, 22), alt=ALT)
def orbital_elements(c):
    X = np.array([1.0, 0.0, 0.0])
    Y = np.array([0.0, 1.0, 0.0])
    th = np.linspace(0, 2 * math.pi, 49)[:-1]
    disc = [2.55 * (math.cos(t) * X + math.sin(t) * Y) for t in th]
    c.polygon3(disc, fill="muted", k=0.86, opacity=0.7, edge="muted")
    us = np.linspace(0, 2 * math.pi, 97)[:-1]
    orb = [at(u) for u in us]
    c.polygon3(orb, fill="accent", k=0.88, opacity=0.55, edge=None)
    for p, q in zip(orb, orb[1:] + orb[:1]):
        c.segment3(p, q, color="accent", width=style.CURVE)
    o = np.zeros(3)
    rn, rd = np.linalg.norm(at(0.0)), np.linalg.norm(at(math.pi))
    lift = 0.004 * Z
    c.segment3(-rd * N_HAT + lift, rn * N_HAT + lift, color="muted", width=style.CTRL, dash="dashed")
    c.segment3(o + lift, 3.3 * X + lift, color="muted", width=style.AXIS, arrow=True)
    c.label(3.3 * X, "x", pos="left")
    c.segment3(o, 1.45 * Z, color="muted", width=style.AXIS, arrow=True)
    c.label(1.45 * Z, "z", pos="left")
    c.segment3(o, 1.45 * L_HAT, color="ink", width=style.VECTOR, arrow=True)
    c.label(1.45 * L_HAT, r"\mathbf{L}", pos="right")
    m = arc3(c, 0.0, NODE, 0.75, X, Y, lift=0.004)
    c.label(m, r"\Omega", pos="below")
    m = arc3(c, 0.0, PERI, 0.62, N_HAT, M_HAT)
    c.label(m, r"\omega", pos="above")
    h = L_HAT - L_HAT[2] * Z                 # the direction of the tilt of L away from z
    m = arc3(c, 0.0, INC, 0.85, Z, h / np.linalg.norm(h))
    c.label(m, "i", pos="above right")
    # the direction of motion near the ascending node
    c.segment3(at(0.10), at(0.22), color="accent", width=style.CURVE, arrow=True)
    c.point(o, "O", pos="below")
    c.point(at(0.0), "N", pos="below right")
    c.point(at(PERI), "P", pos="above right")
    c.point(R, "m", pos="above left", color="accent")
    c.segment3(o, at(PERI), color="muted", width=style.CONSTR)
