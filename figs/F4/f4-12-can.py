"""F4, Chapter 12, fig:tns-can. The stress in the wall of the drink can of ex:tns-can.

The stresses are drawn to 0.006 units per MPa in both panels. (a) The can, upright, with a small square marked on
its wall and a scratch at 30 degrees to its axis; the square is drawn larger beside the can, with 41.25 MPa along
the axis (up the page) and 82.5 MPa round the can (across the page). (b) A square of the wall turned with the
scratch, x'1 at 30 degrees from the axis: 51.6 MPa along the scratch, 72.2 MPa across it, and the shear 17.9 MPa
along all four faces (drawn as short arrows of one length, too small to draw to scale). The numbers come from turn()
in _f4_12 and are asserted there.
"""

import math

import numpy as np

from _f4_12 import CAN, turn

from phb.figlib import FULL, figure, style, tint

K = 0.006
S11, S22, S12 = turn(*CAN, 30)
assert [round(x, 1) for x in (S11, S22, S12)] == [51.6, 72.2, 17.9]

ALT = ("(a) An upright drink can with a small square marked on its wall and a short scratch below it, leaning 30 "
       "degrees from the upright. Beside the can the square is drawn larger, with arrows 41.25 pulling up and down "
       "and longer arrows 82.5 pulling left and right. (b) A square of the wall turned by 30 degrees, with the "
       "scratch through its middle: arrows 51.6 pull along the scratch, longer arrows 72.2 pull across it, and short "
       "arrows 17.9 run along all four sides.")


def num(x):
    return f"{x:.2f}" if abs(100 * x - round(100 * x)) < 1e-9 and abs(10 * x - round(10 * x)) > 1e-9 else f"{x:.1f}"


@figure("f4-12-can", size=(FULL, 2.4), panels=2, ratios=(1.5, 1.0), alt=ALT)
def can(a, b):
    r, h, e = 0.45, 0.85, 0.11
    t = np.radians(np.linspace(180, 360, 61))
    body = [(-r, h)] + [(r * math.cos(x), -h + e * math.sin(x)) for x in t] + [(r, h)]
    a.path(body, color="ink", width=style.CTRL, closed=True, fill=tint("ink", 0.8))
    u = np.radians(np.linspace(0, 360, 121))
    a.path(np.stack([r * np.cos(u), h + e * np.sin(u)], axis=1), color="ink", width=style.CTRL, closed=True,
           fill=tint("ink", 0.65))
    q, d = (0.08, 0.15), 0.09
    a.path([(q[0] - d, q[1] - d), (q[0] + d, q[1] - d), (q[0] + d, q[1] + d), (q[0] - d, q[1] + d)], color="ink",
           width=style.CTRL, closed=True, fill=tint("ink", 0.95))
    s = math.radians(30)
    g = np.array([math.sin(s), math.cos(s)])
    m = np.array([-0.05, -0.4])
    a.path([m - 0.2 * g, m + 0.2 * g], color="accent", width=style.CURVE)

    z, d2 = np.array([1.6, 0.15]), 0.28
    for p, w in (((q[0] + d, q[1] + d), z + (-d2, d2)), ((q[0] + d, q[1] - d), z + (-d2, -d2))):
        a.path([p, w], color="muted", width=style.CONSTR, dash="dotted")
    a.path([z + (-d2, -d2), z + (d2, -d2), z + (d2, d2), z + (-d2, d2)], color="ink", width=style.CTRL, closed=True,
           fill=tint("ink", 0.95))
    sa, sh = K * CAN[0], K * CAN[1]
    for k in (1, -1):
        a.arrow(z + (0, k * d2), z + (0, k * (d2 + sa)), color="ink", width=style.VECTOR)
        a.arrow(z + (k * d2, 0), z + (k * (d2 + sh), 0), color="ink", width=style.VECTOR)
    a.label(z + (0, d2 + sa), num(CAN[0]), pos="right", gap=3)
    a.label(z + (d2 + sh, 0), num(CAN[1]), pos="above", gap=3)
    a.caption = "the can and its wall"

    e1 = np.array([math.sin(s), math.cos(s)])
    e2 = np.array([math.cos(s), -math.sin(s)])
    c = 0.3
    b.path([c * (e1 + e2), c * (e1 - e2), c * (-e1 - e2), c * (-e1 + e2)], color="ink", width=style.CTRL,
           closed=True, fill=tint("ink", 0.95))
    b.path([-c * e1, c * e1], color="accent", width=style.CURVE)
    b.path([(0, 0), (0, 0.78)], color="muted", width=style.CONSTR, dash="dashed")
    b.arc((0, 0), 0.2, 60, 90, color="ink", width=style.CTRL)
    b.label(0.2 * np.array([math.cos(math.radians(75)), math.sin(math.radians(75))]), "30^\\circ", pos=75,
            size="small", gap=2)
    for k in (1, -1):
        for n_, f, ln in ((e1, e2, K * S11), (e2, e1, K * S22)):
            b.arrow(k * (c + 0.12) * n_, k * (c + 0.12 + ln) * n_, color="ink", width=style.VECTOR)
            b.arrow(k * ((c + 0.06) * n_ - 0.15 * f), k * ((c + 0.06) * n_ + 0.15 * f), color="ink",
                    width=style.CTRL)
    b.label((c + 0.12 + K * S11) * e1, num(S11), pos="right", gap=3)
    b.label((c + 0.12 + K * S22) * e2, num(S22), pos="right", gap=3)
    b.label((c + 0.06) * (-e2) - 0.15 * e1, num(S12), pos="below left", size="small", gap=2)
    b.caption = "turned with the scratch"
