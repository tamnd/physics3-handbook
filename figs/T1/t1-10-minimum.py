"""T1, Chapter 10, fig:fre-minimum. A block on a cushion of gas, and the energy, the entropy term and their sum.

n = 0.010 mol at 298.15 K, area 10 cm^2, the load presses with p1 = nRT/(A x 0.200 m) = 123.9 kPa, 2.3 kg of block and
piston and the air at 101.3 kPa. U = p1 A h = 123.9 h, -TS = -24.79 ln(h/0.2) and F = U - TS in joules, h in
metres. The lowest F is at h = nRT/(p1 A) = 0.200 m. Asserted: these numbers and the place of the minimum.
"""

import math

from _t1_10 import GREY, PALE, R, T_GAS, rect

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

NRT, LOAD, H0 = 0.010 * R * T_GAS, 123.9, 0.200
assert round(NRT, 2) == 24.79 and round(NRT / LOAD, 3) == H0


def u_of(h):
    return LOAD * h / 100


def ts(h):
    return -NRT * math.log(h / 100 / H0)


def f_of(h):
    return u_of(h) + ts(h)


assert [round(f_of(h), 2) for h in (10, 15, 20, 30, 40)] == [29.57, 25.72, 24.78, 27.12, 32.38]
assert min(range(50, 401), key=lambda k: f_of(k / 10)) == 200

ALT = ("(a) An upright cylinder. A piston with a heavy block on it closes a gas, and the height of the gas is marked "
       "h, 20 centimetres. (b) Three curves against the height of the piston, from 0 to 40 centimetres, in joules. "
       "The energy U is a straight line that rises from 0 to 50. The term minus T S falls from 34 at 5 centimetres "
       "through 0 at 20 to minus 17 at 40. Their sum F falls from 41 at 5 centimetres to a lowest value of 25 at 20 "
       "centimetres and then rises slowly to 32.")


@figure("t1-10-minimum", size=(FULL, 2.8), panels=2, ratios=(0.55, 1.45), alt=ALT)
def minimum(a, b):
    w, h, top = 0.72, 0.95, 1.75
    rect(a, 0, 0, w, h, PALE, color=None)
    a.path([(0, top), (0, 0), (w, 0), (w, top)], color="ink", width=style.CURVE)
    rect(a, 0.01, h, w - 0.01, h + 0.1, tint("muted", 0.4), width=style.VECTOR)
    rect(a, 0.12, h + 0.1, w - 0.12, h + 0.55, GREY, width=style.VECTOR)
    a.text((w / 2, h / 2), "gas", pos="center")
    ph.dimension(a, (w, 0), (w, h), "h", offset=-0.2)
    a.caption = "the cylinder"
    f = ph.Frame(b, (0, 40), (-20, 60), box=(0, 0, 2.7, 2.15))
    f.axes("h", "", "cm", "", xticks=[0, 10, 20, 30, 40], yticks=[-20, 0, 20, 40, 60], grid=True, over=0.1)
    b.text(f(0, 60) + (0, 0.1), "energy (J)", pos="right", gap=4)
    f.curve(u_of, 0, 40, color="ink", width=style.VECTOR)
    f.curve(ts, 5, 40, color="ink", width=style.VECTOR, dash="dashed")
    f.curve(f_of, 5, 40, color="accent", width=style.CURVE)
    b.path([f(20, -20), f(20, f_of(20))], color="muted", width=style.CTRL, dash="dashed")
    f.point(20, f_of(20), r=2.0, color="accent")
    b.label(f(34, u_of(34)), "U", pos="above left", gap=3)
    b.label(f(31, ts(31)), "-TS", pos="above right", gap=3)
    b.label(f(6.6, f_of(6.6)), "F", pos="above right", gap=3, color="accent")
    b.caption = "energy against entropy"
