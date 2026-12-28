"""B2, Chapter 2, fig:ebl-te-albedo, Section 3 (balance). The emission temperature
T_e = [S0 (1 - alpha)/(4 sigma)]^(1/4) against the albedo, for S0 = 1361 W/m^2. The Earth, alpha = 0.291,
is at 255.4 K. A black planet (alpha = 0) would be at 278.3 K, a planet as white as fresh snow (alpha = 0.8) at
186.1 K. Near the Earth the slope is -90 K per unit of
albedo, so a change of 0.01 in the albedo changes T_e by 0.9 K."""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _b2_02 import S0, t_emission  # noqa: E402

from phb.figlib import figure  # noqa: E402
from phb.figlib import physics as ph  # noqa: E402

TE = t_emission(S0, 0.291)
SLOPE = (t_emission(S0, 0.296) - t_emission(S0, 0.286)) / 0.01
assert round(TE, 1) == 255.4 and round(t_emission(S0, 0), 1) == 278.3 and round(t_emission(S0, 0.8), 1) == 186.1
assert round(SLOPE) == -90 and round(t_emission(S0, 0.30), 1) == 254.6

ALT = ("A graph of the emission temperature in kelvin, from 150 to 300, against the albedo from 0 to 1. The "
       "curve falls from 278 K at albedo 0, slowly at first and then faster, to 186 K at 0.8 and 150 K near 0.92. "
       "A dot at albedo 0.291 and 255 K is labelled Earth.")


@figure("b2-02-te-albedo", size=(4.4, 2.4), aspect="auto", alt=ALT)
def te_albedo(c):
    ph.plot_frame(c, 0, 1, 150, 300, x="\\alpha", y="T_\\mathrm{e}", xunit="", yunit="K",
                  xticks=[0, 0.2, 0.4, 0.6, 0.8, 1.0], xticklabels=["0", "0.2", "0.4", "0.6", "0.8", "1"],
                  yticks=[150, 200, 250, 300], grid=False)
    pts = [(a / 200, t_emission(S0, a / 200)) for a in range(0, 200) if t_emission(S0, a / 200) >= 150]
    c.curve(pts, color="series1", width=1.6)
    c.segment((0.291, 150), (0.291, TE), color="ink", dash="dashed", width=0.5)
    c.point((0.291, TE))
    c.text((0.31, TE + 5), "Earth", pos="above right")
