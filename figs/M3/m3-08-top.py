"""M3, Chapter 8, fig:gyr-heavy. The heavy symmetric top: the model top of _m3_08 in space, in units of 1 cm, with its
tip O fixed at the origin and its axis e3 at theta = 30 degrees from z. The centre of mass C is at the distance l
along the axis. The weight mg acts at C; its torque about O is l e3 x (-m g z) = m g l sin(theta) n, along the line of
nodes (asserted), at right angles to both z and e3, so the parts of L along z and along e3 stay constant."""

import math

import numpy as np

import _m3_08 as k
from phb.figlib import WIDE, figure, style

PHI = math.radians(70)
E3, N = k.axis(PHI, k.TH0), k.nodes(PHI)
TAU = np.cross(3.0 * E3, [0.0, 0.0, -1.0])
assert np.allclose(TAU, 3.0 * math.sin(k.TH0) * N)
ALT = ("A top with its tip O fixed on a table and its axis e 3 leaning 30 degrees from the vertical z. A dot C on the "
       "axis, at the centre of the disc, is at the distance l from O. At the top of the spindle a dashed vertical and "
       "the axis make the angle theta. A red arrow m g points straight down from C. "
       "From O a black arrow tau, the torque, lies level in the table along the dashed line n, at right angles to "
       "the axis and to the vertical.")


@figure("m3-08-top", size=(WIDE, 2.6), view=(-62, 18), alt=ALT)
def heavy(c):
    k.table(c, half=4.0)
    c.segment3((0, 0, 0), (0, 0, 6.6), color="muted", width=style.CTRL, arrow=True)
    c.label((0, 0, 6.6), "z", pos="above", color="muted", gap=2)
    c.segment3(-4.0 * N, 4.0 * N, color="muted", width=style.CONSTR, dash="dashed")
    c.label(-3.5 * N, "n", pos="below", color="muted", gap=3)
    k.top(c, E3, r=1.5)
    c.segment3(5.6 * E3, 7.0 * E3, color="ink", width=style.VECTOR, arrow=True)
    c.label(7.0 * E3, r"\mathbf{e}_3", pos="right", gap=2)
    cm = 3.0 * E3
    c.path(c.P([cm, cm + (0, 0, -2.0)]), color="accent", width=style.VECTOR, arrow="->")
    c.label(cm + (0, 0, -1.2), "mg", pos="right", color="accent", gap=3)
    c.point(cm, r=1.8)
    c.label(cm, "C", pos="above left", gap=3)
    c.path(c.P([(0, 0, 0), 2.2 * TAU]), color="ink", width=style.VECTOR, arrow="->")
    c.label(2.2 * TAU, r"\boldsymbol\tau", pos="below right", gap=2)
    end = 5.6 * E3
    c.segment3(end, end + (0, 0, 1.7), color="muted", width=style.CONSTR, dash="dashed")
    m = k.arc3(c, end, (0, 0, 1), E3, 1.1)
    c.label(m, r"\theta", pos="above", gap=3)
    c.path(c.P([(0, 0, 0), cm]), color="ink", width=style.CTRL, dash="dashed")
    c.label(0.4 * cm, "l", pos="left", gap=3)
    c.point((0, 0, 0), r=1.6)
    c.label((0, 0, 0), "O", pos="below left", gap=3)
