"""T1, Chapter 3, fig:hwk-opening. Joule's paddle-wheel apparatus, after his paper of 1850, not to scale.

A can of water stands on the floor, closed by a lid. An upright axle carries a paddle wheel inside the can: three
rows of turning vanes, with two rows of fixed vanes on the walls of the can between them, which stop the water from
turning as a whole. Above the lid the axle carries a drum. Two cords, wound round the drum, run out to the left and
to the right over two pulleys on posts, and each carries a weight. As the weights fall (the arrows below them)
the cords turn the drum and the paddle wheel. A thermometer goes through the lid into the water above the vanes.
"""

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

WATER = tint("series1", 0.8)
PART = tint("muted", 0.5)
W, H, TOP = 0.65, 1.3, 1.15          # the half width and the height of the can, and the level of the water
TURN = (0.22, 0.5, 0.78)             # the heights of the turning vanes
FIXED = (0.36, 0.64)                 # the heights of the fixed vanes
DRUM = (-0.28, 1.95, 0.28, 2.3)
PX, PY, PR = 1.95, 2.1, 0.17         # the pulleys at x = -PX and PX
WX, WY0, WY1 = PX + PR, 0.55, 1.0    # the weights hang at x = -WX and WX
TX = 0.42                            # the thermometer
CORD = DRUM[3] - 0.03
assert abs(CORD - (PY + PR)) < 1e-9  # the cords run level from the drum to the tops of the pulleys
assert TURN[-1] + 0.03 < TOP - 0.2 and max(FIXED) < TURN[-1]

ALT = ("A sketch of Joule's apparatus. A can of water stands on the floor. An upright axle carries a paddle wheel "
       "inside it: three rows of vanes that turn, with fixed vanes on the walls of the can between them. Above the "
       "lid the axle carries a drum. Two cords run from the drum to the left and to the right, over two pulleys on "
       "posts, and each holds a weight. Arrows show the weights falling. A thermometer goes through the lid into the "
       "water.")


def rect(c, x0, y0, x1, y1, fill, color="ink", width=style.CTRL):
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=fill, color=color, width=width)


@figure("t1-03-opening", size=(FULL, 2.9), alt=ALT)
def opening(c):
    ph.ground(c, -2.7, 2.7, 0.0)
    # the water, the vanes, the can and its lid
    c.polygon([(-W, 0), (W, 0), (W, TOP), (-W, TOP)], fill=WATER, color=None)
    for y in FIXED:
        rect(c, -W, y - 0.025, -W + 0.18, y + 0.025, PART)
        rect(c, W - 0.18, y - 0.025, W, y + 0.025, PART)
    for y in TURN:
        rect(c, -0.4, y - 0.03, 0.4, y + 0.03, "ink")
    c.path([(-W, H), (-W, 0), (W, 0), (W, H)], color="ink", width=style.CURVE)
    rect(c, -W - 0.07, H, W + 0.07, H + 0.08, PART, width=style.VECTOR)
    # the axle and the drum
    c.path([(0, 0.12), (0, DRUM[3] + 0.05)], color="ink", width=style.CURVE)
    rect(c, *DRUM, tint("muted", 0.7), width=style.VECTOR)
    # the cords over the pulleys to the weights
    for s in (-1, 1):
        ph.pulley(c, (s * PX, PY), r=PR, support=(s * PX, 0.0))
        ph.rope(c, [(s * DRUM[2], CORD), (s * PX, CORD)])
        c.arc((s * PX, PY), PR, 0 if s > 0 else 90, 90 if s > 0 else 180, color="ink", width=style.VECTOR)
        ph.rope(c, [(s * WX, PY), (s * WX, WY1)])
        rect(c, s * WX - 0.15, WY0, s * WX + 0.15, WY1, PART, width=style.VECTOR)
        c.arrow((s * WX, WY0 - 0.06), (s * WX, WY0 - 0.4), color="ink", width=style.VECTOR)
    # the thermometer
    c.rounded_rect(TX - 0.03, 1.0, TX + 0.03, 2.0, 0.03, color="ink", width=style.CTRL, fill="white")
    c.path([(TX, 1.0), (TX, 1.55)], color="ink", width=1.2)
    c.circle((TX, 0.98), 0.05, color="ink", width=style.CTRL, fill="ink")
    # the names of the parts
    c.text((-WX - 0.15, (WY0 + WY1) / 2), "weight", pos="left", gap=3)
    c.text((PX, PY + PR), "pulley", pos="above", gap=3)
    c.text((0, DRUM[3] + 0.05), "drum", pos="above", gap=2)
    c.text((TX + 0.03, 1.85), "thermometer", pos="right", gap=3)
    c.path([(-0.3, 0.5), (-0.95, 0.5)], color="ink", width=style.CTRL)
    c.text((-0.95, 0.5), "paddle wheel", pos="left", gap=2)
    c.path([(W - 0.08, 0.64), (0.95, 0.64)], color="ink", width=style.CTRL)
    c.text((0.95, 0.64), "fixed vane", pos="right", gap=2)
    c.path([(0.5, 0.1), (0.95, 0.1)], color="ink", width=style.CTRL)
    c.text((0.95, 0.1), "water", pos="right", gap=2)
