"""A1, Chapter 7, fig:str-butterfly. The butterfly diagram: where the spots appear. For each four Carrington
rotations (4 x 27.3 days) since 1874 and each band of latitude 2 degrees wide, a cell is shaded when spots covered it, darker for a
larger area (the mean daily area in millionths of the hemisphere: more than 0, 10 and 100). Data: data/A1/sunspot-
latitudes, from the Royal Greenwich Observatory and the USAF/NOAA areas (times 1.4 from 1977) as compiled by NASA/MSFC
(hathaway2015, msfc2026), and the NOAA Solar Region Summaries from 2016 (swpc2026srs).

The program checks what the caption and the text say: almost every spot lies within 40 degrees of the equator; each
cycle starts near 25 to 30 degrees and ends near 5 to 10: in cycle 23 the mean latitude of the spot area is 22 degrees
in its first two years and 8 in its last two; the two hemispheres have spots at the same times.
"""

import numpy as np

from phb.figlib import FULL, figure, style, tint
from phb.figlib.physics import Frame

from _a1_07 import butterfly, fill_levels

YEARS, LATS, AREA = butterfly()
assert YEARS[0] < 1875 and YEARS[-1] > 2026
TOTAL = AREA.sum()
assert AREA[:, np.abs(LATS) <= 40].sum() / TOTAL > 0.995
# the mean latitude (both hemispheres folded) in the first and last two years of cycle 23 (1996.6 to 2008.9)
def mean_lat(y0, y1):
    m = (YEARS >= y0) & (YEARS < y1)
    a = AREA[m].sum(axis=0)
    return float((a * np.abs(LATS)).sum() / a.sum())
EARLY, LATE = mean_lat(1996.6, 1998.6), mean_lat(2006.9, 2008.9)
assert 18 < EARLY < 30 and 4 < LATE < 12 and EARLY - LATE > 12, (EARLY, LATE)   # 21.9 and 7.9
# north and south: the yearly areas go up and down together
yr = np.floor(YEARS)
ys = np.unique(yr)
north = np.array([AREA[yr == y][:, LATS > 0].sum() for y in ys])
south = np.array([AREA[yr == y][:, LATS < 0].sum() for y in ys])
assert np.corrcoef(north, south)[0, 1] > 0.75

# For the drawing, four rotations (0.3 year) make one cell, with their mean area: a cell per rotation gives some
# 17 000 boxes, more than TeX can hold. The shades are painted one over the other: first every cell with spots,
# then the cells above 10, then those above 100, so that each shade is a few long runs.
G = 4
NC = len(YEARS) // G
CELLS = AREA[:NC * G].reshape(NC, G, len(LATS)).mean(axis=1).T[::-1]   # rows: latitude, north on top
EDGES = (0.0, 10.0, 100.0)
SHADES = (tint("accent", 0.55), tint("accent", 0.2), "ink")
DT = float((YEARS[-1] - YEARS[0]) / (len(YEARS) - 1))   # one rotation in years, 0.0747

ALT = ("A diagram of latitude, from 60 degrees south to 60 degrees north, against the year from 1874 to 2026. The "
       "spots form a row of wing shapes, two for each 11-year cycle, one north and one south of the equator, like "
       "the wings of butterflies. Each wing starts at about 30 degrees and slants towards the equator over the "
       "cycle, and the next cycle starts again at high latitude before the last one has ended. Almost nothing lies "
       "beyond 40 degrees.")


@figure("a1-07-butterfly", size=(FULL, 1.85), alt=ALT, aspect="auto")
def wings(c):
    f = Frame(c, (1870, 2030), (-60, 60), box=(0, 0, 5.0, 1.45))
    f.axes("", "\\phi", "", "°", xticks=range(1875, 2030, 25), yticks=(-60, -30, 0, 30, 60), grid=False,
           over=(0.08, 0.08))
    for s, edge in enumerate(EDGES):
        lev = np.where(CELLS > edge, s, -1)
        fill_levels(c, lev, f(YEARS[0] - DT / 2, 0)[0], f(0, 60)[1], G * DT * f.kx, 2 * f.ky, SHADES, over=0.15)
    c.path([f(1870, 0), f(2030, 0)], color="muted", width=style.CONSTR, dash="dashed")
