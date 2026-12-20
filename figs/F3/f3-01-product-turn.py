"""F3, Chapter 1, fig:vec-product-turn. The product (1 + 2i)(3 + i) = 1 + 7i as a turn and a stretch.

z1 = 1 + 2i (modulus sqrt 5, argument 63.43 degrees) and z2 = 3 + i (sqrt 10, 18.43 degrees) give z1 z2 = 1 + 7i
(sqrt 50, 81.87 degrees), asserted. The arc at the radius |z1| carries the tip of z1 to z1 turned by arg z2 (the dot
on the arrow of the product), before the stretch by |z2|.
"""

import cmath
import math

from phb.figlib import figure, style

Z1, Z2 = 1 + 2j, 3 + 1j
P = Z1 * Z2
assert P == 1 + 7j
assert abs(abs(Z2) - math.sqrt(10)) < 1e-12 and abs(abs(P) - math.sqrt(50)) < 1e-12
A1, A2, AP = (math.degrees(cmath.phase(z)) for z in (Z1, Z2, P))
assert abs(A1 - 63.43) < 0.005 and abs(A2 - 18.43) < 0.005 and abs(AP - 81.87) < 0.005 and abs(A1 + A2 - AP) < 1e-9
T = Z1 * Z2 / abs(Z2)                       # z1 turned by arg z2, not yet stretched


def xy(z):
    return (z.real, z.imag)


ALT = ("The complex plane with the real axis Re and the imaginary axis Im. A short arrow z 1 = 1 + 2i and a low "
       "arrow z 2 = 3 + i, with the angle arg z 2 marked at the origin above the real axis. A curved arrow "
       "labelled arg z 2 carries the tip of z 1 round to a dot at the same distance from the origin, a little "
       "further counterclockwise. From the origin through that dot, a long arrow, about three times as long as z 1, "
       "goes to the point z 1 z 2 = 1 + 7i, near the imaginary axis. It is labelled with its length, root 5 times "
       "root 10.")


@figure("f3-01-product-turn", size=(3.6, 3.6), alt=ALT)
def product(c):
    c.path([(-0.5, 0), (3.6, 0)], color="ink", width=style.AXIS, arrow="->")
    c.path([(0, -0.3), (0, 7.6)], color="ink", width=style.AXIS, arrow="->")
    c.label((3.6, 0), "\\operatorname{Re}", pos="right")
    c.label((0, 7.6), "\\operatorname{Im}", pos="right")
    for y in range(1, 8):
        c.tick((0, y), (1, 0))
    for x in (1, 2, 3):
        c.tick((x, 0), (0, 1))
    c.label((0, 7), "7", pos="left", size="footnotesize", gap=2.6, tick=True)
    c.label((1, 0), "1", pos="below", size="footnotesize", gap=2.6, tick=True)
    c.arrow((0, 0), xy(Z2), color="ink", width=style.VECTOR)
    c.label(xy(Z2), "z_2 = 3 + i", pos="right")
    c.angle((0, 0), (1, 0), xy(Z2), label="\\arg z_2", r=34)
    c.arrow((0, 0), xy(Z1), color="ink", width=style.VECTOR)
    c.label(xy(Z1), "z_1 = 1 + 2i", pos="right")
    c.arc((0, 0), abs(Z1), A1 + 2, AP - 2, color="ink", width=style.CTRL, arrow="->")
    c.label(xy(Z1 * (Z2 / abs(Z2)) ** 0.5), "\\arg z_2", pos="above right", gap=2)
    c.arrow((0, 0), xy(P), color="accent", width=style.CURVE,
            label="\\lvert z_1 z_2 \\rvert = \\sqrt{5}\\,\\sqrt{10}", at=0.62, pos="right")
    c.point(xy(P), "z_1 z_2 = 1 + 7i", pos="right", color="accent", lcolor="accent", r=2.2)
    c.point(xy(T), r=1.8)
