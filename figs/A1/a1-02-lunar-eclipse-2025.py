"""A1, Chapter 2, fig:ems-lunar-eclipse-2025. The eclipse of the Moon of 7 September 2025: (a) the distance from the
centre of the Moon to the centre of the shadow of the Earth over the night, with the radius of the umbra plus and
minus that of the Moon and the four contacts U1 to U4; (b) the contact times computed here and those of NASA.

The numbers come from the Horizons run "le2025" (geocentric apparent places of the Sun and the Moon every 2 minutes
from 15:00 to 21:30 UT). The centre of the shadow is the point opposite the Sun. The angular radius of the umbra is
that of @eq:ems-shadow-radii, pi_M + pi_sun - s_sun (the parallaxes with the equatorial radius of the Earth, s_sun
the angular radius of the Sun), enlarged by the rule of Danjon that the NASA tables use: 1.01 pi_M + pi_sun - s_sun.
A contact is where the distance equals the radius of the umbra plus or minus that of the Moon, found by linear
interpolation between the 2-minute rows. The program checks the times of the caption, U1 16:27:07, U2 17:30:45,
U3 18:52:54 and U4 19:56:33, each within 7 s of the NASA times of Espenak (16:27:02, 17:30:41, 18:52:47, 19:56:26),
and the partial phase of 209 min and the total phase of 82 min.
"""

import math

import numpy as np

import _a1_02 as k
from phb.figlib import figure, style
from phb.figlib import physics as ph

RE = k.R_EQ                       # the parallaxes of the tables use the equatorial radius
ROWS = k.horizons("le2025")
T = np.array([(r["jd_ut"] - 2460925.5) * 24 for r in ROWS])          # hours UT on 7 September 2025


def unit_vec(ra, dec):
    a, d = np.radians(ra), np.radians(dec)
    return np.stack([np.cos(d) * np.cos(a), np.cos(d) * np.sin(a), np.sin(d)], axis=-1)


SUN_RA = np.array([r["sun_ra"] for r in ROWS])
SUN_DEC = np.array([r["sun_dec"] for r in ROWS])
DM = np.array([r["moon_dist"] for r in ROWS]) * k.AU
DS = np.array([r["sun_dist"] for r in ROWS]) * k.AU
ANTI = unit_vec(SUN_RA + 180.0, -SUN_DEC)                            # the centre of the shadow
MOON = unit_vec(np.array([r["moon_ra"] for r in ROWS]), np.array([r["moon_dec"] for r in ROWS]))
SEP = np.degrees(np.arccos(np.clip((ANTI * MOON).sum(axis=1), -1, 1)))   # degrees
PI_M = np.degrees(np.arcsin(RE / DM))
PI_S = np.degrees(np.arcsin(RE / DS))
S_S = np.degrees(np.arcsin(k.R_SUN / DS))
S_M = np.degrees(np.arcsin(k.R_M / DM))
S_U = 1.01 * PI_M + PI_S - S_S                                      # the umbra by the rule of Danjon
OUTER, INNER = S_U + S_M, S_U - S_M


def crossings(level: np.ndarray) -> list[float]:
    """The times (hours) where SEP - level changes sign, by linear interpolation of both between the rows."""
    g = SEP - level
    out = []
    for i in np.where(np.diff(np.sign(g)) != 0)[0]:
        out.append(T[i] + (T[i + 1] - T[i]) * g[i] / (g[i] - g[i + 1]))
    return out


U1, U4 = crossings(OUTER)
U2, U3 = crossings(INNER)
CONTACTS = [U1, U2, U3, U4]
NASA = ["16:27:02", "17:30:41", "18:52:47", "19:56:26"]


def hms(h: float) -> str:
    s = round(h * 3600)
    return f"{s // 3600:02d}:{s // 60 % 60:02d}:{s % 60:02d}"


def secs(text: str) -> int:
    h, m, s = map(int, text.split(":"))
    return 3600 * h + 60 * m + s


HERE = [hms(u) for u in CONTACTS]
assert HERE == ["16:27:07", "17:30:45", "18:52:54", "19:56:33"], HERE
assert all(0 <= secs(a) - secs(b) <= 7 for a, b in zip(HERE, NASA))
PARTIAL, TOTAL = (U4 - U1) * 60, (U3 - U2) * 60
assert round(PARTIAL) == 209 and round(TOTAL) == 82
MID = int(np.argmin(SEP))
# the middle of the example ex:ems-lunar-2025 (the umbra is 0.7365 degrees there, given as 0.736)
assert abs(S_U[MID] - 0.736) < 0.001 and abs(S_M[MID] - 0.269) < 0.0005 and abs(SEP[MID] - 0.272) < 0.0005

X0, X1, Y0, Y1 = 15.0, 21.5, 0.0, 1.8

ALT = ("Two panels. (a) A graph over the night of 7 September 2025, from 15:00 to 21:30 UT, of the distance from the "
       "centre of the Moon to the centre of the shadow of the Earth, in degrees. The curve falls from about 1.7 "
       "degrees to its least, 0.27 degrees, at about 18:12 UT and rises again. Two nearly level lines mark the "
       "radius of the umbra plus that of the Moon, about 1.01 degrees, and minus it, about 0.47 degrees. The curve "
       "crosses the upper line at U1 and U4 and the lower line at U2 and U3; the partial phase from U1 to U4 lasts "
       "209 minutes and the total phase from U2 to U3 lasts 82 minutes. (b) A table of the four contact times in "
       "UT, computed here from JPL Horizons and given by NASA: U1 16:27:07 and 16:27:02, U2 17:30:45 and 17:30:41, "
       "U3 18:52:54 and 18:52:47, U4 19:56:33 and 19:56:26.")


def graph(c):
    ph.plot_frame(c, X0, X1, Y0, Y1, x="", y="", xticks=range(15, 22), yticks=[0, 0.5, 1.0, 1.5],
                  yticklabels=["0", "0.5", "1.0", "1.5"])
    c.text((X1 + 0.42, Y0), "UT (h)", pos="right", gap=3, size="footnotesize")
    c.text((X0, Y1 + 0.11), "distance (°)", pos="right", gap=4, size="footnotesize")
    c.path(np.stack([T, OUTER], axis=1), color="ink", width=0.6, dash="dashed")
    c.path(np.stack([T, INNER], axis=1), color="ink", width=0.6, dash="dotted")
    c.label((T[-1], OUTER[-1]), r"s_u + s_M", pos="above left", gap=2, halo=True)
    c.label((T[-1], INNER[-1]), r"s_u - s_M", pos="above left", gap=2, halo=True)
    c.path(np.stack([T, SEP], axis=1), color="accent", width=style.CURVE)
    level = {U1: OUTER, U4: OUTER, U2: INNER, U3: INNER}
    where = {U1: "below left", U2: "below left", U3: "below right", U4: "below right"}
    for i, u in enumerate(CONTACTS):
        y = float(np.interp(u, T, level[u]))
        c.point((u, y), r=2.0)
        c.text((u, y), f"U{i + 1}", pos=where[u], gap=2.5, halo=True)
    for a, b, y, txt in ((U1, U4, 1.30, f"{round(PARTIAL)} min"), (U2, U3, 0.66, f"{round(TOTAL)} min")):
        ya = float(np.interp(a, T, level[a]))
        for x in (a, b):
            c.path([(x, ya + 0.04), (x, y + 0.04)], color="muted", width=style.CONSTR, dash="dotted")
        c.path([(a, y), (b, y)], color="ink", width=0.6, arrow="<->")
        c.text(((a + b) / 2, y), txt, pos="above", gap=1.5, halo=True)
    c.caption = "distance from the centre of the shadow"


def table(c):
    c.view(0.0, 3.0, 0.0, 5.6)
    xs = (0.35, 1.35, 2.45)
    for x, head in zip(xs, ("contact", "here", "NASA")):
        c.text((x, 5.0), head, pos="center")
    c.path([(0.0, 4.55), (3.0, 4.55)], color="ink", width=0.5)
    for i in range(4):
        y = 3.85 - 0.95 * i
        c.text((xs[0], y), f"U{i + 1}", pos="center")
        c.text((xs[1], y), HERE[i], pos="center")
        c.text((xs[2], y), NASA[i], pos="center", color="mutedtext")
    c.path([(0.0, 0.5), (3.0, 0.5)], color="ink", width=0.5)
    c.caption = "contact times (UT)"


@figure("a1-02-lunar-eclipse-2025", size=(5.25, 2.4), panels=2, share=False, aspect="auto", ratios=(2.3, 1),
        alt=ALT)
def lunar_eclipse_2025(a, b):
    graph(a)
    table(b)
