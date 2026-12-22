"""A1, Chapter 4, fig:tel-xray-depth. How deep X-rays and gamma rays get into the air.

(a) The column of air above a height, Sigma = p/g (eq:tel-air-column), from the pressures of the U.S. Standard
Atmosphere, 1976 (ussa1976), on a log scale: 10 329 kg/m^2 at sea level, 29.3 kg/m^2 above 40 km. (b) The height at
which half of the photons that come straight down are left, against the photon energy, from the mass attenuation
coefficient of dry air (hubbell2004, data set nist-xray-air) and eq:tel-attenuation: the column ln 2 / kappa, then
the height of that column in the standard atmosphere. The points are the energies of the NIST table from 3 keV to
20 MeV; at 1 to 2 keV the height is above the 86 km of the table. Both panels mark an airliner at 11 km and a balloon
at 40 km.
"""

import math

import _a1_04 as k
from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

Z, P = k.air()
SIG = [math.log10(p / k.G) for p in P]
ES = [e for e in sorted(k.KAPPA) if k.half_height(e) is not None]
HS = [k.half_height(e) for e in ES]
assert ES[0] == 3 and ES[-1] == 20000 and len(ES) == 33
assert round(HS[0]) == 85 and round(k.half_height(10)) == 64 and round(HS[-1]) == 22
assert all(a > b for a, b in zip(HS, HS[1:]))
assert round(k.column(k.AIRLINER), -2) == 2300 and round(k.column(k.BALLOON), 1) == 29.3

ALT = ("Two graphs with the height above the ground on the vertical axis, from 0 to 90 kilometres. Dotted lines mark "
       "an airliner at 11 km and a balloon at 40 km. (a) The mass of air above one square metre, on a log scale "
       "from 0.1 to 10 000 kilograms a square metre: about 10 000 at the ground, about 2300 at 11 km, 29 at 40 km "
       "and less than 0.1 at 80 km; the curve is close to a straight line on this scale. (b) The height at which "
       "half of the photons coming straight down are left, against the photon energy on a log scale from 1 keV to "
       "20 MeV: 85 km at 3 keV, 64 km at 10 keV, 43 km at 30 keV, 37 km at 100 keV and 22 km at 20 MeV. No energy "
       "gets down to the height of an airliner.")


def heights(c, f, x0, x1, left=False):
    """The dotted lines of the airliner and the balloon, with their names at the right (or the left) end."""
    for h, name in ((k.AIRLINER, "airliner"), (k.BALLOON, "balloon")):
        c.path([f(x0, h), f(x1, h)], color="muted", width=style.CONSTR, dash="dotted")
        c.text(f(x0, h) if left else f(x1, h), name, pos="above right" if left else "above left", gap=1.5,
               color="mutedtext", halo=True)


@figure("a1-04-xray-depth", size=(WIDE, 2.5), aspect="auto", panels=2, alt=ALT)
def xray_depth(a, b):
    f = ph.Frame(a, (-1.5, 4.3), (0, 90))
    f.axes(r"\Sigma", "h", "kg/m^2", "km", xticks=[-1, 0, 1, 2, 3, 4],
           xticklabels=["0.1", "1", "10", "10^{2}", "10^{3}", "10^{4}"], yticks=[0, 20, 40, 60, 80], over=(0.3, 6))
    heights(a, f, -1.5, 4.3, left=True)
    a.path(f.pts(SIG, Z), color="series1", width=style.CURVE)
    a.caption = "air above a height"

    g = ph.Frame(b, (0, 4.5), (0, 90))
    g.axes("E", r"h_{1/2}", "keV", "km", xticks=[0, 1, 2, 3, 4],
           xticklabels=["1", "10", "10^{2}", "10^{3}", "10^{4}"], yticks=[0, 20, 40, 60, 80], over=(0.25, 6))
    heights(b, g, 0, 4.5)
    pts = g.pts([math.log10(e) for e in ES], HS)
    b.path(pts, color="series2", width=style.CTRL)
    for p in pts:
        b.point(p, r=1.4, color="series2")
    b.caption = "where half the photons are left"
