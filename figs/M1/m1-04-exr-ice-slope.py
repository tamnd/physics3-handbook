"""M1, Chapter 4, fig:exr-ice-slope. The figure of exr:ice-slope.

A car parked on an icy street that slopes at 15 degrees. The figure gives the angle only; the exercise asks for the
coefficient of static friction that holds the car, mu_s >= tan 15 = 0.27, and compares it with ice (about 0.05 to
0.3), so it gives no answer.
"""

import math

from _m1_04 import car, polar, wedge

from phb.figlib import HALF, figure, style

TH = 15.0
assert abs(math.tan(math.radians(TH)) - 0.268) < 0.001

ALT = ("A side view of a small car parked on a street that slopes up to the right at 15 degrees. The surface of the "
       "street is marked as ice.")


@figure("m1-04-exr-ice-slope", size=(HALF, 1.6), alt=ALT)
def ice(c):
    wedge(c, (0, 0), 4.2, TH)
    c.arc((0, 0), 1.1, 0, TH, color="ink", width=style.CTRL)
    c.label(polar(1.1, TH / 2), "15^\\circ", pos="right", size="small")
    c.segment(polar(0.4, TH), polar(4.2 / math.cos(math.radians(TH)), TH), color="series2", width=style.VECTOR)
    car(c, polar(2.6, TH), deg=TH, length=1.5)
    c.text(polar(3.9, TH), "ice", pos="below right", size="small", color="series2")
