"""E3, Chapter 12, fig:grt-exr-disc (exercise exr:grt-disc-colour). A lamp above a CD on a desk, and an eye, a sketch.

Seen from the side, not to scale. A desk (a long bar) carries a CD lying flat on it, drawn edge on as a thin bar;
its tracks run into the page, so the grating lines are square to the page and the orders spread in the page. A lamp
hangs straight above the disc. Its light comes down square onto the disc (an incoming ray along the normal, drawn a
little to the left of the dashed normal so that both stay visible). The eye looks at the point O of the disc along a
ray at THETA = 40 degrees from the normal (a drawn value; the exercise asks for 25, 40 and 60 degrees), and the arc
between the normal and that ray is labelled theta. A note under the desk says that the tracks run into the page.
No wavelength and no period is printed: the exercise asks for the colours.
"""

import math

import numpy as np

from _e3_12b import W, eye, lamp, ray
from phb.figlib import figure, style

THETA = 40.0
TH = 0.05                                   # the thickness of the disc drawn
O = np.array([0.07, TH])                    # the point of the disc the eye looks at
LAMP = np.array([0.0, 2.15])
S_L = 0.16                                  # the radius of the bulb
X_IN = -0.05                                # the incoming ray, beside the normal
DIR = np.array([math.sin(math.radians(THETA)), math.cos(math.radians(THETA))])
E = O + 1.95 * DIR                          # the eye
assert abs(math.degrees(math.acos(DIR[1])) - THETA) < 1e-9

ALT = ("A side view, not to scale. A CD lies flat on a desk, drawn edge on as a thin bar on a long grey bar. A lamp "
       "hangs straight above the disc, and a ray comes straight down from it onto the disc. A dashed normal stands "
       "on the disc beside that ray. From a point of the disc a second ray rises up and to the right to an eye, "
       "which looks back down along it; the arc between the normal and this ray is labelled theta. A note under the "
       "desk reads: the tracks run into the page.")


@figure("e3-12-exr-disc", size=(W(0.8), 2.4), alt=ALT)
def exr_disc(c):
    # the desk and the disc
    c.path([(-2.3, -0.22), (2.3, -0.22), (2.3, 0.0), (-2.3, 0.0)], color="ink", width=style.CTRL, closed=True,
           fill="muted!30")
    c.path([(-1.0, 0.0), (1.0, 0.0), (1.0, TH), (-1.0, TH)], color="ink", width=style.CONSTR, closed=True,
           fill="muted!70")
    # the lamp and its light, square onto the disc
    lamp(c, LAMP, s=S_L, up=(0.0, -1.0))
    ray(c, (X_IN, LAMP[1] - S_L - 0.03), (X_IN, TH), width=style.CURVE, at=0.5)
    # the normal, the ray to the eye and the angle
    c.segment(O, O + (0.0, 1.55), color="muted", width=style.CONSTR, dash="dashed")
    ray(c, O, E - 0.22 * DIR, width=style.CURVE, at=0.55)
    c.angle(O, E, O + (0.0, 1.0), r"\theta", r=28)
    c.point(O, r=1.4)
    eye(c, E, -DIR)
    # the labels
    c.text(LAMP + (S_L, 0.0), "lamp", pos="right", gap=3)
    c.text(E + (0.0, 0.14), "eye", pos="above", gap=2)
    c.segment((-0.8, TH), (-1.35, 0.55), color="muted", width=style.CONSTR)
    c.text((-1.35, 0.55), "CD", pos="above left", gap=2)
    c.text((1.85, -0.11), "desk", pos="center")
    c.text((0.0, -0.22), "the tracks run into the page", pos="below", gap=3)
