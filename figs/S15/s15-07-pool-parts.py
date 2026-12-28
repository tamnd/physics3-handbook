"""S15, Chapter 7, fig:mom-pool-parts (ex:mom-pool): the velocities after the hit, with their components, at 1 unit
for each m/s. (a) Ball 1: 1.73 m/s at 30 degrees, components 1.50 and 0.87 m/s. (b) Ball 2: 1.0 m/s at -60 degrees,
components 0.50 and -0.87 m/s. The y components cancel, and the x components add to 2.0 m/s, the velocity of ball 1
before the hit. The momenta are m times these velocities.
"""

import numpy as np

from _s15_03a import open_arrow
from _s15_07d import P1X, P1Y, P2X, P2Y, PTH1, PTH2

from phb.figlib import figure
from phb.figlib import physics as ph

assert f"{P1X:.2f} {P1Y:.2f} {P2X:.2f} {P2Y:.2f}" == "1.50 0.87 0.50 -0.87"

ALT = ("Two panels, each with axes x to the right and y up. (a) An open arrow v 1 prime from the origin, up and to "
       "the right at 30 degrees, with its components: a thin arrow along x, marked v 1 x prime = 1.50 m/s, and a "
       "thin arrow up along y, marked v 1 y prime = 0.87 m/s; dashed lines join their tips to the tip of v 1 prime. "
       "(b) An open arrow v 2 prime from the origin, down and to the right at 60 degrees below x, with its "
       "components: a thin arrow along x, marked v 2 x prime = 0.50 m/s, and a thin arrow down along y, marked "
       "v 2 y prime = -0.87 m/s.")


def part(c, vx, vy, th, name, lx, ly, ang):
    o = np.array([0.0, 0.0])
    c.path([(-0.15, 0.0), (1.85, 0.0)], color="muted", width=0.5, arrow="->")
    c.path([(0.0, -1.05), (0.0, 1.05)], color="muted", width=0.5, arrow="->")
    c.label((1.85, 0.0), "x", pos="right", color="muted", gap=2)
    c.label((0.0, 1.05), "y", pos="above", color="muted", gap=2)
    if vy > 0:
        ph.components(c, o, (vx, vy), labels=(lx, ly), pos=("below", "left"))
    else:                                 # the short x part: its name right of its tip, clear of the y axis
        ph.components(c, o, (vx, vy), labels=(None, ly), pos=("above", "left"))
        c.label((vx, 0.0), lx, pos="above right", gap=3)
    open_arrow(c, o, (vx, vy), w=0.03, head=0.12)
    c.label((vx, vy), name, pos="above right" if vy > 0 else "below right", gap=3)
    if vy > 0:
        c.angle(o, (1.0, 0.0), (vx, vy), label=ang, r=22)
    else:
        c.angle(o, (vx, vy), (1.0, 0.0), label=None, r=14)   # its name right of the dashed line, clear of it
        c.label((vx, -0.2), ang, pos="right", gap=3)


@figure("s15-07-pool-parts", size=(4.68, 1.9), panels=2, alt=ALT)
def fig(a, b):
    a.caption = "ball 1"
    b.caption = "ball 2"
    assert (PTH1, PTH2) == (30.0, -60.0)
    part(a, P1X, P1Y, PTH1, "v_1'", r"v_{1x}' = 1.50\,\mathrm{m/s}", r"v_{1y}' = 0.87\,\mathrm{m/s}", r"30^\circ")
    part(b, P2X, P2Y, PTH2, "v_2'", r"v_{2x}' = 0.50\,\mathrm{m/s}", r"v_{2y}' = -0.87\,\mathrm{m/s}", r"60^\circ")
