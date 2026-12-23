"""A1, Chapter 9, fig:die-tracks-massive. The tracks of stars of 15 and 25 solar masses on the HR diagram, from the
MIST v1.2 models of data/A1/mist-tracks (choi2016, dotter2016; the track of 25 solar masses is made by the MIST web
interpolator between the tracks of 24 and 26), from the zero-age main sequence to the ignition of carbon, where the
tracks end. The track of one solar mass is drawn thin and grey for comparison, to the tip of the red giant branch.

The program checks the words of the text: both tracks cross to the right at nearly constant luminosity (within a
factor of 2.5 for 15 and 1.6 for 25 from the end of the main sequence to carbon ignition) and end as red
supergiants cooler than 4500 K and larger than 900 R_sun; the star of 25 keeps 14.1 solar masses at carbon ignition.
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

from _a1_09 import events, hr_frame, track

E15, E25, E1 = events(15.0), events(25.0), events(1.0)
for e, k in ((E15, 2.5), (E25, 1.6)):
    assert 10 ** (e["C_burn_start"]["log_L"] - e["TAMS"]["log_L"]) < k
    assert 10 ** e["C_burn_start"]["log_Teff"] < 4500 and 10 ** e["C_burn_start"]["log_R"] > 900
assert round(E25["C_burn_start"]["star_mass"], 1) == 14.1

ALT = ("An HR diagram, the luminosity on a log scale from 0.3 to 1 million times the Sun's, against the surface "
       "temperature from 50 000 kelvin on the left to 2300 kelvin on the right. The track of 15 solar masses starts "
       "on the main sequence near 32 000 kelvin and 21 000 suns, moves up a little, then crosses to the right at "
       "about 50 000 to 100 000 suns and ends as a red supergiant near 3300 kelvin. The track of 25 solar masses "
       "starts near 39 000 kelvin and 81 000 suns and crosses at about 200 000 suns to end near 4300 kelvin. A thin "
       "grey track of one solar mass sits far below, from the main sequence up the red giant branch.")


@figure("a1-09-tracks-massive", size=(FULL, 3.0), aspect="auto", alt=ALT)
def tracks_massive(c):
    f, at = hr_frame(c, (0, 0, 6.0, 3.4), 50000.0, 2300.0, -0.5, 6.0, (40000, 20000, 10000, 5000, 3000),
                     [0, 2, 4, 6], ph)
    c.label(f(-math.log10(2300.0), -0.5) + (0.2, 0), r"T_\mathrm{eff}\ (\mathrm{K})", pos="right", gap=3)
    c.label(f(-math.log10(50000.0), 6.0) + (0, 0.15), r"L / L_\odot", pos="right", gap=4)
    t1 = track(1.0)
    k = (t1["eep"] >= E1["ZAMS"]["eep"]) & (t1["eep"] <= E1["RGB_tip"]["eep"])
    f.curve((-t1["log_Teff"][k], t1["log_L"][k]), color="muted", width=style.CTRL)
    c.text(at(10 ** E1["ZAMS"]["log_Teff"], 10 ** E1["ZAMS"]["log_L"]), r"1 solar mass", pos="right", gap=4)
    for m, e, col, dash in ((15.0, E15, "series1", "solid"), (25.0, E25, "series2", "dashed")):
        t = track(m)
        k = t["eep"] >= e["ZAMS"]["eep"]
        f.curve((-t["log_Teff"][k], t["log_L"][k]), color=col, width=style.CURVE, dash=dash)
        mid = t["log_L"][k][np.argmin(abs(t["log_Teff"][k] - math.log10(12000.0)))]
        c.text(at(12000.0, 10 ** mid), f"{m:.0f} solar masses", pos="above" if m > 20 else "below", gap=4)
        end = e["C_burn_start"]
        c.point(at(10 ** end["log_Teff"], 10 ** end["log_L"]), color=col)
    end = E15["C_burn_start"]
    c.text(at(3500.0, 1.2e4), "red supergiants", pos="center")
