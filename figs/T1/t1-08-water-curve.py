"""T1, Chapter 8, fig:ent-water-curve. The entropy of 1.0 kg of water from ice at -20 °C to steam at 140 °C.

At the pressure of the air: ice with c = 2100 J/(kg K), a jump 334 kJ/273.15 K = 1.223 kJ/K, water with
4186 J/(kg K), a jump 2256 kJ/373.15 K = 6.046 kJ/K, and steam with 2.0 kJ/(kg K). The entropy counts from the ice at
-20 °C. Asserted: the four heights 0.160, 1.382, 2.688 and 8.734 kJ/K at the ends of the jumps.
"""

import math

from _t1_08 import C_WATER, L_ICE, ZERO

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

C_ICE, C_STEAM, L_V = 2100.0, 2000.0, 2256e3
S1 = C_ICE * math.log(ZERO / (ZERO - 20)) / 1000
S2 = S1 + L_ICE / ZERO / 1000
S3 = S2 + C_WATER * math.log((ZERO + 100) / ZERO) / 1000
S4 = S3 + L_V / (ZERO + 100) / 1000
assert [round(s, 3) for s in (S1, S2, S3, S4)] == [0.160, 1.382, 2.688, 8.734]

ALT = ("A graph of the entropy of one kilogram of water, from 0 to 10 kilojoules per kelvin, against the temperature "
       "from minus 20 to 140 degrees Celsius. It starts at zero with ice at minus 20 degrees and rises slowly to 0.16 "
       "at 0 degrees. There it jumps up by 1.22, where the ice melts. It rises slowly to 2.69 at 100 degrees, and "
       "jumps by 6.05 where the water boils. The steam then warms with a slow rise to 8.9.")


@figure("t1-08-water-curve", size=(WIDE, 2.7), alt=ALT)
def water_curve(c):
    f = ph.Frame(c, (-20, 140), (0, 10), box=(0, 0, 3.4, 2.2))
    f.axes(r"\theta", "S", r"^\circ\mathrm{C}", "kJ/K", xticks=[-20, 0, 20, 40, 60, 80, 100, 120, 140],
           yticks=[0, 2, 4, 6, 8, 10], grid=True, over=0.12)
    f.curve(lambda t: C_ICE * math.log((t + ZERO) / (ZERO - 20)) / 1000, -20, 0, color="accent", width=style.CURVE)
    f.curve(lambda t: S2 + C_WATER * math.log((t + ZERO) / ZERO) / 1000, 0, 100, color="accent", width=style.CURVE)
    f.curve(lambda t: S4 + C_STEAM * math.log((t + ZERO) / (ZERO + 100)) / 1000, 100, 140, color="accent",
            width=style.CURVE)
    for t, lo, hi in ((0, S1, S2), (100, S3, S4)):
        c.path([f(t, lo), f(t, hi)], color="accent", width=style.CURVE, dash="dashed")
    c.text(f(0, S2), "ice melts", pos="above", gap=4, size="footnotesize")
    c.label(f(4, 0.62), r"1.22\,\mathrm{kJ/K}", pos="right", gap=2, size="footnotesize")
    c.text(f(100, 6.3), "water boils", pos="left", gap=5, size="footnotesize")
    c.label(f(100, 5.5), r"6.05\,\mathrm{kJ/K}", pos="left", gap=5, size="footnotesize")
    c.text(f(52, 2.1), "water", pos="above left", gap=4, size="footnotesize")
    c.text(f(121, 8.8), "steam", pos="above", gap=4, size="footnotesize")
