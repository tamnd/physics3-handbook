"""S15, Chapter 2, fig:wrk-exr-handle (exr:wrk-handle). Mai walks to the right on a level platform and pulls a suitcase
on two small wheels by its straight handle, at 50 degrees above the level (HD_* of _s15_02c.py): a dotted level line
and the arc at the foot of the handle, with its label inside the angle, and an open arrow for the displacement of
150 m. The stick person (head on the neck, from _s15_02b.py) is placed so that her back hand lies on the line of the
handle. No forces (the reader draws those).
"""

import numpy as np

from _s15_02b import angle_mark, open_arrow, person, unit
from _s15_02c import HD_D, HD_T1

from phb.figlib import figure, style
from phb.figlib import physics as ph

assert (HD_D, HD_T1) == (150.0, 50.0)

ALT = ("A person walks to the right on a level platform. Behind her a suitcase stands upright on two small wheels. "
       "A straight handle runs from the top right corner of the suitcase up to the right, to her back hand, at an "
       "angle marked 50 degrees above a dotted level line. An open arrow above the suitcase points right, marked "
       "d = 150 m.")

W, H, R = 0.42, 0.5, 0.05          # the case, W by H, on two wheels of radius R
PH, ARM, LEAN = 1.7, -150.0, 0.04  # the person: height, angle of the back arm, lean


@figure("s15-02-exr-handle", size=(3.6, 2.2), alt=ALT)
def handle(c):
    b = 2 * R
    c.path([(-W / 2, b), (W / 2, b), (W / 2, b + H), (-W / 2, b + H)], color="ink", width=style.VECTOR,
           closed=True, fill="muted!25")
    for x in (-0.13, 0.13):
        c.circle((x, R), R, color="ink", width=style.VECTOR, fill="white")
    edge = np.array([W / 2, b + H])
    e = unit(HD_T1)
    # the hand of person(): shoulder at (x + LEAN, 0.73 PH), then 0.32 PH along ARM
    hy = 0.73 * PH + 0.32 * PH * unit(ARM)[1]
    hand = edge + (hy - edge[1]) / e[1] * e
    x = hand[0] - LEAN - 0.32 * PH * unit(ARM)[0]
    got = person(c, (x, 0.0), PH, arm=ARM, back=-80.0, lean=LEAN)
    assert np.allclose(got, hand)
    c.path([tuple(edge), tuple(hand)], color="ink", width=2.0)
    c.path([tuple(edge), tuple(edge + (0.5, 0.0))], color="muted", width=style.CONSTR, dash="dotted")
    angle_mark(c, edge, edge + (0.5, 0.0), edge + 0.5 * e, r"50^\circ", r=16.0, at=0.33)
    y = b + H + 0.32
    open_arrow(c, (-0.5, y), (0.08, y), w=0.035, head=0.13)
    c.label((-0.26, y + 0.12), r"d = 150\,\mathrm{m}", pos="above")
    ph.ground(c, -0.75, x + 0.45, 0.0)
