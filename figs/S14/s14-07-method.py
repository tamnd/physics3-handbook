"""S14, Chapter 7, fig:snd-method. The five steps of the method of sec:snd-method for a box that a person pushes
along a level floor, in five small drawings side by side, each under the name of its step. (1) The person, the box
and the floor; a dashed circle marks the box as the one body. (2) The box with its four forces from its middle: the
push of the hand (forward), the friction of the floor (back), the weight (down) and the push of the floor (up), named
by the bodies that exert them. (3) The box as a dot on an axis x, positive forward; the two forces along the axis
marked + and -, the two forces up and down grey (they balance). (4) The two forces along the axis head to tail and the
net force. (5) The box with the net force and its acceleration, a = F_net / m. A sketch, no numbers: the push of the
hand 0.60 units, the friction 0.35 units, so the net force is 0.25 units forward.
"""

import math

from _s14_03a import acc_arrow

from phb.figlib import figure, style
from phb.figlib import physics as ph

PUSH, FRIC, UPDN = 0.60, 0.35, 0.42     # the lengths of the arrows (a sketch)
NET = PUSH - FRIC
BW, BH = 0.36, 0.28                     # the box
XS = [0.35, 1.55, 2.75, 3.85, 4.85]     # the middle of each drawing
TOP = 1.05                              # the height of the names of the steps

ALT = ("Five small drawings in a row, each under the name of a step. 1, one body: a stick person pushes a box along "
       "a floor, and a dashed circle goes round the box. 2, its forces: the box with four arrows from its middle, "
       "a long one forward marked hand, a shorter one back marked floor, one down marked Earth and one up marked "
       "floor. 3, an axis: the box as a dot above an arrow marked x; the forward force is marked plus and the "
       "backward force minus, and the up and down arrows are grey. 4, the sum: the forward arrow, then the backward "
       "arrow from its head, and a thick arrow from the first tail to the last head, marked F net. 5, solve: the box "
       "with the thick net force arrow and a thin arrow above it, both forward, marked a equals F net over m.")


def dashed_circle(c, p, r):
    pts = [(p[0] + r * math.cos(2 * math.pi * k / 72), p[1] + r * math.sin(2 * math.pi * k / 72)) for k in range(73)]
    c.path(pts, color="ink", width=style.CONSTR, dash="dashed")


@figure("s14-07-method", size=(5.3, 1.75), alt=ALT)
def method(c):
    for x, name in zip(XS, ("1 one body", "2 its forces", "3 an axis", "4 the sum", "5 solve"), strict=True):
        c.text((x, TOP), name, pos="center")

    # 1: the scene
    hand = ph.person(c, (XS[0] - 0.33, -0.25), h=0.85, arm=-50.0, lean=0.07)
    b1 = 2 * (hand[1] + 0.25) - 0.05           # a box as high as twice the hand, so that the hand meets its side
    m1 = (hand[0] + 0.2, -0.25 + b1 / 2)
    ph.ground(c, XS[0] - 0.5, m1[0] + 0.4, -0.25)
    ph.block(c, m1, 0.4, b1)
    dashed_circle(c, m1, 0.36)

    # 2: the forces, named by the bodies that exert them
    m2 = (XS[1], 0.25)
    ph.block(c, m2, BW, BH)
    tip = ph.force(c, m2, (PUSH, 0.0), kind="push")
    c.text((m2[0] + PUSH - 0.12, m2[1]), "hand", pos="above", gap=5)
    tip = ph.force(c, m2, (-FRIC - 0.12, 0.0), kind="friction")
    c.text(tip, "floor", pos="below", gap=3, color="series2")
    tip = ph.force(c, m2, (0.0, -UPDN), kind="weight")
    c.text(tip, "Earth", pos="right", gap=3, color="series1")
    tip = ph.force(c, m2, (0.0, UPDN), kind="normal")
    c.text(tip, "floor", pos="right", gap=3, color="series3")
    c.point(m2, r=1.4)

    # 3: an axis
    m3 = (XS[2] - 0.05, 0.25)
    c.path([(m3[0], m3[1] + 0.06), (m3[0], m3[1] + UPDN)], color="muted", width=ph.FORCE, arrow="->")
    c.path([(m3[0], m3[1] - 0.06), (m3[0], m3[1] - UPDN)], color="muted", width=ph.FORCE, arrow="->")
    ph.force(c, m3, (PUSH * 0.8, 0.0), kind="push")
    c.label((m3[0] + PUSH * 0.8, m3[1]), "+", pos="right", gap=2)
    ph.force(c, m3, (-FRIC * 0.8, 0.0), kind="friction")
    c.label((m3[0] - FRIC * 0.8, m3[1]), "-", pos="left", gap=2, color="series2")
    c.point(m3, r=1.6)
    c.path([(m3[0] - 0.45, -0.35), (m3[0] + 0.55, -0.35)], color="ink", width=style.AXIS, arrow="->")
    c.label((m3[0] + 0.55, -0.35), "x", pos="right", gap=2)
    c.tick((m3[0], -0.35), (0, 1))

    # 4: head to tail
    x0 = XS[3] - 0.35
    ph.force(c, (x0, 0.45), (PUSH, 0.0), kind="push")
    c.path([(x0 + PUSH, 0.45), (x0 + PUSH, 0.25)], color="muted", width=style.CONSTR, dash="dotted")
    ph.force(c, (x0 + PUSH, 0.25), (-FRIC, 0.0), kind="friction")
    c.path([(x0, 0.55), (x0, -0.1)], color="muted", width=style.CONSTR)
    c.path([(x0 + NET, 0.25), (x0 + NET, -0.05)], color="muted", width=style.CONSTR, dash="dotted")
    c.arrow((x0, -0.05), (x0 + NET, -0.05), color="ink", width=1.8)
    c.label((x0 + NET / 2, -0.07), r"F_\text{net}", pos="below", gap=3)

    # 5: solve
    m5 = (XS[4] - 0.1, 0.25)
    ph.ground(c, m5[0] - 0.45, m5[0] + 0.55, m5[1] - BH / 2)
    ph.block(c, m5, BW, BH)
    c.arrow(m5, (m5[0] + BW / 2 + NET + 0.05, m5[1]), color="ink", width=1.8)
    c.label((m5[0] + BW / 2 + NET + 0.05, m5[1]), r"F_\text{net}", pos="right", gap=2)
    acc_arrow(c, (m5[0] - 0.1, m5[1] + BH / 2 + 0.15), (m5[0] + 0.35, m5[1] + BH / 2 + 0.15))
    c.label((m5[0] + 0.35, m5[1] + BH / 2 + 0.15), "a", pos="right", gap=2)
    c.label((m5[0] + 0.05, -0.35), r"a = F_\text{net}/m", pos="below", gap=2)
