"""M2, Chapter 7, fig:trw-predict. The two questions of the Predict section.

(a) A pulse on a heavy rope moves toward a knot where a light string begins. (b) A pulse on a string moves toward an
end tied to a light ring that slides on a smooth pole. The reader says what comes back in each case.
"""

import numpy as np

from phb.figlib import FULL, figure, style

ALT = ("Two drawings. (a) A thick heavy rope on the left joined by a knot to a thin light string on the right. An "
       "upward pulse on the heavy rope moves right toward the knot, with a question mark at the knot. (b) A string "
       "whose right end is a small ring on a vertical pole. An upward pulse moves right toward the ring, with a "
       "question mark near the pole.")


def bump(x, x0):
    return 0.28 * np.exp(-((x - x0) / 0.25) ** 2)


@figure("m2-07-predict", size=(FULL, 1.25), panels=2, share=False, alt=ALT)
def predict(a, b):
    xs = np.linspace(-2.2, 0, 300)
    a.path(list(zip(xs, bump(xs, -1.3))), color="ink", width=2.6)
    a.path([(0, 0), (1.2, 0)], color="ink", width=0.7)
    a.point((0, 0), r=2.4, color="accent")
    a.arrow((-1.1, 0.42), (-0.6, 0.42))
    a.label((0.15, 0.25), "?", pos="above right", math=False)
    a.text((-1.6, -0.1), "heavy rope", pos="below")
    a.text((0.65, -0.1), "light string", pos="below")
    a.caption = "a heavy rope tied to a light string"
    b.path(list(zip(xs, bump(xs, -1.3))), color="ink", width=1.4)
    b.segment((0.06, -0.35), (0.06, 0.65), color="ink", width=1.6)
    b.circle((0.06, 0.0), 0.06, color="ink", width=0.8)
    b.arrow((-1.1, 0.42), (-0.6, 0.42))
    b.label((0.2, 0.25), "?", pos="above right", math=False)
    b.text((0.06, -0.35), "ring on a pole", pos="below")
    b.caption = "a string with a free end"
