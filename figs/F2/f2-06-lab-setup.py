"""F2, Chapter 6, fig:prp-lab-setup. The set-up of the tree-height lab (_f2_06, lab:prp-tree-height).

(a) A tree on level ground, drawn to scale, 1 cm = 10 m: its top at 16.50 m, the height of the simulation. Three places
to stand at 8, 15 and 40 m from its foot, each with a dimension line along the ground, the tape. At each place the
phone is a dot at the eye height h_e = 1.50 m, and a line of sight runs from it to the top; h_e is marked at 40 m.
(b) The phone held at the eye, its long edge along the line of sight to the top, the horizontal, and the angle theta
between that edge and the horizontal. (c) The zero test: the phone lies on a table and is read, is turned end for end
(a dot marks one end), and is read again.
"""

import math

import numpy as np

from _f2_06 import HE, LAB_D, TOP_TRUE

from phb.figlib import figure, style
from phb.figlib import physics as ph

S = 0.1                               # drawing units per metre in (a)
assert LAB_D == (8.0, 15.0, 40.0) and (HE, TOP_TRUE) == (1.5, 16.5)

ALT = ("Three panels. (a) A tree on level ground at the left, its crown a circle on a trunk. At 8, 15 and 40 m to "
       "the right of its foot are three dots just above the ground, each with a line running up to the top of the "
       "tree; below the ground three dimension lines from the foot of the tree are labelled 8 m, 15 m and 40 m. At "
       "the farthest dot a short dimension line from the ground is labelled h_e. (b) An eye at the left, labelled "
       "eye, and a phone, a long thin rectangle labelled phone, tilted up from it; its lower edge lies on a dashed line labelled to the top. A "
       "horizontal dashed line runs from the eye, and the angle between the two lines is labelled theta. (c) Two "
       "pictures one above the other of a phone lying on a table, labelled table, with a dot at its left end in the "
       "upper one, labelled read, and at its right end in the lower one, labelled read again; between them the "
       "words turn end for end, and a curved arrow on the right runs from the upper to the lower.")


def site(c):
    top = (0, S * TOP_TRUE)
    ph.ground(c, -0.45, S * 43)
    c.polygon([(-0.05, 0), (0.05, 0), (0.05, 1.0), (-0.05, 1.0)], color="ink", width=style.CTRL, fill="muted")
    c.circle((0, S * TOP_TRUE - 0.45), 0.45, color="ink", width=style.CTRL, fill="light")
    c.point(top, color="ink", r=1.6)
    for k, d in enumerate(LAB_D):
        eye = (S * d, S * HE)
        c.segment(eye, top, color="accent", width=style.CTRL)
        c.segment((S * d, 0), eye, color="muted", width=style.CONSTR)
        c.point(eye, color="accent", r=1.6)
        ph.dimension(c, (0, 0), (S * d, 0), f"{d:.0f}\\ \\mathrm{{m}}", offset=-0.35 - 0.35 * k)
    x = S * LAB_D[-1]
    ph.dimension(c, (x, 0), (x, S * HE), r"h_\mathrm{e}", offset=-0.2)


def sight(c):
    th = math.radians(32)
    u, n = (math.cos(th), math.sin(th)), (-math.sin(th), math.cos(th))
    c.circle((0, 0), 0.09, color="ink", width=style.VECTOR, fill="white")
    c.label((0, -0.09), r"\text{eye}", pos="below", gap=3)
    c.segment((0, 0), (2.3 * u[0], 2.3 * u[1]), color="accent", width=style.CTRL, dash="dashed")
    c.label((2.3 * u[0], 2.3 * u[1]), r"\text{to the top}", pos="above left", color="accent", gap=3)
    c.segment((0, 0), (2.2, 0), color="muted", width=style.CTRL, dash="dashed")
    a, b, w = 0.35, 1.75, 0.16
    ua, na = np.array(u), np.array(n)
    pts = [a * ua, b * ua, b * ua + w * na, a * ua + w * na]
    c.polygon(pts, color="ink", width=style.VECTOR, fill="light")
    c.label((pts[2] + pts[3]) / 2, r"\text{phone}", pos="above left", gap=3)
    c.angle((0, 0), (1, 0), u, r"\theta", r=30)


def zero(c):
    w, h, y1 = 1.5, 0.12, 2.0
    for y, end in ((y1, 0), (0, 1)):
        ph.ground(c, -0.1, w + 0.1, y)
        c.polygon([(0, y), (w, y), (w, y + h), (0, y + h)], color="ink", width=style.VECTOR, fill="light")
        c.point((0.12 + end * (w - 0.24), y + h / 2), color="accent", r=1.6)
    c.label((w / 2, y1 + h), r"\text{read}", pos="above", gap=3)
    c.label((w / 2, 1.08), r"\text{turn end for end}", pos="center", color="accent", gap=0)
    c.label((w / 2, h), r"\text{read again}", pos="above", gap=3)
    c.label((w / 2, -0.15), r"\text{table}", pos="below", gap=3)
    # c.arc always runs counterclockwise; this arrow runs clockwise, from the upper phone down to the lower one.
    a = np.radians(np.linspace(70, -70, 40))
    c.path(np.stack([w - 0.2 + 0.75 * np.cos(a), 1.06 + 0.75 * np.sin(a)], axis=1), color="accent",
           width=style.VECTOR, arrow="->")


@figure("f2-06-lab-setup", size=(5.0, 2.6), panels=3, share=False, ratios=(2.0, 1.3, 1), alt=ALT)
def lab_setup(a, b, c):
    site(a)
    sight(b)
    zero(c)
