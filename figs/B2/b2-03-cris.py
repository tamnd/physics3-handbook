"""B2, Chapter 3, fig:ghg-cris, Section 3 (the Earth seen from space). One spectrum of the infrared that leaves the
Earth, from CrIS on NOAA-20 at 12.56 N, 118.71 E on 15 April 2025, 05:29 UTC (data/B2/olr-spectrum, refs/han2012cris):
radiance in mW/(m^2 sr cm^-1) against the wave number, for its three bands, 650 to 1095, 1210 to 1750 and 2155 to
2550 cm^-1, with black bodies at 300 K and 220 K dashed. The 300 K curve per unit of wave number peaks near 588 cm^-1
(17.0 micrometres), left of the plot. The marked features: the window near 900 cm^-1 (brightness about 298 K), the
band of carbon dioxide near 667 with its central peak, ozone near 1042, the bend of water from 1300 to 1750."""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _b2_03 import BANDS, C2, planck_nu  # noqa: E402

from phb.figlib import figure  # noqa: E402
from phb.figlib import physics as ph  # noqa: E402

NU_PEAK = 2.821439 * 300 / (100 * C2)
assert round(NU_PEAK) == 588 and round(1e4 / NU_PEAK, 1) == 17.0
TOP = max(r for b in BANDS.values() for _, r, _ in b)
assert TOP < 150 and planck_nu(650, 300) < 160

ALT = ("A graph of the radiance in milliwatts per square metre per steradian per inverse centimetre, from 0 to 160, "
       "against the wave number from 600 to 2600 inverse centimetres. Two dashed curves, labelled 300 K and 220 K, "
       "fall from the left edge towards zero at the right; the 300 K curve starts near 150. The measured spectrum, "
       "in three pieces with gaps, follows the 300 K curve in the window near 900, drops to the 220 K curve near "
       "667 with a narrow spike in the middle, dips near 1042, and lies low and jagged from 1300 to 1750. The "
       "features are labelled carbon dioxide, window, ozone and water.")


@figure("b2-03-cris", size=(5.3, 2.9), aspect="auto", alt=ALT)
def cris(c):
    ph.plot_frame(c, 600, 2600, 0, 170, x=r"\tilde\nu", xunit="cm^{-1}", y="L", yunit=r"mW/(m^2\,sr\,cm^{-1})",
                  xticks=[600, 1000, 1400, 1800, 2200, 2600], yticks=[0, 40, 80, 120, 160], grid=False)
    for t, lab, y in ((300, r"300\ \mathrm{K}", 1650), (220, r"220\ \mathrm{K}", 1000)):
        c.curve([(n, planck_nu(n, t)) for n in range(600, 2601, 5)], color="muted", width=0.8, dash="dashed")
        c.label((y, planck_nu(y, t)), lab, pos="above right", color="muted")
    for b in BANDS.values():
        c.curve([(n, r) for n, r, _ in b], color="series1", width=0.5)
    c.label((667, 30), r"\mathrm{CO_2}", pos="below right")
    c.text((930, 147), "window", pos="above")
    c.label((1045, 30), r"\mathrm{O_3}", pos="above")
    c.label((1520, 42), r"\mathrm{H_2O}", pos="above")
