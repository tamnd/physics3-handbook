"""R1, Chapter 1, fig:gal-ship. Galileo's cabin below decks, after the Second Day of the Dialogue (Drake 1967).

Two panels with the same cabin: a bottle hangs from the ceiling and lets drops fall into a narrow jar below it, a
bowl of water with a fish stands on a table, and two butterflies fly. (a) The ship at anchor. (b) The ship moves
smoothly to the right at v, shown by the arrow over the hull and the wake: the drops still fall straight into the jar.
"""

import math

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

ALT = ("Two drawings of the same cabin below the deck of a ship. A bottle hangs from the ceiling and drops fall "
       "straight down from it into a narrow jar on the floor; a fish swims in a bowl on a table; two butterflies "
       "fly. In the first drawing the ship lies at anchor on calm water. In the second an arrow marked v shows the "
       "ship moving smoothly to the right, with a wake behind it, and everything in the cabin looks the same.")


def butterfly(c, p, s=0.12):
    x, y = p
    for sgn in (-1, 1):
        c.polygon([(x, y), (x + sgn * s, y + 0.8 * s), (x + sgn * 1.1 * s, y - 0.3 * s)], color="ink",
                  width=style.CONSTR, fill=tint("series4", 0.6))
    c.segment((x, y - 0.25 * s), (x, y + 0.35 * s), color="ink", width=style.CTRL)


def cabin(c, moving: bool):
    # the hull and the water
    c.polygon([(-0.3, 0.0), (4.3, 0.0), (3.9, -0.55), (0.1, -0.55)], color="ink", width=ph.PART,
              fill=tint("muted", 0.75))
    xs = [-0.9 + 0.05 * i for i in range(115)]
    c.path([(x, -0.42 + 0.03 * math.sin(6 * x)) for x in xs], color="muted", width=style.CTRL)
    if moving:
        c.arrow((1.3, 2.35), (2.7, 2.35), color="ink", width=1.1)
        c.label((2.0, 2.35), "v", pos="above")
        for k in range(3):
            c.segment((-0.35 - 0.25 * k, -0.33 - 0.04 * k), (-0.75 - 0.25 * k, -0.33 - 0.04 * k), color="muted",
                      width=style.CTRL)
    # the cabin
    c.polygon([(0.0, 0.0), (4.0, 0.0), (4.0, 2.0), (0.0, 2.0)], color="ink", width=ph.PART, fill="white")
    # the bottle and the drops into the jar
    c.segment((1.0, 2.0), (1.0, 1.78), color="ink", width=style.CTRL)
    c.polygon([(0.9, 1.78), (1.1, 1.78), (1.1, 1.5), (1.03, 1.45), (0.97, 1.45), (0.9, 1.5)], color="ink",
              width=ph.PART, fill=tint("series1", 0.7))
    for y in (1.25, 0.95, 0.65):
        c.point((1.0, y), r=1.3, color="series1")
    c.path([(0.88, 0.45), (0.88, 0.0)], color="ink", width=ph.PART)
    c.path([(1.12, 0.45), (1.12, 0.0)], color="ink", width=ph.PART)
    # the table, the bowl and the fish
    c.segment((2.4, 0.6), (3.6, 0.6), color="ink", width=ph.PART)
    for x in (2.5, 3.5):
        c.segment((x, 0.6), (x, 0.0), color="ink", width=ph.PART)
    c.arc((3.0, 0.92), 0.32, 200, 340, color="ink", width=ph.PART)
    c.polygon([(3.0 + 0.32 * math.cos(math.radians(a)), 0.92 + 0.32 * math.sin(math.radians(a)))
               for a in range(200, 341, 10)], color=None, fill=tint("series1", 0.8))
    c.polygon([(2.88, 0.8), (3.05, 0.86), (3.12, 0.8), (3.05, 0.74)], color="ink", width=style.CONSTR,
              fill=tint("series2", 0.5))
    c.polygon([(2.88, 0.8), (2.8, 0.86), (2.8, 0.74)], color="ink", width=style.CONSTR, fill=tint("series2", 0.5))
    butterfly(c, (2.1, 1.55))
    butterfly(c, (3.2, 1.7))


@figure("r1-01-ship", size=(FULL, 1.9), panels=2, alt=ALT)
def ship(a, b):
    cabin(a, False)
    a.caption = "at anchor"
    cabin(b, True)
    b.caption = "moving smoothly"
