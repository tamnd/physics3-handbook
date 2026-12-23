"""T1, Chapter 9, fig:frg-fridge-door. A fridge with its door open in a closed kitchen.

The kitchen of _t1_09 from above, not to scale. The fridge draws P = 100 W with K_fr = 1.5: it takes 150 W of heat
from the air at its open door and gives 250 W to the air from the coils at its back, so the kitchen gains 100 W,
the electrical power. The arrows are as wide as their powers. Asserted: the three powers and the gain.
"""

from _t1_06 import band
from _t1_07 import FILL
from _t1_09 import kitchen

from phb.figlib import WIDE, figure

P, K = 100.0, 1.5
QC = K * P
QH = QC + P
assert (QC, QH, QH - QC) == (150.0, 250.0, P)
S = 0.002                           # the width of an arrow for each watt


def watts(v):
    return f"{v:g}" + r"\,\mathrm{W}"


ALT = ("A closed kitchen seen from above, with a fridge in the middle and its door swung wide open. A broad blue "
       "arrow of 150 watts goes from the air of the kitchen into the open front of the fridge. A broader red "
       "arrow of 250 watts goes from the coils at its back into the air. A narrow grey arrow of 100 watts comes "
       "along the cable from a socket on the wall. The kitchen gains 100 watts.")


@figure("t1-09-fridge-door", size=(WIDE, 2.7), alt=ALT)
def fridge_door(c):
    p = kitchen(c, door=100.0)
    band(c, (1.5, 0.12), (1.5, 0.88), S * QC, FILL["cold"], length=0.14)
    c.label((1.5 + S * QC / 2, 0.45), watts(QC), pos="right", gap=3)
    band(c, (1.5, 1.62), (1.5, 1.95), S * QH, FILL["hot"], length=0.12)
    c.label((1.5 + S * QH / 2, 1.70), watts(QH), pos="right", gap=3)
    band(c, (2.85, 1.15), (1.95, 1.15), S * P, FILL["work"], length=0.12)
    c.label((2.4, 1.15 - S * P / 2), watts(P), pos="below", gap=2)
    c.text((0.1, 1.9), "kitchen", pos="below right", gap=0)
    c.text((1.5, 1.2), "fridge", pos="center")
    c.text((2.9, 0.1), r"the kitchen gains " + "100 W", pos="above left", gap=0)
