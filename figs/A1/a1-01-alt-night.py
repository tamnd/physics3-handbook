"""A1, Chapter 1, fig:sky-alt-night. The altitude of Polaris, Sirius and Canopus over the night of 1 to 2 January 2027
in Hanoi, from 18:00 to 06:00 (UTC+7), above the horizon. Polaris stays near 21 degrees; Sirius crosses the meridian
at 23:58 at 52.2 degrees; Canopus is up for 7.9 hours, from 19:39 to 03:35, and climbs to 16.26 degrees.

The altitudes are computed with the helper _a1_01 (the model of sims/A1/skychart) for the stars of the Bright Star
Catalogue, every minute; the program checks the transit of Sirius against sims/A1/skychart/out/summary.json.
"""

import json
import os

import numpy as np

from phb.figlib import WIDE, figure
from phb.figlib import physics as ph

import _a1_01 as k

LAT, LON = k.PLACES["Hanoi"]
T0 = k.jd(2027, 1, 1, 0)
HOURS = np.linspace(18, 30, 12 * 60 + 1)          # clock time in hours from midnight at the start of 1 January
SERIES = [("Polaris", "series1", "solid"), ("Sirius", "series2", "dashed"), ("Canopus", "series3", "dotted")]
ALTS = {n: np.array([k.star_altaz(k.star_by_name(n), T0 + h / 24, LAT, LON)[0] for h in HOURS]) for n, *_ in SERIES}


def crossing(name: str, h0: float, h1: float) -> float:
    """The clock time (hours) at which the star crosses the horizon between h0 and h1, by bisection."""
    s = k.star_by_name(name)

    def alt(h):
        return k.star_altaz(s, T0 + h / 24, LAT, LON)[0]
    a0 = alt(h0)
    for _ in range(60):
        m = (h0 + h1) / 2
        if (alt(m) > 0) == (a0 > 0):
            h0 = m
        else:
            h1 = m
    return h0


i = int(np.argmax(ALTS["Sirius"]))
SIRIUS_T, SIRIUS_H = HOURS[i], ALTS["Sirius"][i]
RISE, SET = crossing("Canopus", 18, 22), crossing("Canopus", 25, 29)
assert abs(crossing("Sirius", 18, 20) - (18 + 26 / 60)) < 1 / 60                   # rises at 18:26
assert abs(crossing("Sirius", 28, 30) - (29 + 31 / 60)) < 1 / 60                   # sets at 05:31
SUMMARY = json.load(open(os.path.join(k.OUT, "summary.json")))
assert abs(SIRIUS_H - SUMMARY["sirius_alt"]) < 0.01 and abs(SIRIUS_H - 52.2) < 0.05
assert abs(SIRIUS_T - (23 + 58 / 60)) < 1.5 / 60                    # 23:58
assert abs(ALTS["Polaris"].mean() - 21) < 0.5 and np.ptp(ALTS["Polaris"]) < 1.3
assert abs(SET - RISE - 7.94) < 0.02                                 # about 8 hours
assert abs(ALTS["Canopus"].max() - 16.26) < 0.01                     # the caption rounds it to 16

ALT = ("A graph of altitude in degrees against clock time from 18:00 on 1 January to 06:00 on 2 January 2027 in "
       "Hanoi. Polaris, a solid line, stays between 20.5 and 21.7 degrees all night. Sirius, a dashed line, rises "
       "at 18:26, climbs to 52.2 degrees at 23:58, when it crosses the meridian, and sets at 05:31. Canopus, "
       "a dotted line, rises at 19:39, climbs to 16 degrees and sets at 03:35, so it is up for 7.9 hours.")


def clock(h: float) -> str:
    """The clock time h (hours) as 23:58."""
    return f"{int(h) % 24:02d}:{int(round(h % 1 * 60)):02d}"


@figure("a1-01-alt-night", size=(WIDE, 2.4), aspect="auto", alt=ALT)
def alt_night(c):
    f = ph.Frame(c, (18, 30), (0, 60))
    xt = [18, 21, 24, 27, 30]
    f.axes("", "", xticks=xt, xticklabels=[""] * len(xt), yticks=[0, 15, 30, 45, 60],
           yticklabels=[f"{t}^\\circ" for t in (0, 15, 30, 45, 60)], over=(0.3, 3))
    for name, color, dash in SERIES:
        a = ALTS[name]
        up = a >= 0
        pts = f.pts(HOURS[up], a[up])
        c.path(pts, color=color, width=1.2, dash=dash)
    c.text(f(29.5, 22.5), "Polaris", pos="above left", color="series1")
    c.text(f(27.6, 41), "Sirius", pos="right", color="series2")
    c.text(f(24, 11.5), "Canopus", color="series3")
    c.point(f(SIRIUS_T, SIRIUS_H), color="series2", r=2.0)
    c.text(f(SIRIUS_T, SIRIUS_H), f"52.2°, {clock(SIRIUS_T)}", pos="above", gap=3, color="series2")
    c.path([f(RISE, 3.2), f(SET, 3.2)], color="series3", width=0.5, arrow="<->")
    c.label(f((RISE + SET) / 2, 3.2), "7.9\\ \\mathrm{h}", pos="above", gap=1.5, color="series3", halo=True)
    for t in xt:
        c.text(f(t, 0), clock(t), pos="below", gap=2.6)
    c.text(f(18, 63), "altitude", pos="right", gap=4, color="muted")
    c.text(f(24, -6.5), "clock time (UTC+7)", pos="below", gap=0, color="muted")
