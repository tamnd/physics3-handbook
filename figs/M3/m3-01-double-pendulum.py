"""M3, Chapter 1, fig:cns-double-pendulum. The double pendulum with its generalized coordinates: the angles theta_1
and theta_2 of the rods from the downward vertical, with the lengths l_1 and l_2 and the masses m_1 and m_2."""

import math

import numpy as np

import _m3_01 as k
from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

T1, T2 = math.radians(25), math.radians(50)
L1, L2 = 1.0, 0.85

ALT = ("A pivot on a ceiling. A rod of length l 1 hangs from it at the angle theta 1 from a dashed vertical line, "
       "with the bob m 1 at its end. A second rod of length l 2 hangs from m 1 at the larger angle theta 2 from "
       "another dashed vertical, with the bob m 2 at its end.")


def end(p, th, length):
    return np.array([p[0] + length * math.sin(th), p[1] - length * math.cos(th)])


@figure("m3-01-double-pendulum", size=(0.55 * FULL, 2.6), alt=ALT)
def dp(c):
    c.view(-0.75, 1.75, -1.95, 0.25)
    o = np.array([0.0, 0.0])
    ph.ceiling(c, -0.5, 0.5, 0.0)
    b1 = end(o, T1, L1)
    b2 = end(b1, T2, L2)
    for p, length in ((o, 0.75), (b1, 0.6)):
        c.segment(p, p - (0, length), color="muted", width=style.CTRL, dash="dashed")
    c.segment(o, b1, color="ink", width=ph.PART)
    c.segment(b1, b2, color="ink", width=ph.PART)
    c.angle(o, o - (0, 1), b1, r"\theta_1", r=22)
    c.angle(b1, b1 - (0, 1), b2, r"\theta_2", r=20)
    c.label((o + b1) / 2, "l_1", pos="right", gap=4)
    c.label((b1 + b2) / 2, "l_2", pos="above right", gap=4)
    k.bead(c, b1, 0.09)
    k.bead(c, b2, 0.09)
    c.label(b1, "m_1", pos="left", gap=8)
    c.label(b2, "m_2", pos="right", gap=8)
