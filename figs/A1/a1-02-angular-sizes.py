"""A1, Chapter 2, fig:ems-angular-sizes. The angular diameters of the Moon (solid) and the Sun (dashed) seen from
the centre of the Earth over 2026 and 2027, with the four eclipses of the Sun of these years marked: the annular
eclipses of 17 February 2026 and 6 February 2027 with the Moon smaller than the Sun, the total eclipses of
12 August 2026 and 2 August 2027 with the Moon larger.

The numbers come from the Horizons run "year" (geocentric distances every 6 hours) with ang_diam of the helper, the
radius of the Moon 1737.4 km and the nominal radius of the Sun 695700 km. The program checks the numbers of the
text: the Moon from 29.4 to 33.5 arcminutes at the distances 406600 km and 356700 km, the Sun from 31.4 to 32.5
arcminutes, largest in early January. The time of each eclipse is the least elongation of the Moon near the date
(a parabola through the three nearest samples); it falls within 2 hours of the greatest eclipse of NASA.
"""

import numpy as np

import _a1_02 as k
from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

T0 = k.jd(2026, 1, 1, 0, 0, tz=0)
ROWS = k.horizons("year")
DAY = np.array([r["jd_ut"] for r in ROWS]) - T0
DM = np.array([r["moon_dist"] for r in ROWS]) * k.AU
DS = np.array([r["sun_dist"] for r in ROWS]) * k.AU
MOON = np.array([k.ang_diam(2 * k.R_M, d) for d in DM]) * 60          # arcminutes
SUN = np.array([k.ang_diam(2 * k.R_SUN, d) for d in DS]) * 60
ELONG = np.array([r["moon_elong"] for r in ROWS])

assert len(ROWS) == 2921 and DAY[0] == 0 and DAY[-1] == 730
assert round(MOON.min(), 1) == 29.4 and round(MOON.max(), 1) == 33.5
assert round(DM.max(), -2) == 406600 and round(DM.min(), -2) == 356700
assert int(np.argmin(MOON)) == int(np.argmax(DM)) and int(np.argmax(MOON)) == int(np.argmin(DM))
assert round(SUN.min(), 1) == 31.4 and round(SUN.max(), 1) == 32.5
for y in (0, 1):                                    # the Sun is largest in early January of each year
    part = slice(1460 * y, 1460 * (y + 1))
    assert DAY[part][int(np.argmax(SUN[part]))] - 365 * y < 7
# the Moon swings once in each anomalistic month (27.55 days): the mean time between the least distances of the data
lows = [i for i in range(1, len(DM) - 1) if DM[i] < DM[i - 1] and DM[i] <= DM[i + 1]]
assert abs(np.diff(DAY[lows]).mean() - 27.55) < 0.2

# the eclipses of the Sun: (year, month, day, the greatest eclipse of NASA in hours UT, the kind)
ECLIPSES = ((2026, 2, 17, 12 + 13 / 60, "annular"), (2026, 8, 12, 17 + 46 / 60, "total"),
            (2027, 2, 6, 16 + 0 / 60, "annular"), (2027, 8, 2, 10 + 7 / 60, "total"))


def new_moon(y: int, m: int, d: int) -> float:
    """The day (from 0 h UT on 1 January 2026) of the least elongation of the Moon on or near the date."""
    t = k.jd(y, m, d, 12, 0, tz=0) - T0
    near = np.flatnonzero(np.abs(DAY - t) < 1.5)
    i = near[int(np.argmin(ELONG[near]))]
    e0, e1, e2 = ELONG[i - 1:i + 2]
    return DAY[i] + 0.25 * 0.5 * (e0 - e2) / (e0 - 2 * e1 + e2)


MARKS = []
for y, m, d, h, kind in ECLIPSES:
    t = new_moon(y, m, d)
    assert abs(t - (k.jd(y, m, d, h, 0, tz=0) - T0)) < 2 / 24
    mo, su = float(np.interp(t, DAY, MOON)), float(np.interp(t, DAY, SUN))
    assert (mo < su) == (kind == "annular")
    MARKS.append((t, mo, su, kind))

MONTHS = [k.jd(2026 + i // 12, i % 12 + 1, 1, 0, 0, tz=0) - T0 for i in range(25)]
NAMES = ["Jan", "Apr", "Jul", "Oct"] * 2 + ["Jan"]
X0, X1, Y0, Y1 = 0.0, 730.0, 28.4, 34.6

ALT = ("A graph of the angular diameters of the Moon and the Sun seen from the centre of the Earth, in arcminutes "
       "from 29 to 34, over 2026 and 2027, from JPL Horizons. The Moon, a solid line, swings up and down about "
       "once a month between 29.4 and 33.5 arcminutes. The Sun, a dashed line, changes slowly between 31.4 and "
       "32.5 arcminutes, largest in early January. Four marks show the eclipses of the Sun: the annular eclipses "
       "of 17 February 2026 and 6 February 2027, where the Moon is below the line of the Sun, and the total "
       "eclipses of 12 August 2026 and 2 August 2027, where it is above.")


@figure("a1-02-angular-sizes", size=(WIDE, 2.4), aspect="auto", alt=ALT)
def angular_sizes(c):
    f = ph.Frame(c, (X0, X1), (Y0, Y1))
    yt = [29, 30, 31, 32, 33, 34]
    f.axes("", r"\theta", "", "{}'", xticks=MONTHS, xticklabels=[""] * len(MONTHS), yticks=yt, grid=False,
           over=(16, 0.2))
    for x, name in zip(MONTHS[::3], NAMES):
        c.path([f(x, 29), f(x, 34)], color="light", width=style.GRID, layer=0)
        c.text(f(x, Y0), name, pos="below", gap=3, color="mutedtext")
    for t in yt:
        c.path([f(X0, t), f(X1, t)], color="light", width=style.GRID, layer=0)
    for i, year in enumerate(("2026", "2027")):
        c.text(f(182.5 + 365 * i, Y0), year, pos="below", gap=13, color="mutedtext")
    c.path(f.pts(DAY, MOON), color="series1", width=style.VECTOR)
    c.path(f.pts(DAY, SUN), color="series2", width=style.CURVE, dash="dashed")
    # the eclipses: the Moon against the Sun, and a leader to the name in the band below or above the curves
    for t, mo, su, kind in MARKS:
        y = 28.68 if kind == "annular" else 34.22
        c.segment(f(t, mo), f(t, y + (0.2 if kind == "annular" else -0.2)), color="muted", width=style.CONSTR)
        c.segment(f(t, mo), f(t, su), color="ink", width=style.CTRL)
        c.point(f(t, mo), r=2.2, color="ink")
        c.text(f(t, y), kind, pos="center")
    # the legend, in the band below the curves
    for j, (name, col, dash, w) in enumerate((("Moon", "series1", "solid", style.VECTOR),
                                               ("Sun", "series2", "dashed", style.CURVE))):
        x = 476 + 134 * j
        c.path([f(x, 28.68), f(x + 30, 28.68)], color=col, width=w, dash=dash)
        c.text(f(x + 35, 28.68), name, pos="right", gap=0)
