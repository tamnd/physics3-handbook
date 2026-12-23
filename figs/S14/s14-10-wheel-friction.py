"""S14, Chapter 10, fig:frc-wheel-friction (sec:frc-roads). The friction of the road on a tyre while the car moves to
the right. (a) A driven wheel: the engine turns it, the bottom of the tyre would slide backward on smooth ice, so the
friction of the road points forward. (b) A braking wheel: the brake slows it, the bottom of the tyre would slide
forward on smooth ice, so the friction of the road points backward. In each panel a curved arrow shows the turning
(clockwise), an open ink arrow the motion of the car, the friction (kind "friction") starts at the point of contact,
and a dashed ink arrow below the ground shows the slide on smooth ice. No numbers.
"""

import numpy as np

from _s14_02a import open_arrow
from _s14_10b import wheel

from phb.figlib import figure, style
from phb.figlib import physics as ph

R = 0.45

ALT = ("Two panels, each a wheel on hatched ground with a curved arrow above it that turns clockwise, and an open "
       "arrow to the right of it, marked motion. (a) The words the engine turns it are above the curved arrow. From "
       "the point where the tyre touches the ground, an arrow points forward, to the right, marked friction of the "
       "road. Below the ground a dashed arrow points backward, marked slide on smooth ice. (b) The words the brake "
       "slows it are above the curved arrow. From the point of contact, an arrow points backward, to the left, "
       "marked friction of the road. Below the ground a dashed arrow points forward, marked slide on smooth ice.")


def panel(c, driven):
    c.view(-1.0, 1.35, -0.7, 1.45)
    ph.ground(c, -0.85, 0.85, 0.0)
    wheel(c, (0.0, R), R)
    c.arc((0.0, R), R + 0.13, 55, 125, color="ink", width=style.CTRL, arrow="<-")
    c.text((0.0, 2 * R + 0.2), "the engine turns it" if driven else "the brake slows it", pos="above", gap=3)
    open_arrow(c, (0.62, R), (1.05, R), color="ink", w=0.035, head=0.13)
    c.text((0.835, R + 0.05), "motion", pos="above", gap=3)
    s = 1 if driven else -1
    p = np.array([0.0, 0.0])
    tip = ph.force(c, p, (s * 0.42, 0.0), kind="friction")
    c.text(tuple(p + (s * 0.21, 0.0)), "friction of the road", pos="below", gap=12, color=ph.FORCES["friction"])
    c.arrow(tuple(p + (0.0, -0.42)), tuple(p + (-s * 0.42, -0.42)), color="ink", width=style.CTRL, dash="dashed")
    c.text(tuple(p + (-s * 0.21, -0.42)), "slide on smooth ice", pos="below", gap=3)
    return tip


@figure("s14-10-wheel-friction", size=(5.3, 2.2), panels=2, aspect="equal", alt=ALT)
def wheel_friction(a, b):
    a.caption = "driven wheel"
    panel(a, True)
    b.caption = "braking wheel"
    panel(b, False)
