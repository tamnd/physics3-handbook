"""A1, Chapter 7, fig:str-exr-year (exr:str-year). The flux of sunlight above the air at the distance of the Earth
over one year, for a Sun of constant power: F = 1361 W/m^2 (1 au / r)^2, with r from Kepler's equation for the
eccentricity 0.0167 and perihelion on day 3 (3 January). A dashed line marks 1361 W/m^2.

The program checks the numbers of the problem: the largest flux 1408 W/m^2 near day 3 and the smallest 1317 W/m^2
half a year later, near day 186 (early July).
"""

import math

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

from _a1_07 import F_EARTH

E, PERI, YEAR_D = 0.0167, 3.0, 365.256


def distance(day: float) -> float:
    """The distance of the Earth from the Sun in au on a day of the year, from Kepler's equation."""
    m = 2 * math.pi * (day - PERI) / YEAR_D
    ea = m
    for _ in range(30):
        ea = m + E * math.sin(ea)
    return 1 - E * math.cos(ea)


def flux(day: float) -> float:
    return F_EARTH / distance(day) ** 2


DAYS = [i * 0.5 for i in range(0, 731)]
HI = max(DAYS, key=flux)
LO = min(DAYS, key=flux)
assert round(flux(HI)) == 1408 and abs(HI - 3) < 1, (flux(HI), HI)
assert round(flux(LO)) == 1317 and abs(LO - 185.6) < 1.5, (flux(LO), LO)

XR, YR = (0.0, 365.0), (1300.0, 1420.0)
MONTHS = [0, 31, 59, 90, 120, 151, 181, 212, 243, 273, 304, 334]
NAMES = [r"\text{" + n + "}" for n in ("Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec")]

ALT = ("A plot of the flux of sunlight above the air, from 1300 to 1420 watts per square metre, against the day of "
       "the year, with the months marked. The curve is highest, near 1408, in early January, falls to its lowest, "
       "near 1317, in early July, and rises again. A dashed line marks 1361.")


@figure("a1-07-exr-year", size=(WIDE, 2.3), aspect="auto", alt=ALT)
def year(c):
    f = ph.Frame(c, XR, YR, box=(0, 0, 5.0, 2.8))
    f.axes(r"\text{day of the year}", r"F\ (\mathrm{W/m^2})", xticks=MONTHS, xticklabels=NAMES,
           yticks=[1300, 1320, 1340, 1360, 1380, 1400, 1420], grid=True)
    f.curve(lambda x: F_EARTH, 0.0, 365.0, color="muted", dash="dashed", width=style.CTRL)
    f.curve(flux, 0.0, 365.0, color="accent")
