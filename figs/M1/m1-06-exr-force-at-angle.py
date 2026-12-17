"""M1, Chapter 6, exr:force-at-angle. A suitcase pulled 40 m along a level floor by a strap at 35 degrees with a
tension of 60 N."""

import math

from _m1_06 import box, force, ground

from phb.figlib import HALF, figure, style

ALT = ("A suitcase on a level floor. A strap leaves its front top corner at 35 degrees above the horizontal, and an "
       "arrow along the strap shows the tension F_T of 60 newtons. An arrow below the floor shows the displacement of "
       "40 metres to the right.")


@figure("m1-06-exr-force-at-angle", size=(HALF, 1.6), alt=ALT)
def suitcase(c):
    ground(c, -0.3, 3.4, 0.0)
    box(c, 0.6, 0.0, 1.0, 0.6, label=None)
    c.segment((0.45, 0.6), (0.45, 0.72), color="ink", width=style.VECTOR)
    c.segment((0.75, 0.6), (0.75, 0.72), color="ink", width=style.VECTOR)
    c.segment((0.45, 0.72), (0.75, 0.72), color="ink", width=style.VECTOR)
    p = (1.1, 0.55)
    a = math.radians(35)
    q = (p[0] + 1.2 * math.cos(a), p[1] + 1.2 * math.sin(a))
    c.segment(p, q, color="ink", width=style.VECTOR)
    force(c, q, (0.8 * math.cos(a), 0.8 * math.sin(a)), r"\mathbf{F}_T", pos="right")
    c.helper(p, (p[0] + 1.0, p[1]))
    c.angle(p, (p[0] + 1, p[1]), q, r"35^\circ", r=18)
    c.arrow((0.1, -0.45), (2.4, -0.45), color="ink", width=style.VECTOR, label=r"\Delta\mathbf{r},\ 40\ \mathrm{m}",
            pos="right")
