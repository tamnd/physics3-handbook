"""Q1, Chapter 5, fig:xry-recoil. The fraction K/E of the energy of the photon that the recoil electron takes,
eq:xry-recoil, against the scattering angle, for molybdenum K-alpha (17.4 keV) and for gamma rays of 662 keV."""

import math

from phb.figlib import WIDE, figure
from phb.figlib import physics as ph

ALT = ("A plot of the fraction of the photon energy that the electron takes, from 0 to 0.8, against the scattering "
       "angle from 0 to 180 degrees. A lower curve labelled 17.4 keV rises slowly from 0 to about 0.06 at 180 "
       "degrees. An upper curve labelled 662 keV rises from 0 through about 0.56 at 90 degrees to about 0.72 at 180 "
       "degrees.")

MEC2 = 510.99895                # keV


def frac(e_kev: float, deg: float) -> float:
    k = e_kev / MEC2 * (1 - math.cos(math.radians(deg)))
    return k / (1 + k)


assert f"{frac(17.4, 180):.2f}" == "0.06" and f"{frac(662, 90):.2f}" == "0.56" and f"{frac(662, 180):.2f}" == "0.72"


@figure("q1-05-recoil", size=(WIDE, 2.5), alt=ALT)
def recoil(c):
    g = ph.Frame(c, (0, 180), (0, 0.8), box=(0, 0, 5.4, 3.0))
    g.axes(r"\theta\;(^\circ)", r"K/E", xticks=[0, 45, 90, 135, 180], yticks=[0, 0.2, 0.4, 0.6, 0.8])
    g.curve(lambda d: frac(662, d), 0, 180, color="accent")
    g.curve(lambda d: frac(17.4, d), 0, 180, color="ink")
    c.label(g(120, frac(662, 120)), r"662\ \mathrm{keV}", pos="above left", gap=4)
    c.label(g(150, frac(17.4, 150)), r"17.4\ \mathrm{keV}", pos="above", gap=4)
