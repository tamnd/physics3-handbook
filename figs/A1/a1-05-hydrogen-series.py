"""A1, Chapter 5, fig:spc-hydrogen-series. The lines of the Lyman, Balmer and Paschen series of hydrogen from the
NIST ASD (data/Q1/nist-h-lines) on a log axis of wavelength from 90 nm to 2000 nm. NIST gives the Lyman lines in
vacuum and the others in air; the difference, under 0.03 percent, does not show at this scale. The visible band,
380 nm to 700 nm, is shaded in colour; the Balmer lines in it are drawn in their colours, the others in ink. Each
series crowds towards its limit on the short side.
"""

import math

import numpy as np

from _a1_05 import h_lines
from _a1_05 import wl_colour_b as wl_colour

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

SERIES = {s: [r["obs_wl_nm"] for r in h_lines(s)] for s in ("Lyman", "Balmer", "Paschen")}
assert round(max(SERIES["Lyman"]), 1) == 121.6 and round(max(SERIES["Balmer"]), 1) == 656.3
assert round(max(SERIES["Paschen"])) == 1875 and min(SERIES["Lyman"]) > 91 and min(SERIES["Paschen"]) > 820

ALT = ("Three groups of vertical lines on a log axis of wavelength from 90 nm to 2000 nm. The Lyman lines lie "
       "between 91 nm and 122 nm, in the ultraviolet. The Balmer lines lie between 365 nm and 656 nm, mostly in the "
       "visible band, which is shaded in the colours of the rainbow. The Paschen lines lie between 820 nm and 1875 "
       "nm, in the infrared. In each group the lines crowd together towards the short end.")


@figure("a1-05-hydrogen-series", size=(FULL, 1.5), alt=ALT)
def hydrogen_series(c):
    g = ph.Frame(c, (math.log10(80), math.log10(2200)), (0, 1), box=(0, 0, 10.0, 1.6))
    for w in np.arange(380.0, 700.01, 1.0):
        c.segment(g(math.log10(w), 0), g(math.log10(w), 0.12), color=wl_colour(w), width=1.2)
    for name, ws in SERIES.items():
        for w in ws:
            col = wl_colour(w) if 380 <= w <= 700 else "ink"
            c.segment(g(math.log10(w), 0.2), g(math.log10(w), 1.0), color=col, width=0.6)
        c.text(g(math.log10(max(ws)), 1.0), name, pos="above left" if name != "Lyman" else "above", gap=2)
    c.path([g(math.log10(80), 0), g(math.log10(2200), 0) + (0.25, 0)], color="ink", width=style.AXIS, arrow="->")
    for w in (100, 200, 500, 1000, 2000):
        c.tick(g(math.log10(w), 0), (0, 1))
        c.label(g(math.log10(w), 0), str(w), pos="below", size="footnotesize", gap=2.6, tick=True)
    for w in (90, 300, 400, 600, 700, 800, 900, 1500):
        c.tick(g(math.log10(w), 0), (0, 1), length=1.8)
    c.label(g(math.log10(2200), 0) + (0.25, 0), r"\lambda\ (\mathrm{nm})", pos="right", gap=3)
