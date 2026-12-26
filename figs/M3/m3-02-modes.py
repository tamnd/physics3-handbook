"""M3, Chapter 2, fig:lag-modes. The two normal modes of the double pendulum of rulers from ex:lag-ruler-modes,
drawn at the largest swing to each side (ink to the right, light grey to the left): (a) the slow mode, theta_2 =
1.43 theta_1, with theta_1 = 12 degrees; (b) the fast mode, theta_2 = -2.10 theta_1, with theta_1 = 8 degrees. The
angles are larger than small, so that the shapes show."""

import math

import _m3_02 as k
from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

AMP = (math.radians(12), math.radians(8))
ALT = ("Two panels, each with the double pendulum of rulers at its two largest swings, one drawn in black and one "
       "in light grey. (a) Both rulers lean the same way, the lower one a little more. (b) The rulers lean "
       "opposite ways, the lower one about twice as much, so that the lower ruler turns about a point near its "
       "middle.")


@figure("m3-02-modes", size=(0.75 * FULL, 2.4), panels=2, alt=ALT)
def modes(a, b):
    for cv, amp, shape, name in ((a, AMP[0], k.SHAPES[0], r"slow mode, $\omega_1$"),
                                 (b, AMP[1], k.SHAPES[1], r"fast mode, $\omega_2$")):
        cv.view(-0.95, 0.95, -2.1, 0.2)
        ph.ceiling(cv, -0.3, 0.3, 0.12)
        cv.segment((0, 0.12), (0, 0.0), color="ink", width=ph.PART)
        cv.segment((0, 0), (0, -2.0), color="muted", width=style.CTRL, dash="dashed")
        k.rulers(cv, -amp, -shape * amp, fill=tint("ink", 0.93), color=tint("ink", 0.6), width=style.CONSTR)
        k.rulers(cv, amp, shape * amp)
        cv.caption = name
