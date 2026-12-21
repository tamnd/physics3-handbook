"""A1, Chapter 1, fig:sky-circumpolar. The celestial sphere at the latitude of Hanoi, 21.03 degrees N, seen from the
west: the meridian is the circle of the drawing, north on the left, and the daily path of each star is a straight
chord at right angles to the axis. The caps of the stars that never set (delta > 68.97) and never rise
(delta < -68.97) are shaded. Kochab, Betelgeuse, Canopus and Acrux are drawn on their paths, at their upper transit.

The declinations are those of the date, 1 January 2027, from the bright-star catalogue through the helper (proper
motion and precession); the limits follow eq:sky-circumpolar and eq:sky-never-rises, and the altitudes at the
meridian eq:sky-meridian-altitude, as in ex:sky-never-rise.
"""

import math

import numpy as np

import _a1_01 as k
from phb.figlib import WIDE, figure

PHI = k.PLACES["Hanoi"][0]
LIM = 90.0 - PHI
assert abs(LIM - 68.97) < 0.005
T = k.jd(2027, 1, 1, 20)
NAMES = ("Kochab", "Betelgeuse", "Canopus", "Acrux")
DEC = {n: k.star_place(k.star_by_name(n), T)[1] for n in NAMES}
MAG = {n: k.star_by_name(n)["vmag"] for n in NAMES}
assert DEC["Kochab"] > LIM                                       # never sets
assert -LIM < DEC["Betelgeuse"] < LIM and -LIM < DEC["Canopus"] < LIM and -LIM < DEC["Acrux"] < LIM
assert abs(DEC["Acrux"] - (-63.24)) < 0.02 and abs(DEC["Canopus"] - (-52.71)) < 0.02
assert abs((90 - PHI + DEC["Acrux"]) - 5.73) < 0.02 and abs((90 - PHI + DEC["Canopus"]) - 16.26) < 0.02
assert abs(DEC["Kochab"] - 74.0) < 0.3 and abs(DEC["Betelgeuse"] - 7.41) < 0.02

f = math.radians(PHI)
AX = np.array([-math.cos(f), math.sin(f)])        # toward the north celestial pole: north is on the left
NR = np.array([math.sin(f), math.cos(f)])         # at right angles to it, toward the equator above the south point


def chord(dec):
    """The two ends of the path of declination dec: lower transit, upper transit."""
    d = math.radians(dec)
    m = math.sin(d) * AX
    return m - math.cos(d) * NR, m + math.cos(d) * NR


def arc(a0, a1, n=60):
    t = np.radians(np.linspace(a0, a1, n))
    return np.stack([np.cos(t), np.sin(t)], axis=1)


ALT = ("A circle is the meridian of the sky of Hanoi, seen from the west, with the north point N on the left, the "
       "south point S on the right and the zenith Z at the top. The horizon is a thick horizontal line through the "
       "centre. The axis runs from the south celestial pole P' to the north celestial pole P, 21 degrees above N. "
       "The daily paths of the stars are straight lines at right angles to the axis, solid above the horizon and "
       "dashed below. A shaded cap round P holds the stars with declination above 69 degrees, which never set; "
       "Kochab is in it. A shaded cap round P' holds the stars with declination below minus 69 degrees, which "
       "never rise. The paths of Betelgeuse, Canopus and Acrux cross the horizon: Canopus reaches 16 degrees and "
       "Acrux 6 degrees above S.")


@figure("a1-01-circumpolar", size=(WIDE, 3.1), alt=ALT)
def circumpolar(c):
    # the caps: from N up to the chord of declination +LIM, and from S down to the chord of -LIM
    cap_n = arc(180 - 2 * PHI, 180)
    cap_s = arc(-2 * PHI, 0)
    c.region(cap_n, color="muted", k=0.8, edge=None)
    c.region(cap_s, color="muted", k=0.8, edge=None)
    for dec in (LIM, -LIM):
        a, b = chord(dec)
        c.segment(a, b, color="muted", width=0.5)
    c.circle((0, 0), 1.0, color="ink", width=0.8)
    k.horizon(c, -1.0, 1.0, 0.0, depth=0.1, gap=0.12)            # hatches inside the circle, clear of N and S
    c.path([(-1.3, 0.0), (1.3, 0.0)], color="ink", width=k.HORIZON)
    # the axis and the equator
    c.segment(-AX, AX, color="ink", width=0.5)
    a, b = chord(0.0)
    k.equator(c, [a, b])
    # the paths of the four stars
    for n in NAMES:
        lo, hi = chord(DEC[n])
        if lo[1] >= 0:
            c.path([lo, hi], color="accent", width=1.0)
        elif hi[1] <= 0:
            c.path([lo, hi], color="accent", width=0.6, dash="dashed")
        else:
            s = lo[1] / (lo[1] - hi[1])
            x = lo + s * (hi - lo)
            c.path([lo, x], color="accent", width=0.6, dash="dashed")
            c.path([x, hi], color="accent", width=1.0)
        k.star(c, hi, MAG[n])
    lab = {"Kochab": "right", "Betelgeuse": "above right", "Canopus": "right", "Acrux": "right"}
    for n in NAMES:
        lo, hi = chord(DEC[n])
        c.text(hi, n, pos=lab[n], gap=k.star_r(MAG[n]) + 2, halo=True)
    # the points of the meridian
    P = AX
    for q, name, pos in ((P, "P", "left"), (-P, "P'", "right"), ((0, 1), "Z", "above")):
        c.point(q, r=1.5)
        c.label(q, name, pos=pos, gap=2)
    c.text((-1.0, 0), "N", pos="above left", gap=2)
    c.text((1.0, 0), "S", pos="below right", gap=2, halo=True)
    c.angle((0, 0), P, (-1, 0), r=30)
    c.label(0.5 * np.array([-math.cos(f / 2), math.sin(f / 2)]), r"\phi", pos="center")
    # the words
    c.text((-1.22, 0.85), r"never sets, $\delta > 69^\circ$", pos="left")
    c.segment((-1.2, 0.83), (-0.87, 0.42), color="muted", width=0.4)
    c.text((1.22, -0.85), r"never rises, $\delta < -69^\circ$", pos="right")
    c.segment((1.2, -0.83), (0.87, -0.42), color="muted", width=0.4)
    c.text((-1.3, 0), "horizon", pos="left", gap=2)
    c.text(a, "celestial equator", pos="below left", gap=1.5)
