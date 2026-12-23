"""A1, Chapter 5, fig:spc-stefan. The power that one square metre of a black body sends out, M = sigma T^4
(eq:spc-stefan), against the temperature T, on log scales of both: a line with the slope 4. The dots mark a body at
room temperature (300 K), a stove ring (800 K), a lamp filament (2800 K), Betelgeuse (3650 K), the Sun (5772 K) and
Rigel (12 000 K).

The program checks the numbers of the text: 459 W for one square metre at 300 K, 6.29e7 W at 5772 K, and the factor
117 between Rigel and Betelgeuse.
"""

import math

from phb.figlib import figure, style
from phb.figlib import physics as ph

import _a1_05 as s

BODIES = (("room", 300.0, "right"), ("stove ring", 800.0, "right"), ("lamp filament", 2800.0, "left"),
          ("Betelgeuse", 3650.0, "right"), ("Sun", s.T_SUN, "left"), ("Rigel", 12000.0, "left"))
assert round(s.stefan(300.0)) == 459 and round(s.stefan(s.T_SUN) / 1e5) == 629
assert round(s.stefan(12000.0) / s.stefan(3650.0)) == 117

XR, YR = (2.0, 4.3), (0.0, 10.0)            # log10 of T in K, log10 of M in W m^-2

ALT = ("A graph of the power that one square metre of a black body sends out, from 1 to ten to the 10 watts per "
       "square metre, against its temperature, from 100 to 20 000 kelvin, both on log scales. A straight line rises "
       "with the slope 4. Dots on the line mark, from the bottom left, a body at room temperature, a stove ring, a "
       "lamp filament, Betelgeuse, the Sun and Rigel at the top right.")


@figure("a1-05-stefan", size=(4.25, 3.0), aspect="auto", alt=ALT)
def stefan(c):
    f = ph.Frame(c, XR, YR, box=(0, 0, 6.5, 4.6))
    f.axes(r"T", r"M", "K", r"W\,m^{-2}", xticks=[2, 3, 4], yticks=[0, 2, 4, 6, 8, 10],
           xticklabels=[r"10^2", r"10^3", r"10^4"],
           yticklabels=[r"1", r"10^2", r"10^4", r"10^6", r"10^8", r"10^{10}"], grid=True)
    f.curve(lambda x: math.log10(s.stefan(10 ** x)), XR[0], XR[1], color="accent", width=style.CURVE)
    for name, t, pos in BODIES:
        p = f(math.log10(t), math.log10(s.stefan(t)))
        c.point(p, color="ink", r=1.8)
        c.text(p, name, pos=pos, gap=4, size="footnotesize", halo=True)
