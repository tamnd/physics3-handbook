"""S14, Chapter 4, fig:ffa-well. The depth of a well from the sound of a stone (ex:ffa-well). A stone is let go at
the top and falls to the water; the sound of the splash comes back up to the ear. The timer runs from the release
to the sound. Not to scale.
"""

import math

from _s14_04a import stone

from phb.figlib import figure, style
from phb.figlib import physics as ph

X0, X1 = 0.5, 2.7          # the inner walls of the shaft
TOP, WATER = 2.3, 0.35
XS, XW = 0.8, 2.35         # the path of the stone and of the sound

ALT = ("A cut through the ground shows a deep shaft with water at the bottom. A stone is drawn at the top of the "
       "shaft, with a dashed arrow down to the water, marked stone falls. Near the other wall a wavy arrow goes up "
       "from the water to the top, marked sound comes up. A double arrow outside the shaft, from the top to the "
       "water, is marked h.")


@figure("s14-04-well", size=(3.6, 2.6), alt=ALT)
def well(c):
    ph.ground(c, 0.0, X0, TOP)
    ph.ground(c, X1, 3.4, TOP)
    ph.wall(c, X0, WATER - 0.15, TOP, side="left")
    ph.wall(c, X1, WATER - 0.15, TOP, side="right")
    c.region([(X0, WATER - 0.15), (X1, WATER - 0.15), (X1, WATER), (X0, WATER)], color="accent", k=0.35)
    c.path([(X0, WATER), (X1, WATER)], color="accent", width=style.CURVE)
    stone(c, (XS, TOP - 0.08), s=0.2)
    c.path([(XS, TOP - 0.2), (XS, WATER + 0.05)], color="ink", width=style.CONSTR, dash="dashed", arrow="->")
    wave = [(XW + 0.04 * math.sin(i * 0.9), WATER + 0.1 + (TOP - WATER - 0.25) * i / 60) for i in range(61)]
    c.path(wave, color="ink", width=style.CTRL, arrow="->")
    c.text((XS, 1.6), "stone falls", pos="right", gap=6)
    c.text((XW, 1.0), "sound comes up", pos="left", gap=8)
    ph.dimension(c, (X1 + 0.35, TOP), (X1 + 0.35, WATER), "h")
