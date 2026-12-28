"""B2, Chapter 2, fig:ebl-insolation, Section 1 (sunlight). The daily insolation at the top of the air against the
day of the year (in months) and the latitude, from insolation() of _b2_02.py (@eq:ebl-daily) with S0 = 1361 W/m^2 and
the distance of each day. Lines every 50 W/m^2, thicker every 100 W/m^2, labelled at the right edge (31 December). The
polar night, where the Sun does not rise, is shaded; the dashed line is the declination, where the Sun is overhead at
noon. A model, not a measurement."""

import functools
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _b2_02 import daily, orbit  # noqa: E402

from phb.figlib import figure  # noqa: E402
from phb.figlib import physics as ph  # noqa: E402

DAYS = 365.25 / 12          # one month on the axis


@functools.lru_cache(maxsize=None)
def q(m: float, lat: float) -> float:
    return daily(max(-89.999, min(89.999, lat)), m * DAYS)


LEVELS = range(50, 551, 50)
assert round(q(171 / DAYS, 90)) == 524 and q(354 / DAYS, 80) == 0 and round(q(354 / DAYS, -89.999)) == 559


def right_edge(level: float) -> float | None:
    """The northernmost latitude where the level meets the right edge, or None."""
    lats = [90 - 0.25 * i for i in range(721)]
    for a, b in zip(lats, lats[1:]):
        fa, fb = q(12, a) - level, q(12, b) - level
        if (fa < 0) != (fb < 0):
            return a + (b - a) * fa / (fa - fb)
    return None


EDGE = {lv: right_edge(lv) for lv in (100, 200, 300, 400)}
assert all(v is not None for v in EDGE.values())

ALT = ("A map of the daily insolation with the month from 1 to 12 across and the latitude from 90 degrees south "
       "to 90 degrees north upwards. Lines of equal insolation every 50 watts per square metre are labelled 100, "
       "200, 300 and 400 at the right edge. Shaded areas at the top in the northern winter and at the bottom in "
       "the southern winter mark the polar night. A dashed wave between 23 degrees north and south marks where "
       "the Sun is overhead at noon. The highest values, above 500, are at the poles in their summers.")


@figure("b2-02-insolation", size=(5.2, 3.3), aspect="auto", alt=ALT)
def insolation(c):
    ph.plot_frame(c, 0, 12, -90, 90, x="", y="\\varphi", xunit="", yunit="°",
                  xticks=[0.5 + i for i in range(12)], xticklabels=[str(i + 1) for i in range(12)],
                  yticks=[-90, -60, -30, 0, 30, 60, 90], grid=False)
    c.text((6, -112), "month", pos="center")
    ms = [i * 0.05 for i in range(241)]
    dec = [orbit(m * DAYS)[0] for m in ms]
    north = [(m, 90 + d) for m, d in zip(ms, dec) if d < 0]
    for part in ([p for p in north if p[0] < 6], [p for p in north if p[0] > 6]):
        if part:
            c.region(part + [(part[-1][0], 90), (part[0][0], 90)], color="ink", k=0.75)
    south = [(m, -90 + d) for m, d in zip(ms, dec) if d > 0]
    c.region(south + [(south[-1][0], -90), (south[0][0], -90)], color="ink", k=0.75)
    c.curve(list(zip(ms, dec)), color="ink", dash="dashed", width=0.6)
    for lv in LEVELS:
        for line in ph.contour(q, (0, 12, -90, 90), lv, n=120):
            c.curve([tuple(p) for p in line], color="series1", width=1.0 if lv % 100 == 0 else 0.4)
    for lv, lat in EDGE.items():
        c.text((12.15, lat), str(lv), pos="right")
    c.label((12.15, 100), "\\mathrm{W/m^2}", pos="right")
