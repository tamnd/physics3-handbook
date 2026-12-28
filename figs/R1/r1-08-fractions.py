"""R1, Chapter 8, fig:emc-fractions. The share of the mass that a reaction gives out as energy, on a log scale from
1e-11 to 1 (sec:emc-nuclear).

- Hydrogen burns to liquid water: 285.8 kJ for 18.015 g [cox1989], 285.8e3/c^2/0.018015 = 1.77e-10.
- The fission of 235U into 141Ba, 92Kr and three neutrons: 0.186021 u of 236.052593 u = 7.88e-4 (ex:emc-fission).
- The fusion of 2H and 3H: 0.018882889 u of 5.030151059 u = 3.75e-3 (ex:emc-dt).
- Hydrogen into helium in the Sun: 0.028696874 u of 4.031300128 u = 7.12e-3.
- An electron and a positron that annihilate: 1.
"""

import math

from phb.figlib import WIDE, figure, style, tint
from phb.figlib import physics as ph

C = 299792458.0
ROWS = [
    ("hydrogen burns to water", 285.8e3 / C ** 2 / 0.018015),
    ("fission of uranium 235", 0.186021 / 236.052593),
    ("fusion of deuterium and tritium", 0.018882889 / 5.030151059),
    ("hydrogen into helium in the Sun", 0.028696874 / 4.031300128),
    ("electron and positron annihilate", 1.0),
]
SHOWN = ["1.8 \\times 10^{-10}", "7.9 \\times 10^{-4}", "3.8 \\times 10^{-3}", "7.1 \\times 10^{-3}", "1"]
assert [f"{v:.1e}" for _, v in ROWS[:4]] == ["1.8e-10", "7.9e-04", "3.8e-03", "7.1e-03"]

X0, X1 = -11.0, 0.0
ALT = ("Five horizontal bars on a log scale of the share of the mass given out, from 10 to the minus 11 to 1. The "
       "bar for hydrogen burning to water is short and ends at 1.8 times 10 to the minus 10. The bars for the "
       "fission of uranium 235, the fusion of deuterium and tritium, and hydrogen into helium in the Sun end close "
       "together, at 7.9 times 10 to the minus 4, 3.8 times 10 to the minus 3 and 7.1 times 10 to the minus 3. The "
       "bar for an electron and a positron that annihilate runs to 1.")


@figure("r1-08-fractions", size=(WIDE, 2.4), aspect="auto", alt=ALT)
def fractions(c):
    n = len(ROWS)
    f = ph.Frame(c, (X0, X1), (0.0, float(n)), box=(0.0, 0.0, 3.0, 2.0))
    f.axes(r"\Delta m/m", "", xticks=[-10, -8, -6, -4, -2, 0],
           xticklabels=["10^{-10}", "10^{-8}", "10^{-6}", "10^{-4}", "10^{-2}", "1"], yticks=[], grid=False)
    for i, ((name, v), shown) in enumerate(zip(ROWS, SHOWN)):
        y = n - 1 - i + 0.35
        lv = math.log10(v)
        c.polygon([f(X0, y - 0.13), f(lv, y - 0.13), f(lv, y + 0.13), f(X0, y + 0.13)], color="ink",
                  width=style.CONSTR, fill=tint("accent", 0.55))
        c.text(f(X0, y + 0.13), name, pos="above right", gap=2, size="footnotesize")
        c.label(f(lv, y), shown, pos="right", gap=3, size="footnotesize")
