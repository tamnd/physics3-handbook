"""A1, Chapter 9, fig:die-track-sun. The track of a star of one solar mass on the HR diagram, from the MIST v1.2 model
of data/A1/mist-tracks (choi2016, dotter2016): log L against log T_eff, hot on the left, from the zero-age main
sequence to the start of the white dwarf cooling track. The rows of the helium flash (EEP 605 to 631, which MIST
fills by interpolation) are dashed. The stages are named; the Sun today (5772 K, 1 L_sun) and Arcturus (4286 K and
196 L_sun from its radius, ex:die-arcturus, ramirez2011) are marked.

The program checks the numbers of the text: the tip of the red giant branch at 173 R_sun, 2400 L_sun and 3070 K; the
burning of helium in the core between 47 and 102 L_sun for 110 million years; the largest size on the asymptotic
giant branch, 352 R_sun and 5700 L_sun; the white dwarf of 0.54 M_sun at 47 600 K. Arcturus lies on the hot side of
the red giant branch of the model at its luminosity.
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

from _a1_09 import ARCTURUS, T_SUN, events, hr_frame, lum, track

T = track(1.0)
E = events(1.0)
tip, zahb, tahb = E["RGB_tip"], E["ZACHeB"], E["TACHeB"]
agb, wd = E["AGB_max_R"], E["WD_cooling_start"]
assert round(10 ** tip["log_R"]) == 173 and round(10 ** tip["log_L"], -2) == 2400
assert round(10 ** tip["log_Teff"], -1) == 3070
assert round(10 ** zahb["log_L"]) == 47 and round(10 ** tahb["log_L"]) == 102
assert round((tahb["star_age"] - zahb["star_age"]) / 1e6, -1) == 110
assert round(10 ** agb["log_R"]) == 352 and round(10 ** agb["log_L"], -2) == 5700
assert round(wd["star_mass"], 2) == 0.54 and round(10 ** wd["log_Teff"], -2) == 47600
L_ARC = lum(ARCTURUS["r"], ARCTURUS["teff"])
assert round(L_ARC) == 196
EEP, LT, LL = T["eep"], T["log_Teff"], T["log_L"]
rgb = (EEP >= E["TAMS"]["eep"]) & (EEP <= tip["eep"])
t_rgb = 10 ** float(np.interp(math.log10(L_ARC), LL[rgb], LT[rgb]))
assert t_rgb < ARCTURUS["teff"] - 200, t_rgb
assert 1.0e5 < 10 ** max(T["log_Teff"]) < 2.0e5

T_HOT, T_COOL = 200000.0, 2300.0
L_LO, L_HI = -0.5, 4.2

ALT = ("An HR diagram, the luminosity on a log scale from 0.3 to 16 000 times the Sun's against the surface "
       "temperature from 200 000 kelvin on the left to 2300 kelvin on the right. The track of a star of one solar "
       "mass starts on the main sequence near the Sun, marked with a dot. It moves right and then climbs steeply "
       "along the red giant branch to the tip at 2400 suns and 3070 kelvin. Arcturus sits a little to the left of "
       "this climb at about 200 suns. A dashed line drops from the tip to a small clump near 50 to 100 suns, the "
       "burning of helium in the core. The track then climbs again along the asymptotic giant branch to about 5700 "
       "suns, crosses far to the left at high luminosity to about 120 000 kelvin, and drops to the start of the white "
       "dwarf near 47 600 kelvin and 1.6 suns.")


def seg(a: float, b: float):
    k = (EEP >= a) & (EEP <= b)
    return LT[k], LL[k]


@figure("a1-09-track-sun", size=(FULL, 3.2), aspect="auto", alt=ALT)
def track_sun(c):
    box = (0, 0, 6.0, 3.6)
    f, at = hr_frame(c, box, T_HOT, T_COOL, L_LO, L_HI, (100000, 50000, 20000, 10000, 5000, 3000), [0, 1, 2, 3, 4], ph)
    c.label(f(-math.log10(T_COOL), L_LO) + (0.2, 0), r"T_\mathrm{eff}\ (\mathrm{K})", pos="right", gap=3)
    c.label(f(-math.log10(T_HOT), L_HI) + (0, 0.15), r"L / L_\odot", pos="right", gap=4)

    def draw(a, b, dash="solid"):
        lt, ll = seg(a, b)
        f.curve((-lt, ll), color="accent", width=style.CURVE, dash=dash)

    draw(E["ZAMS"]["eep"], tip["eep"])
    draw(tip["eep"], zahb["eep"], "dashed")
    draw(zahb["eep"], wd["eep"])
    c.point(at(T_SUN, 1.0), color="ink")
    c.text(at(T_SUN, 1.0), "Sun today", pos="right", gap=4)
    c.point(at(ARCTURUS["teff"], L_ARC), color="ink")
    c.text(at(ARCTURUS["teff"], L_ARC), "Arcturus", pos="left", gap=3)
    c.text(at(6200, 0.75), "main sequence", pos="left", gap=2)
    c.text(at(4250, 30), "red giant branch", pos="right", gap=2)
    c.text(at(10 ** tip["log_Teff"], 10 ** tip["log_L"]), "helium flash", pos="right", gap=3)
    c.text(at(10 ** zahb["log_Teff"], 10 ** zahb["log_L"]), "helium burns in the core", pos="left", gap=4)
    c.text(at(10 ** agb["log_Teff"], 10 ** agb["log_L"]), "asymptotic giant branch", pos="above", gap=4)
    c.text(at(10 ** wd["log_Teff"], 10 ** wd["log_L"]), "white dwarf", pos="below", gap=4)
    c.point(at(10 ** wd["log_Teff"], 10 ** wd["log_L"]), color="accent")
