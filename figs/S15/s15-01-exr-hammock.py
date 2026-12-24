"""S15, Chapter 1, fig:fan-exr-hammock (exr:fan-hammock). A hammock between two trees, not to scale: the cloth sags
between its two ends, and from each end a rope runs straight to its tree, the left rope at 30 degrees above the
level and the right rope at 50 degrees (HM_* of _s15_01c.py), each with a dotted level line and its arc. The lines
of the two ropes meet above the middle of the hammock. The hammock is marked 60 kg. No forces (the reader draws
those).
"""

import numpy as np

from _s15_01c import HM_M, HM_T1, HM_T2, cosd, sind

from phb.figlib import figure, style
from phb.figlib import physics as ph

assert (HM_M, HM_T1, HM_T2) == (60.0, 30.0, 50.0)

ALT = ("Two tree trunks stand on the ground, the left one further from the middle. A hammock hangs between them, its "
       "cloth sagging in a curve and marked 60 kg. From the left end of the hammock a straight rope rises to the left "
       "trunk at an angle marked 30 degrees above a dotted level line. From the right end a straight rope rises to the "
       "right trunk, more steeply, at an angle marked 50 degrees above a dotted level line.")

XL, XR, Y0 = -2.2, 1.6, -1.0   # the two trunks and the ground
UL = np.array([-cosd(HM_T1), sind(HM_T1)])
UR = np.array([cosd(HM_T2), sind(HM_T2)])
EL, ER = 0.5 * UL, 0.5 * UR    # the ends of the cloth on the lines of the ropes, which meet at the origin


@figure("s15-01-exr-hammock", size=(3.9, 2.3), alt=ALT)
def hammock(c):
    for x in (XL, XR):
        c.path([(x - 0.07, Y0), (x + 0.07, Y0), (x + 0.07, 2.45), (x - 0.07, 2.45)], color="ink",
               width=style.VECTOR, closed=True, fill="muted!40")
    ph.ground(c, XL - 0.4, XR + 0.4, Y0)
    tl = EL + (XL + 0.07 - EL[0]) / UL[0] * UL
    tr = ER + (XR - 0.07 - ER[0]) / UR[0] * UR
    ph.rope(c, [tuple(EL), tuple(tl)])
    ph.rope(c, [tuple(ER), tuple(tr)])
    s = np.linspace(0.0, 1.0, 41)
    ctl = np.array([-0.05, -0.55])
    cloth = [(1 - u) ** 2 * EL + 2 * u * (1 - u) * ctl + u * u * ER for u in s]
    c.path([tuple(p) for p in cloth], color="ink", width=1.4)
    low = min(cloth, key=lambda p: p[1])
    c.label(tuple(low), r"60\,\mathrm{kg}", pos="below", gap=3)
    c.path([tuple(EL), tuple(EL - np.array([0.75, 0.0]))], color="muted", width=style.CONSTR, dash="dotted")
    c.angle(tuple(EL), tuple(EL + 0.6 * UL), tuple(EL - np.array([0.6, 0.0])), r"30^\circ", r=24)
    c.path([tuple(ER), tuple(ER + (0.75, 0.0))], color="muted", width=style.CONSTR, dash="dotted")
    c.angle(tuple(ER), tuple(ER + (0.6, 0.0)), tuple(ER + 0.6 * UR), r"50^\circ", r=20)
