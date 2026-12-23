"""E3, Chapter 6, fig:frs-lab-setup. The set-up of the lab, seen from the side and not to scale.

A sheet of glass lies flat on black cloth on a table. The laptop stands behind it (to the left) with its screen
tilted back and a white window on it. The eye looks at the reflection of the window in the glass through a polarizer
sheet held across the ray, its axis vertical (in the page, so it passes p light). The ray leaves the window, reflects
at the point O on the glass and reaches the eye; the angle theta_1 is marked between the normal at O and the
reflected ray. The eye is at height h above the glass (a dotted line carries the level of the glass out under the
eye) and at the distance x from O along the table, so that tan theta_1 = x / h; the drawing uses theta_1 = 56.2
degrees, the angle of the lab (not marked as a number).
"""

import math

import numpy as np

from _e3_06 import W, eye, ray
from phb.figlib import figure, style
from phb.figlib import physics as ph

T1 = 56.2
G = 0.14                                    # the top of the glass above the table
XE = 4.0                                    # the distance x of the eye from O
HE = XE / math.tan(math.radians(T1))        # its height h above the glass
O = np.array([0.0, G])
E = O + np.array([XE, HE])
HINGE = np.array([-2.0, 0.08])
TILT = math.radians(15.0)                   # the screen leans back by this from the vertical
SCR = np.array([-math.sin(TILT), math.cos(TILT)])
SLEN = 2.2


def _hit():
    """Where the ray from O, mirrored, meets the front of the screen: O + s (-sin T1, cos T1) = HINGE + u SCR."""
    d = np.array([-math.sin(math.radians(T1)), math.cos(math.radians(T1))])
    m = np.column_stack([d, -SCR])
    s, u = np.linalg.solve(m, HINGE - O)
    return O + s * d, u


HIT, U_HIT = _hit()
assert 0.3 < U_HIT < SLEN - 0.3

ALT = ("The set-up of the lab seen from the side. A sheet of glass lies flat on black cloth on a table. A laptop "
       "stands to the left with its screen tilted back and a white window on it. A ray leaves the window, reflects "
       "from the glass at a point O and rises to an eye on the right, which looks through a polarizer sheet held "
       "across the ray with its axis vertical. A dashed normal stands at O, and the angle theta 1 is marked between "
       "it and the reflected ray. The eye is at the height h above the glass and at the distance x from O along "
       "the table.")


@figure("e3-06-lab-setup", size=(W(1.0), 2.8), alt=ALT)
def lab_setup(c):
    # the table, the cloth and the glass
    c.path([(-3.3, -0.22), (5.0, -0.22), (5.0, 0.0), (-3.3, 0.0)], color="ink", width=style.CTRL, closed=True,
           fill="muted!30")
    c.path([(-0.8, 0.0), (1.9, 0.0), (1.9, 0.06), (-0.8, 0.06)], color="ink", width=style.CONSTR, closed=True,
           fill="ink!85")
    c.path([(-0.6, 0.06), (1.6, 0.06), (1.6, G), (-0.6, G)], color="ink", width=style.CONSTR, closed=True,
           fill="accent!12")
    # the laptop: the base on the table and the screen leaning back from the hinge
    c.path([(HINGE[0], 0.0), (-1.0, 0.0), (-1.0, HINGE[1]), (HINGE[0], HINGE[1])], color="ink", width=style.CTRL,
           closed=True, fill="muted!60")
    nrm = np.array([SCR[1], -SCR[0]])       # the front of the screen faces the glass
    th = 0.07
    top = HINGE + SLEN * SCR
    c.path([HINGE, top, top - th * nrm, HINGE - th * nrm], color="ink", width=style.CTRL, closed=True,
           fill="ink!70")
    w0, w1 = HIT - 0.32 * SCR, HIT + 0.32 * SCR
    c.path([w0, w1, w1 + 0.05 * nrm, w0 + 0.05 * nrm], color="ink", width=style.CONSTR, closed=True, fill="white")
    # the ray, the normal and the angle
    d_eye = (E - O) / np.linalg.norm(E - O)
    sheet = E - 0.55 * d_eye
    ray(c, HIT + 0.05 * nrm, O, width=style.CURVE, at=0.5)
    ray(c, O, sheet, width=style.CURVE, at=0.55)
    c.segment(sheet, E - 0.2 * d_eye, color="accent", width=style.CURVE)
    c.segment(O, O + (0, 1.3), color="muted", width=style.CONSTR, dash="dashed")
    c.angle(O, E, O + (0, 1.3), r"\theta_1", r=26)
    c.point(O, r=1.6)
    c.label(O + 0.42 * np.array([math.cos(math.radians(118)), math.sin(math.radians(118))]), "O", pos="center")
    # the polarizer across the ray, with its axis vertical, and the eye
    across = np.array([-d_eye[1], d_eye[0]])
    c.path([sheet - 0.34 * across - 0.03 * d_eye, sheet + 0.34 * across - 0.03 * d_eye,
            sheet + 0.34 * across + 0.03 * d_eye, sheet - 0.34 * across + 0.03 * d_eye], color="ink",
           width=style.CONSTR, closed=True, fill="muted!45")
    c.arrow(sheet + (0, -0.2), sheet + (0, 0.2), color="ink", width=style.VECTOR, both=True)
    eye(c, E, -d_eye)
    # h and x, with the level of the glass carried out under the eye
    c.segment((3.7, G), (4.7, G), color="muted", width=style.CONSTR, dash="dotted")
    c.segment(E + (0, -0.16), (XE, G), color="muted", width=style.CONSTR, dash="dotted")
    ph.dimension(c, (4.4, G), (4.4, G + HE), "h", offset=-0.25)
    ph.dimension(c, (0.0, -0.22), (XE, -0.22), "x", offset=-0.3)
    # the labels
    c.text(top, "laptop", pos="above", gap=3)
    q = w1 + 0.05 * nrm
    c.segment(q, (-1.4, 2.1), color="muted", width=style.CONSTR)
    c.text((-1.4, 2.1), "white window", pos="right", gap=2)
    c.text((1.1, G), "glass", pos="above", gap=3)
    c.segment((1.75, 0.03), (2.3, 0.5), color="muted", width=style.CONSTR)
    c.text((2.3, 0.5), "black cloth", pos="right", gap=2)
    c.text(sheet + 0.34 * across, "polarizer", pos="left", gap=6)
    c.text(E + (0, 0.14), "eye", pos="above", gap=2)
