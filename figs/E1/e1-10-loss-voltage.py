"""E1, Chapter 10, fig:far-loss-voltage. The loss in the line of Estimate far-grid against the voltage, on
logarithmic scales (computed).

The line has R = 10 ohm and carries P = 500 MW. At the voltage V the current is P/V and the line takes
I^2 R = P^2 R / V^2, the fraction P R / V^2 of the power: a straight line of slope -2 on logarithmic scales. The
points: 3.1 % at 400 kV (16 MW), 41 % at 110 kV, 1250 % at 20 kV (6.3 GW). The loss would equal the power at
V = sqrt(P R) = 71 kV; below it the formula has no meaning, since a line cannot lose more than it carries (the
shaded band). The axes are log10 of V in kV and of the loss in percent.
"""

import math

import numpy as np

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

P, RES = 500e6, 10.0                       # W, ohm


def loss_pct(v_kv):
    """The loss in the line in percent of the power, at the voltage v_kv in kV."""
    return 100 * P * RES / (v_kv * 1e3) ** 2


VSTAR = math.sqrt(P * RES) / 1e3           # kV, where the loss equals the power
PTS = [(400, "above right"), (110, "above right"), (20, "above right")]
assert f"{loss_pct(400):.1f}" == "3.1" and f"{loss_pct(400) * P / 100 / 1e6:.0f}" == "16"
assert f"{loss_pct(110):.0f}" == "41"
assert f"{loss_pct(20):.0f}" == "1250" and f"{loss_pct(20) * P / 100 / 1e9:.2f}" == "6.25"
assert f"{VSTAR:.0f}" == "71" and abs(loss_pct(VSTAR) - 100) < 1e-9
assert abs(math.log10(loss_pct(100)) - math.log10(loss_pct(10)) + 2) < 1e-12       # slope -2

XT = [10, 20, 50, 100, 200, 500, 1000]
YT = [0.1, 1, 10, 100, 1000, 10000]

ALT = ("A graph with logarithmic scales of the loss in the line, in percent of the power, against the voltage from "
       "10 to 1000 kilovolts. A straight line falls from left to right, by a factor 100 for each factor 10 in "
       "voltage. Points mark 1250 percent at 20 kilovolts, 41 percent at 110 kilovolts and 3.1 percent at 400 "
       "kilovolts. A horizontal line at 100 percent meets it at 71 kilovolts; the band above that line is shaded.")


@figure("e1-10-loss-voltage", size=(WIDE, 2.6), alt=ALT)
def loss_voltage(c):
    f = ph.Frame(c, (1, 3), (-1, 4), box=(0, 0, 4.2, 2.6))
    f.axes("V", r"\text{loss}", "kV", r"\%", xticks=[math.log10(x) for x in XT],
           yticks=[math.log10(y) for y in YT], xticklabels=[str(x) for x in XT],
           yticklabels=["0.1", "1", "10", "100", "1000", r"10\,000"])
    c.region([f(1, 2), f(3, 2), f(3, 4), f(1, 4)], color="muted")
    c.segment(f(1, 2), f(3, 2), color="muted", width=style.CTRL, dash="dashed")
    c.text(f(2.45, 3.4), "loss larger than the power", pos="center", size="small")
    f.curve(lambda x: math.log10(loss_pct(10 ** x)), 1, 3, color="accent", n=2)
    c.segment(f(math.log10(VSTAR), -1), f(math.log10(VSTAR), 2), color="muted", width=style.CTRL, dash="dotted")
    f.point(math.log10(VSTAR), 2, r"71\ \mathrm{kV}", pos="above right", color="ink")
    for v, pos in PTS:
        y = loss_pct(v)
        lab = f"{y:.1f}" if y < 10 else f"{y:.0f}"
        f.point(math.log10(v), math.log10(y), rf"{lab}\,\%", pos=pos, color="accent")
