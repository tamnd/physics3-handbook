"""A1, Chapter 11, fig:hub-light-curve. The light curve of the Cepheid Z Lacertae from the epoch photometry of Gaia
DR3 (vallenari2023), data/A1/cepheids-gaia: the 52 magnitudes in the G band, measured over 992 days, folded with the
period of Gaia DR3 vari_cepheid, P = 10.886 days. Phase 0 is the brightest point. Each point is drawn twice, at its
phase and one cycle later, so that two cycles show.

The program checks the numbers of sec:hub-cepheids: 52 points over 91 cycles, the period of 10.886 days, and the
range from G = 7.65 to 8.38, 0.73 magnitudes.
"""

import numpy as np

from phb.figlib import figure, style
from phb.figlib import physics as ph

from _a1_11 import fold, zlac

T, G, PER = zlac()
PH = fold(T, G, PER)
assert len(G) == 52 and round(PER, 3) == 10.886 and round((T.max() - T.min()) / PER) == 91
assert round(G.min(), 2) == 7.65 and round(G.max(), 2) == 8.38 and round(G.max() - G.min(), 2) == 0.73
ORDER = np.argsort(PH)

ALT = ("A graph of the G magnitude of Z Lacertae, 8.5 at the bottom and 7.6 at the top, so that brighter is "
       "higher, against the phase from 0 to 2, two cycles of 10.9 days. The dots trace a smooth wave: from the "
       "peak at phase 0 the star fades steadily for about half a cycle, to its faintest near magnitude 8.4, then "
       "brightens again to the next peak, at phase 1. The second cycle repeats the first.")


@figure("a1-11-light-curve", size=(4.25, 2.3), aspect="auto", alt=ALT)
def light_curve(c):
    f = ph.Frame(c, (0.0, 2.0), (8.5, 7.45), box=(0.0, 0.0, 3.6, 1.85))
    f.axes(r"\mathrm{phase}", "G", "", "", xticks=[0, 0.5, 1, 1.5, 2], xticklabels=["0", "0.5", "1", "1.5", "2"],
           yticks=[8.4, 8.2, 8.0, 7.8, 7.6], grid=False, over=(0.12, 0.1))
    for k in (0, 1):
        for p, g in zip(PH, G):
            f.point(p + k, g, color="series1", r=1.4)
    c.path([f(1.0, 8.5), f(1.0, 7.45)], color="muted", width=style.GRID, dash="dashed")
    c.arrow(f(1.0, 7.53), f(2.0, 7.53), color="ink", width=style.CTRL, both=True)
    c.text(f(1.5, 7.53), "one period, 10.886 days", pos="above", size="footnotesize", gap=1.5)
