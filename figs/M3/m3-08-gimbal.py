"""M3, Chapter 8, fig:gyr-gimbal. A wheel in two gimbal rings, drawn in space: the outer ring turns by phi about the
upright axis z, the inner ring turns by theta about the line n across the outer ring, and the wheel spins by psi
about its axis e3, which is fixed in the inner ring at right angles to n. (a) At theta = 50 degrees the three axes
point three ways. (b) At theta = 0 the axis e3 lies along z, so turning the outer ring and spinning the wheel do the
same thing: the gimbals have lost a direction (sec:gyr-euler-angles)."""

import math

import numpy as np

import _m3_08 as k
from phb.figlib import FULL, figure, style

PHI = math.radians(20)
ALT = ("Two drawings of a wheel held in two rings. (a) The outer ring stands upright and turns about the vertical "
       "axis z. The inner ring is pinned to it along the level line n, and is tipped by 50 degrees. The wheel spins "
       "about its axis e 3, which is fixed across the inner ring and leans 50 degrees from z. (b) The inner ring lies "
       "in the plane of the outer ring and the axis e 3 of the wheel points straight up along z, so the two axes "
       "are one line.")


def rig(c, th):
    n = k.nodes(PHI)
    e3 = k.axis(PHI, th)
    up = np.array([0.0, 0.0, 1.0])
    side = np.cross(up, n)
    t = np.linspace(0, 2 * math.pi, 97)
    outer = 2.4 * (np.outer(np.cos(t), n) + np.outer(np.sin(t), up))
    inner = 1.9 * (np.outer(np.cos(t), n) + np.outer(np.sin(t), e3))
    for ring in (outer, inner):
        for p, q in zip(ring[:-1], ring[1:]):
            c.segment3(p, q, color="ink", width=style.CURVE)
    c.segment3(-1.9 * e3, 1.9 * e3, color="ink", width=style.VECTOR)
    c.polygon3(k.circle3((0, 0, 0), e3, 1.3, n=49)[:-1], fill="accent", k=0.8, opacity=1.0, edge="accent",
               width=style.CTRL)
    for e, ln, name, pos, col in ((up, 3.3, "z", "above", "muted"), (n, 3.0, "n", "below left", "muted"),
                                  (e3, 2.6 if th > 0.1 else 2.9, r"\mathbf{e}_3", "right", "accent")):
        c.segment3(-ln * e, ln * e, color=col, width=style.CTRL, dash="dashed")
        c.label(ln * e, name, pos=pos, color=col, gap=2)
    assert abs(side @ n) < 1e-12
    for s in (1, -1):
        c.point(s * 2.4 * up, r=1.6)
        c.point(s * 1.9 * n, r=1.6)
        c.point(s * 1.9 * e3, r=1.6, color="accent")


@figure("m3-08-gimbal", size=(FULL, 2.6), panels=2, ratios=(1.0, 1.0), view=(-35, 18), alt=ALT)
def gimbal(a, b):
    rig(a, math.radians(50))
    a.caption = r"$\theta = 50^\circ$: three axes"
    rig(b, 0.0)
    b.caption = r"$\theta = 0$: $\mathbf{e}_3$ along $z$"
