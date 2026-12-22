"""F3, Chapter 12, fig:fod-exr-house. A house in the daily swing of the air outside (exr:fod-house).

Outside (ink): T_out = 28 + 6 cos(2 pi (t - 15 h)/24 h) C, warmest at 15 h. Inside (accent): the steady periodic
solution of dT/dt = -(T - T_out)/tau with tau = 6.0 h, T = 28 + 6 r cos(2 pi (t - 15 h)/24 h - phi), with
r = 1/sqrt(1 + (omega tau)^2) = 0.537 and phi = arctan(omega tau) = 1.004 rad, a delay of 3.83 h (asserted), over two
days, from 0 to 48 h.
"""

import math

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

TH, W = 6.0, 2 * math.pi / 24
R = 1 / math.sqrt(1 + (W * TH) ** 2)
PHI = math.atan(W * TH)
assert round(R, 3) == 0.537 and round(PHI, 3) == 1.004 and round(PHI / W, 2) == 3.83
out = lambda t: 28 + 6 * math.cos(W * (t - 15))
inside = lambda t: 28 + 6 * R * math.cos(W * (t - 15) - PHI)

ALT = ("A graph of temperature against the time over two days, from 0 to 48 hours. A wave of the air outside swings "
       "between 22 and 34 degrees, warmest in the middle of the afternoon. A smaller wave of the air inside swings "
       "about the same middle, 28 degrees, by about half as much, and its peaks come a few hours later.")


@figure("f3-12-exr-house", size=(WIDE, 1.95), alt=ALT)
def exr_house(c):
    f = ph.Frame(c, (0, 48), (20, 36), box=(0, 0, 3.0, 1.5))
    f.axes("t", "T", "h", "^\\circ C", xticks=[0, 6, 12, 18, 24, 30, 36, 42, 48], yticks=[20, 24, 28, 32, 36],
           grid=False)
    f.curve(out, 0, 48, color="ink", width=style.VECTOR)
    f.curve(inside, 0, 48, color="accent")
    c.text(f(15, out(15)), "outside", pos="above")
    c.text(f(23.5, inside(23.5) + 0.3), "inside", pos="above right")
