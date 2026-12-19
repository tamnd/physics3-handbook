"""E1, Chapter 8, fig:bsv-parallel-forces. Two long parallel wires at x = -1 and x = +1, seen end on, with the field
lines of their sum. In the plane the field lines of currents along z are the level lines of
psi = I1 ln r1 + I2 ln r2 (B = (mu0/2 pi) z x grad psi), so lines at equal steps of psi are as dense as the field.
(a) Same currents (both out of the page): the lines with psi < 0 go round one wire, the lines with psi > 0 round both;
on the positive x axis psi = ln(x^2 - 1), so each line starts there at x = sqrt(1 + e^psi) and is traced with RK4
steps along B until it closes; psi = 0 is the figure of eight r1 r2 = 1, drawn exactly. (b) Opposite currents: psi = ln(r1/r2), and the level lines are the circles of
Apollonius, drawn exactly. The arrows B1 (the field of wire 1 at wire 2) and F12 (the force on wire 2) follow
F = I dl x B: toward wire 1 in (a), away from it in (b) (assert)."""

import math

import numpy as np
from _e1_08 import wire_in, wire_out, wires_2d

from phb.figlib import FULL, figure, style

SAME = [(1.0, (-1.0, 0.0)), (1.0, (1.0, 0.0))]
OPP = [(1.0, (-1.0, 0.0)), (-1.0, (1.0, 0.0))]
VIEW = (-3.2, 3.2, -2.4, 2.4)


def trace2(wires, start, h=0.01, nmax=20000):
    """A closed field line of long wires from start, by RK4 steps along B/|B|, until it comes back to the start."""
    p = np.array(start, float)
    pts = [p.copy()]
    away = False

    def u(q):
        b = wires_2d(wires, q)
        return b / np.linalg.norm(b)

    for _ in range(nmax):
        k1 = u(p)
        k2 = u(p + 0.5 * h * k1)
        k3 = u(p + 0.5 * h * k2)
        k4 = u(p + h * k3)
        p = p + h * (k1 + 2 * k2 + 2 * k3 + k4) / 6
        pts.append(p.copy())
        d = math.dist(p, start)
        if d > 5 * h:
            away = True
        elif away and d < 1.5 * h:
            pts.append(np.array(start, float))
            break
    return np.array(pts)


PSI = (-2.25, -1.5, -0.75, 0.75, 1.5, 2.25, 3.0)
SAME_LINES = []
for psi in PSI:
    x = math.sqrt(1 + math.exp(psi))
    pts = trace2(SAME, (x, 0.0), h=0.005 if psi < 0 else 0.03)
    SAME_LINES.append(pts)
    if psi < 0:
        SAME_LINES.append(pts * np.array([-1.0, 1.0]))

# psi = 0 is the figure of eight through the saddle at the origin, r1 r2 = 1: the lemniscate r^2 = 2 cos(2 theta)
TL = np.linspace(-math.pi / 4, math.pi / 4, 201)
LEM = np.stack([np.sqrt(2 * np.cos(2 * TL)) * np.cos(TL), np.sqrt(2 * np.cos(2 * TL)) * np.sin(TL)], axis=1)
assert abs(math.dist(LEM[100], (-1, 0)) * math.dist(LEM[100], (1, 0)) - 1) < 1e-9

# opposite currents: |p - w1| = k |p - w2| with k = e^s; the circle has its centre on the x axis
CIRCLES = []
for s in np.arange(-2.0, 2.01, 0.5):
    if abs(s) < 1e-9:
        continue
    k = math.exp(s)
    cx = (k * k * 1.0 - (-1.0)) / (k * k - 1)
    rad = k * 2.0 / abs(k * k - 1)
    CIRCLES.append((cx, rad))


def force_dir(wires):
    """The direction of the force on wire 2: I2 z x B1 at wire 2, with B1 the field of wire 1 alone."""
    b1 = wires_2d(wires[:1], np.array(wires[1][1]))
    f = wires[1][0] * np.array([-b1[1], b1[0]])
    return b1 / np.linalg.norm(b1), f / np.linalg.norm(f)


B_S, F_S = force_dir(SAME)
B_O, F_O = force_dir(OPP)
assert F_S[0] < -0.99 and F_O[0] > 0.99

ALT = ("(a) Two wires side by side, both with the current out of the page. Small closed field lines go round each "
       "wire, a figure of eight passes between them, and larger lines go round both wires. At the right wire an "
       "arrow B1 points up and an arrow F12 points left, toward the other wire. (b) The left wire has its current out "
       "of the page and the right one into the page. The field lines are circles round each wire, crowded between "
       "them. At the right wire B1 points up and F12 points right, away from the other wire.")


def heads(c, pts, wires, n=2):
    """Arrowheads along B at n points of a line."""
    for f in np.linspace(0, 1, n, endpoint=False) + 0.5 / n:
        k = int(f * (len(pts) - 1))
        p = pts[k]
        b = wires_2d(wires, p)
        d = b / np.linalg.norm(b)
        c.arrow(p - 0.07 * d, p + 0.07 * d, color="accent", width=0.7)


@figure("e1-08-parallel-forces", size=(FULL, 2.4), panels=2, alt=ALT)
def parallel(a, b):
    a.view(*VIEW)
    for pts in SAME_LINES:
        a.path(pts, color="accent", width=0.7)
        heads(a, pts, SAME, 1)
    for sx in (1, -1):
        a.path(LEM * np.array([sx, 1.0]), color="accent", width=0.7)
    wire_out(a, (-1, 0), r=0.13)
    wire_out(a, (1, 0), r=0.13)
    a.label((-1, 0), "1", pos="below left", gap=6)
    a.label((1, 0), "2", pos="below right", gap=6)
    a.arrow((1, 0.15), (1, 0.15) + 0.8 * B_S, color="ink", width=style.CURVE, label=r"\mathbf{B}_1", pos="right")
    a.arrow((0.85, 0), (0.85, 0) + 0.8 * F_S, color="ink", width=style.CURVE, label=r"\mathbf{F}_{12}",
            pos="below")
    a.caption = "same direction: attract"

    b.view(*VIEW)
    t = np.linspace(0, 2 * math.pi, 241)
    for cx, rad in CIRCLES:
        pts = np.stack([cx + rad * np.cos(t), rad * np.sin(t)], axis=1)
        b.path(pts, color="accent", width=0.7)
        top = np.array([cx, rad])
        d = wires_2d(OPP, top)
        d = d / np.linalg.norm(d)
        b.arrow(top - 0.07 * d, top + 0.07 * d, color="accent", width=0.7)
    wire_out(b, (-1, 0), r=0.13)
    wire_in(b, (1, 0), r=0.13)
    b.label((-1, 0), "1", pos="below left", gap=6)
    b.label((1, 0), "2", pos="below right", gap=6)
    b.arrow((1, 0.15), (1, 0.15) + 0.8 * B_O, color="ink", width=style.CURVE, label=r"\mathbf{B}_1", pos="left")
    b.arrow((1.15, 0), (1.15, 0) + 0.8 * F_O, color="ink", width=style.CURVE, label=r"\mathbf{F}_{12}",
            pos="below")
    b.caption = "opposite directions: repel"
