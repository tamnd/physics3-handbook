"""F4, Chapter 1, fig:anf-inverse-map. Lines become circles under w = 1/z.

(a) The lines x = 0.5, 1 and 2 (accent) and y = 0.5, 1 and 2 (ink) of the z plane, and the point 1 + i. (b) Their
images: x = c goes to the circle with the centre 1/(2c) and the radius 1/(2c), and y = c to the circle with the
centre -i/(2c) and the same radius (asserted on samples); each circle passes through 0, the image of the far ends of
the line. The point 1 + i goes to (1 - i)/2, where the two circles of c = 1 cross.
"""

import numpy as np
from _f4_01 import zaxes

from phb.figlib import WIDE, figure, style

VALS = [0.5, 1.0, 2.0]
for cc in VALS:
    t = np.linspace(-50, 50, 101)
    w = 1 / (cc + 1j * t)
    assert np.allclose(np.abs(w - 1 / (2 * cc)), 1 / (2 * cc))
    w = 1 / (t + 1j * cc)
    assert np.allclose(np.abs(w + 1j / (2 * cc)), 1 / (2 * cc))
assert 1 / (1 + 1j) == 0.5 - 0.5j

ALT = ("(a) The z plane, with three vertical lines in colour at x = 0.5, 1 and 2, three horizontal lines at y = 0.5, "
       "1 and 2, and a dot at 1 + i. (b) The w plane. The vertical lines have become three coloured circles that "
       "touch the origin and lie to its right, with centres at 1, 0.5 and 0.25 on the real axis. The horizontal "
       "lines have become three circles that touch the origin and lie below it. The dot is now at 0.5 minus 0.5i, "
       "where two of the circles cross at a right angle.")


@figure("f4-01-inverse-map", size=(WIDE, 2.0), panels=2, share=False, alt=ALT)
def inverse_map(a, b):
    a.view(-0.45, 2.6, -0.45, 2.6)
    zaxes(a, -0.3, 2.35, -0.3, 2.35, zero="")
    for cc in VALS:
        a.segment((cc, -0.3), (cc, 2.35), color="accent", width=style.CURVE)
        a.segment((-0.3, cc), (2.35, cc), color="ink", width=style.VECTOR)
    a.point((1.0, 1.0), "1 + i", pos="above right", r=2.0)
    a.caption = "the z plane"

    b.view(-0.45, 2.25, -2.25, 0.45)
    zaxes(b, -0.3, 2.1, -2.1, 0.3, names=("u", "v"), zero="")
    for cc in VALS:
        b.circle((1 / (2 * cc), 0.0), 1 / (2 * cc), color="accent", width=style.CURVE)
        b.circle((0.0, -1 / (2 * cc)), 1 / (2 * cc), color="ink", width=style.VECTOR)
    b.helper((0.5, -0.5), (1.35, -1.2))
    b.point((0.5, -0.5), r=2.0)
    b.label((1.35, -1.2), "\\tfrac{1}{2}(1 - i)", pos="below right")
    b.caption = "its image under 1/z"
