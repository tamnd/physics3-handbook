"""A1, Chapter 2, fig:ems-eclipse-limits. The ecliptic latitude beta of the Moon at the 25 new Moons (filled dots)
and the 25 full Moons (open dots) of 2026 and 2027, from the Horizons run "year", with the limits of the text: an
eclipse of the Sun needs |beta| < 1.47 degrees at a new Moon, an eclipse of the Moon in the umbra |beta| < 0.955
degrees and one in the penumbra |beta| < 1.49 degrees at a full Moon. The two outer limits differ by 0.02 degrees,
less than a line on the page, so they share the light band; the dark band is the limit for the umbra.

Horizons gives the apparent right ascension and declination of date. The program turns them into the ecliptic
longitude and latitude of date with the true obliquity: the mean obliquity of Meeus (chapter 22) and the main term
of the nutation, 9.20 arcseconds times cos of the longitude of the node of the Moon. The check of the frame is the
Sun, whose latitude stays below 0.001 degree. A new Moon is the time when the longitudes of the Moon and the Sun
agree, a full Moon when they differ by 180 degrees; the time and the latitude come from cubics through the four
samples (6 hours apart) around each crossing.

The program checks the numbers of the text: 50 syzygies; inside the limits the four eclipses of the Sun, the
annular ones of 17 February 2026 (beta = -0.93 degrees) and 6 February 2027 (-0.27) and the total ones of
12 August 2026 (0.90) and 2 August 2027 (0.15), the total eclipse of the Moon of 3 March 2026 (-0.36) and the partial
one of 28 August 2026 (0.47), the only two in the umbra, and the eclipses of the Moon in the penumbra only of
20 February, 18 July and 17 August 2027 (-1.06, -1.43, 1.16); outside them the next ones, the new Moon of 19 March
2026 (1.75) and the full Moon of 22 January 2027 (1.66); the latitude of the Moon reaches 5.29 degrees; and the
limits on the angle u from the node, tan beta = tan i sin u with i = 5.145 degrees, 10.7 and 16.6 degrees, with the
windows of 20.5 and 32 days at 1.04 degrees a day. The latitude of 18 July 2027 is -1.4250 degrees, on the edge of
the rounding between -1.42 and -1.43; the checks allow 0.006 degree.
"""

import math
from datetime import datetime, timedelta

import numpy as np

import _a1_02 as k
from phb.figlib import WIDE, figure, style, tint
from phb.figlib import physics as ph

ROWS = k.horizons("year")
T0 = k.jd(2026, 1, 1, 0, 0, tz=0)
JD = np.array([r["jd_ut"] for r in ROWS])
DAY = JD - T0
assert len(ROWS) == 2921 and DAY[0] == 0 and DAY[-1] == 730

T = (JD - 2451545.0) / 36525
NODE = np.radians(125.04452 - 1934.136261 * T)
EPS = np.radians(23.439291 - 0.0130042 * T + 9.20 / 3600 * np.cos(NODE))     # the true obliquity of date


def ecliptic(ra, dec):
    """The ecliptic longitude and latitude (degrees) of the apparent places of date."""
    a, d = np.radians(ra), np.radians(dec)
    x, y, z = np.cos(d) * np.cos(a), np.cos(d) * np.sin(a), np.sin(d)
    yy = y * np.cos(EPS) + z * np.sin(EPS)
    zz = -y * np.sin(EPS) + z * np.cos(EPS)
    return np.degrees(np.arctan2(yy, x)) % 360, np.degrees(np.arcsin(zz))


LM, BM = ecliptic(np.array([r["moon_ra"] for r in ROWS]), np.array([r["moon_dec"] for r in ROWS]))
LS, BS = ecliptic(np.array([r["sun_ra"] for r in ROWS]), np.array([r["sun_dec"] for r in ROWS]))
assert np.abs(BS).max() < 0.001                        # the frame: the Sun stays on the ecliptic
assert round(np.abs(BM).max(), 2) == 5.29
EL = (LM - LS) % 360


def syzygies(level: float) -> list[tuple[float, float]]:
    """The days and the latitudes of the Moon when the difference of longitude passes level (0 new, 180 full)."""
    out = []
    for i in range(1, len(EL) - 2):
        d0, d1 = ((EL[i] - level + 180) % 360 - 180, (EL[i + 1] - level + 180) % 360 - 180)
        if d0 < 0 <= d1 and d1 - d0 < 90:
            s = slice(i - 1, i + 3)
            t = DAY[s] - DAY[i]
            pe = np.polyfit(t, (EL[s] - level + 180) % 360 - 180, 3)
            pb = np.polyfit(t, BM[s], 3)
            x = (DAY[i + 1] - DAY[i]) * -d0 / (d1 - d0)
            for _ in range(20):
                x -= np.polyval(pe, x) / np.polyval(np.polyder(pe), x)
            assert 0 <= x <= DAY[i + 1] - DAY[i]
            out.append((DAY[i] + x, float(np.polyval(pb, x))))
    return out


NEW, FULL = syzygies(0.0), syzygies(180.0)
assert len(NEW) == 25 and len(FULL) == 25


def date(day: float) -> str:
    return (datetime(2026, 1, 1) + timedelta(days=float(day))).strftime("%Y-%m-%d")


SUN_LIM, UMBRA_LIM, PEN_LIM = 1.47, 0.955, 1.49
B_NEW = {date(t): b for t, b in NEW}
B_FULL = {date(t): b for t, b in FULL}
INSIDE_NEW = {"2026-02-17": -0.93, "2026-08-12": 0.90, "2027-02-06": -0.27, "2027-08-02": 0.15}
INSIDE_FULL = {"2026-03-03": -0.36, "2026-08-28": 0.47, "2027-02-20": -1.06, "2027-07-18": -1.43, "2027-08-17": 1.16}
assert {d for d, b in B_NEW.items() if abs(b) < SUN_LIM} == set(INSIDE_NEW)
assert {d for d, b in B_FULL.items() if abs(b) < PEN_LIM} == set(INSIDE_FULL)
assert {d for d, b in B_FULL.items() if abs(b) < UMBRA_LIM} == {"2026-03-03", "2026-08-28"}
for table, text in ((B_NEW, INSIDE_NEW), (B_FULL, INSIDE_FULL), (B_NEW, {"2026-03-19": 1.75}),
                    (B_FULL, {"2027-01-22": 1.66})):
    for d, b in text.items():
        assert abs(table[d] - b) <= 0.006, (d, table[d], b)
assert {d[5:7] for d in list(INSIDE_NEW) + list(INSIDE_FULL)} == {"02", "03", "07", "08"}
# the limits on the angle from the node and the windows, as in the text
I = math.radians(5.145)
U = {lim: math.degrees(math.asin(math.tan(math.radians(lim)) / math.tan(I))) for lim in (UMBRA_LIM, SUN_LIM)}
assert round(U[UMBRA_LIM], 1) == 10.7 and round(U[SUN_LIM], 1) == 16.6
RATE = 360 / 346.62                                    # the Sun past the nodes, degrees a day (the eclipse year)
assert round(RATE, 2) == 1.04 and round(2 * U[UMBRA_LIM] / RATE, 1) == 20.5 and round(2 * U[SUN_LIM] / RATE) == 32

MONTHS = [k.jd(2026 + i // 12, i % 12 + 1, 1, 0, 0, tz=0) - T0 for i in range(25)]
NAMES = ["Jan", "Apr", "Jul", "Oct"] * 2 + ["Jan"]
X0, X1, Y0, Y1 = 0.0, 730.0, -5.8, 5.8
LIGHT, DARK = tint("muted", 0.85), tint("muted", 0.62)

ALT = ("A graph of the latitude of the Moon, its angle from the ecliptic in degrees from minus 5 to 5, at each "
       "new Moon, filled dots, and each full Moon, open dots, of 2026 and 2027, from JPL Horizons. The dots rise "
       "and fall between about minus 5 and 5 degrees over a period a little shorter than a year for each kind. "
       "A light band covers latitudes within 1.47 degrees of zero, the limit for an eclipse of the Sun, "
       "which is also the limit of 1.49 degrees for an eclipse of the Moon in the penumbra; a darker band inside "
       "it covers 0.955 degrees, the limit for an eclipse of the Moon in the umbra. Nine dots lie in the bands, "
       "in two groups each year, in February and March and in July and August: four new Moons, the eclipses of "
       "the Sun, and five full Moons, two of them in the dark band.")


@figure("a1-02-eclipse-limits", size=(WIDE, 2.7), aspect="auto", alt=ALT)
def eclipse_limits(c):
    f = ph.Frame(c, (X0, X1), (Y0, Y1))
    yt = [-4, -2, 0, 2, 4]
    f.axes("", r"\beta", "", r"{}^\circ", xticks=MONTHS, xticklabels=[""] * len(MONTHS), yticks=yt, grid=False,
           over=(16, 0.3))
    for x, name in zip(MONTHS[::3], NAMES):
        c.path([f(x, Y0), f(x, Y1)], color="light", width=style.GRID, layer=0)
        c.text(f(x, Y0), name, pos="below", gap=3, color="mutedtext")
    for i, year in enumerate(("2026", "2027")):
        c.text(f(182.5 + 365 * i, Y0), year, pos="below", gap=13, color="mutedtext")
    lim = max(SUN_LIM, PEN_LIM)
    c.path([f(X0, -lim), f(X1, -lim), f(X1, lim), f(X0, lim)], color=None, closed=True, fill=LIGHT, layer=1)
    c.path([f(X0, -UMBRA_LIM), f(X1, -UMBRA_LIM), f(X1, UMBRA_LIM), f(X0, UMBRA_LIM)], color=None, closed=True,
           fill=DARK, layer=1)
    c.path([f(X0, 0), f(X1, 0)], color="muted", width=style.GRID)
    for t, b in NEW:
        c.point(f(t, b), r=2.2, color="series1")
    for t, b in FULL:
        c.point(f(t, b), r=2.2, color="series2", hollow=True)
    # the legend, above the frame
    y1, y2 = Y1 + 1.25, Y1 + 2.45
    c.point(f(120, y2), r=2.2, color="series1")
    c.text(f(132, y2), "new Moon", pos="right", gap=0)
    c.point(f(300, y2), r=2.2, color="series2", hollow=True)
    c.text(f(312, y2), "full Moon", pos="right", gap=0)
    for x0, fill, words in ((112, DARK, r"umbra, $0.955^\circ$"),
                            (300, LIGHT, r"Sun, $1.47^\circ$; penumbra, $1.49^\circ$")):
        c.path([f(x0, y1 - 0.35), f(x0 + 18, y1 - 0.35), f(x0 + 18, y1 + 0.35), f(x0, y1 + 0.35)], color=None,
               closed=True, fill=fill)
        c.text(f(x0 + 24, y1), words, pos="right", gap=0)
