"""F3, Chapter 1, fig:vec-times-i. Multiplication by i is a quarter turn counterclockwise.

z = 2 + i goes to iz = -1 + 2i, i^2 z = -2 - i and i^3 z = 1 - 2i, and i^4 z = z (asserted). The four arrows have
the length sqrt(5) and lie on the dashed circle of that radius; a curved arrow outside the circle carries each tip to
the next.
"""

import cmath
import math

from phb.figlib import figure, style

Z = 2 + 1j
ZS = [Z * 1j ** k for k in range(4)]
assert ZS == [2 + 1j, -1 + 2j, -2 - 1j, 1 - 2j] and Z * 1j ** 4 == Z
R = abs(Z)
NAMES = ("z = 2 + i", "iz = -1 + 2i", "i^2 z = -2 - i", "i^3 z = 1 - 2i")
POS = ("right", "above left", "left", "below right")

ALT = ("The complex plane with the real axis Re and the imaginary axis Im, and a dashed circle about the origin. "
       "Four arrows of equal length from the origin: z = 2 + i to the upper right, i z = minus 1 + 2 i to the upper "
       "left, i squared z = minus 2 minus i to the lower left, and i cubed z = 1 minus 2 i to the lower right. Each "
       "is a quarter turn counterclockwise from the one before, and a right-angle mark sits between z and i z. "
       "Curved arrows labelled times i go round the circle from each tip to the next.")


@figure("f3-01-times-i", size=(3.6, 3.0), alt=ALT)
def times_i(c):
    c.path([(-3.0, 0), (3.1, 0)], color="ink", width=style.AXIS, arrow="->")
    c.path([(0, -2.7), (0, 2.8)], color="ink", width=style.AXIS, arrow="->")
    c.label((3.1, 0), "\\operatorname{Re}", pos="right")
    c.label((0, 2.8), "\\operatorname{Im}", pos="right")
    c.circle((0, 0), R, color="muted", width=style.CONSTR, dash="dashed")
    for k, (z, name, pos) in enumerate(zip(ZS, NAMES, POS, strict=True)):
        p = (z.real, z.imag)
        col = "accent" if k == 0 else "ink"
        c.arrow((0, 0), p, color=col, width=style.CURVE if k == 0 else style.VECTOR)
        c.point(p, name, pos=pos, color=col, r=2.0)
        a0 = math.degrees(cmath.phase(z))
        c.arc((0, 0), R + 0.28, a0 + 12, a0 + 78, color="ink", width=style.CTRL, arrow="->")
        m = math.radians(a0 + 45)
        c.label(((R + 0.28) * math.cos(m), (R + 0.28) * math.sin(m)), "\\times i", pos=a0 + 45, gap=2.5)
    c.right_angle((0, 0), (ZS[0].real, ZS[0].imag), (ZS[1].real, ZS[1].imag), s=7)
