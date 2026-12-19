"""E1, Chapter 10, fig:far-rod-charges. The emf of a moving rod, seen from the charges.

(a) A rod moves at v (to the right) through a uniform field B into the page. A charge q in the rod moves with it and
feels the magnetic force q v x B; with v along +x and B along -z, v x B points along +y, up the rod. (b) With no
circuit the free electrons are pushed down: they pile up at the lower end and leave the upper end positive. These
charges make a field E in the rod, from the upper end down to the lower end, which grows until q E = q v B. Then the
voltage between the ends is E l = v B l. Not to scale.
"""

import numpy as np

from phb.figlib import WIDE, figure, style, tint
from phb.figlib import physics as ph
from _e1_10 import b_grid

HW, HL = 0.13, 1.0          # the half width and half length of the rod
STEP = 0.5

V, B = np.array([1.0, 0, 0]), np.array([0, 0, -1.0])
assert np.allclose(np.cross(V, B), [0, 1, 0])          # q v x B points up the rod for q > 0

ALT = ("Two panels. In the first, an upright rod moves to the right at the speed v through a field into the page, "
       "shown by crosses. A positive charge q in the rod feels a force q v cross B that points up along the rod. In "
       "the second, the upper end of the rod has plus signs and the lower end minus signs, and a field E inside the "
       "rod points down from the upper end to the lower end. The length of the rod is l.")


def rod(c):
    c.path([(-HW, -HL), (HW, -HL), (HW, HL), (-HW, HL)], color="ink", width=style.VECTOR, closed=True,
           fill=tint("muted", 0.8))


@figure("e1-10-rod-charges", size=(WIDE, 2.6), panels=2, alt=ALT)
def rod_charges(a, b):
    def skip_a(x, y):
        return abs(x) < 0.4 or (x < 0 and -0.2 < y < 0.75) or (x > 0 and 0.55 < y < 1.15 and x < 1.3)

    b_grid(a, -1.0, 1.0, -1.0, 1.0, STEP, sign=-1, skip=skip_a)
    rod(a)
    a.arrow((HW + 0.05, 0.75), (1.0, 0.75), color="ink", width=style.VECTOR, label=r"\mathbf{v}", pos="above")
    a.circle((0, -0.35), 0.09, color="accent", width=style.VECTOR, fill="white")
    a.label((0, -0.35), "+", pos="center", color="accent", size="footnotesize", gap=0)
    a.label((0, -0.35), "q", pos="right", color="accent", gap=8)
    a.arrow((0, -0.24), (0, 0.55), color="ink", width=style.VECTOR)
    a.label((0, 0.2), r"q\mathbf{v}\times\mathbf{B}", pos="left", gap=7)
    a.label((-1.0, -1.0), r"\mathbf{B}", pos="below left", color="accent", gap=3)

    def skip_b(x, y):
        return (abs(x) < 0.4 or -0.75 < x < 0 or (x > 0 and -0.3 < y < 0.3)
                or (x > 0 and 0.55 < y < 1.15 and x < 1.3) or (x < -0.75 and abs(y) < 0.3))

    b_grid(b, -1.0, 1.0, -1.0, 1.0, STEP, sign=-1, skip=skip_b)
    rod(b)
    b.arrow((HW + 0.05, 0.75), (1.0, 0.75), color="ink", width=style.VECTOR, label=r"\mathbf{v}", pos="above")
    for y in (0.62, 0.78, 0.92):
        b.label((0, y), "+", pos="center", color="accent", size="footnotesize", gap=0)
    for y in (-0.62, -0.78, -0.92):
        b.label((0, y), "-", pos="center", color="ink", size="footnotesize", gap=0)
    b.arrow((0, 0.42), (0, -0.42), color="ink", width=style.VECTOR)
    b.label((HW, 0.0), r"\mathbf{E}", pos="right", gap=4)
    ph.dimension(b, (-0.55, -HL), (-0.55, HL), r"\ell", ext=True)
