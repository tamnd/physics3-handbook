"""F4, Chapter 6, fig:pde-diffusivities. Diffusivities near room temperature on a log scale.

Seven diffusivities D in m^2/s, one row each, as dots on a scale of log10 D from -10 to -3: a food dye in set
gelatine 4.0e-10 (the opening), sucrose in water 5.2e-10, oxygen in water 2.1e-9, heat in water 1.43e-7, heat in air
2.1e-5, water vapour in air 2.5e-5, heat in copper 1.16e-4. The upper scale gives the time t = L^2 / (2 D) for L = 1 cm
at D = 5.787e-10 (1 day), 1.389e-8 (1 h), 8.333e-7 (1 min) and 5.0e-5 (1 s) (asserted), with light lines down.
"""

import math

from _f4_06 import D_CU, D_DYE

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

L = 1e-2
ROWS = [("a dye in gelatine", D_DYE), ("sugar in water", 5.2e-10), ("oxygen in water", 2.1e-9),
        ("heat in water", 1.43e-7), ("heat in air", 2.1e-5), ("water vapour in air", 2.5e-5), ("heat in copper", D_CU)]
TOPS = [("1 day", 86400.0), ("1 h", 3600.0), ("1 min", 60.0), ("1 s", 1.0)]
DT = [L * L / (2 * t) for _, t in TOPS]
assert [f"{d:.3e}" for d in DT] == ["5.787e-10", "1.389e-08", "8.333e-07", "5.000e-05"]
assert round(L * L / (2 * 5.2e-10)) == 96154 and L * L / (2 * D_CU) < 1.0
assert all(-10 < math.log10(d) < -3 for _, d in ROWS)

ALT = ("A horizontal scale of the diffusivity D in square metres per second, from ten to the minus 10 to ten to the "
       "minus 3, with seven rows of dots. From slow to fast: a dye in gelatine and sugar in water near 5 times ten to "
       "the minus 10, oxygen in water near 2 times ten to the minus 9, heat in water near ten to the minus 7, heat in "
       "air and water vapour in air near 2 times ten to the minus 5, and heat in copper near ten to the minus 4. An "
       "upper scale marks the time to spread one centimetre: 1 day, 1 hour, 1 minute and 1 second, from left to right.")


@figure("f4-06-diffusivities", size=(FULL, 2.45), alt=ALT)
def diffusivities(c):
    f = ph.Frame(c, (-10.0, -3.0), (0.0, 7.6), box=(0, 0, 4.7, 2.0))
    y0, y1 = 0.6, 7.0
    c.path([f(-10.0, y0), f(-3.0, y0)], color="ink", width=style.AXIS, arrow="->")
    c.path([f(-10.0, y1), f(-3.0, y1)], color="ink", width=style.AXIS)
    for k in range(-10, -3):
        c.tick(f(k, y0), (0, 1))
        c.label(f(k, y0), f"10^{{{k}}}", pos="below", size="footnotesize", gap=2.6, tick=True)
    c.label(f(-3.0, y0), ph.quantity("D", "m^2/s"), pos="right", gap=6)
    for (name, _), d in zip(TOPS, DT):
        x = math.log10(d)
        c.path([f(x, y0), f(x, y1)], color="light", width=style.GRID)
        c.tick(f(x, y1), (0, 1))
        c.label(f(x, y1), name, pos="above", size="footnotesize", gap=2.6, tick=True, math=False)
    c.text(f(-3.0, y1), "to spread 1 cm", pos="right", size="small", gap=6)
    for i, (name, d) in enumerate(ROWS):
        x, y = math.log10(d), 6.2 - 0.85 * i
        f.point(x, y, r=2.2)
        c.text(f(x, y), name, pos="left" if d > 1e-6 else "right", size="small", gap=5)
