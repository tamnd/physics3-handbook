"""M1, Chapter 12, fig:iss-ground-track. The ground track of the ISS over three turns.

From the CelesTrak elements of 16 December 2026 in _m1_12_data.py: the mean motion 15.49898308 turns a day gives
T = 5574.6 s, and the inclination is 51.6312 degrees. The orbit is drawn as a circle (e = 0.0007), on a sphere that
turns once in a sidereal day of 86164.1 s under it. The first pass starts at an ascending node at the longitude 0; the
real longitude of the node needs the other elements and the time, which the figure does not use. The slow turn of
the plane of the orbit by the bulge of the Earth (about 5 degrees a day) is left out: over three turns it moves the
track by less than 1 degree. The program checks the shift of 23.3 degrees from one pass to the next.
"""

import math

import numpy as np
from _m1_12 import DAY
from _m1_12_data import DATA

from phb.figlib import FULL, figure, style

ISS = DATA["iss"]
T = DAY / float(ISS["mean_motion_rev_per_day"])
INC = math.radians(float(ISS["inclination_deg"]))
SIDEREAL = 86164.1
SHIFT = 360 * T / SIDEREAL
assert abs(T - 5574.6) < 0.1 and abs(SHIFT - 23.3) < 0.05


def track(t):
    u = 2 * math.pi * t / T
    lat = np.degrees(np.arcsin(np.sin(INC) * np.sin(u)))
    lon = np.degrees(np.arctan2(np.cos(INC) * np.sin(u), np.cos(u))) - 360 * t / SIDEREAL
    return (lon + 180) % 360 - 180, lat


ALT = ("A map of latitude against longitude, from minus 180 to 180 degrees and from minus 90 to 90 degrees. A coloured "
       "wavy line, the track of the station, goes three times between the dashed lines at 51.6 degrees north and "
       "south. Each wave starts on the equator a little to the west of the one before; numbers 1, 2 and 3 mark the "
       "three crossings of the equator going north, and a short arrow shows the shift of 23.3 degrees.")


@figure("m1-12-iss-ground-track", size=(FULL, 2.7), aspect="auto", alt=ALT)
def ground_track(c):
    c.view(-205, 200, -112, 100)
    c.grid(-180, 180, -90, 90, step=30)
    c.axes(-180, 180, -90, 90, xlabel=r"\text{longitude}\ (^\circ)", ylabel=r"\text{latitude}\ (^\circ)",
           xticks=(-180, -120, -60, 0, 60, 120, 180), yticks=(-90, -60, -30, 0, 30, 60, 90), origin=(-180, -90),
           over=0)
    lim = math.degrees(INC)
    for y in (lim, -lim):
        c.segment((-180, y), (180, y), color="muted", width=style.CTRL, dash="dashed")
    c.label((180, lim), r"51.6^\circ", pos="above left", color="muted")
    c.segment((-180, 0), (180, 0), color="muted", width=style.CONSTR)
    t = np.linspace(0, 3 * T, 3001)
    lon, lat = track(t)
    cut = np.nonzero(np.abs(np.diff(lon)) > 180)[0]
    for piece in np.split(np.column_stack([lon, lat]), cut + 1):
        c.path(piece, color="accent", width=style.CURVE)
    for k in range(3):
        x = -SHIFT * k
        c.point((x, 0), r=2.0)
        c.label((x, 0), str(k + 1), pos="below right")
    c.arrow((0, -20), (-SHIFT, -20), color="ink", width=style.CTRL)
    c.label((-SHIFT / 2, -20), r"23.3^\circ", pos="below")
