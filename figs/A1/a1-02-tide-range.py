"""A1, Chapter 2, fig:ems-tide-range. The range of the equilibrium tide over 2027 from eq:ems-tide-sum,
h = sqrt(h_M^2 + h_sun^2 + 2 h_M h_sun cos 2E), with the distances of the Moon and the Sun and the elongation E of
the Moon every 6 hours from JPL Horizons (run "year"). The ranges of M1, 0.538 m for the Moon and 0.247 m for the
Sun at the mean distances (384 400 km and 1 au), are scaled as 1/d^3. The model has the Moon and the Sun over the
equator.

The marks at the top are the new Moons (filled) and the full Moons (open), at the least and the largest elongation;
those at the bottom are the perigees, at the least distance. Each is refined by a parabola through the three samples
about it. The program checks the numbers of the caption and the text: the largest range, 0.93 m on 22 January, at a
full Moon about 14 hours after a perigee at 357 300 km; the smallest, 0.21 m on 6 November.
"""

import numpy as np

import _a1_02 as k
from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

HM, HS = 0.538, 0.247
T0 = 2461406.5                                   # 2027 January 1, 0 h UT
ROWS = [r for r in k.horizons("year") if r["date_ut"].startswith("2027")]
T = np.array([r["jd_ut"] for r in ROWS]) - T0
DM = np.array([r["moon_dist"] for r in ROWS]) * k.AU
DS = np.array([r["sun_dist"] for r in ROWS])
EL = np.array([r["moon_elong"] for r in ROWS])
AM = HM * (k.D_MOON / DM) ** 3
AS = HS / DS ** 3
H = np.sqrt(AM ** 2 + AS ** 2 + 2 * AM * AS * np.cos(np.radians(2 * EL)))


def extremes(v, kind):
    """The times (days of 2027) and values of the local minima (kind=-1) or maxima (+1) of v, by parabolas."""
    out = []
    for i in range(1, len(v) - 1):
        if kind * (v[i] - v[i - 1]) > 0 and kind * (v[i] - v[i + 1]) >= 0:
            a, b, c = v[i - 1], v[i], v[i + 1]
            x = 0.5 * (a - c) / (a - 2 * b + c)
            out.append((T[i] + 0.25 * x, b - 0.25 * (a - c) * x))
    return out


NEW = [t for t, _ in extremes(EL, -1)]
FULLM = [t for t, _ in extremes(EL, +1)]
PERI = extremes(DM, -1)
assert len(NEW) == 13 and len(FULLM) == 12 and len(PERI) == 13

i_max, i_min = int(np.argmax(H)), int(np.argmin(H))
assert round(H[i_max], 2) == 0.93 and ROWS[i_max]["date_ut"].startswith("2027-Jan-22")
assert round(H[i_min], 2) == 0.21 and ROWS[i_min]["date_ut"].startswith("2027-Nov-06")
full_jan = min(FULLM, key=lambda t: abs(t - 21))
peri_jan = min(PERI, key=lambda p: abs(p[0] - 21))
assert 13 < 24 * (full_jan - peri_jan[0]) < 15.5 and abs(peri_jan[1] - 357300) < 50
assert abs(100 * (H[i_max] / (HM + HS) - 1) - 18) < 0.6                          # 18 percent over 0.785 m

MONTH_DAY = [0, 31, 59, 90, 120, 151, 181, 212, 243, 273, 304, 334, 365]
NAMES = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
Y0, Y1 = 0.0, 1.0
Y_TOP, Y_BOT = 1.05, 0.05

ALT = ("A graph of the range of the equilibrium tide, in metres from 0 to 1, over the twelve months of 2027. The "
       "curve swings up and down twice a month, high at each new and full Moon, marked by dots along the top, and "
       "low at the quarters. The highs are larger near the perigees of the Moon, marked by triangles along the "
       "bottom. The largest range, 0.93 metres, is on 22 January, at a full Moon about 14 hours after a perigee; the "
       "smallest, 0.21 metres, is on 6 November, at a quarter near an apogee.")


@figure("a1-02-tide-range", size=(FULL, 2.6), aspect="auto", alt=ALT)
def tide_range(c):
    f = ph.Frame(c, (0, 365), (Y0, Y1))
    f.axes("", "h", "", "m", xticks=MONTH_DAY, xticklabels=[""] * 13, yticks=[0, 0.2, 0.4, 0.6, 0.8, 1.0],
           yticklabels=["0", "0.2", "0.4", "0.6", "0.8", "1.0"], over=(12, 0.12))
    for m, name in enumerate(NAMES):
        c.text(f((MONTH_DAY[m] + MONTH_DAY[m + 1]) / 2, Y0), name, pos="below", gap=3, color="mutedtext")
    c.path(f.pts(T, H), color="accent", width=style.VECTOR)
    for t in NEW:
        c.point(f(t, Y_TOP), r=2.0, color="ink")
    for t in FULLM:
        c.point(f(t, Y_TOP), r=2.0, color="ink", hollow=True)
    for t, _ in PERI:
        x, y = f(t, Y_BOT)
        c.polygon([(x - 2.2, y - 0.022), (x + 2.2, y - 0.022), (x, y + 0.03)], fill="ink", color="ink",
                  width=style.CTRL)
    c.point(f(T[i_max], H[i_max]), r=2.2, color="accent")
    c.point(f(T[i_min], H[i_min]), r=2.2, color="accent")
    c.text(f(T[i_max], H[i_max]), "0.93 m, 22 Jan", pos="right", gap=4, halo=True)
    c.text(f(T[i_min], H[i_min]), "0.21 m, 6 Nov", pos="below left", gap=3, halo=True)
