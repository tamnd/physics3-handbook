"""S15, Chapter 12, fig:amo-diver (02). A diver in the air seen from the side, as a simple stick shape, with the axis
of the somersault through the middle of the body, seen end on. (a) The layout: the body straight, the arms along the
sides. (b) The tuck: the knees pulled to the chest and the hands on the shins. Round each axis, a curved arrow in the
accent shows the angle turned in the same short time: 50 degrees in the layout (omega_1) and four times as much,
200 degrees, in the tuck (omega_2), since the moment of inertia is about four times smaller. Under each shape, the
moment of inertia of the rough estimate in 02: about 14 kg m^2 (a thin rod of 60 kg and 1.7 m about its middle) and
about 3.5 kg m^2 (a solid ball of 60 kg and radius 0.38 m) (DV_* of _s15_12a.py).
"""

import numpy as np
from _s15_12a import DV_I_LAYOUT, DV_I_TUCK, axis_mark, turn_arrow, unit

from phb.figlib import figure, style

assert f"{DV_I_LAYOUT:.0f}" == "14" and f"{DV_I_TUCK:.1f}" == "3.5"
assert f"{DV_I_LAYOUT / DV_I_TUCK:.0f}" == "4"

ALT = ("Two panels with a diver in the air seen from the side, drawn as a simple stick shape. The axis of the turn "
       "is a small circle with a dot at the middle of the body. (a) Layout: the body is straight and the arms lie "
       "along the sides. A short curved arrow in colour, labelled omega 1, goes a little way round the axis. Under "
       "the body: I about 14 kilogram metres squared. (b) Tuck: the knees are pulled up to the chest and the hands "
       "hold the shins, and the head is bent toward the knees. The arms are drawn thinner, in grey. A curved arrow in colour, labelled omega 2, goes more than half way round the axis. Under "
       "the body: I about 3.5 kilogram metres squared.")

LIMB, TRUNK, ARM = 2.4, 5.0, 1.6                 # widths in points: the legs, the trunk, the arms (muted grey)
HEAD_TUCK = 28.0                                 # (b) the direction from the shoulders to the head, degrees
TILT = 12.0                                      # (a) the tilt of the straight body, degrees
SWEEP1 = 50.0                                    # degrees turned in the layout in the drawn time
SWEEP2 = SWEEP1 * round(DV_I_LAYOUT / DV_I_TUCK)  # four times as far in the tuck
assert SWEEP2 == 200.0
YLAB = -0.62                                     # the height of the labels of I


def rot(p, a):
    u, n = unit(a), unit(a + 90)
    return tuple(p[0] * u + p[1] * n)


def limb(c, pts, color, width):
    """A polyline with round caps and round joins: a dot of the line's half width at every point."""
    pts = [tuple(p) for p in pts]
    for p, q in zip(pts, pts[1:]):                 # separate segments, so a sharp knee has no long mitre spike
        c.segment(p, q, color=color, width=width)
    for p in pts:
        c.point(p, color=color, r=width / 2)


def layout(c):
    # The front of the body is on the clockwise side of the line from the hips to the shoulders, as in (b), where
    # the knees come up on that side; so the arm lies on that side too, below the trunk.
    P = {k: rot(v, TILT) for k, v in dict(foot=(-0.86, 0.0), hip=(-0.08, 0.0), sh=(0.44, 0.0), head=(0.56, 0.0),
                                           hand=(-0.12, -0.075), arm=(0.42, -0.03)).items()}
    limb(c, [P["foot"], P["hip"]], "ink", LIMB)
    limb(c, [P["hip"], P["sh"]], "ink", TRUNK)
    limb(c, [P["arm"], P["hand"]], "muted", ARM)
    c.circle(P["head"], 0.10, color="ink", width=style.VECTOR, fill="white")


def tuck(c):
    hip, sh = np.array([-0.12, -0.12]), np.array([0.06, 0.20])
    d = (sh - hip) / np.linalg.norm(sh - hip)
    head = sh + 0.115 * unit(HEAD_TUCK)             # the head bent forward, toward the knees
    # the thighs folded up against the chest, the shins folded back down, the feet near the seat, the hands on
    # the shins
    knee, foot = (0.17, 0.09), (-0.01, -0.16)
    hand = (foot[0] + 0.75 * (knee[0] - foot[0]), foot[1] + 0.75 * (knee[1] - foot[1]))  # near the knee, clear of the axis
    limb(c, [hip, knee, foot], "ink", LIMB)
    limb(c, [hip, sh], "ink", TRUNK)
    limb(c, [sh - 0.02 * d, hand], "muted", ARM)
    c.circle(tuple(head), 0.09, color="ink", width=style.VECTOR, fill="white")


@figure("s15-12-diver", size=(4.2, 2.1), panels=2, ratios=(1.55, 1.0), alt=ALT)
def diver(a, b):
    a.caption = "layout"
    b.caption = "tuck"
    layout(a)
    turn_arrow(a, (0.0, 0.0), 0.62, 90 - SWEEP1 / 2, 90 + SWEEP1 / 2, color="accent")
    a.label(tuple(0.62 * unit(90)), r"\omega_1", pos="above", gap=3.0, color="accent")
    axis_mark(a, (0.0, 0.0), 0.04)
    a.label((0.0, YLAB), r"I \approx 14\ \mathrm{kg\,m^2}", pos="center")

    o = np.array([0.05, 0.05])
    tuck(b)
    turn_arrow(b, tuple(o), 0.52, -10, -10 + SWEEP2, color="accent")
    b.label(tuple(o + 0.52 * unit(90)), r"\omega_2", pos="above", gap=3.0, color="accent")
    axis_mark(b, tuple(o), 0.04)
    b.label((0.05, YLAB), r"I \approx 3.5\ \mathrm{kg\,m^2}", pos="center")
