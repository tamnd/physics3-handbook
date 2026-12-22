"""B1, Chapter 6, fig:cok-conductivity, Section 1 (conductors and insulators). The thermal conductivity of ten kitchen
materials on a logarithmic axis. Water at 20 °C is from data/B1/water-properties (NIST WebBook); ice is at 273 K;
the others are the values of Bergman et al. (2011) near 300 K: air 0.0263, oak across the grain 0.17, human muscle
0.41, plate glass 1.4, ice 1.88, stainless steel AISI 304 14.9, plain carbon steel 60.5, aluminium 237, copper 401,
all in W/(m K)."""

import math

from phb.figlib import figure

from _b1_06 import WATER

LAM = [("air", 0.0263), ("oak", 0.17), ("muscle", 0.41), ("water", WATER[20.0][2]), ("glass", 1.4), ("ice", 1.88),
       ("stainless steel", 14.9), ("carbon steel", 60.5), ("aluminium", 237.0), ("copper", 401.0)]
assert round(LAM[3][1], 3) == 0.598
assert round(LAM[3][1] / LAM[0][1]) == 23

ALT = ("A horizontal bar chart of the thermal conductivity in watts per metre kelvin, on a logarithmic axis from "
       "0.01 to 1000. From the top: air 0.026, oak 0.17, muscle 0.41, water 0.60, glass 1.4, ice 1.9, stainless "
       "steel 14.9, carbon steel 60.5, aluminium 237 and copper 401.")


SHOW = ["0.026", "0.17", "0.41", "0.60", "1.4", "1.9", "14.9", "60.5", "237", "401"]   # the printed values
assert all(abs(float(s) - v) / v < 0.02 for s, (_, v) in zip(SHOW, LAM))


@figure("b1-06-conductivity", size=(4.5, 2.9), aspect="auto", alt=ALT)
def conductivity(c):
    n = len(LAM)
    x0, x1 = -2.0, 3.0
    for k, (name, v) in enumerate(LAM):
        y = n - 1 - k
        c.region([(x0, y - 0.3), (math.log10(v), y - 0.3), (math.log10(v), y + 0.3), (x0, y + 0.3)],
                 color="accent", k=0.45, edge="accent", width=0.5)
        c.text((x0, y), name, pos="left")
        c.label((math.log10(v), y), r"\text{" + SHOW[k] + "}", pos="right", size="footnotesize")
    for e in range(-2, 4):
        c.segment((e, -0.6), (e, n - 0.4), color="light", width=0.4)
        c.tick((e, -0.6), (0, 1))
        c.label((e, -0.6), f"10^{{{e}}}", pos="below", size="footnotesize", tick=True)
    c.segment((x0, -0.6), (x1 + 0.2, -0.6), color="ink", width=0.5)
    c.label((0.5, -1.75), r"k\ (\mathrm{W/(m\,K)})", pos="center")
    c.view(-3.3, 3.4, -2.05, n - 0.3)
