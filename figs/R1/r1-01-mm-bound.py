"""R1, Chapter 1, fig:gal-mm-bound and ex:gal-mm-bound. The amplitude of the swing of eq:gal-swing, amp(v) =
L beta^2 / lambda (amp of _r1_01, L = 11 m, 550 nm), against the speed v through the ether from 0 to 35 km/s. It
reaches 0.20 fringe at the orbital speed 29.8 km/s (a dot). The readings of 1887 put the amplitude below 0.02 fringe,
a tinted band; the curve leaves the band at 9.4 km/s (a hollow dot, with a thin line down to the axis).
"""

import math

from _r1_01 import amp

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

VB = 29.8 * math.sqrt(0.02 / 0.20)
assert round(VB, 1) == 9.4 and abs(amp(VB) - 0.1 * amp(29.8)) < 1e-12
assert round(amp(29.8), 2) == 0.20 and round(amp(35), 2) == 0.27

ALT = ("A graph of the amplitude of the swing of the fringes, from 0 to 0.3 fringe, against the speed through the "
       "ether, from 0 to 35 kilometres per second. The curve is a parabola from the origin that reaches 0.20 fringe "
       "at 29.8 kilometres per second, the orbital speed of the Earth, marked by a dot. A shaded band along the "
       "bottom, below 0.02 fringe, holds what the readings of 1887 allow. The curve leaves the band at 9.4 "
       "kilometres per second, marked by an open dot.")


@figure("r1-01-mm-bound", size=(WIDE, 2.4), alt=ALT)
def mm_bound(c):
    f = ph.Frame(c, (0, 35), (0, 0.3), box=(0, 0, 3.2, 1.9))
    c.region([f(0, 0), f(35, 0), f(35, 0.02), f(0, 0.02)], color="accent")
    f.axes("v", "", "km/s", xticks=[0, 10, 20, 30], yticks=[0, 0.1, 0.2, 0.3])
    f.curve(amp, 0, 35, color="accent")
    c.segment(f(VB, 0), f(VB, amp(VB)), color="muted", width=style.CONSTR, dash="dashed")
    c.segment(f(0, amp(29.8)), f(29.8, amp(29.8)), color="muted", width=style.CONSTR, dash="dashed")
    f.point(29.8, amp(29.8), color="accent", r=2.2)
    f.point(VB, amp(VB), color="accent", r=2.2, hollow=True)
    c.label(f(29.8, amp(29.8)), r"29.8\ \mathrm{km/s}", pos="below right", color="accent")
    c.label(f(VB, 0.02), r"9.4\ \mathrm{km/s}", pos="above left", color="accent")
    c.text(f(24, 0.02), "allowed by the readings", pos="above", gap=2)
    c.text(f(0, 0.3) + (-0.1, 0.3), "amplitude (fringe)", pos="right", gap=2)
