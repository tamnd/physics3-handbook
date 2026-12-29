"""B2, Chapter 3, fig:ghg-bands, Section 3 (the bands). The spectrum of Planck per unit of wavelength of a black body at
288 K, scaled to a peak of 1 at 10.06 micrometres, from 0 to 30 micrometres, with the window from 8 to 13 micrometres
shaded and the centres of the fundamental bands that change the dipole marked (refs/cccbdb2022, refs/herzberg1945):
water at 3756 and 3657 cm^-1 (2.66 and 2.73 micrometres) and 1595 cm^-1 (6.27); carbon dioxide at 2349 (4.26) and
667 (15.0); methane at 3019 (3.31) and 1306 (7.66); ozone at 1042 (9.60). An arrow marks the turning of water beyond
15 micrometres (refs/pierrehumbert2010)."""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _b2_03 import B_WIEN, T_S, planck_lam  # noqa: E402

from phb.figlib import figure  # noqa: E402
from phb.figlib import physics as ph  # noqa: E402

WN = {"H2O": [3756, 3657, 1595], "CO2": [2349, 667], "CH4": [3019, 1306], "O3": [1042]}
UM = {g: [1e4 / w for w in v] for g, v in WN.items()}
assert [round(x, 2) for x in UM["H2O"]] == [2.66, 2.73, 6.27] and [round(x, 2) for x in UM["CO2"]] == [4.26, 14.99]
assert [round(x, 2) for x in UM["CH4"]] == [3.31, 7.66] and round(UM["O3"][0], 2) == 9.60
PEAK = planck_lam(B_WIEN / T_S, T_S)
NAME = {"H2O": r"\mathrm{H_2O}", "CO2": r"\mathrm{CO_2}", "CH4": r"\mathrm{CH_4}", "O3": r"\mathrm{O_3}"}
COL = {"H2O": "series2", "CO2": "series1", "CH4": "ink", "O3": "ink"}
# (gas, wavelength of the mark, height of its label, side of the label)
MARKS = [("H2O", 2.7, 1.12, "above left"), ("CH4", 3.31, 1.52, "above"), ("CO2", 4.26, 1.32, "above right"),
         ("H2O", 6.27, 1.12, "above"), ("CH4", 7.66, 1.32, "above"), ("O3", 9.60, 1.52, "above"),
         ("CO2", 15.0, 1.12, "above")]

ALT = ("A graph of the spectrum of a black body at 288 K, scaled to a peak of 1, against the wavelength from 0 to 30 "
       "micrometres. The curve rises from zero near 3, peaks near 10 and falls slowly. A shaded strip from 8 to 13 "
       "is labelled window. Vertical marks show band centres: water near 2.7 and at 6.3, methane at 3.3 and 7.7, "
       "carbon dioxide at 4.3 and 15, and ozone at 9.6. An arrow from 18 to 30 is labelled water, turning.")


@figure("b2-03-bands", size=(5.2, 2.7), aspect="auto", alt=ALT)
def bands(c):
    ph.plot_frame(c, 0, 30, 0, 1.68, x=r"\lambda\;(\mu\mathrm{m})", y=r"B_\lambda/B_{\lambda,\mathrm{max}}",
                  xticks=[0, 5, 10, 15, 20, 25, 30], yticks=[0, 0.5, 1], yticklabels=["0", "0.5", "1"], grid=False)
    c.region([(8, 0), (13, 0), (13, 1.02), (8, 1.02)], color="muted", k=0.82)
    c.text((11.3, 0.12), "window", pos="above")
    c.curve([(x, planck_lam(x * 1e-6, T_S) / PEAK) for x in [1 + 0.05 * i for i in range(581)]], color="ink",
            width=1.4)
    for g, x, y, side in MARKS:
        c.segment((x, 0), (x, y - 0.06), color=COL[g], width=0.9)
        c.label((x, y), NAME[g], pos=side, color=COL[g])
    c.arrow((18, 0.85), (29.5, 0.85), color="series2", width=0.9)
    c.text((23.7, 0.88), "water, turning", pos="above", color="series2")
