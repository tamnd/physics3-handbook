"""T1, Chapter 7, fig:sdl-one-way. Three processes that go one way.

(a) A block slides on a floor with the speed v, slows and stops; the block and the floor at the place where it
rubbed grow warm. (b) A hot brick touches a cold one and heat Q flows from the hot to the cold until both are at the
same temperature. (c) A glass of water at 80 °C and one at 20 °C, of equal mass, are mixed to water at 50 °C, the
mean. The first law allows each one backward. Asserted: the mixed temperature.
"""

from _t1_06 import rect

from phb.figlib import FULL, figure, style, tint

T_MIX = (80 + 20) / 2
assert T_MIX == 50

HOT, COLD, MID = tint("series5", 0.6), tint("series1", 0.6), tint("series5", 0.82)

ALT = ("Three small drawings. (a) A block on a floor, drawn dashed at the left with an arrow v, and solid further "
       "right where it has stopped. The floor under it is marked warm. (b) Two bricks side by side, one hot and one "
       "cold, with an arrow Q from the hot one to the cold one. (c) Two glasses of water, at 80 and at 20 degrees "
       "Celsius, and an arrow to one larger glass at 50 degrees.")


def glass(c, x, y, w, h, fill, text):
    """A glass of water of width w and height h standing on y, with its temperature."""
    c.polygon([(x - w / 2, y), (x + w / 2, y), (x + w / 2, y + 0.8 * h), (x - w / 2, y + 0.8 * h)], fill=fill,
              color=None)
    c.path([(x - w / 2, y + h), (x - w / 2, y), (x + w / 2, y), (x + w / 2, y + h)], color="ink", width=style.CURVE)
    c.label((x, y), text, pos="below", gap=3)


@figure("t1-07-one-way", size=(FULL, 1.5), panels=3, alt=ALT)
def one_way(a, b, c):
    # (a) the block
    a.path([(-0.2, 0.0), (2.4, 0.0)], color="ink", width=style.CURVE)
    a.path([(0.0, 0.0), (0.6, 0.0), (0.6, 0.4), (0.0, 0.4)], closed=True, color="ink", width=style.CTRL,
           dash="dashed")
    a.arrow((0.65, 0.2), (1.1, 0.2), label="v", pos="above")
    rect(a, 1.5, 0.0, 2.1, 0.4, tint("muted", 0.75))
    a.path([(0.6, -0.03), (2.1, -0.03)], color=HOT, width=2.4)
    a.text((1.35, -0.05), "warm", pos="below", gap=3)
    a.caption = "friction"
    # (b) the bricks
    rect(b, 0.0, 0.0, 0.8, 0.45, HOT)
    rect(b, 0.8, 0.0, 1.6, 0.45, COLD)
    b.text((0.4, 0.0), "hot", pos="below", gap=3)
    b.text((1.2, 0.0), "cold", pos="below", gap=3)
    b.arrow((0.55, 0.65), (1.05, 0.65), label="Q", pos="above")
    b.path([(-0.1, -0.35), (-0.1, -0.35)])
    b.caption = "heat flow"
    # (c) the glasses
    glass(c, 0.0, 0.0, 0.35, 0.55, HOT, r"80\,^\circ\mathrm{C}")
    glass(c, 0.6, 0.0, 0.35, 0.55, COLD, r"20\,^\circ\mathrm{C}")
    c.arrow((0.95, 0.3), (1.35, 0.3))
    glass(c, 1.8, 0.0, 0.5, 0.75, MID, r"50\,^\circ\mathrm{C}")
    c.caption = "mixing"
