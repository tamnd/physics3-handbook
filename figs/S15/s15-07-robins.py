"""S15, Chapter 7, fig:mom-robins: Robins's ballistic pendulum, after his words in New Principles of Gunnery (1742),
Proposition VIII, not a copy of his plate. Two poles of the frame meet at the axis. The iron pendulum hangs from it,
faced low down with a thick piece of wood that catches the ball. A ribbon fixed to the bottom of the pendulum
passes between two steel edges on a brace across the frame, and its slack lies below. A gun stands on the left, and
a ball flies toward the wood. The dashed outline is the pendulum swung up by PHI_DRAW of _s15_07f.py (larger than
his swing, so that it can be seen); the chord c joins the two places of the bottom of the pendulum.
"""

import math

import numpy as np

from _s15_03a import open_arrow
from _s15_07f import PHI_DRAW

from phb.figlib import figure, style
from phb.figlib import physics as ph

AX = np.array([2.2, 3.0])           # the axis
R_BOT, R_WOOD = 2.4, 2.1            # the bottom of the pendulum and the middle of the wood, below the axis
IW = 0.05                           # half the width of the iron
WW, WH = 0.25, 0.24                 # half the width and half the height of the wood
YB, YE = 0.3, 0.45                  # the brace and the steel edges

ALT = ("Two poles of a frame lean together and meet at the top at a small circle marked axis. A narrow bar marked "
       "iron hangs down from the axis, and a block marked wood is fixed on its lower part. Below the bottom of the "
       "bar, a ribbon runs down between two small wedges marked steel edges, which stand on a brace across the "
       "frame; the rest of the ribbon lies loose below. On the left, a gun marked gun points to the right, and a "
       "small ball with an open arrow flies toward the wood. A dashed outline shows the bar and the block swung up "
       "to the right. A thin straight line marked c joins the bottom of the bar at rest and the bottom of the "
       "dashed bar.")


def turn(p, phi):
    """The point p turned about the axis by phi degrees, counter-clockwise."""
    t = math.radians(phi)
    d = np.asarray(p, float) - AX
    return AX + np.array([d[0] * math.cos(t) - d[1] * math.sin(t), d[0] * math.sin(t) + d[1] * math.cos(t)])


def pendulum(c, phi=0.0, dashed=False):
    """The iron and the wood, turned by phi degrees; gives back the bottom of the pendulum."""
    x, yb, yw = AX[0], AX[1] - R_BOT, AX[1] - R_WOOD
    upper = [(x - IW, yw + WH), (x - IW, AX[1] - 0.06), (x + IW, AX[1] - 0.06), (x + IW, yw + WH)]
    lower = [(x - IW, yw - WH), (x - IW, yb), (x + IW, yb), (x + IW, yw - WH)]
    wood = [(x - WW, yw - WH), (x + WW, yw - WH), (x + WW, yw + WH), (x - WW, yw + WH)]
    upper, lower, wood = ([tuple(turn(p, phi)) for p in pts] for pts in (upper, lower, wood))
    if dashed:
        for pts in (upper, lower):
            c.path(pts, color="muted", width=style.CTRL, dash="dashed")
        c.path(wood, color="muted", width=style.CTRL, dash="dashed", closed=True)
    else:
        for pts in (upper, lower):
            c.path(pts, color="ink", width=style.CTRL, closed=True, fill="muted!70")
        c.path(wood, color="ink", width=style.CURVE, closed=True, fill="muted!25")
    return turn((x, yb), phi)


@figure("s15-07-robins", size=(4.0, 2.55), alt=ALT)
def fig(c):
    ph.ground(c, -0.55, 4.05, 0.0)
    for foot in ((0.5, 0.0), (3.9, 0.0)):
        c.path([foot, tuple(AX)], color="ink", width=style.CURVE)
    xl = 0.5 + 1.7 * YB / 3.0
    c.path([(xl, YB), (4.4 - xl, YB)], color="ink", width=style.CURVE)
    c.path([(AX[0] - 0.05, YB), (AX[0] - 0.05, YE - 0.07), (AX[0] + 0.05, YE - 0.07), (AX[0] + 0.05, YB)],
           color="ink", width=style.CTRL)

    pendulum(c, PHI_DRAW, dashed=True)
    bot = pendulum(c)
    c.text(tuple(AX + (-0.07, 1.0 - R_WOOD - 0.1)), "iron", pos="left", gap=3)
    c.text((AX[0], AX[1] - R_WOOD), "wood", pos="center")
    c.circle(tuple(AX), 0.05, color="ink", width=style.CTRL, fill="white")
    c.text(tuple(AX), "axis", pos="right", gap=8)

    # the ribbon through the steel edges, its slack below the brace
    c.path([tuple(bot), (AX[0], YE), (AX[0], YB - 0.05), (AX[0] - 0.12, 0.17), (AX[0] + 0.12, 0.08),
            (AX[0] + 0.32, 0.12)], color="ink", width=style.CTRL)
    for s in (-1, 1):
        c.path([(AX[0] + s * 0.012, YE), (AX[0] + s * 0.13, YE + 0.05), (AX[0] + s * 0.13, YE - 0.05)],
               color="ink", width=style.CTRL, closed=True, fill="muted!70")
    c.text((AX[0] - 0.16, YE), "steel edges", pos="left", gap=3)
    c.text((AX[0] + 0.36, 0.1), "ribbon", pos="right", gap=3)

    top = turn(bot, PHI_DRAW)
    c.path([tuple(bot), tuple(top)], color="ink", width=style.CONSTR)
    c.label(tuple((bot + top) / 2 + (0.15, -0.03)), "c", pos="below", gap=2)

    # the gun and the ball
    yg = AX[1] - R_WOOD
    c.path([(-0.05, yg - 0.03), (0.55, yg - 0.03), (0.55, yg + 0.03), (-0.05, yg + 0.03)], color="ink",
           width=style.CTRL, closed=True, fill="muted!70")
    c.path([(-0.05, yg - 0.03), (-0.45, yg - 0.15), (-0.45, yg - 0.03), (-0.05, yg + 0.03)], color="ink",
           width=style.CTRL, closed=True, fill="muted!40")
    c.text((0.1, yg - 0.12), "gun", pos="below", gap=3)
    ph.ball(c, (1.35, yg), 0.045)
    open_arrow(c, (1.43, yg), (1.8, yg), w=0.025, head=0.1)
