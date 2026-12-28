"""R1, Chapter 5, fig:std-moon and ex:std-moon. The flashes on the Moon and on the Earth, in seconds and light seconds.

The Earth rests at x = 0 and the Moon at x = 384 400 km = 1.282 light seconds. The flash M on the Moon at ct = 0 sends
light along the dashed ray to the Earth, which it reaches at ct = 1.282 (a lightlike pair). The flash L1 on the Earth
at ct = 1.000 lies below the ray: s^2 = 1 - 1.644 = -0.644, a spacelike pair. The flash L2 at ct = 2.000 lies above
it: s^2 = 4 - 1.644 = 2.356, a timelike pair. The line from M to L2 is the world line of a rocket at 0.641c toward the
Earth, whose clock reads sqrt(2.356) = 1.535 s between the two flashes.
"""

import math

from _r1_05 import axes_st, light

from phb.figlib import FULL, figure, style

C = 299792.458
D = 384400 / C
assert round(D, 3) == 1.282
assert round(1.0 - D * D, 3) == -0.644 and round(4.0 - D * D, 3) == 2.356
assert round(D / 2.0, 3) == 0.641 and round(math.sqrt(4.0 - D * D), 3) == 1.535

ALT = ("A spacetime diagram of the frame of the Earth and the Moon, with x across in light seconds and c t up in "
       "seconds, from 0 to about 2.3. The Earth is the c t axis, and the Moon is an upright line at x equal to "
       "1.282. A dot M on the line of the Moon at c t equal to 0 sends a grey dashed ray up and to the left, which "
       "meets the Earth at a grey dot at 1.282 seconds. Two dots on the line of the Earth mark L 1 at 1 second, "
       "below the ray, and L 2 at 2 seconds, above it. A line from M to L 2 is labelled rocket.")


@figure("r1-05-moon", size=(0.8 * FULL, 3.0), alt=ALT)
def moon(c):
    c.view(-0.75, 2.35, -0.3, 2.55)
    axes_st(c, -0.2, 1.75, -0.2, 2.2)
    c.path([(D, -0.2), (D, 2.35)], color="ink", width=style.CURVE)
    c.tick((1.0, 0.0), (0, 1))
    c.label((1.0, 0.0), "1", pos="below", size="footnotesize", gap=2.6, tick=True)
    for y in (1.0, 2.0):
        c.tick((0.0, y), (1, 0))
    light(c, (D, 0.0), (0.0, D))
    c.path([(D, 0.0), (0.0, 2.0)], color="accent", width=style.CURVE)
    c.point((D, 0.0), color="ink", r=2.2)
    c.label((D, 0.0), "M", pos="below right", gap=4)
    c.point((0.0, D), color="muted", r=2.0)
    c.label((0.0, D), "1.282", pos="left", size="footnotesize", gap=3)
    c.point((0.0, 1.0), color="ink", r=2.2)
    c.label((0.0, 1.0), "L_1", pos="left", gap=4)
    c.point((0.0, 2.0), color="accent", r=2.2)
    c.label((0.0, 2.0), "L_2", pos="left", color="accent", gap=4)
    c.text((D, 2.35), "Moon", pos="above", gap=3)
    c.text((0.0, 2.45), "Earth", pos="left", gap=4)
    c.text((0.5 * D, 1.22), "rocket", pos="above right", color="accent", gap=3)
