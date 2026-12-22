"""Q1, Chapter 1, fig:cri-xray-tube. A sketch, not to scale, of Röntgen's arrangement of 1895: cathode rays hit
the glass at the end of the tube; X-rays from that spot pass through a black card and a hand and make a screen
glow, and the bones cast a shadow."""

import math

from phb.figlib import WIDE, figure, style

ALT = ("A sketch of a glass tube with a cathode on the left and an anode at the side. Cathode rays go from the "
       "cathode to the right end of the glass. From the spot where they hit the glass, straight lines of X-rays "
       "spread out to the right through a black card to a screen, which glows. A hand between the card and the "
       "screen casts a shadow of its bones.")

SPOT = (1.6, 0.0)
SCREEN_X, CARD_X, HAND_X = 4.6, 2.5, 3.5


@figure("q1-01-xray-tube", size=(WIDE, 2.4), alt=ALT)
def tube(c):
    bulb = [(1.6 * math.cos(t), 0.7 * math.sin(t)) for t in (2 * math.pi * k / 120 for k in range(120))]
    c.polygon(bulb, fill="#EEF2F7", color="ink", width=style.VECTOR)
    c.arc((-0.9, 0.0), 0.45, 155, 205, color="ink", width=2.0)
    c.path([(-1.33, 0.0), (-2.2, 0.0)], color="ink", width=style.CTRL)
    c.text((-2.2, 0.0), "cathode", pos="left")
    c.polygon([(-0.12, 0.35), (0.12, 0.35), (0.12, 0.69), (-0.12, 0.69)], fill="ink", color="ink",
              width=style.CTRL)
    c.path([(0.0, 0.69), (0.0, 1.15)], color="ink", width=style.CTRL)
    c.text((0.05, 1.15), "anode", pos="right")
    for y in (-0.12, 0.0, 0.12):
        c.arrow((-0.85, y), (1.5, y * 0.2), color="muted", width=style.CTRL, dash="dashed")
    c.text((0.2, -0.45), "cathode rays", pos="center", size="footnotesize")
    c.point(SPOT, color="accent", r=3.0)
    for k in range(-3, 4):
        end = (SCREEN_X, 0.38 * k)
        c.path([SPOT, end], color="accent", width=style.CTRL)
    c.text((2.0, 1.0), "X-rays", pos="center", color="accent")
    c.polygon([(CARD_X - 0.06, -1.3), (CARD_X + 0.06, -1.3), (CARD_X + 0.06, 1.3), (CARD_X - 0.06, 1.3)],
              fill="ink", color="ink", width=style.CTRL)
    c.text((CARD_X, -1.3), "black card", pos="below")
    hand = [(HAND_X + 0.22 * math.cos(t), 0.55 * math.sin(t)) for t in (2 * math.pi * k / 80 for k in range(80))]
    c.polygon(hand, fill="#F3D9C4", color="ink", width=style.CTRL)
    for y in (-0.3, -0.1, 0.1, 0.3):
        c.path([(HAND_X - 0.03, y), (HAND_X + 0.03, y)], color="ink", width=2.4)
    c.text((HAND_X, -0.6), "hand", pos="below")
    c.polygon([(SCREEN_X, -1.3), (SCREEN_X + 0.16, -1.3), (SCREEN_X + 0.16, 1.3), (SCREEN_X, 1.3)],
              fill="#B7EBC6", color="ink", width=style.CTRL)
    for y in (-0.39, -0.13, 0.13, 0.39):
        c.path([(SCREEN_X + 0.02, y - 0.06), (SCREEN_X + 0.02, y + 0.06)], color="ink", width=2.4)
    c.text((SCREEN_X + 0.08, -1.3), "screen", pos="below")
