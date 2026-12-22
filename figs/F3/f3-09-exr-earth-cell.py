"""F3, Chapter 9, fig:crv-exr-earth-cell. Cells of the latitude and longitude grid of exr:crv-earth-cell.

A globe of radius 1 with the circles of latitude every 30 degrees and the meridians every 30 degrees, the near side
light. Two cells drawn ten times larger than one degree, 10 by 10 degrees, are shaded: one from 60 to 70 N and one from
0 to 10 N, both between the meridians 0 and 10 E. The sides of the northern cell are labelled R d theta (along the
meridian) and R sin(theta) d phi (along the circle of latitude). Its area is near cos(65 deg) = 0.42 of the
equatorial one (asserted, from the integral of sin theta).
"""

import math

import numpy as np
from _f3_09 import eye_vector, globe, sph

from phb.figlib import HALF, figure, style

AZ, EL = 20.0, 25.0
ratio = (math.sin(math.radians(70)) - math.sin(math.radians(60))) / math.sin(math.radians(10))
assert abs(ratio - math.cos(math.radians(65))) < 0.01

ALT = ("A globe with lines of latitude and longitude every 30 degrees. Two shaded cells sit on the same pair of "
       "meridians: one on the equator and one far to the north. Both span the same angles, but the northern cell "
       "is much narrower east to west. Its side along the meridian is labelled R d theta, and its side along the "
       "circle of latitude is labelled R sin theta d phi.")


def cell(c, lat0, lat1, lon0, lon1, n=8):
    ts = np.linspace(90 - lat1, 90 - lat0, n)
    ps = np.linspace(lon0, lon1, n)
    for i in range(n - 1):
        for j in range(n - 1):
            c.polygon3([sph(1, ts[i], ps[j]), sph(1, ts[i + 1], ps[j]), sph(1, ts[i + 1], ps[j + 1]),
                        sph(1, ts[i], ps[j + 1])], fill="accent", k=0.6, opacity=0.9, edge=None)
    for t in (ts[0], ts[-1]):
        for p, q in zip(ps[:-1], ps[1:]):
            c.segment3(sph(1, t, p), sph(1, t, q), color="accent", width=style.CTRL)
    for p in (ps[0], ps[-1]):
        for s, u in zip(ts[:-1], ts[1:]):
            c.segment3(sph(1, s, p), sph(1, u, p), color="accent", width=style.CTRL)


@figure("f3-09-exr-earth-cell", size=(HALF, 2.5), view=(AZ, EL), alt=ALT)
def exr_earth_cell(c):
    eye = eye_vector(AZ, EL)
    c.circle((0, 0), 1.0, color="ink", width=style.VECTOR)
    globe(c, 1.0, eye, lats=(-60, -30, 0, 30, 60), lons=range(0, 360, 30), color="light", width=style.CONSTR)
    cell(c, 60, 70, 0, 10)
    cell(c, 0, 10, 0, 10)
    c.label(sph(1, 25, 0), "R\\,\\mathrm{d}\\theta", pos="left", gap=2)
    c.label(sph(1, 30, 5), "R\\sin\\theta\\,\\mathrm{d}\\varphi", pos="below right", gap=3)
