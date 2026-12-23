"""B1, Chapter 6, fig:cok-h, Section 4 (the heat transfer coefficient). The heat transfer coefficient h of six kitchen
cases on a logarithmic axis. The values are model values inside the typical ranges of Bergman et al. (2011),
Table 1.1, in W/(m^2 K): free convection of gases 2 to 25, of liquids 50 to 1000; forced convection of gases 25 to
250, of liquids 100 to 20000; boiling and condensation 2500 to 100000. The values for air include the radiation, about
5 W/(m^2 K) near room temperature (sec:bdy-keeping-warm), so still air and the oven sit near the top of the range of
free convection of gases. Boiling water is a liquid in free convection, stirred by its bubbles."""

import math

from phb.figlib import figure

H = [("still air", 8.0), ("oven", 20.0), ("fan oven", 40.0), ("frying oil", 400.0), ("boiling water", 1500.0),
     ("condensing steam", 10000.0)]
RANGE = {"still air": (2, 25 + 5), "oven": (2, 25 + 5), "fan oven": (25, 250), "frying oil": (50, 1000),
         "boiling water": (50, 20000), "condensing steam": (2500, 100000)}
assert all(lo <= v <= hi for name, v in H for lo, hi in [RANGE[name]])
assert round(1500 * (100 - 35) / (20 * (180 - 35))) == 34          # ex:cok-hand

ALT = ("A horizontal bar chart of the heat transfer coefficient in watts per square metre kelvin, on a logarithmic "
       "axis from 1 to 100000. From the top: still air 8, oven 20, fan oven 40, frying oil 400, boiling water 1500 "
       "and condensing steam 10000.")

SHOW = ["8", "20", "40", "400", "1500", "10000"]
assert all(float(s) == v for s, (_, v) in zip(SHOW, H))


@figure("b1-06-h", size=(4.2, 2.0), aspect="auto", alt=ALT)
def h_chart(c):
    n = len(H)
    x0, x1 = 0.0, 5.0
    for k, (name, v) in enumerate(H):
        y = n - 1 - k
        c.region([(x0, y - 0.3), (math.log10(v), y - 0.3), (math.log10(v), y + 0.3), (x0, y + 0.3)],
                 color="accent", k=0.45, edge="accent", width=0.5)
        c.text((x0, y), name, pos="left")
        c.label((math.log10(v), y), r"\text{" + SHOW[k] + "}", pos="right", size="footnotesize")
    for e in range(0, 6):
        c.segment((e, -0.6), (e, n - 0.4), color="light", width=0.4)
        c.tick((e, -0.6), (0, 1))
        c.label((e, -0.6), f"10^{{{e}}}", pos="below", size="footnotesize", tick=True)
    c.segment((x0, -0.6), (x1 + 0.2, -0.6), color="ink", width=0.5)
    c.label((2.5, -1.75), r"h\ (\mathrm{W/(m^2\,K)})", pos="center")
    c.view(-1.9, 5.7, -2.05, n - 0.3)
