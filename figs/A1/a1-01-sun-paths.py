"""A1, Chapter 1, fig:sky-sun-paths. The path of the Sun across the sky of Hanoi on 21 June, 20 March and 22 December
2027, altitude against azimuth, with a dot at each whole hour of the clock (UTC+7).

The places come from k.sun_altaz, the formulas of skychart (Meeus, chapter 25), for the centre of the Sun with no
refraction, every minute of the clock. On 21 June the Sun crosses the meridian north of the zenith, so its azimuth
runs from 65 degrees up to about 80 and back to 0 (north) before noon, and from 360 down to 295 after: the path is
drawn in two pieces that meet at the top, at 87.6 degrees, on the north line at both ends of the axis.
"""

import math

import numpy as np

import _a1_01 as k
from phb.figlib import FULL, figure
from phb.figlib import physics as ph

LAT, LON = 21.0285, 105.8542
# (label, month, day, series colour, dash)
DAYS = [("21 June", 6, 21, "series1", "solid"), ("20 March", 3, 20, "series2", "dashed"),
        ("22 December", 12, 22, "series3", "dotted")]


def path(m, d):
    """The altitude and the azimuth of the Sun every minute of the clock from 04:00 to 20:00, the times in hours."""
    hours = np.arange(4 * 60, 20 * 60 + 1) / 60
    pts = np.array([k.sun_altaz(k.jd(2027, m, d, h), LAT, LON) for h in hours])
    return hours, pts[:, 0], pts[:, 1]


def rise_set(hours, alt, az):
    """The azimuths at the rising and the setting (altitude 0, linear between minutes) and their clock times."""
    out = []
    for i in range(len(alt) - 1):
        if alt[i] * alt[i + 1] < 0:
            s = alt[i] / (alt[i] - alt[i + 1])
            out.append((hours[i] + s / 60, az[i] + s * (az[i + 1] - az[i])))
    return out


PATHS = {m: path(m, d) for _, m, d, _, _ in DAYS}

# the numbers of the caption
(t_r, a_r), (t_s, a_s) = rise_set(*PATHS[6])
assert round(a_r) == 65 and a_r < 90                     # north of east
j = int(np.argmax(PATHS[6][1]))
TOP_JUN = PATHS[6][1][j]
assert round(TOP_JUN, 1) == 87.6
assert min(PATHS[6][2][j], 360 - PATHS[6][2][j]) < 3     # at the top the Sun is on the north side of the meridian
(t_r, a_rd), _ = rise_set(*PATHS[12])
assert round(a_rd) == 115
TOP_DEC = PATHS[12][1].max()
assert round(TOP_DEC, 1) == 45.5
assert abs(PATHS[12][2][int(np.argmax(PATHS[12][1]))] - 180) < 1
(_, a_rm), _ = rise_set(*PATHS[3])
assert abs(a_rm - 90) < 1

X0, X1, Y0, Y1 = 0, 360, 0, 95

ALT = ("A graph of the altitude of the Sun against its azimuth in Hanoi on three days of 2027, with the azimuth "
       "from 0 to 360 degrees across, north at both ends, east at 90, south at 180 and west at 270, and a dot at "
       "each whole hour. On 21 June the Sun rises at 65 degrees of azimuth, north of east, climbs to 87.6 degrees "
       "on the north side of the zenith before noon, so its path leaves the left edge at the top and comes back "
       "from the right edge, and sets at 295 degrees. On 20 March it rises at due east, crosses the south at 68.7 "
       "degrees and sets due west. On 22 December it rises at 115 degrees, south of east, crosses the south at "
       "45.5 degrees and sets at 245 degrees.")


@figure("a1-01-sun-paths", size=(FULL, 2.9), aspect="auto", alt=ALT)
def sun_paths(c):
    f = ph.Frame(c, (X0, X1), (Y0, Y1))
    xt = list(range(0, 361, 45))
    f.axes("A", "h", "", "", xticks=xt, xticklabels=[f"{t}^\\circ" for t in xt], yticks=range(0, 91, 15),
           yticklabels=[f"{t}^\\circ" for t in range(0, 91, 15)], over=(14, 4))
    for az, name in ((0, "N"), (90, "E"), (180, "S"), (270, "W"), (360, "N")):
        c.text(f(az, Y0) + (0, -4.5), name, pos="below", gap=3, color="mutedtext")
    for label, m, d, colour, dash in DAYS:
        hours, alt, az = PATHS[m]
        up = alt >= 0
        if m == 6:                                   # two pieces that meet at the top, on the north line
            j = int(np.argmax(alt))
            am = [(a, h) for a, h, u in zip(az[:j], alt[:j], up[:j]) if u]
            pm = [(a, h) for a, h, u in zip(az[j + 1:], alt[j + 1:], up[j + 1:]) if u]
            am = [(a - 360 if a > 180 else a, h) for a, h in am] + [(0.0, alt[j])]
            pm = [(360.0, alt[j])] + [(a + 360 if a < 180 else a, h) for a, h in pm]
            for piece in (am, pm):
                p = np.array(piece)
                c.path(f.pts(p[:, 0], p[:, 1]), color=colour, width=1.3, dash=dash)
        else:
            c.path(f.pts(az[up], alt[up]), color=colour, width=1.3, dash=dash)
        for h, a, z in zip(hours, alt, az):
            if a > 0 and abs(h - round(h)) < 1e-9:
                c.point(f(z, a), r=1.7, color=colour)
    # the names of the days
    c.text(f(300, 45), "21 June", pos="right", gap=3, color="series1")
    c.text(f(180, TOP_JUN - 87.6 + 68.7), "20 March", pos="above", gap=4, color="series2")
    c.text(f(180, TOP_DEC), "22 December", pos="above", gap=4, color="series3")
    # the numbers of the caption
    c.text(f(a_r, 0), r"$65^\circ$", pos="above left", gap=3, color="series1")
    c.text(f(a_rd, 0), r"$115^\circ$", pos="above left", gap=2, color="series3")
    c.text(f(0, TOP_JUN), r"$87.6^\circ$", pos="below right", gap=4, color="series1")
    c.text(f(180, TOP_DEC), r"$45.5^\circ$", pos="below", gap=4, color="series3")
