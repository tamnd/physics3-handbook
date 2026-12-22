"""B1, Chapter 3, fig:bnc-lab-setup, Section 6 (the squash ball lab). The set-up seen from the side. On the left,
three places where the ball rests before a drop: a fridge, the room, and a closed bag in a bowl of warm water; these
icons are not to scale. On the right, to scale in metres: the ball is dropped from h_0 = 1.00 m (from the bottom of
the ball) onto a hard floor, and a phone lies on the floor 50 cm from the point of the drop. The first flight after
the first bounce, the interval tau_1 between the first two clicks, is drawn as a parabola, moved to the right of the
drop so that it does not cover the fall; its height is e_0^2 h_0 = 0.29 m for the warm ball. The next, shorter
flight is grey."""

import numpy as np

from phb.figlib import figure, tint
from phb.figlib import physics as ph

H0, R = 1.00, 0.035            # m
X0, PHONE = 0.30, 0.50          # the drop point; the distance of the phone from it
E0 = 0.539
H1 = E0 * E0 * H0
assert round(H1, 2) == 0.29 and PHONE == 0.50

ALT = ("A side view of the lab. On the left are three small drawings, labelled fridge, room and bag in warm water: a "
       "ball on a shelf in a fridge, a ball on a small table, and a ball in a bag in a bowl of water. An arrow goes "
       "from them to a ball at the top on the right. A line goes down from the ball to a hatched floor, and a "
       "dimension arrow on the right marks the height h 0 = 1.00 m. From the point of the drop a coloured arc rises "
       "and falls to the right and is labelled tau 1; a smaller grey arc follows it. A phone lies flat on the floor, "
       "and a dimension arrow under the floor marks 50 cm from the point of the drop to the phone.")


def flight(c, x0, w, h, color, arrow):
    xs = np.linspace(0, w, 61)
    c.path([(x0 + x, 4 * h * x * (w - x) / (w * w)) for x in xs], color=color, arrow=arrow)


@figure("b1-03-lab-setup", size=(4.6, 2.3), alt=ALT)
def lab_setup(c):
    ball = tint("accent", 0.6)
    # the fridge
    c.rounded_rect(-1.62, 0.55, -1.27, 1.15, 0.03, color="ink", width=0.8)
    c.segment((-1.62, 0.95), (-1.27, 0.95), color="ink", width=0.6)
    c.segment((-1.58, 0.75), (-1.31, 0.75), color="muted", width=0.6)
    c.circle((-1.445, 0.75 + R), R, color="ink", width=0.6, fill=ball)
    c.text((-1.445, 0.52), "fridge", pos="below")
    # the room: a ball on a small table
    c.segment((-1.08, 0.75), (-0.82, 0.75), color="ink", width=1.0)
    c.segment((-1.04, 0.75), (-1.04, 0.55), color="ink", width=0.8)
    c.segment((-0.86, 0.75), (-0.86, 0.55), color="ink", width=0.8)
    c.circle((-0.95, 0.75 + R), R, color="ink", width=0.6, fill=ball)
    c.text((-0.95, 0.52), "room", pos="below")
    # a closed bag in a bowl of warm water
    th = np.linspace(np.pi, 2 * np.pi, 61)
    bowl = [(-0.42 + 0.2 * np.cos(t), 0.80 + 0.22 * np.sin(t)) for t in th]
    c.polygon(bowl, fill=tint("accent", 0.85), color="ink", width=0.8)
    c.rounded_rect(-0.49, 0.62, -0.35, 0.80, 0.03, color="muted", width=0.6)
    c.circle((-0.42, 0.62 + R + 0.01), R, color="ink", width=0.6, fill=ball)
    c.text((-0.42, 0.52), "bag in warm water", pos="below")
    c.path([(-0.15, 0.95), (0.20, 1.03)], color="muted", width=0.8, arrow="->")
    # the drop
    ph.ground(c, -0.3, 1.25, 0.0)
    c.circle((X0, H0 + R), R, color="ink", width=0.8, fill=ball)
    c.path([(X0, H0 - 0.02), (X0, 0.06)], color="muted", width=0.6, dash="dashed", arrow="->")
    c.segment((X0 + R + 0.02, H0), (1.12, H0), color="muted", width=0.4, dash="dashed")
    ph.dimension(c, (1.08, H0), (1.08, 0.0), r"h_0 = 1.00\ \mathrm{m}", offset=0.0)
    flight(c, X0 + 0.04, 0.20, H1, "accent", "->")
    c.label((X0 + 0.14, H1), r"\tau_1", pos="above", color="accent")
    flight(c, X0 + 0.24, 0.11, E0 * E0 * H1, "muted", "->")
    # the phone on the floor
    c.polygon([(X0 + PHONE - 0.05, 0.0), (X0 + PHONE + 0.05, 0.0), (X0 + PHONE + 0.05, 0.025),
               (X0 + PHONE - 0.05, 0.025)], fill="accent", color="accent")
    c.text((X0 + PHONE, 0.04), "phone", pos="above")
    ph.dimension(c, (X0 + PHONE, -0.2), (X0, -0.2), r"50\ \mathrm{cm}", offset=0.0)
