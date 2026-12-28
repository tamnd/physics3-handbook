"""Q2, Chapter 5, fig:brk-ellipse. Eight arrows of length 1, and what the matrix with the rows (1, 0.5) and (0.5, 1) makes of
them. Its eigenvalues are 1.5 at 45 degrees and 0.5 at 135 degrees.
"""

import os
import sys

from phb.figlib import FULL, figure, style

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_05 import act, ket  # noqa: E402

for angle, value in ((45, 1.5), (135, 0.5)):
    assert all(abs(p - value * q) < 1e-12 for p, q in zip(act(((1, 0.5), (0.5, 1)), ket(angle)), ket(angle)))
ALT = ("Picture a: eight arrows of length 1 from the middle of a circle, 45 degrees apart. The ones at 45 and at "
       "135 degrees are red and heavy. Picture b: the tips of the arrows now lie on an ellipse that is long "
       "along 45 degrees. The red arrow at 45 degrees has the length 1.5, the red one at 135 degrees has the "
       "length 0.5. The other arrows have turned towards the long axis of the ellipse.")


@figure("q2-05-ellipse", size=(FULL, 2.5), panels=2, share=True, alt=ALT)
def ellipse(a, b):
    m = ((1, 0.5), (0.5, 1))
    for c, f in ((a, lambda s: s), (b, lambda s: act(m, s))):
        c.path([f(ket(3 * i)) for i in range(120)], color="muted", width=style.AXIS, closed=True)
        for t in range(0, 360, 45):
            main = t in (45, 135)
            c.arrow((0, 0), f(ket(t)), color="accent" if main else "ink", width=style.CURVE if main else style.AXIS)
        c.view(-1.25, 1.25, -1.15, 1.25)
    b.label(act(m, ket(45)), "1.5", pos="above", size="footnotesize")
    b.label(act(m, ket(135)), "0.5", pos="above left", size="footnotesize")
    a.caption, b.caption = "before", "after the matrix"
