"""M3, Chapter 1, fig:cns-ideal. Four ideal constraints, in the house style of the volume: the forces of constraint
dashed in the accent, the virtual displacements dotted. (a) A bead on a smooth surface: the push along the normal,
the displacement along the tangent. (b) A rigid rod: equal and opposite forces along the rod, and two displacements
with the same part along the rod (the rod keeps its length). (c) A string over a smooth pulley: equal tensions up,
and one mass goes up by as much as the other goes down. (d) A wheel that rolls: the normal force and the friction
act at the point of contact, which does not move; the centre moves."""

import math

import numpy as np

import _m3_01 as k
from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("Four panels. (a) A bead resting on a curved surface. A dashed arrow from the bead points away from the "
       "surface, at a right angle to a dotted arrow along the surface. (b) Two dots joined by a rod. A dashed "
       "arrow on each dot points along the rod toward the other. Each dot has a dotted arrow in a different "
       "direction. (c) A pulley with a block hanging on each side. A dashed arrow up on each string. A dotted "
       "arrow up beside the left block and a dotted arrow down beside the right block. (d) A wheel on the ground. "
       "At the point of contact, a dashed arrow up and a dashed arrow along the ground, and the point is marked "
       "at rest. A dotted arrow from the centre points along the ground.")

DR = r"\delta\mathbf{r}"


def vdisp(c, p, v, label=None, pos="auto"):
    c.arrow(p, np.asarray(p) + np.asarray(v), color="ink", width=style.VECTOR, dash="dotted")
    if label:
        c.label(np.asarray(p) + np.asarray(v), label, pos=pos, gap=2)


def cforce(c, p, v):
    c.arrow(p, np.asarray(p) + np.asarray(v), color="accent", width=style.VECTOR, dash="dashed")


@figure("m3-01-ideal", size=(FULL, 1.75), panels=4, alt=ALT)
def ideal(a, b, c, d):
    for cv in (a, b, c, d):
        cv.view(-1.05, 1.05, -0.85, 1.25)

    # (a) a smooth surface: a bowl of radius 2 about (0, 1.6)
    o, rr = np.array([0.0, 1.6]), 2.0
    angs = np.radians(np.linspace(-122, -58, 60))
    rim = [o + rr * np.array([math.cos(t), math.sin(t)]) for t in angs]
    a.path(rim + [np.array([rim[-1][0], -0.8]), np.array([rim[0][0], -0.8])], color=None, closed=True,
           fill="light")
    a.path(rim, color="ink", width=style.CURVE)
    t0 = math.radians(-106)
    q = o + rr * np.array([math.cos(t0), math.sin(t0)])
    n = (o - q) / rr
    tg = np.array([n[1], -n[0]])
    p = q + 0.09 * n
    cforce(a, p, 0.6 * n)
    a.label(p + 0.6 * n, r"\mathbf{F}^{(\mathrm{c})}", pos="above", gap=2, color="accent")
    vdisp(a, p, 0.5 * tg, DR, pos="below right")
    a.right_angle(p, p + n, p + tg)
    k.bead(a, p, r=0.09)
    a.caption = "smooth surface"

    # (b) a rigid rod
    r1, r2 = np.array([-0.7, -0.35]), np.array([0.55, 0.3])
    u = (r2 - r1) / np.linalg.norm(r2 - r1)
    nn = np.array([-u[1], u[0]])
    b.segment(r1, r2, color="ink", width=style.CURVE)
    cforce(b, r1, 0.38 * u)
    cforce(b, r2, -0.38 * u)
    d1 = np.array([0.15, 0.45])
    d2 = float(d1 @ u) * u - 0.35 * nn
    vdisp(b, r1, d1, r"\delta\mathbf{r}_1", pos="above")
    vdisp(b, r2, d2, r"\delta\mathbf{r}_2", pos="right")
    for r in (r1, r2):
        b.point(r, color="ink", r=3.0)
    b.caption = "rigid rod"

    # (c) a string over a smooth pulley
    ph.ceiling(c, -0.45, 0.45, 1.05)
    pul = ph.pulley(c, (0, 0.72), 0.25, support=(0, 1.05))
    m1 = ph.block(c, (-0.25, -0.2), 0.3, 0.3)
    m2 = ph.block(c, (0.25, 0.1), 0.3, 0.3)
    c.segment((-0.25, 0.72), m1.side("top"), color="ink", width=ph.PART)
    c.segment((0.25, 0.72), m2.side("top"), color="ink", width=ph.PART)
    cforce(c, m1.side("top"), (0, 0.32))
    cforce(c, m2.side("top"), (0, 0.32))
    vdisp(c, (-0.55, -0.35), (0, 0.32), r"\delta y", pos="left")
    vdisp(c, (0.55, 0.25), (0, -0.32), r"\delta y", pos="right")
    c.caption = "string and pulley"

    # (d) a wheel that rolls
    ph.ground(d, -1.0, 1.0, -0.6)
    ctr, rw = np.array([0.0, -0.05]), 0.55
    d.circle(ctr, rw, color=None, fill=k.BODY)
    d.circle(ctr, rw, color="ink", width=style.CURVE)
    d.point(ctr, color="ink", r=1.8)
    cp = np.array([0.0, -0.6])
    cforce(d, cp, (0, 0.45))
    cforce(d, cp, (-0.45, 0))
    d.point(cp, color="accent", r=2.2)
    d.text(cp + np.array([0.0, -0.11]), "at rest", pos="below", gap=2)
    vdisp(d, ctr, (0.8, 0), DR, pos="above")
    d.caption = "rolling wheel"
