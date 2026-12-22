"""A1, Chapter 2, fig:ems-months. (a) Why the synodic month is longer than the sidereal month: the Earth and the Moon
seen from the north at a new Moon, and again one sidereal month later, when the Moon points the same way among the
stars but the Earth has moved 27 degrees along its orbit. Not to scale. (b) The 24 intervals between the 25 new
Moons of 2026 and 2027, against the mean synodic month 29.530589 days (meeus1998), dashed.

The new Moons are the times when the ecliptic longitudes of the Moon and the Sun are equal (the obliquity of the date,
as calc4 of the chapter), found in the Horizons run "year" (every 6 hours) by a cubic through the four samples around
each crossing. The angle of panel (a) is 360 T_sid/T_yr = 26.93 degrees, and the Moon needs T_syn - T_sid = 2.21
days more to come back between the Earth and the Sun.
"""

import math

import numpy as np

import _a1_02 as k
from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

T_SID, T_YR, T_MEAN = 27.321661, 365.256363, 29.530589
T_SYN = T_SID * T_YR / (T_YR - T_SID)
ANGLE = 360 * T_SID / T_YR
assert round(T_SYN, 4) == 29.5306 and round(ANGLE) == 27 and abs(T_SYN - T_SID - 2.2) < 0.05

ROWS = k.horizons("year")
JD = np.array([r["jd_ut"] for r in ROWS])


def ecl_lon(ra, dec, jd):
    """The ecliptic longitude of the date, degrees, from the apparent right ascension and declination."""
    t = (jd - 2451545.0) / 36525
    eps = np.radians(23.439291 - 0.0130042 * t)
    ra, dec = np.radians(ra), np.radians(dec)
    x = np.cos(dec) * np.cos(ra)
    y = np.cos(dec) * np.sin(ra) * np.cos(eps) + np.sin(dec) * np.sin(eps)
    return np.degrees(np.arctan2(y, x)) % 360


DL = (ecl_lon(np.array([r["moon_ra"] for r in ROWS]), np.array([r["moon_dec"] for r in ROWS]), JD)
      - ecl_lon(np.array([r["sun_ra"] for r in ROWS]), np.array([r["sun_dec"] for r in ROWS]), JD) + 180) % 360 - 180


def new_moons() -> np.ndarray:
    out = []
    for i in range(1, len(JD) - 2):
        if DL[i] < 0 <= DL[i + 1]:
            t = JD[i - 1:i + 3] - JD[i]
            y = np.unwrap(np.radians(DL[i - 1:i + 3])) * 180 / math.pi
            roots = [r.real for r in np.roots(np.polyfit(t, y, 3)) if abs(r.imag) < 1e-9 and 0 <= r.real <= 0.25]
            assert len(roots) == 1
            out.append(JD[i] + roots[0])
    return np.array(out)


NEW = new_moons()
GAPS = np.diff(NEW)
assert len(NEW) == 25 and len(GAPS) == 24
assert round(GAPS.min(), 2) == 29.28 and round(GAPS.max(), 2) == 29.81, (GAPS.min(), GAPS.max())
JD2026 = 2461041.5          # 1 January 2026, 0 h UT
MID = 2026 + ((NEW[:-1] + NEW[1:]) / 2 - JD2026) / 365.25

ALT = ("Two panels. (a) A view from the north, not to scale: the Sun on the left and an arc of the orbit of the "
       "Earth. At the lower place the Moon is between the Earth and the Sun, a new Moon. One sidereal month later "
       "the Earth has moved 27 degrees along its orbit, to the upper place, and the Moon points the same way among "
       "the stars as before, so it is not yet between the Earth and the Sun. It needs about two more days to "
       "reach the next new Moon, drawn dashed. (b) A graph of the 24 intervals between the 25 new Moons of 2026 and "
       "2027 from JPL Horizons, one dot each, against the time. They run from 29.28 to 29.81 days, above and below "
       "a dashed line at the mean, 29.53 days.")


def body(c, p, r, toward):
    """A sphere at p seen from above, lit on the side toward the point `toward` (the Sun)."""
    v = np.asarray(toward, float) - np.asarray(p, float)
    k.moon_face(c, p, r, 90.0, waxing=True, tilt=math.degrees(math.atan2(v[1], v[0])))


@figure("a1-02-months", size=(WIDE, 2.75), panels=2, ratios=(1.2, 1.0), share=False, alt=ALT)
def months(a, b):
    ro, rm = 3.0, 0.9
    sun = np.array([0.0, 0.0])
    u1 = np.array([math.cos(math.radians(-ANGLE / 2)), math.sin(math.radians(-ANGLE / 2))])
    u2 = np.array([math.cos(math.radians(ANGLE / 2)), math.sin(math.radians(ANGLE / 2))])
    e1, e2 = ro * u1, ro * u2
    m1, m2, m3 = e1 - rm * u1, e2 - rm * u1, e2 - rm * u2
    a.arc(sun, ro, -32, 32, color="muted", width=style.CONSTR)
    a.arc(sun, ro, 22, 29, color="ink", width=style.VECTOR, arrow="->")
    for e in (e1, e2):
        a.circle(e, rm, color="muted", width=style.CONSTR, dash="dotted")
        a.segment(sun + 0.32 * (e / ro), e, color="muted", width=style.CONSTR, dash="dashed")
    a.angle(sun, e1, e2, r"27^\circ", r=34)
    k.sun(a, sun, r=0.15, ray=0.09)
    a.text(sun, "Sun", pos="below", gap=12)
    # the same direction among the stars: from each Earth toward its first Moon
    for e in (e1, e2):
        a.segment(e, e - rm * u1, color="ink", width=style.CTRL)
    a.arc(e2, rm + 0.16, math.degrees(math.atan2(-u1[1], -u1[0])), math.degrees(math.atan2(-u2[1], -u2[0])),
          color="accent", width=style.VECTOR, arrow="->")
    a.circle(m3, 0.09, color="ink", width=style.CTRL, dash="dashed", fill="white")
    body(a, e1, 0.14, sun)
    body(a, e2, 0.14, sun)
    body(a, m1, 0.09, sun)
    body(a, m2, 0.09, sun)
    a.text(e1 - (0.0, rm), "new Moon", pos="below", gap=3)
    a.text(e2 + (-0.4, rm), "one sidereal month later", pos="above", gap=3)
    a.text(m2 + (-0.2, 0.06), "about 2 more days", pos="left", gap=2, color="accent", halo=True)
    k.not_to_scale(a, (-0.3, -1.75), pos="right")

    f = ph.Frame(b, (2026, 2028), (29.2, 29.9), box=(0, 0, 3.2, 2.4))
    f.axes("", r"T_\mathrm{syn}", "", "d", xticks=(2026, 2026.5, 2027, 2027.5, 2028),
           xticklabels=("2026", "", "2027", "", "2028"), yticks=(29.2, 29.4, 29.6, 29.8),
           over=(0.12, 0.15))
    b.path([f(2026, T_MEAN), f(2028, T_MEAN)], color="ink", width=style.CTRL, dash="dashed")
    for x, y in zip(MID, GAPS):
        b.point(f(x, y), r=1.7, color="ink")
