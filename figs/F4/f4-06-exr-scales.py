"""F4, Chapter 6, fig:pde-exr-scales. The time to spread a distance, for three diffusivities.

t = L^2 / (2 D) on log scales, L from 1 um to 1 m and t from 1e-4 s to 1e9 s, for oxygen in water (D = 2.1e-9 m^2/s),
heat in water (1.43e-7) and water vapour in air (2.5e-5), in ink with the dashes of style.SERIES_DASH, clipped to the
frame. Dotted levels at 1 s, 1 h, 1 day and 1 year (3.156e7 s) on the right, and a key at the top left. Oxygen in
water: 0.0238 s at 10 um, 6.61 h at 1 cm and 7.5 years at 1 m (asserted).
"""

import math

import numpy as np

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

SERIES = [("oxygen in water", 2.1e-9), ("heat in water", 1.43e-7), ("water vapour in air", 2.5e-5)]
LEVELS = [("1 s", 1.0), ("1 h", 3600.0), ("1 day", 86400.0), ("1 year", 3.156e7)]
Y0, Y1 = -4.0, 9.0


def t_of(L, d):
    return L * L / (2 * d)


assert round(t_of(1e-5, 2.1e-9), 4) == 0.0238 and round(t_of(1e-2, 2.1e-9) / 3600, 2) == 6.61
assert round(t_of(1.0, 2.1e-9) / 3.156e7, 1) == 7.5

ALT = ("Time against distance on logarithmic scales, from one micrometre to one metre across and from ten to the minus "
       "4 to ten to the 9 seconds upwards. Three parallel straight lines rise with slope 2: oxygen in water highest, "
       "heat in water in the middle and water vapour in air lowest. Dotted levels mark one second, one hour, one day "
       "and one year.")


@figure("f4-06-exr-scales", size=(WIDE, 2.4), alt=ALT)
def scales(c):
    f = ph.Frame(c, (-6, 0), (Y0, Y1), box=(0, 0, 2.9, 2.0))
    f.axes("L", "t", "m", "s", xticks=list(range(-6, 1)), yticks=[-4, -2, 0, 2, 4, 6, 8],
           xticklabels=[f"10^{{{k}}}" for k in range(-6, 1)],
           yticklabels=[f"10^{{{k}}}" for k in range(-4, 9, 2)], grid=False)
    for name, s in LEVELS:
        y = math.log10(s)
        c.path([f(-2.5, y), f(0, y)], color="muted", width=style.GRID, dash="dotted")
        c.text(f(0, y), name, pos="right", size="small", gap=3)
    for k, (name, d) in enumerate(SERIES):
        xl = np.linspace(-6, 0, 121)
        yl = np.log10(t_of(10.0 ** xl, d))
        keep = (yl >= Y0) & (yl <= Y1)
        f.curve((xl[keep], yl[keep]), color="ink", width=style.CURVE, dash=style.SERIES_DASH[k])
        y = 8.3 - 0.9 * k
        c.path([f(-5.8, y), f(-5.1, y)], color="ink", width=style.CURVE, dash=style.SERIES_DASH[k])
        c.text(f(-5.0, y), name, pos="right", size="small", gap=2)
