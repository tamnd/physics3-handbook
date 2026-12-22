"""A1, Chapter 2, fig:ems-lab-setup. The set-up of lab:ems-shadows, not to scale.

(a) The shadow part, in an oblique view from the south-west: a stick on a level board, the height L of its tip
measured along a plumb line, and the marks of the shadow of the tip every 10 minutes from 11:00 to 12:30, with the
length s from the foot of the plumb line to the mark of 11:00, and the ray of that moment from the Sun past the tip.
The stick is drawn tilted, since only the height of the tip along the thread counts. The marks are the shadow of a
tip 1.000 m high for the model Sun of the sample record (Hanoi, 15 October 2027: latitude 21.0285 degrees,
declination -8.4209 degrees, local noon 11:42:28); they run from west to east about 0.56 m north of the foot, the
morning marks in the west. (b) The pinhole part, in a side view: the observer with the back to the Sun holds a box
with a sheet of foil with a pinhole on its side toward the Sun; the image of the Sun falls on a white card at the
distance x behind the hole, in the shade of the box.
"""

import math

import numpy as np

from phb.figlib import figure, tint
from phb.figlib import physics as ph

import _a1_02 as k

PHI, DEC, NOON = 21.0285, -8.4209, 11 + 42 / 60 + 28 / 3600
L = 1.000
TIMES = [11 + i / 6 for i in range(10)]                         # 11:00 to 12:30


def sun_dir(t: float) -> np.ndarray:
    """The unit vector toward the model Sun at the local time t (hours): east, north, up."""
    H, f, d = math.radians(15 * (t - NOON)), math.radians(PHI), math.radians(DEC)
    return np.array([-math.cos(d) * math.sin(H),
                     math.cos(f) * math.sin(d) - math.sin(f) * math.cos(d) * math.cos(H),
                     math.sin(f) * math.sin(d) + math.cos(f) * math.cos(d) * math.cos(H)])


def mark(t: float) -> np.ndarray:
    """The shadow of the tip (0, 0, L) on the board at the time t."""
    u = sun_dir(t)
    return np.array([0.0, 0.0, L]) - L / u[2] * u


MARKS = [mark(t) for t in TIMES]
for t, m in zip(TIMES, MARKS):
    z = math.acos(sun_dir(t)[2])
    assert abs(m[2]) < 1e-12 and abs(math.hypot(m[0], m[1]) - L * math.tan(z)) < 1e-12
assert MARKS[0][0] < 0 < MARKS[-1][0] and all(m[1] > 0.55 for m in MARKS)    # morning west, all north
assert abs(math.hypot(*MARKS[0][:2]) - 0.6066) < 1e-4                          # the true value at 11:00 of lab.py

# the oblique view from the south-west: east to the right, north into the page and to the left, up
KN, AN = 0.8, math.radians(25)


def P(p) -> np.ndarray:
    x, y, z = p
    return np.array([x - KN * y * math.cos(AN), KN * y * math.sin(AN) + z])


ALT = ("Two drawings of the set-up of the lab, not to scale. (a) A level board in the Sun, seen from the south-west, "
       "with a stick on it. A plumb line hangs from the tip of the stick to the board, and the height L of the tip is "
       "measured along the thread. A ray from the Sun passes the tip and ends at the shadow of the tip on the "
       "board. Ten marks, one every 10 minutes from 11:00 to 12:30, lie in a row from west to east north of the "
       "stick, and the length s runs from the foot of the plumb line to one mark. (b) A side view of an observer "
       "with the back to the Sun, holding a box with a sheet of foil on its side toward the Sun. The light that "
       "passes the pinhole in the foil makes an image of the Sun on a white card at the distance x behind the hole, "
       "in the shade of the box.")


def shadow_part(c):
    # the board, with its south and west edges, the two seen from the south-west
    x0, x1, y0, y1, th = -0.75, 0.65, -0.45, 0.75, 0.04
    c.path([P((x0, y0, 0)), P((x1, y0, 0)), P((x1, y1, 0)), P((x0, y1, 0))], closed=True, color="ink", width=0.9,
           fill=tint("muted", 0.88))
    c.path([P((x0, y0, 0)), P((x1, y0, 0)), P((x1, y0, -th)), P((x0, y0, -th))], closed=True, color="ink", width=0.6,
           fill=tint("muted", 0.7))
    c.path([P((x0, y0, 0)), P((x0, y1, 0)), P((x0, y1, -th)), P((x0, y0, -th))], closed=True, color="ink", width=0.6,
           fill=tint("muted", 0.6))
    # the north on the board
    n0 = np.array([-0.65, -0.43, 0.0])
    c.arrow(P(n0), P(n0 + (0, 0.25, 0)), color="muted", width=0.5)
    c.text(P(n0 + (0, 0.25, 0)), "N", pos="above", gap=1.5, color="mutedtext")
    # the marks of the shadow of the tip, a small cross each
    for m in MARKS:
        q = P(m)
        c.path([q - (0.022, 0), q + (0.022, 0)], color="ink", width=0.7)
        c.path([q - (0, 0.016), q + (0, 0.016)], color="ink", width=0.7)
    c.label(P(MARKS[0]), r"\text{11:00}", pos="left", gap=4, size="footnotesize", halo=True)
    c.label(P(MARKS[-1]), r"\text{12:30}", pos="above left", gap=2, size="footnotesize", halo=True)
    # the length s from the foot of the plumb line to the mark of 11:00, and the ray of that moment past the tip
    foot, tip = np.zeros(3), np.array([0.0, 0.0, L])
    c.path([P(foot), P(MARKS[0])], color="ink", width=0.5, dash="dashed")
    c.label((P(foot) + P(MARKS[0])) / 2, "s", pos="below", gap=2, halo=True)
    u = sun_dir(TIMES[0])
    c.arrow(P(tip + 0.6 * u), P(MARKS[0]) + (0.012, 0.012), color="accent", width=0.6)
    k.sun(c, P(tip + 0.72 * u), r=0.07, ray=0.05)
    # the stick, tilted, and the plumb line from its tip, with the weight at its foot
    base = np.array([0.1, 0.25, 0.0])
    c.path([P(base), P(tip)], color="ink", width=2.6)
    c.path([P(tip), P((0, 0, 0.07))], color="ink", width=0.4)
    c.path([P((0, 0, 0.07)) + (-0.018, 0), P((0, 0, 0.07)) + (0.018, 0), P((0, 0, 0.02))], closed=True, color="ink",
           width=0.4, fill="ink")
    c.point(P(foot), r=1.3)
    c.text(P(tip), "stick", pos="above left", gap=2, halo=True)
    c.text(P((0, 0, 0.55)), "plumb line", pos="right", gap=3, halo=True)
    # the height L of the tip along the thread
    xd = 0.82
    c.path([P(tip) + (0.03, 0), P(tip) + (xd + 0.05, 0)], color="muted", width=0.3)
    c.path([P(foot) + (0.03, 0), P(foot) + (xd + 0.05, 0)], color="muted", width=0.3)
    ph.dimension(c, P(foot) + (xd, 0), P(tip) + (xd, 0), "L", offset=0.0)
    c.text(P((0.1, y0, -th)), "board", pos="below", gap=2)
    k.not_to_scale(c, (-0.85, -0.32), pos="center")
    c.view(-1.35, 1.05, -0.42, 1.72)
    c.caption = "the shadow part"


def pinhole_part(c):
    alt = math.radians(40)                                     # the drawn altitude of the Sun
    d = np.array([math.cos(alt), -math.sin(alt)])             # the direction of the sunlight
    n = np.array([-d[1], d[0]])                               # across the beam, up and right
    ph.ground(c, -0.7, 2.45, 0.0)
    hand = ph.person(c, (0.0, 0.0), h=1.7, arm=30)
    w, depth = 0.15, 0.25                                      # the box: half across and along the beam
    hole = hand + 0.1 * n - 0.5 * depth * d                    # in the foil on the side toward the Sun
    box = [hole + w * n, hole - w * n, hole - w * n + depth * d, hole + w * n + depth * d]
    xcard = 1.5
    card = hole + xcard * d
    # the shade of the box, along the sunlight down to the ground
    ends = [e + e[1] / -d[1] * d for e in (box[1], box[0])]
    c.region([box[0], box[1], ends[0], ends[1]], color="muted", k=0.85)
    c.path(box, closed=True, color="ink", width=0.8, fill="white")
    c.path([hole + w * n, hole + 0.02 * n], color="ink", width=1.8)
    c.path([hole - w * n, hole - 0.02 * n], color="ink", width=1.8)
    # the Sun and its light on the foil, and the beam through the hole to the card
    k.sun(c, hole - 1.55 * d, r=0.12, ray=0.07)
    for s in (0.1, -0.1):
        c.arrow(hole - 1.2 * d + s * n, hole - 0.06 * d + s * n, color="accent", width=0.5)
    c.path([hole, card], color="accent", width=0.6)
    # the card on its stand, in the shade, with the image
    hc = 0.12
    assert hc < w and abs(np.dot(card - hole, n)) < 1e-12              # the card lies in the shade of the box
    c.path([card + hc * n, card - hc * n], color="ink", width=1.6)
    stand = card + 0.02 * d
    c.path([stand, (stand[0], 0.0)], color="ink", width=0.6)
    c.path([card - 0.04 * n - 0.025 * d, card + 0.04 * n - 0.025 * d], color="accent", width=2.4)
    ph.dimension(c, hole, card, "x", offset=0.32)
    c.text(hole + w * n, "foil with pinhole", pos="above right", gap=2, halo=True)
    c.text(box[2], "box", pos="below", gap=3, halo=True)
    c.text(card + hc * n, "white card", pos="right", gap=4, halo=True)
    c.text((-0.3, 0.55), "observer", pos="left", gap=3)
    k.not_to_scale(c, (1.95, -0.3), pos="center")
    c.view(-1.0, 2.45, -0.42, 2.85)
    c.caption = "the pinhole part"


@figure("a1-02-lab-setup", size=(5.25, 2.7), panels=2, share=False, ratios=(1.0, 1.15), alt=ALT)
def lab_setup(a, b):
    shadow_part(a)
    pinhole_part(b)
