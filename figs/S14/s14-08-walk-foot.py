"""S14, Chapter 8, fig:trd-walk-foot (sec:trd-walking). The push of the ground on a bare foot, in its two parts: the
up push of the surface (the normal force, Chapter 9, colour of kind "normal") and the friction of the ground
(Chapter 10, colour of kind "friction"). (a) At the push-off the heel is up and the toes press on the ground: the
foot would slide backward, so the friction points forward. (b) Just after the landing the toes are up and the heel
presses on the ground: the foot would slide forward, so the friction points backward. A dashed ink arrow shows the
slide that the friction opposes, as on smooth ice. Not to scale; no values.
"""

import math

import numpy as np

from phb.figlib import figure, style
from phb.figlib import physics as ph

ALT = ("Two panels, each a bare foot and a lower leg seen from the side, walking to the right on hatched ground. "
       "(a) The heel is lifted and the toes press on the ground. From the toes a long arrow points up, marked up "
       "push of the surface, and a shorter arrow points forward, marked friction of the ground. Below the ground a "
       "dashed arrow points backward, marked slide on smooth ice. (b) The toes are lifted and the heel presses on "
       "the ground. From the heel a long arrow points up, marked up push of the surface, and a shorter arrow points "
       "backward, marked friction of the ground. Below the ground a dashed arrow points forward, marked slide on "
       "smooth ice.")

# a bare foot facing right in its own coordinates: the sole on y = 0 from the heel (0.04) to the toes (0.6)
# the smooth outline starts and ends in the middle of the sole, so that it closes there
FOOT = [(0.25, 0.0), (0.45, 0.0), (0.57, 0.005), (0.62, 0.035), (0.6, 0.065), (0.47, 0.085), (0.3, 0.13),
        (0.19, 0.18), (0.17, 0.22), (0.05, 0.22), (0.01, 0.16), (0.0, 0.05), (0.04, 0.0), (0.25, 0.0)]
SHIN = [(0.03, 0.17), (0.18, 0.17), (0.165, 0.5), (0.025, 0.5)]


def foot(c, pivot, contact, angle):
    """The foot turned by `angle` degrees about the point `pivot` of its sole (foot coordinates), with that point
    put at `contact` on the ground."""
    a = math.radians(angle)
    rot = np.array([[math.cos(a), -math.sin(a)], [math.sin(a), math.cos(a)]])

    def P(q):
        return tuple(np.asarray(contact) + rot @ (np.asarray(q) - np.asarray(pivot)))

    c.path([P(q) for q in SHIN], color="ink", width=style.VECTOR, closed=True, fill="muted!25")
    c.path([P(q) for q in FOOT], color="ink", width=style.VECTOR, closed=True, fill="muted!25", smooth=True)


def panel(c, push_off):
    p = np.array([0.25, 0.0])
    ph.ground(c, -0.3 if push_off else -0.2, 0.75 if push_off else 0.85, 0.0)
    if push_off:
        foot(c, (0.55, 0.0), p, -28)
    else:
        foot(c, (0.06, 0.0), p, 22)
    s = 1 if push_off else -1
    ph.force(c, p, (0, 0.7), kind="normal")
    ph.force(c, p, (s * 0.38, 0), kind="friction")
    c.text(tuple(p + (0, 0.7)), "up push of the surface", pos="above", gap=3)
    c.text(tuple(p + (s * 0.38, 0)), "friction of the ground", pos="below", gap=17)
    c.arrow(tuple(p + (0, -0.36)), tuple(p + (-s * 0.42, -0.36)), color="ink", width=style.CTRL, dash="dashed")
    c.text(tuple(p + (-s * 0.21, -0.36)), "slide on smooth ice", pos="below", gap=3)


@figure("s14-08-walk-foot", size=(5.3, 2.4), panels=2, alt=ALT)
def walk_foot(a, b):
    panel(a, True)
    panel(b, False)
