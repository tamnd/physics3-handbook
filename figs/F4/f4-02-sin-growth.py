"""F4, Chapter 2, fig:ctr-sin-growth. The sine is bounded on the real axis and grows off it.

(a) |sin x| along the real axis (ink), at most 1, and |sin iy| = sinh|y| along the imaginary axis (accent), against
x and against y from -3.2 to 3.2 on one axis; the dots mark sinh 3 = 10.018 (asserted) at y = +-3. (b) The level
curves |sin z| = 0.5, 1, 2 and 4 in the strip -pi <= x <= pi, |y| <= 2.4, computed by ph.contour from |sin z|^2 =
sin^2 x + sinh^2 y, and the zeros 0 and +-pi (dots). The level 0.5 (ink) closes round each zero; the level 1
(accent) passes through +-pi/2 on the real axis, where sin^2 x = 1, and crosses the imaginary axis at y = +-arcsinh
1 = +-0.8814; the levels 2 and 4 (ink) stay off the real axis and cross the strip (asserted from their heights at x
= 0 and x = pi/2).
"""

import math

import numpy as np
from _f4_01 import zaxes

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

LEVELS = [0.5, 1, 2, 4]
assert round(math.sinh(3), 3) == 10.018 and round(math.asinh(1), 4) == 0.8814


def mod2(x, y):
    return math.sin(x) ** 2 + math.sinh(y) ** 2


for lev in (2, 4):
    lo, hi = math.asinh(math.sqrt(lev * lev - 1)), math.asinh(lev)     # heights at x = pi/2 and x = 0
    assert 0 < lo < hi < 2.4
assert abs(mod2(math.pi / 2, 0) - 1) < 1e-12

ALT = ("(a) A graph against the distance from 0 along an axis, from minus 3.2 to 3.2. A dark curve of arches between "
       "0 and 1, the size of the sine on the real axis; a coloured curve shaped like a V with curved sides, the size "
       "of the sine on the imaginary axis, rising past 10 at plus and minus 3, where two dots sit. (b) The strip "
       "from minus pi to pi in x, with level curves of the size of the sine: small ovals round the zeros at 0 and at "
       "plus and minus pi, larger closed curves that meet at plus and minus pi over 2 on the real axis, and two "
       "wavy curves above and two below that run across the whole strip.")


@figure("f4-02-sin-growth", size=(WIDE, 2.0), panels=2, share=False, alt=ALT)
def sin_growth(a, b):
    f = ph.Frame(a, (-3.2, 3.2), (0, 11), box=(0, 0, 2.0, 1.9))
    f.axes("x,\\ y", "", xticks=[-3, -2, -1, 0, 1, 2, 3], yticks=[0, 1, 5, 10], grid=False, yat=0.0)
    t = np.linspace(-3.2, 3.2, 641)
    f.curve((t, np.abs(np.sin(t))), color="ink", width=style.CURVE)
    f.curve((t, np.sinh(np.abs(t))), color="accent", width=style.CURVE)
    for s in (-3, 3):
        f.point(s, math.sinh(3), r=1.8, color="accent")
    a.caption = "on the two axes"

    box = (-math.pi, math.pi, -2.4, 2.4)
    b.view(-3.6, 3.9, -2.7, 2.9)
    zaxes(b, -3.3, 3.3, -2.5, 2.5, xticks=[-2, -1, 1, 2], yticks=[-2, -1, 1, 2], yticklabels=["", "", "", ""],
          zero="")
    b.label((0.0, 2.0), "2", pos="below right", gap=2)   # the zero at 0 has its dot; the level 4 passes at y = 2.09
    b.label((0.0, -2.0), "-2", pos="above right", gap=2)
    for lev in LEVELS:
        for pts in ph.contour(mod2, box, lev * lev, n=240):
            b.path(pts, color="accent" if lev == 1 else "ink", width=style.VECTOR)
    for x in (-math.pi, 0.0, math.pi):
        b.point((x, 0.0), r=1.6)
    b.caption = "level curves"
