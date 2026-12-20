"""E1, Chapter 12, fig:mxw-leaky. (a) A charged capacitor, not joined to anything, whose gap holds a material that
conducts a little. At four heights the current density J_f (ink) points from the positive plate to the negative
plate and dD/dt (accent) points back with the same length; B = 0. (b) Q/Q0 = exp(-t/tau) against t/tau, with the
point (1, 1/e) marked."""

import math

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

ALT = ("Two panels. (a) A charged capacitor on its own, its gap filled with a shaded material that conducts a "
       "little. At four heights two arrows of the same length lie side by side: one in ink points from the "
       "positive plate to the negative plate, the current density, and one in the accent points back, the rate of "
       "change of D. A note says that B is zero. (b) A graph of the charge, as a fraction of its first value, "
       "against the time in units of tau. It falls from 1 along an exponential curve, and a dot marks the value "
       "1 over e at one tau.")


@figure("e1-12-leaky", size=(WIDE, 2.0), panels=2, cols=2, alt=ALT)
def leaky(a, b):
    a.view(-1.7, 1.3, -1.15, 1.15)
    a.region([(-0.7, -0.85), (0.7, -0.85), (0.7, 0.85), (-0.7, 0.85)], color="muted", k=0.85)
    a.segment((-0.75, -0.9), (-0.75, 0.9), color="accent", width=2.4)
    a.segment((0.75, -0.9), (0.75, 0.9), color="ink", width=2.4)
    a.text((-0.75, 0.9), "+Q", pos="above", color="accent")
    a.text((0.75, 0.9), "−Q", pos="above")
    for y in (-0.6, -0.2, 0.2, 0.6):
        a.arrow((-0.4, y + 0.06), (0.4, y + 0.06), color="ink")
        a.arrow((0.4, y - 0.06), (-0.4, y - 0.06), color="accent")
    a.label((0.0, 0.66), r"\mathbf{J}_\mathrm{f}", pos="above", size="footnotesize")
    a.label((0.0, -0.66), r"\partial\mathbf{D}/\partial t", pos="below", color="accent", size="footnotesize")
    a.label((-1.3, 0.0), r"\mathbf{B} = 0", pos="center", size="footnotesize")
    a.caption = "a leaky capacitor"

    f = ph.Frame(b, (0, 4), (0, 1), box=(0, 0, 2.6, 2.0))
    f.axes(r"t/\tau", r"Q/Q_0", xticks=[0, 1, 2, 3, 4], yticks=[0, 0.5, 1])
    f.curve(lambda t: math.exp(-t), 0, 4, color="accent")
    b.helper(f(1, 0), f(1, math.exp(-1)))
    b.helper(f(0, math.exp(-1)), f(1, math.exp(-1)))
    f.point(1, math.exp(-1), r"1/e", pos="above right", color="accent")
    b.caption = "the charge decays"
