"""F3, Chapter 8, fig:ith-wmm-br. The radial component of the Earth's magnetic field over the whole sphere.

The data are data/F3/wmm2025/extract/br-sphere.csv (data set wmm2025): the radial component B_r of the World Magnetic
Model 2025.0 on the sphere of radius 6371.2 km, at the centres of 2592 cells of 5 x 5 degrees, in microtesla
(positive outward), with the area of each cell in km^2. The map is equirectangular: longitude -180 to 180 degrees
across, latitude 90 - colatitude up. Each cell is filled by its value in steps of 10 microtesla: positive values in
shades of the accent, from light to dark; negative values in shades of grey, from light to dark. The thick line is
B_r = 0, by marching squares on the bilinear interpolation of the cell values (periodic in longitude); the dashed line
is the equator. The extremes are marked: the largest value 66.5 at colatitude 152.5, longitude 137.5 (south of
Australia), the smallest -60.7 at colatitude 22.5, longitude 102.5 (Siberia). The colour bar below runs from -61 to
67 microtesla. Asserted: 2592 cells; min -60.749 and max 66.4807 at those cells; the area-weighted share of the
positive cells is 0.523; the sum of B_r dA (microtesla times km^2 is weber) over the positive cells is 7.855369e9 Wb
and over the negative cells -7.855782e9 Wb, as the 5 degree row of flux.csv; the 0.5 degree row of flux.csv rounds to
7.8555e9, -7.8555e9 and a net -4.2e3 Wb.
"""

import csv
import math
import os

import numpy as np

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

HERE = os.path.dirname(os.path.abspath(__file__))
EXTRACT = os.path.join(HERE, "..", "..", "data", "F3", "wmm2025", "extract")


def read(name):
    with open(os.path.join(EXTRACT, name), newline="") as fh:
        return list(csv.DictReader(fh))


_rows = read("br-sphere.csv")
COLAT = np.array([float(r["colat_deg"]) for r in _rows])
LON = np.array([float(r["lon_deg"]) for r in _rows])
BR = np.array([float(r["Br_uT"]) for r in _rows])
AREA = np.array([float(r["area_km2"]) for r in _rows])
assert len(BR) == 2592
NLAT, NLON = 36, 72
_i = np.round((COLAT - 2.5) / 5).astype(int)
_j = np.round((LON + 177.5) / 5).astype(int)
GRID = np.full((NLAT, NLON), np.nan)        # GRID[i, j]: colatitude 2.5 + 5 i, longitude -177.5 + 5 j
GRID[_i, _j] = BR
assert not np.isnan(GRID).any()

assert round(float(BR.min()), 3) == -60.749 and round(float(BR.max()), 4) == 66.4807
IMIN, IMAX = int(BR.argmin()), int(BR.argmax())
assert (COLAT[IMIN], LON[IMIN]) == (22.5, 102.5) and (COLAT[IMAX], LON[IMAX]) == (152.5, 137.5)
SHARE = float(AREA[BR > 0].sum() / AREA.sum())
assert round(SHARE, 3) == 0.523
_flux = {(r["model"], r["grid_deg"]): r for r in read("flux.csv")}
OUT, IN = float((BR * AREA)[BR > 0].sum()), float((BR * AREA)[BR < 0].sum())
_r5 = _flux[("WMM2025", "5")]
assert abs(OUT - float(_r5["outward_Wb"])) < 1e-6 * OUT and abs(IN - float(_r5["inward_Wb"])) < 1e-6 * OUT
assert round(OUT, -6) == 7.855e9 and round(IN, -6) == -7.856e9
_r05 = _flux[("WMM2025", "0.5")]
assert round(float(_r05["outward_Wb"]), -5) == 7.8555e9 and round(float(_r05["inward_Wb"]), -5) == -7.8555e9
assert round(float(_r05["net_Wb"]), -2) == -4.2e3

STEP, BMIN, BMAX = 10.0, -61.0, 67.0
assert BMIN <= BR.min() and BR.max() <= BMAX


def shade(b):
    """The fill of the value b (microtesla): a shade of the accent above zero, of grey below."""
    k = min(int(abs(b) // STEP), 6)
    return tint("accent", 0.86 - 0.13 * k) if b > 0 else tint("ink", 0.92 - 0.11 * k)


def br_at(lon, lat):
    """B_r by bilinear interpolation of the cell values, periodic in longitude."""
    u = (lon + 177.5) / 5
    v = min(max((90 - lat - 2.5) / 5, 0.0), NLAT - 1.0)
    j0, i0 = math.floor(u), min(math.floor(v), NLAT - 2)
    fu, fv = u - j0, v - i0
    j0, j1 = j0 % NLON, (j0 + 1) % NLON
    return ((1 - fu) * (1 - fv) * GRID[i0, j0] + fu * (1 - fv) * GRID[i0, j1] + (1 - fu) * fv * GRID[i0 + 1, j0]
            + fu * fv * GRID[i0 + 1, j1])


ZERO = ph.contour(br_at, (-180.0, 180.0, -90.0, 90.0), 0.0, 180)

ALT = ("A world map, longitude from -180 to 180 degrees across and latitude from -90 to 90 degrees up, in cells of 5 "
       "by 5 degrees coloured by the radial component of the Earth's magnetic field from the World Magnetic Model "
       "2025: outward (positive) in shades of the accent colour over most of the southern half, inward (negative) in "
       "shades of grey over most of the northern half. A thick line marks where the radial component is zero; it "
       "wanders well away from the dashed equator. The largest value, 66.5 microtesla, is marked south of Australia, "
       "and the smallest, -60.7 microtesla, over Siberia. A colour bar below runs from -61 to 67 microtesla. The "
       "positive part is 52.3 percent of the area.")

YBAR = -130.0                               # the colour bar, in the units of the map (degrees)


def xbar(b):
    return -150 + 300 * (b - BMIN) / (BMAX - BMIN)


@figure("f3-08-wmm-br", size=(FULL, 3.25), alt=ALT)
def wmm_br(c):
    for i in range(NLAT):
        lat1 = 90 - 5 * i
        j = 0
        while j < NLON:
            f = shade(GRID[i, j])
            k = j
            while k + 1 < NLON and shade(GRID[i, k + 1]) == f:
                k += 1
            x0, x1 = -180 + 5 * j, min(-174.7 + 5 * k, 180)     # a little overlap, so that no seam shows
            y0 = max(lat1 - 5.3, -90)
            c.path([(x0, y0), (x1, y0), (x1, lat1), (x0, lat1)], color=None, closed=True, fill=f, layer=1)
            j = k + 1
    for x in range(-150, 180, 30):
        c.path([(x, -90), (x, 90)], color="white", width=style.CONSTR)
    for y in (-60, -30, 30, 60):
        c.path([(-180, y), (180, y)], color="white", width=style.CONSTR)
    c.path([(-180, 0), (180, 0)], color="muted", width=style.CONSTR, dash="dashed")
    for p in ZERO:
        c.path(p, color="ink", width=1.8)
    c.polygon([(-180, -90), (180, -90), (180, 90), (-180, 90)], color="ink", width=style.AXIS)
    for x in range(-180, 181, 60):
        c.tick((x, -90), (0, 1))
        c.label((x, -90), f"{x}^\\circ", pos="below", gap=2.6, tick=True, size="footnotesize")
    for y in range(-90, 91, 30):
        c.tick((-180, y), (1, 0))
        c.label((-180, y), f"{y}^\\circ", pos="left", gap=2.6, tick=True, size="footnotesize")
    c.text((0, -101), "longitude", pos="below", gap=2)
    c.text((-180, 90), "latitude", pos="above", gap=3)
    for lon, lat, txt, pos in ((LON[IMAX], 90 - COLAT[IMAX], "66.5", "right"),
                               (LON[IMIN], 90 - COLAT[IMIN], "-60.7", "right")):
        c.point((lon, lat), color="white", r=2.2)
        c.point((lon, lat), color="ink", r=1.3)
        c.label((lon, lat), txt, pos=pos, gap=3, halo=True)
    edges = [BMIN] + [STEP * k for k in range(-6, 7)] + [BMAX]
    for b0, b1 in zip(edges[:-1], edges[1:]):
        c.path([(xbar(b0), YBAR), (xbar(b1), YBAR), (xbar(b1), YBAR + 7), (xbar(b0), YBAR + 7)], color=None,
               closed=True, fill=shade((b0 + b1) / 2), layer=1)
    c.polygon([(xbar(BMIN), YBAR), (xbar(BMAX), YBAR), (xbar(BMAX), YBAR + 7), (xbar(BMIN), YBAR + 7)],
              color="ink", width=style.AXIS)
    c.segment((xbar(0), YBAR - 2), (xbar(0), YBAR + 9), color="ink", width=1.8)
    for b in range(-60, 61, 20):
        c.tick((xbar(b), YBAR), (0, 1))
        c.label((xbar(b), YBAR), f"{b}", pos="below", gap=2.6, tick=True, size="footnotesize")
    c.label((xbar(BMAX), YBAR + 3.5), "B_r\\;(\\mu\\mathrm{T})", pos="right", gap=4)
    c.text((0, YBAR - 13), "positive part 52.3\\% of the area", pos="below", gap=2)
