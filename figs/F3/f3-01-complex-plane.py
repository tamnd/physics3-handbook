"""F3, Chapter 1, fig:vec-complex-plane. The number z = 3 + 2i in the complex plane, and its conjugate.

|z| = sqrt(13) = 3.606 and arg z = 33.69 degrees (asserted). The conjugate 3 - 2i is the mirror image of z in the
real axis; the dashed lines carry the parts of z to the two axes.
"""

import cmath
import math

from phb.figlib import figure, style

Z = 3 + 2j
assert abs(abs(Z) - math.sqrt(13)) < 1e-12 and abs(math.degrees(cmath.phase(Z)) - 33.7) < 0.05

ALT = ("The complex plane, with the real axis Re across and the imaginary axis Im up, and ticks at 1, 2 and 3 and at "
       "minus 2 to 2. An arrow from the origin to the point (3, 2) is labelled z = 3 + 2i, with its length marked "
       "as the modulus root 13 and the angle arg z marked at the origin. Dashed lines join the point to 3 on the "
       "real axis and to 2 on the imaginary axis. A second, thinner arrow goes to the point (3, minus 2), labelled z "
       "bar = 3 minus 2i, its mirror image in the real axis.")


@figure("f3-01-complex-plane", size=(3.6, 2.7), alt=ALT)
def plane(c):
    c.path([(-0.6, 0), (4.1, 0)], color="ink", width=style.AXIS, arrow="->")
    c.path([(0, -2.6), (0, 2.7)], color="ink", width=style.AXIS, arrow="->")
    c.label((4.1, 0), "\\operatorname{Re}", pos="right")
    c.label((0, 2.7), "\\operatorname{Im}", pos="right")
    for x in (1, 2, 3):
        c.tick((x, 0), (0, 1))
        c.label((x, 0), str(x), pos="below left" if x == 3 else "below", size="footnotesize", gap=2.6, tick=True)
    for y in (-2, -1, 1, 2):
        c.tick((0, y), (1, 0))
        c.label((0, y), str(y), pos="left", size="footnotesize", gap=2.6, tick=True)
    p, q = (Z.real, Z.imag), (Z.real, -Z.imag)
    c.helper(p, (p[0], 0))
    c.helper(p, (0, p[1]))
    c.helper(q, (q[0], 0))
    c.arrow((0, 0), q, color="ink", width=style.VECTOR)
    c.point(q, "\\bar{z} = 3 - 2i", pos="right", r=2.0)
    c.arrow((0, 0), p, color="accent", width=style.CURVE, label="\\lvert z \\rvert = \\sqrt{13}", at=0.5,
            pos="above left")
    c.point(p, "z = 3 + 2i", pos="right", color="accent", lcolor="accent", r=2.2)
    c.angle((0, 0), (1, 0), p, label="\\arg z", r=30)
