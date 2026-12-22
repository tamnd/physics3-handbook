"""A1, Chapter 7, fig:str-atmosphere. The temperature of the atmosphere of the Sun against the height above the
visible surface, drawn as a schematic after fraknoi2022, Figure 15.8 (Section 15.1): about 5800 K in the photosphere, a
shallow minimum above it, about 10 000 K in the chromosphere, 2000 to 3000 km thick, a steep rise through a thin
transition region, and a million kelvin and more in the corona. The curve passes through rounded points and is not a
model; the axis of the temperature is logarithmic.

The program checks the numbers that the caption and the text give: 5800 K at the surface, 10 000 K near the top of the
chromosphere, more than 1e6 K in the corona, a rise of a factor of 100 within 300 km.
"""

import numpy as np

from phb.figlib import WIDE, figure
from phb.figlib.physics import Frame

PTS = [(0, 5800), (250, 4900), (500, 4400), (800, 5000), (1200, 6200), (1600, 7300), (1900, 8700), (2050, 10500),
       (2120, 2.0e4), (2170, 1.0e5), (2220, 5.0e5), (2300, 1.0e6), (2500, 1.4e6), (3000, 1.7e6)]
H = np.array([p[0] for p in PTS], float)
LT = np.log10([p[1] for p in PTS])


def logT(h):
    return float(np.interp(h, H, LT))


assert abs(10 ** logT(0) - 5800) < 1
assert 0.8e4 < 10 ** logT(2000) < 1.2e4
assert 10 ** logT(2400) > 1e6
assert logT(2350) - logT(2050) > 2.0

ALT = ("A graph of the temperature of the Sun's atmosphere against the height above the visible surface, from 0 to "
       "3000 kilometres, with a logarithmic temperature axis from 3000 to 3 million kelvin. The curve starts near "
       "6000 kelvin, dips a little, then climbs slowly to about 10 000 kelvin at 2000 kilometres. Then it shoots up "
       "almost vertically to above a million kelvin and stays there. Shaded bands name the layers: photosphere, "
       "chromosphere, transition region and corona.")


@figure("a1-07-atmosphere", size=(WIDE, 2.2), alt=ALT, aspect="auto")
def atmosphere(c):
    f = Frame(c, (0, 3000), (3.5, 6.5), box=(0, 0, 3.6, 1.8))
    f.axes("h", "T", "km", "K", xticks=(0, 500, 1000, 1500, 2000, 2500, 3000),
           yticks=(4, 5, 6), yticklabels=("10^{4}", "10^{5}", "10^{6}"), grid=False)
    for x0, x1, k in ((0, 500, 0.9), (2120, 2250, 0.82)):
        c.region([f(x0, 3.5), f(x1, 3.5), f(x1, 6.5), f(x0, 6.5)], color="accent", k=k)
    hs = np.linspace(0, 3000, 601)
    f.curve((hs, [logT(h) for h in hs]))
    c.text(f(250, 5.0), "photo-", pos="above", gap=0)
    c.text(f(250, 5.0), "sphere", pos="below", gap=0)
    c.text(f(1250, 4.6), "chromosphere", pos="center")
    c.text(f(2120, 5.1), "transition region", pos="left")
    c.text(f(2650, 6.0), "corona", pos="above", gap=8)
