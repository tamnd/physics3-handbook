"""F3, Chapter 9, fig:crv-earth-step. The steps of one degree north and one degree east at 45 degrees north.

A globe of radius 1 with the circles of latitude and the meridians every 15 degrees, the near side solid, the
equator and the meridian of the point a little darker. At the point of latitude 45 N on the meridian 0 the step of one
degree north (along -theta-hat, of length R d theta) and the step of one degree east (along phi-hat, of length
R sin(theta) d phi) are drawn 14 times larger, with the cell they span shaded. For the mean radius R = 6371.0088 km
of constants.yaml the steps are 111.20 and 78.63 km (asserted), in the ratio sin 45 deg = 0.7071; the labels give
111.2 km and 78.6 km.
"""

import math

import numpy as np
from _f3_09 import eye_vector, globe, sph, sph_units

from phb.figlib import HALF, figure, style

RE = 6371.0088
D = math.radians(1.0)
N_KM, E_KM = RE * D, RE * math.sin(math.radians(45.0)) * D
assert round(N_KM, 2) == 111.20 and round(E_KM, 2) == 78.63
AZ, EL, BIG = 12.0, 24.0, 14.0
TH, PH = 45.0, 0.0

ALT = ("A globe seen from a little above the equator, covered with lines of latitude and longitude every 15 "
       "degrees. At 45 degrees north two arrows start from one point, drawn much larger than one degree: one "
       "points north along the meridian and is labelled 111.2 km, the other points east along the circle of "
       "latitude and is shorter, labelled 78.6 km. The small shaded cell they span has a right angle at the point.")


@figure("f3-09-earth-step", size=(HALF, 2.6), view=(AZ, EL), alt=ALT)
def earth_step(c):
    eye = eye_vector(AZ, EL)
    c.circle((0, 0), 1.0, color="ink", width=style.VECTOR)
    globe(c, 1.0, eye, lats=range(-75, 76, 15), lons=range(0, 360, 15), color="light", width=style.CONSTR)
    globe(c, 1.0, eye, lats=(0, 45), lons=(0,), color="muted", width=style.CTRL)
    r, th, ph = sph_units(TH, PH)
    P = sph(1.0, TH, PH)
    n = -th * D * BIG
    e = ph * math.sin(math.radians(TH)) * D * BIG
    c.polygon3([P, P + n, P + n + e, P + e], fill="accent", k=0.8, opacity=0.8, edge="muted", width=style.CONSTR)
    c.arrow3(P, P + n, color="accent", width=style.CURVE)
    c.arrow3(P, P + e, color="accent", width=style.CURVE)
    c.point(P, r=1.5)
    c.text(P + n, "111.2 km", pos="above left", gap=2)
    c.text(P + e, "78.6 km", pos="right", gap=2)
    c.label(P, "45^\\circ\\,\\mathrm{N}", pos="left", gap=3)
