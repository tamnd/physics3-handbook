"""Q2, Chapter 2, fig:sst-products. The products psi_1 psi_1, psi_1 psi_2 and psi_1 psi_3 of box states with their
areas, 1, 0 and 0 (eq:sst-orthonormal, asserted).
"""

import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, "figs/Q2")
from _q2_02 import box  # noqa: E402

ALT = ("Three panels over the box from 0 to a, each a curve with the area under it shaded. Panel a: psi 1 times "
       "psi 1, one hump above the axis. Panel b: psi 1 times psi 2, a hump above the axis in the left half and an "
       "equal hump below it in the right half. Panel c: psi 1 times psi 3, two small humps above the axis near the "
       "walls and one deep hump below it in the middle.")
XS = [i / 240 for i in range(241)]
AREA = [sum(box(1, x) * box(n, x) for x in XS) / 240 for n in (1, 2, 3)]
assert all(abs(p - q) < 1e-9 for p, q in zip(AREA, (1, 0, 0)))


@figure("q2-02-products", size=(FULL, 1.9), panels=3, share=True, alt=ALT)
def products(*panels):
    for n, c in enumerate(panels, 1):
        g = ph.Frame(c, (0, 1), (-2.1, 2.2), box=(0, 0, 4.2, 3.0))
        ys = [box(1, x) * box(n, x) for x in XS]
        c.region([g(0, 0)] + [g(x, y) for x, y in zip(XS, ys)] + [g(1, 0)], color="accent", k=0.75)
        c.arrow(g(0, 0), g(1.12, 0), color="ink", width=style.AXIS)
        c.label(g(1.12, 0), "x", pos="right", gap=2)
        for x in (0, 1):
            c.segment(g(x, -2.1), g(x, 2.2), color="ink", width=style.AXIS)
        g.curve((XS, ys), color="accent")
        c.label(g(0, -2.1), "0", pos="below", size="footnotesize")
        c.label(g(1, -2.1), "a", pos="below", size="footnotesize")
        c.caption = [r"$\psi_1\psi_1$", r"$\psi_1\psi_2$", r"$\psi_1\psi_3$"][n - 1]
