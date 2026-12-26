"""M3, Chapter 1, fig:cns-exr-blocks. Two blocks on the smooth faces of a fixed wedge, at 30 and 45 degrees, joined
by a cord over a small pulley at the top (exr:cns-blocks). The dotted arrows are a virtual displacement: the cord
moves by delta s, so one block goes up its face by delta s and the other comes down by delta s."""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

A1, A2 = math.radians(30), math.radians(45)
H = 1.0
FOOT1 = np.array([-H / math.tan(A1), 0.0])
FOOT2 = np.array([H / math.tan(A2), 0.0])
APEX = np.array([0.0, H])

ALT = ("A wedge with a peak, its left face at 30 degrees and its right face at 45 degrees. A small pulley sits at "
       "the peak. A block m 1 on the left face and a block m 2 on the right face are joined by a cord over the "
       "pulley. A dotted arrow at m 1 points up its face, marked delta s, and a dotted arrow at m 2 points down "
       "its face, marked delta s.")


@figure("m3-01-exr-blocks", size=(0.6 * FULL, 1.6), alt=ALT)
def blocks(c):
    c.view(-1.95, 1.25, -0.2, 1.35)
    c.path([FOOT1, FOOT2, APEX], color=None, closed=True, fill="light")
    c.path([FOOT1, FOOT2, APEX], color="ink", width=ph.PART, closed=True)
    ph.ground(c, FOOT1[0] - 0.1, FOOT2[0] + 0.1, 0.0)
    c.angle(FOOT1, FOOT2, APEX, r"30^\circ", r=20)
    c.angle(FOOT2, APEX, FOOT1, r"45^\circ", r=20)
    pc = APEX + np.array([0.0, 0.08])
    ph.pulley(c, pc, 0.08)
    u1 = (APEX - FOOT1) / np.linalg.norm(APEX - FOOT1)
    u2 = (APEX - FOOT2) / np.linalg.norm(APEX - FOOT2)
    n1, n2 = np.array([-u1[1], u1[0]]), np.array([u2[1], -u2[0]])
    s1, s2 = 1.1, 0.8
    w, h = 0.32, 0.22
    b1 = ph.block(c, FOOT1 + s1 * u1 + 0.5 * h * n1, w, h, angle=30, label="m_1")
    b2 = ph.block(c, FOOT2 + s2 * u2 + 0.5 * h * n2, w, h, angle=-45, label="m_2")
    c1 = b1.center + 0.5 * w * u1
    c2 = b2.center + 0.5 * w * u2
    c.segment(c1, APEX + 0.5 * h * n1 * 0.7, color="ink", width=ph.PART)
    c.segment(c2, APEX + 0.5 * h * n2 * 0.7, color="ink", width=ph.PART)
    p1 = b1.center + 0.9 * h * n1
    c.arrow(p1, p1 + 0.35 * u1, color="ink", width=style.VECTOR, dash="dotted")
    c.label(p1 + 0.35 * u1, r"\delta s", pos="above left", gap=2)
    p2 = b2.center + 0.9 * h * n2 + 0.1 * u2
    c.arrow(p2, p2 - 0.35 * u2, color="ink", width=style.VECTOR, dash="dotted")
    c.label(p2 - 0.35 * u2, r"\delta s", pos="above right", gap=2)
