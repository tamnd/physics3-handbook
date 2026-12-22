"""A1, Chapter 3, fig:kep-loop-geometry. Why Mars loops: the Earth and Mars on their orbits every 16 days for 128 days
about the nearest approach in the plane, 13 January 2025, seen from above the north pole of the ecliptic, with the
line of sight from the Earth to Mars at each date. The Earth, on the inside track, moves faster and overtakes Mars
near the opposition of 16 January 2025; for some weeks on either side, the line of sight turns backward (clockwise),
and Mars moves west among the stars. The band at the top shows the place of Mars on the sky at the same dates, its
geocentric ecliptic longitude across (east on the left) and its latitude up, stretched 2 times.

The vectors are heliocentric, in the ecliptic of J2000, from data/A1/horizons-sky (earth-mars-2024-2025.csv, every 2
days). The drawing is turned so that the direction of Mars at the middle date points up the page; the scale is true
for the orbits.
"""

import math

import numpy as np

import _a1_01 as k
import _a1_03 as p3
from phb.figlib import WIDE, figure

T, EV, MV = p3.earth_mars()
I0 = int(np.argmin(np.linalg.norm(MV[:, :2] - EV[:, :2], axis=1)))      # the nearest approach in the plane
STEP = 16
IDX = [I0 + j * STEP // 2 for j in range(-4, 5)]                         # every 16 days, rows 2 days apart
assert all(abs(T[i] - T[I0] - 16 * j) < 1e-9 for i, j in zip(IDX, range(-4, 5)))
assert p3.date_of(T[I0]).isoformat() == "2025-01-13"
assert p3.date_of(T[IDX[0]]).isoformat() == "2024-11-10" and p3.date_of(T[IDX[-1]]).isoformat() == "2025-03-18"
DATES = [p3.date_of(T[i]) for i in IDX]

# the turn: the direction from the Sun to Mars at the middle date points up the page
ANG = math.pi / 2 - math.atan2(MV[I0, 1], MV[I0, 0])
ROT = np.array([[math.cos(ANG), -math.sin(ANG)], [math.sin(ANG), math.cos(ANG)]])
E = (ROT @ EV[:, :2].T).T
M = (ROT @ MV[:, :2].T).T
YS = 2.15                                                                # where the lines of sight stop
KX, KY, YB = 0.115, 0.115 * 2, 2.65                                      # the scale of the sky band at the top


def geo(i):
    """The geocentric ecliptic longitude and latitude of Mars (degrees) at row i."""
    d = MV[i] - EV[i]
    return math.degrees(math.atan2(d[1], d[0])) % 360, math.degrees(math.asin(d[2] / np.linalg.norm(d)))


LAM = np.array([geo(i)[0] for i in range(len(T))])
BET = np.array([geo(i)[1] for i in range(len(T))])
LC = 0.5 * (LAM[IDX].max() + LAM[IDX].min())


def band(i):
    """The place of Mars on the sky band: east (larger longitude) on the left, the latitude stretched 2 times."""
    return np.array([-(LAM[i] - LC) * KX, YB + (BET[i] - 3.0) * KY])


def stop(e, m):
    """The point where the line of sight from e through m reaches the height YS."""
    d = m - e
    return e + (YS - e[1]) / d[1] * d


# the longitude grows from 1 to 3, falls from 3 to 8 and grows again from 8 to 9: the loop
L9 = LAM[IDX]
assert L9[1] > L9[0] and L9[2] > L9[1] and all(L9[j + 1] < L9[j] for j in range(2, 7)) and L9[8] > L9[7]
assert abs(L9.max() - L9.min() - 18.8) < 0.1
assert abs(np.linalg.norm(EV[I0]) - 0.983) < 0.003 and abs(np.linalg.norm(MV[I0]) - 1.624) < 0.003

ALT = ("A drawing from above, to scale for the orbits. The Sun is at the bottom. Above it are an arc of the orbit of "
       "the Earth and, further out, an arc of the orbit of Mars. Nine numbered positions of the Earth and nine of "
       "Mars, 16 days apart from 10 November 2024 to 18 March 2025, are joined in pairs by lines of sight that point "
       "up the page. At the top, a band of the sky shows where Mars appears on each date, with east on the left: "
       "from 1 to 3 Mars moves to the left, from 3 to 8 it moves back to the right, and from 8 to 9 it moves to the "
       "left again, drawing a loop. The Earth, moving faster on the inside, overtakes Mars at position 5.")


@figure("a1-03-loop-geometry", size=(WIDE, 3.4), alt=ALT)
def loop_geometry(c):
    k.sun(c, (0, 0), r=0.07, ray=0.05)
    c.text((0, 0), "Sun", pos="below", gap=7)
    for V in (E, M):
        c.path(V[IDX[0] - 6:IDX[-1] + 7], color="ink", width=0.5)
    c.text(E[IDX[-1] + 6], "Earth", pos="below right", gap=3)
    c.text(M[IDX[-1] + 6], "Mars", pos="below right", gap=3)
    for n, i in enumerate(IDX, start=1):
        e, m = E[i], M[i]
        c.segment(e, stop(e, m), color="accent" if n == 5 else "muted", width=0.5 if n == 5 else 0.4)
        c.circle(e, 0.035, color="ink", width=0.5, fill="ink")
        c.circle(m, 0.04, color="accent", width=0.5, fill="accent")
        c.label(e, str(n), pos="below", gap=3)
    # the sky band: the path of Mars among the stars, seen from the Earth
    x0, x1 = -1.35, 1.35
    c.path([(x0, YB - 0.4), (x1, YB - 0.4), (x1, YB + 0.4), (x0, YB + 0.4)], color="muted", width=0.4,
           closed=True)
    run = [band(i) for i in range(IDX[0] - 4, IDX[-1] + 5)]
    c.curve(run, color="accent", width=1.0)
    c.path(run[-6:], color="accent", width=1.0, arrow="->")
    for n, i in enumerate(IDX, start=1):
        q = band(i)
        c.point(q, r=1.6, color="accent")
        c.label(q, str(n), pos={3: "left", 8: "right"}.get(n, "below"), gap=2.5)
    c.text((x0, YB + 0.4), "east", pos="above right", gap=2, color="muted")
    c.text((x1, YB + 0.4), "west", pos="above left", gap=2, color="muted")
    c.text((0, YB + 0.4), "the sky seen from the Earth", pos="above", gap=2, color="muted")
