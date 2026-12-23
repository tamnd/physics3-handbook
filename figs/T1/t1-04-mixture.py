"""T1, Chapter 4, fig:cal-mixture. The answer to the predict question: a block of 1 kg at 100 °C in 1 kg of water at
20 °C, with no heat lost.

The block and the water each relax to the same final temperature T_f = (C_b 100 + C_w 20)/(C_b + C_w) (eq:cal-mixture)
along exponentials with one time constant, the model of two bodies that exchange heat with each other and with
nothing else. The time scale is a sketch, so the time axis has no numbers. With c = 385 J/(kg K) for copper,
897 J/(kg K) for aluminium and 4186 J/(kg K) for water: (a) copper ends at 26.74 °C, (b) aluminium at 34.12 °C.
Asserted: these two values, and that the heat lost by each block equals the heat gained by its water.
"""

import math

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

C_W, T_B, T_W = 4186.0, 100.0, 20.0
CASES = {"copper": 385.0, "aluminium": 897.0}


def final(cb):
    return (cb * T_B + C_W * T_W) / (cb + C_W)


assert round(final(CASES["copper"]), 2) == 26.74 and round(final(CASES["aluminium"]), 2) == 34.12
for cb in CASES.values():
    assert math.isclose(cb * (T_B - final(cb)), C_W * (final(cb) - T_W))

ALT = ("Two graphs of the temperature, from 0 to 100 degrees Celsius, against the time. In each a block starts at 100 "
       "degrees and its water at 20 degrees, and the two curves meet at a final temperature, marked by a dashed line. "
       "(a) With copper the final temperature is 26.7 degrees. (b) With aluminium it is 34.1 degrees, higher, "
       "because aluminium has more than twice the specific heat capacity of copper.")


def panel(c, cb):
    tf = final(cb)
    f = ph.Frame(c, (0, 5), (0, 100), box=(0, 0, 2.0, 1.7))
    f.axes("t", "T", "", "^\\circ\\mathrm{C}", xticks=[], yticks=[0, 20, 40, 60, 80, 100], grid=False, over=0.12)
    f.curve(lambda t: tf + (T_B - tf) * math.exp(-1.5 * t), color="ink", width=style.CURVE)
    f.curve(lambda t: tf - (tf - T_W) * math.exp(-1.5 * t), color="accent", width=style.CURVE)
    c.segment(f(0, tf), f(5, tf), color="muted", width=style.CTRL, dash="dashed")
    c.label(f(5, tf), f"{tf:.1f}\\,^\\circ\\mathrm{{C}}", pos="above left", size="footnotesize")
    c.text(f(0.55, 60), "block", pos="right", size="footnotesize")
    c.text(f(0.6, T_W), "water", pos="right", size="footnotesize")


@figure("t1-04-mixture", size=(FULL, 2.3), panels=2, alt=ALT)
def mixture(a, b):
    panel(a, CASES["copper"])
    a.caption = "copper"
    panel(b, CASES["aluminium"])
    b.caption = "aluminium"
