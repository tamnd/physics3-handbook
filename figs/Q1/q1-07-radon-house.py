"""Q1, Chapter 7, fig:dcy-radon-house. How radon gets into a house: a sketch in cut, not to scale. Radon-222 comes
from the radium in the rock, rises through the soil and enters through a crack in the floor slab and through the gap
around a pipe. The warm air that rises in the house and leaves through the roof draws soil gas in at the floor."""

import math

import numpy as np

from phb.figlib import WIDE, figure, style

ALT = ("A sketch in cut of a house on soil. Below the house, rock labelled uranium and radium. Wavy arrows labelled "
       "Rn-222 rise from the rock through the soil. They enter the house through a crack in the floor slab and "
       "through a gap around a pipe. Inside, a room labelled Rn and its daughters Po-218, Pb-214, Bi-214, Po-214. A "
       "small figure of a person stands in the room. A dashed arrow labelled warm air rises inside the house and "
       "leaves through a gap in the roof.")

GROUND, ROCK = 3.0, 1.3            # the top of the soil and the top of the rock
SLAB = 3.25                        # the top of the floor slab
X0, X1, EAVE, APEX = 2.0, 8.0, 5.6, 7.2
CRACK = (3.95, 4.15)               # the crack in the slab
PIPE, GAP = (6.55, 6.75), (6.25, 6.85)  # the pipe and the hole in the slab around it

# the daughters in the room: the chain from radon-222 down to polonium-214, by alpha (A - 4) and beta (A same) steps
DAUGHTERS = [(84, 218), (82, 214), (83, 214), (84, 214)]
assert [a for _, a in DAUGHTERS] == [222 - 4, 222 - 8, 222 - 8, 222 - 8]
assert [z for z, _ in DAUGHTERS] == [86 - 2, 86 - 4, 86 - 3, 86 - 2]
assert CRACK[1] < GAP[0] and GAP[0] < PIPE[0] < PIPE[1] < GAP[1]


def roof_y(x):
    """The height of the roof line above x."""
    return APEX - (APEX - EAVE) * abs(x - 5.0) / 3.4


def wavy(c, x, y0, y1, straight):
    """A wavy arrow up from (x, y0) to (x, y1); the last `straight` of it is straight, to pass a narrow gap."""
    ys = np.linspace(y0, y1 - straight, 60)
    pts = [(x + 0.12 * math.sin(2 * math.pi * (y - y0) / 0.6), y) for y in ys]
    pts += [(x, y1 - straight + 0.15), (x, y1)]
    c.path(pts, color="series2", width=style.VECTOR, arrow="->")


@figure("q1-07-radon-house", size=(WIDE, 3.3), alt=ALT)
def house(c):
    # the ground: rock below, soil above
    c.region([(0, 0), (10, 0), (10, ROCK), (0, ROCK)], color="muted", k=0.55)
    c.region([(0, ROCK), (10, ROCK), (10, GROUND), (0, GROUND)], color="muted", k=0.85)
    c.segment((0, GROUND), (X0 - 0.15, GROUND), color="ink", width=style.CURVE)
    c.segment((X1 + 0.15, GROUND), (10, GROUND), color="ink", width=style.CURVE)
    c.text((5.0, 0.62), "uranium and radium", halo=True)
    c.text((9.0, 2.2), "soil", halo=True)
    # the floor slab, cut at the crack and around the pipe
    for a, b in ((X0 - 0.15, CRACK[0]), (CRACK[1], GAP[0]), (GAP[1], X1 + 0.15)):
        c.region([(a, GROUND), (b, GROUND), (b, SLAB), (a, SLAB)], color="ink", k=0.45, edge="ink")
    # the walls and the roof, with an opening near the top on the right
    c.path([(X0, SLAB), (X0, roof_y(X0))], color="ink", width=style.CURVE)
    c.path([(X1, SLAB), (X1, roof_y(X1))], color="ink", width=style.CURVE)
    c.path([(1.6, roof_y(1.6)), (5.0, APEX), (6.1, roof_y(6.1))], color="ink", width=style.CURVE)
    c.path([(6.55, roof_y(6.55)), (8.4, roof_y(8.4))], color="ink", width=style.CURVE)
    # the pipe: down through the slab into the soil and out to the right
    c.path([(PIPE[0], 4.0), (PIPE[0], 1.75), (10, 1.75)], color="ink", width=style.VECTOR)
    c.path([(PIPE[1], 4.0), (PIPE[1], 1.95), (10, 1.95)], color="ink", width=style.VECTOR)
    # radon from the rock, through the soil, into the house
    wavy(c, 4.05, 0.95, 4.15, 1.4)      # three waves in the soil, straight through the slab
    wavy(c, 6.4, 0.95, 4.15, 1.4)
    c.label((5.22, 2.15), r"{}^{222}\mathrm{Rn}", pos="center", color="series2", halo=True)
    # the room
    c.text((5.0, 5.2), "Rn and its daughters", pos="center")
    c.label((5.0, 4.72), r",\ ".join(rf"{{}}^{{{a}}}\mathrm{{{s}}}" for s, (_, a) in
                                     zip(("Po", "Pb", "Bi", "Po"), DAUGHTERS)), pos="center")
    # a person standing on the floor
    px = 2.75
    c.circle((px, 4.72), 0.15, color="ink", width=style.VECTOR)
    c.path([(px, 4.57), (px, 3.95)], color="ink", width=style.VECTOR)
    c.path([(px - 0.25, 3.25), (px, 3.95), (px + 0.25, 3.25)], color="ink", width=style.VECTOR)
    c.path([(px - 0.3, 4.05), (px, 4.42), (px + 0.3, 4.05)], color="ink", width=style.VECTOR)
    # warm air up through the house and out at the roof
    c.path([(7.25, 3.7), (7.25, 5.0), (6.9, 5.8), (6.33, 6.45), (6.2, 7.3)], color="series1", width=style.VECTOR,
           dash="dashed", arrow="->", smooth=True)
    c.text((6.4, 7.3), "warm air", pos="right")
