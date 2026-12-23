"""F3, Chapter 12, fig:fod-exr-square. The circuit of ex:fod-rc-charge switched on and off each second
(exr:fod-square).

The emf is E = 9.0 V for 1 s and 0 for 1 s, again and again (muted, dashed), with RC = 1.000 s, from 0 to 10 s. The
voltage of the capacitor (accent) climbs in a saw toward a steady swing between E e^-1/(1 + e^-1) = 2.42 V and
E/(1 + e^-1) = 6.58 V (asserted), drawn as dotted levels; after five periods it is within 0.01 V of them
(asserted).
"""

import math

from _f3_12 import EMF, RC

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

HI, LO = EMF / (1 + math.exp(-1)), EMF * math.exp(-1) / (1 + math.exp(-1))
assert round(HI, 2) == 6.58 and round(LO, 2) == 2.42


def volts(t: float) -> float:
    v, k = 0.0, 0
    while k + 1 <= t:
        e = EMF if k % 2 == 0 else 0.0
        v = e + (v - e) * math.exp(-1 / RC)
        k += 1
    e = EMF if k % 2 == 0 else 0.0
    return e + (v - e) * math.exp(-(t - k) / RC)


assert abs(volts(9.0) - HI) < 0.01 and abs(volts(10.0) - LO) < 0.01

ALT = ("A graph against the time from 0 to 10 seconds. A dashed line steps between 9 volts and zero each second. A "
       "curve, the voltage of the capacitor, rises during each second with the battery and falls during each second "
       "without it, like the teeth of a saw. Its peaks and its dips climb at first and then settle between two "
       "dotted levels, near 2.4 and 6.6 volts.")


@figure("f3-12-exr-square", size=(WIDE, 1.9), alt=ALT)
def exr_square(c):
    f = ph.Frame(c, (0, 10), (0, 10), box=(0, 0, 3.0, 1.45))
    f.axes("t", "V", "s", "V", xticks=[0, 2, 4, 6, 8, 10], yticks=[0, 3, 6, 9], grid=False)
    pts = []
    for k in range(10):
        e = EMF if k % 2 == 0 else 0.0
        pts += [f(k, e), f(k + 1, e)]
    c.path(pts, color="muted", width=style.CTRL, dash="dashed")
    for y in (HI, LO):
        c.segment(f(0, y), f(10, y), color="muted", width=style.CONSTR, dash="dotted")
    f.curve(volts, 0, 10, color="accent", n=600)
