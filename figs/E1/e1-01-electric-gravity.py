"""E1, Chapter 1, fig:chg-electric-gravity. The electric force over the gravitational force, on a log scale.

The ratio k e^2 / (G m^2) does not depend on the distance. For two protons it is 1.24e36, for two electrons 4.2e42;
the second bar runs past the end of the scale (10^40) and ends in an arrow. Constants: k from epsilon_0 (CODATA 2022),
e exact, G = 6.674e-11, m_p = 1.673e-27 kg (as in the text), m_e = 9.109e-31 kg.
"""

import math

from _e1_01 import E_SI, K, NEG, POS

from phb.figlib import FULL, figure, style, tint

G = 6.674e-11
M_P, M_E = 1.673e-27, 9.109e-31
R_P = K * E_SI ** 2 / (G * M_P ** 2)
R_E = K * E_SI ** 2 / (G * M_E ** 2)
assert round(R_P / 1e36, 2) == 1.24 and round(R_E / 1e42, 1) == 4.2

TOP = 40                       # the scale runs from 10^0 to 10^TOP
S = 0.12                       # drawing units per power of ten
H = 0.32                       # the height of a bar

ALT = ("A horizontal log scale of force ratios from 1 to 10 to the 40. A long bar for two protons reaches 1.24 times "
       "10 to the 36. A longer bar for two electrons reaches 4.2 times 10 to the 42, beyond the scale end with an "
       "arrow. Labelled ticks mark 1, 10 to the 10, 10 to the 20, 10 to the 30 and 10 to the 40.")


@figure("e1-01-electric-gravity", size=(FULL, 1.45), alt=ALT)
def electric_gravity(c):
    xe = S * TOP
    # the scale
    c.path([(0, 0), (xe, 0)], color="ink", width=style.AXIS)
    for k in range(TOP + 1):
        c.tick((S * k, 0), (0, 1), length=4.5 if k % 10 == 0 else 2.2)
    for k in range(0, TOP + 1, 10):
        c.label((S * k, 0), "1" if k == 0 else f"10^{{{k}}}", pos="below", size="footnotesize", gap=3)
    c.text((xe / 2, -0.42), "electric force / gravitational force", pos="below", size="small")
    # two protons
    y1 = 0.45
    xp = S * math.log10(R_P)
    c.polygon([(0, y1), (xp, y1), (xp, y1 + H), (0, y1 + H)], color=POS, width=style.CTRL, fill=tint(POS, 0.75))
    c.text((0.08, y1 + H / 2), "two protons", pos="right", size="footnotesize")
    c.label((xp - 0.04, y1 + H / 2), "1.24\\times10^{36}", pos="left", size="footnotesize")
    # two electrons, past the end of the scale
    y2 = y1 + H + 0.22
    xm = xe + 0.35
    c.polygon([(0, y2), (xm, y2), (xm, y2 + H), (0, y2 + H)], color=NEG, width=style.CTRL, fill=tint(NEG, 0.75))
    c.arrow((xm, y2 + H / 2), (xm + 0.45, y2 + H / 2), color=NEG, width=style.VECTOR)
    c.text((0.08, y2 + H / 2), "two electrons", pos="right", size="footnotesize")
    c.label((xm + 0.45, y2 + H / 2), "4.2\\times10^{42}", pos="right", size="footnotesize")
    c.helper((xe, 0), (xe, y2 + H + 0.12))
