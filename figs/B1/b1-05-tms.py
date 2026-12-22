"""B1, Chapter 5, fig:bik-tms, Section 4 (self-stability). The two-mass-skate bicycle of Kooijman and others (2011),
from the side, the front to the right, not to scale. Each wheel has a second wheel above it, off the ground, that
spins the other way, so that each pair has no spin angular momentum. The steering axis is nearly upright and meets
the ground a little behind the front contact: the trail is negative (-4 mm in the paper, drawn larger here). A mass
on the front frame sits ahead of the steering axis, and a mass on the back frame sits above the back wheel."""

import math

import numpy as np

from phb.figlib import figure
from phb.figlib import physics as ph

W, R, RU, UP, HEAD = 1.0, 0.1, 0.07, 0.19, 83.0
TH = math.radians(HEAD)
U = np.array([-math.cos(TH), math.sin(TH)])        # along the steering axis, up and back
GP = np.array([W - 0.05, 0.0])                     # the axis meets the ground behind the front contact
M_F = GP + 0.66 * U / math.sin(TH) + np.array([0.2, 0.0])
M_B = np.array([0.12, 0.62])
assert GP[0] < W and M_F[0] > (GP + 0.66 * U / math.sin(TH))[0]

ALT = ("A small bicycle from the side, not to scale, with the front to the right, on a hatched ground. It has two "
       "small wheels on the ground. Just above each wheel, joined to its axle and off the ground, is a second, "
       "smaller wheel. Curved arrows show that each lower wheel spins clockwise and each upper wheel counterclockwise. "
       "A dashed steering axis, nearly upright, meets the ground a little behind the front contact; below the "
       "ground a thin line joins this short distance to the label c less than 0. A rod on the front frame carries a "
       "quartered circle, a mass, ahead of the steering axis, and a second mass sits on the back frame above the "
       "back wheel.")


def spin(c, p, r, cw: bool):
    c.arc(p, 0.62 * r, 30.0, 150.0, color="ink", width=0.7, arrow="<-" if cw else "->")


@figure("b1-05-tms", size=(3.4, 2.3), alt=ALT)
def tms(c):
    ph.ground(c, -0.25, 1.3, 0.0)

    def ax(y):
        return GP + (y / math.sin(TH)) * U

    ra, fa = np.array([0.0, R]), np.array([W, R])
    ru, fu = ra + (0, UP), fa + (0, UP)
    c.segment(GP - 0.05 * U, ax(0.95), color="muted", width=0.8, dash="dashed")
    c.path([ru, ax(0.45)], color="ink", width=1.2)
    c.path([ru, M_B, ax(0.8)], color="ink", width=1.2)
    c.path([ax(0.45), ax(0.8)], color="ink", width=2.4)
    c.path([ax(0.45), fu], color="ink", width=1.4)
    c.path([ax(0.66), M_F], color="ink", width=1.2)
    for p, q in ((ra, ru), (fa, fu)):
        c.path([p, q], color="ink", width=1.0)
        c.circle(p, R, color="ink", width=1.4, fill="white")
        c.circle(q, RU, color="ink", width=1.4, fill="white")
        spin(c, p, R, cw=True)
        spin(c, q, RU, cw=False)
    ph.cm_mark(c, M_F, r=0.04)
    ph.cm_mark(c, M_B, r=0.04)
    c.point((W, 0), r=1.6)
    c.segment((GP[0] + 0.025, -0.06), (1.15, -0.14), color="muted", width=0.5)
    c.segment(GP - (0, 0.03), (W, -0.03), color="muted", width=0.8)
    c.label((1.15, -0.14), r"c < 0", pos="right")
    c.view(-0.25, 1.3, -0.25, 1.05)
