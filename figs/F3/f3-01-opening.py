"""F3, Chapter 1, fig:vec-opening. The ring held at rest by three ropes (the question of the chapter).

(a) The ring with its three ropes: F1 = 40 N at 0 degrees, F2 = 30 N at 120 degrees, and the third rope along F3, the
arrow that cancels their sum, 36.1 N at 226.1 degrees (asserted in _f3_01). (b) The three pulls head to tail close a
triangle, because their sum is zero.
"""

import numpy as np
from _f3_01 import F1, F2, F3, PULLS, ring

from phb.figlib import FULL, figure, style

S = 0.03                                    # units of the drawing per newton
assert np.allclose(F1 + F2 + F3, 0)

ALT = ("(a) A metal ring at the centre with three ropes. One rope goes to the right and pulls with an arrow labelled "
       "F 1 = 40 N. A second rope goes up to the left, at 120 degrees to the first, with an arrow F 2 = 30 N. The "
       "third rope goes down to the left, with an arrow F 3 and a question mark. (b) The three arrows drawn one after "
       "another, the tail of each at the tip of the one before: F 1 to the right, F 2 up to the left, and F 3 back "
       "down to the start. They close a triangle.")


@figure("f3-01-opening", size=(FULL, 2.6), panels=2, ratios=(1.25, 1), share=False, alt=ALT)
def opening(a, b):
    for k, (F, name) in enumerate(((F1, "\\mathbf{F}_1 = 40\\ \\mathrm{N}"), (F2, "\\mathbf{F}_2 = 30\\ \\mathrm{N}"),
                                   (F3, "\\mathbf{F}_3 = {?}"))):
        u = F / np.hypot(*F)
        end = 2.1 * u
        a.segment(0.12 * u, end, color="muted", width=2.0)
        a.point(end, r=3.0, color="ink")
        a.arrow(0.12 * u, 0.12 * u + S * F, color=PULLS[k], width=style.CURVE, label=name, at=0.75,
                pos="above" if k == 0 else ("right" if k == 1 else "left"))
    ring(a)
    a.angle((0, 0), F1, F2, label="120^\\circ", r=24)
    a.caption = "the ring and three ropes"

    p = np.zeros(2)
    for k, (F, name) in enumerate(((F1, "\\mathbf{F}_1"), (F2, "\\mathbf{F}_2"), (F3, "\\mathbf{F}_3"))):
        q = p + S * F
        b.arrow(p, q, color=PULLS[k], width=style.CURVE, label=name, at=0.5,
                pos=("below", "right", "left")[k])
        p = q
    b.point((0, 0), r=1.6)
    b.caption = "head to tail: a closed triangle"
