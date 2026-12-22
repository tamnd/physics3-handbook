"""S14, Chapter 8, fig:trd-walk-fbd (ex:trd-walker). REAL DATA (data/S14/walking-grf) at t = 0.500 s, when only the
left foot is on the force plate. (a) The walker: the back (left) leg stands on the plate, the right leg swings
forward in the air.
(b) The free-body diagram of the walker as one system, to scale (the same scale for the three forces): the weight
728.9 N down, the up push of the ground 749.3 N, the friction of the ground 84.6 N forward. The sideways part, 30.1
N, is left out, as in the text. Colours of the kinds "weight", "normal" and "friction".
"""

import numpy as np

from _s14_08b import EX_FWD, EX_UP, EX_W

from phb.figlib import figure, style
from phb.figlib import physics as ph

assert (EX_W, EX_UP, EX_FWD) == (728.9, 749.3, 84.6)
K = 1.5 / 800                     # the scale of panel (b): 1.5 units of the drawing for 800 N

ALT = ("Two panels. (a) A stick person walks to the right. The back leg stands on a flat plate in the floor, marked "
       "force plate, and the foot on it is marked left foot; the front leg swings forward in the air. (b) A dot "
       "with three arrows: a long arrow down marked weight, a long arrow up of nearly the same length marked up push "
       "of the ground, and a short arrow to the right marked friction of the ground.")


def stride(c, foot, h=1.6):
    """A stick person in the middle of a step, walking to the right, the back foot at `foot` (on the ground) and the
    front foot in the air. Gives back the middle of the body."""
    x, y = foot
    hip = np.array([x + 0.16 * h, y + 0.48 * h])
    neck = hip + (0.05 * h, 0.3 * h)
    hr = 0.11 * h
    c.circle(tuple(neck + (0.01 * h, hr + 0.02 * h)), hr, color="ink", width=style.VECTOR, fill="white")
    c.path([tuple(hip), tuple(neck)], color="ink", width=style.CURVE)
    c.path([tuple(hip), (x, y + 0.01 * h), (x + 0.08 * h, y)], color="ink", width=style.CURVE)       # stance leg
    knee = hip + (0.14 * h, -0.2 * h)
    ankle = knee + (-0.02 * h, -0.2 * h)
    c.path([tuple(hip), tuple(knee), tuple(ankle), tuple(ankle + (0.07 * h, 0.0))], color="ink", width=style.CURVE)
    sh = neck - (0, 0.05 * h)
    c.path([tuple(sh), tuple(sh + (0.12 * h, -0.27 * h))], color="ink", width=style.CURVE)
    c.path([tuple(sh), tuple(sh + (-0.14 * h, -0.25 * h))], color="ink", width=style.CURVE)
    return hip + (0.02 * h, 0.12 * h)


@figure("s14-08-walk-fbd", size=(5.3, 2.6), panels=2, ratios=(1.0, 1.0), share=False, alt=ALT)
def walk_fbd(a, b):
    ph.ground(a, -0.6, 1.4, 0.0)
    a.path([(-0.2, 0.0), (0.5, 0.0), (0.5, -0.1), (-0.2, -0.1)], color="ink", width=style.VECTOR, closed=True,
           fill="muted!40")
    a.text((0.15, -0.1), "force plate", pos="below", gap=10)
    foot = np.array([0.05, 0.0])
    stride(a, foot)
    a.text(tuple(foot + (-0.05, 0.08)), "left foot", pos="left", gap=3)

    o = np.array([0.0, 0.0])
    b.point(tuple(o), r=2.4)
    ph.force(b, o, (0, -K * EX_W), kind="weight")
    ph.force(b, o, (0, K * EX_UP), kind="normal")
    ph.force(b, o, (K * EX_FWD, 0), kind="friction")
    b.text(tuple(o + (0, -K * EX_W)), "weight", pos="right", gap=4)
    b.text(tuple(o + (0, K * EX_UP)), "up push of the ground", pos="right", gap=4)
    b.text(tuple(o + (K * EX_FWD, 0)), "friction of the ground", pos="right", gap=4)
