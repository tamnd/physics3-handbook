"""S15, Chapter 2, fig:wrk-exr-box (exr:wrk-box). Nam walks to the right on a level floor and drags a box of books of
30 kg by a rope from its top front edge at 25 degrees above the level (BX_* of _s15_02c.py): a dotted level line and
the arc at the edge, with its label inside the angle, and an open arrow for the displacement of 6.0 m. The stick
person (head on the neck, from _s15_02b.py) is placed so that his back hand lies on the line of the rope. No forces
(the reader draws those).
"""

import numpy as np

from _s15_02b import angle_mark, open_arrow, person, unit
from _s15_02c import BX_D, BX_M, BX_T

from phb.figlib import figure, style
from phb.figlib import physics as ph

assert (BX_M, BX_T, BX_D) == (30.0, 25.0, 6.0)

ALT = ("A person walks to the right on a level floor. Behind him a box marked 30 kg rests on the floor. A rope runs "
       "from the top front edge of the box up to the right, to his back hand, at an angle marked 25 degrees above a "
       "dotted level line. An open arrow above the box points right, marked d = 6.0 m.")

W, H = 0.7, 0.42                    # the box, its bottom on the floor, centred at x = 0
PH, ARM, BACK, LEAN = 1.7, -145.0, -70.0, 0.08


@figure("s15-02-exr-box", size=(3.8, 1.9), alt=ALT)
def box(c):
    ph.block(c, (0.0, H / 2), W, H, label=r"30\,\mathrm{kg}")
    edge = np.array([W / 2, H])
    e = unit(BX_T)
    hy = 0.73 * PH + 0.32 * PH * unit(ARM)[1]
    hand = edge + (hy - edge[1]) / e[1] * e
    x = hand[0] - LEAN - 0.32 * PH * unit(ARM)[0]
    got = person(c, (x, 0.0), PH, arm=ARM, back=BACK, lean=LEAN)
    assert np.allclose(got, hand)
    ph.rope(c, [tuple(edge), tuple(hand)])
    c.path([tuple(edge), tuple(edge + (0.6, 0.0))], color="muted", width=style.CONSTR, dash="dotted")
    angle_mark(c, edge, edge + (0.6, 0.0), edge + 0.6 * e, r"25^\circ", r=18.0, at=0.46)
    y = H + 0.3
    open_arrow(c, (-0.38, y), (0.22, y), w=0.035, head=0.13)
    c.label((-0.08, y + 0.05), r"d = 6.0\,\mathrm{m}", pos="above")
    ph.ground(c, -0.65, x + 0.45, 0.0)
