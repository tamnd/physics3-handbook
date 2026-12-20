"""E1, Chapter 7, fig:mag-hall. The Hall effect with positive and with negative carriers.

The strip lies in the page, the current I goes to the right (+x) and B = B z points out of the page. (a) Positive
carriers drift with v_d = +v x: q v x B = q v B (x x z) = -q v B y, toward the lower edge, which becomes positive.
(b) Negative carriers, q = -e, drift with v_d = -v x for the same current:
q v_d x B = (-e)(-v) B (x x z) = -e v B y, again toward the lower edge, which now becomes negative. E_H points from the positive edge to the
negative edge, and its force on the carriers balances the magnetic force.
"""

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph
from _e1_07 import charge, dots

xh, zh = np.array([1.0, 0, 0]), np.array([0, 0, 1.0])
assert np.cross(+1 * xh, zh)[1] < 0            # positive carriers: force down
assert (-1) * np.cross(-1 * xh, zh)[1] < 0     # negative carriers moving left: force down

L, W = 3.0, 1.2

ALT = ("Two panels with the same flat strip, a current I toward the right, and a field B out of the page shown by "
       "dots. In the first, positive carriers drift to the right, and an arrow shows the magnetic force on one of "
       "them pointing down. The lower edge is marked with plus signs and the upper edge with minus signs, and the "
       "Hall field E points up from the lower edge to the upper edge. In the second, negative carriers drift to the "
       "left. The magnetic force on them also points down, so now the lower edge has minus signs and the upper edge "
       "plus signs, and the Hall field points down.")


def strip(c, sign):
    c.polygon([(0, 0), (L, 0), (L, W), (0, W)], color="ink", width=1.2)
    dots(c, 0.25, L - 0.25, 0.25, W - 0.2, step=0.45, r=0.9,
         skip=lambda x, y: abs(x - 1.5) < 0.4 or (abs(y - 0.6) < 0.2 and x > 2.2))
    ph.current(c, (-0.6, W / 2), (0.0, W / 2), label="I")
    c.segment((L, W / 2), (L + 0.4, W / 2), color="ink", width=style.VECTOR)
    c.segment((-0.6, W / 2), (0.0, W / 2), color="ink", width=style.VECTOR)
    low, up = ("+", "-") if sign > 0 else ("-", "+")
    for x in np.arange(0.3, L, 0.4):
        c.text((x, 0.1), low, pos="center", size="footnotesize")
        c.text((x, W - 0.1), up, pos="center", size="footnotesize")
    # one carrier with its drift and the magnetic force on it
    p = np.array([1.5, 0.6])
    charge(c, p, sign, r=0.11)
    c.arrow(p + (0.15 * sign, 0), p + (0.6 * sign, 0), color="ink", width=style.VECTOR,
            label=r"\mathbf{v}_\mathrm{d}", pos="above")
    ph.force(c, p - (0, 0.13), (0, -0.3))
    c.label(p + (0, -0.3), r"q\mathbf{v}_\mathrm{d}\times\mathbf{B}", pos="right", size="footnotesize")
    # the Hall field across the strip, from the positive edge to the negative edge
    y0, y1 = (0.3, 0.9) if sign > 0 else (0.9, 0.3)
    c.arrow((2.55, y0), (2.55, y1), color="ink", width=1.1, label=r"\mathbf{E}_\mathrm{H}", pos="right")
    c.label((L, W), r"\mathbf{B}", pos="above right", color="accent")


@figure("e1-07-hall", size=(FULL * 0.95, 1.8), panels=2, share=True, alt=ALT)
def hall(a, b):
    strip(a, +1)
    a.caption = "positive carriers"
    strip(b, -1)
    b.caption = "negative carriers"
