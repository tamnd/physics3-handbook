"""T1, Chapter 8, fig:ent-mixing. Mixing 1.0 kg of water at 80 °C with 1.0 kg at 20 °C: heats that cancel, entropies that do not.

Both end at 323.15 K. The heat is 4186 x 30 = 125.58 kJ. The entropies change by 4186 ln(323.15/353.15) = -371.62 J/K
and 4186 ln(323.15/293.15) = +407.85 J/K, sum +36.23 J/K. Asserted: these numbers.
"""

import math

from _t1_08 import C_WATER, PALE, SOFT, ZERO, rect

from phb.figlib import WIDE, figure, style

HOT, COLD = 80 + ZERO, 20 + ZERO
TF = (HOT + COLD) / 2
Q = C_WATER * (HOT - TF) / 1000
SH, SC = C_WATER * math.log(TF / HOT), C_WATER * math.log(TF / COLD)
assert round(Q, 1) == 125.6 and round(SH, 2) == -371.62 and round(SC, 2) == 407.85 and round(SH + SC, 1) == 36.2

ALT = ("Two panels of upright bars, above and below a zero line. (a) The heat: the hot water has a bar of minus 125.6 "
       "kilojoules below the line, the cold water one of plus 125.6 above it, and their sum is zero. (b) The change "
       "of the entropy: the hot water has a bar of minus 371.6 joules per kelvin, the cold water one of plus 407.9, "
       "and a third, small bar shows the sum, plus 36.2.")


def panel(c, vals, texts, k, unit, tick):
    c.path([(0, -1.0), (0, 1.0)], color="ink", width=style.AXIS)
    for j in (-1, 0, 1):
        c.path([(-0.05, k * tick * j), (0, k * tick * j)], color="ink", width=style.AXIS)
        c.label((-0.05, k * tick * j), str(tick * j), pos="left", size="footnotesize", gap=2)
    c.label((0, 1.0), unit, pos="above", size="footnotesize", gap=3)
    for i, (v, t, name) in enumerate(zip(vals, texts, ("hot", "cold", "sum"))):
        x = 0.14 + 0.56 * i
        up = v >= 0
        if abs(v) > 1e-9:
            rect(c, x, 0, x + 0.42, k * v, (PALE, SOFT, "accent")[i])
        c.label((x + 0.21, k * v), t, pos="above" if up else "below", size="footnotesize", gap=2)
        c.text((x + 0.21, 0), name, pos="below" if up else "above", size="footnotesize", gap=3)
    c.path([(0, 0), (1.76, 0)], color="ink", width=style.AXIS)


@figure("t1-08-mixing", size=(WIDE, 2.7), panels=2, share=True, alt=ALT)
def mixing(a, b):
    panel(a, (-Q, Q, 0.0), ("-125.6", "+125.6", "0"), 0.82 / Q, r"Q\ (\mathrm{kJ})", 100)
    panel(b, (SH, SC, SH + SC), ("-371.6", "+407.9", "+36.2"), 0.82 / SC, r"\Delta S\ (\mathrm{J/K})", 400)
    a.caption, b.caption = "heat", "entropy"
