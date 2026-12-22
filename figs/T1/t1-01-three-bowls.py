"""T1, Chapter 1, fig:tem-three-bowls. Locke's test with three bowls of water (Essay, Book II, Chapter VIII).

Three bowls in a row: hot water (series colour 2), water at room temperature (muted) and cold water (series1). (a) The left
hand rests in the hot bowl and the right hand in the cold bowl. (b) Both hands go into the middle bowl; the left hand,
warmer than the water, feels it cold, and the right hand, colder, feels it warm. The arrows show the flow of energy:
from the left hand into the water, and from the water into the right hand. Not to scale.
"""

import math

from phb.figlib import FULL, figure, style, tint

BOWLS = [(-1.25, "hot", "series2"), (0.0, "room", "muted"), (1.25, "cold", "series1")]
W, H = 0.5, 0.42                  # the half width and the depth of a bowl

ALT = ("Two drawings of three bowls of water in a row: hot on the left, at room temperature in the middle, cold on "
       "the right. (a) The left hand is in the hot bowl and the right hand in the cold bowl. (b) Both hands are in "
       "the middle bowl. The left hand feels the water cold, and an arrow shows energy leaving it; the right hand "
       "feels the same water warm, and an arrow shows energy entering it.")


def bowl(c, x, name, col):
    rim = [(x + W * math.cos(t), H * math.sin(t)) for t in [math.pi + k * math.pi / 40 for k in range(41)]]
    water = [(x + 0.9 * W * math.cos(t), 0.9 * H * math.sin(t)) for t in [math.pi + k * math.pi / 40
                                                                            for k in range(41)]]
    c.polygon([(px, py - 0.04) for px, py in water], fill=tint(col, 0.75), color=tint(col, 0.75),
              width=style.CTRL)
    c.path(rim, color="ink", width=style.CURVE)
    c.text((x, -H), name, pos="below", gap=3, size="footnotesize")


def hand(c, x, tilt=0.0):
    """A hand dipped into the water at x: a rounded palm and an arm up out of the picture."""
    c.rounded_rect(x - 0.09, -0.3, x + 0.09, 0.08, 0.07, color="ink", width=style.VECTOR, fill="white")
    c.path([(x - 0.07, 0.08), (x - 0.07 + tilt, 0.75)], color="ink", width=style.VECTOR)
    c.path([(x + 0.07, 0.08), (x + 0.07 + tilt, 0.75)], color="ink", width=style.VECTOR)


@figure("t1-01-three-bowls", size=(FULL, 1.9), panels=2, alt=ALT)
def three_bowls(a, b):
    for c in (a, b):
        for x, name, col in BOWLS:
            bowl(c, x, name, col)
    hand(a, -1.25)
    hand(a, 1.25)
    a.text((-1.25, 0.75), "left hand", pos="above", gap=2, size="footnotesize")
    a.text((1.25, 0.75), "right hand", pos="above", gap=2, size="footnotesize")
    a.caption = "before"

    hand(b, -0.17, tilt=-0.45)
    hand(b, 0.17, tilt=0.45)
    b.arrow((-0.28, -0.12), (-0.46, -0.12), color="series2", width=style.VECTOR)
    b.arrow((0.46, -0.12), (0.28, -0.12), color="series2", width=style.VECTOR)
    b.text((-0.62, 0.75), "feels cold", pos="above left", gap=2, size="footnotesize")
    b.text((0.62, 0.75), "feels warm", pos="above right", gap=2, size="footnotesize")
    b.caption = "both hands in the middle bowl"
