"""A1, Chapter 1, fig:sky-analemma. The analemma of Hanoi: the place of the Sun at 12:00 of the local mean time on each
day of 2027, from analemma_alt and analemma_az of sims/A1/skychart/out/year.csv, with the first of each month marked.

The sky near the meridian is drawn as seen looking south: up is the angle along the meridian from the south point of
the horizon through the zenith (90 degrees) to the north, and across is the angle east or west of the plane of the
meridian, east on the left. So the eight is drawn the same way above and below the zenith. The east-west scale is
stretched against the vertical one; the axes give both. The bottom, in December, is at 45.5 degrees (caption).
"""

import math

import numpy as np

import _a1_01 as k
from phb.figlib import figure
from phb.figlib import physics as ph

NAMES = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
YEAR = k.year()


def place(alt, az):
    """(x, y) in degrees: x the angle west of the meridian plane (east negative), y the angle from the south point
    along the meridian (90 the zenith)."""
    v = k.vec(alt, az)                       # x east, y north, z up
    return -math.degrees(math.asin(v[0])), math.degrees(math.atan2(v[2], -v[1]))


PTS = np.array([place(r["analemma_alt"], r["analemma_az"]) for r in YEAR])
FIRST = [i for i, r in enumerate(YEAR) if r["date"].endswith("-01")]
assert len(FIRST) == 12
alts = [r["analemma_alt"] for r in YEAR]
i_lo = int(np.argmin(alts))
assert YEAR[i_lo]["date"] == "2027-12-22" and round(alts[i_lo], 1) == 45.5
assert abs(PTS[:, 1].min() - 45.53) < 0.01
# the top of the eight is in June, north of the zenith: 90 + (23.44 - 21.03) = 92.4
i_top = int(np.argmax(PTS[:, 1]))
assert YEAR[i_top]["date"].startswith("2027-06") and abs(PTS[i_top, 1] - 92.4) < 0.15
# November (equation of time +16 min): the Sun is about 4 degrees west of the meridian
assert 3.5 < PTS[:, 0].max() < 4.5 and -4.0 < PTS[:, 0].min() < -3.0

X0, X1, Y0, Y1 = -5, 5, 40, 95

ALT = ("A tall, thin figure eight drawn on the sky near the meridian of Hanoi, as seen looking south, with east on "
       "the left. Up is the angle from the south point of the horizon along the meridian, from 40 to 95 degrees, "
       "with the zenith at 90; across is the angle east or west of the meridian, from 4 degrees east to 4 degrees "
       "west, stretched for clarity. The eight goes from 45.5 degrees in December at the bottom to a little past "
       "the zenith, on its north side, in June at the top. The lower loop is wider: it reaches about 4 degrees "
       "west in early November and about 3.5 degrees east in February. Dots mark the first day of each month.")


@figure("a1-01-analemma", size=(3.15, 3.4), aspect="auto", alt=ALT)
def analemma(c):
    f = ph.Frame(c, (X0, X1), (Y0, Y1))
    xt = [-4, -2, 0, 2, 4]
    f.axes("", "", "", "", xticks=xt, xticklabels=[f"{abs(t)}^\\circ" if t else "0" for t in xt],
           yticks=range(40, 100, 10), yticklabels=[f"{t}^\\circ" for t in range(40, 100, 10)], over=(0.6, 2.5))
    c.text(f(X0, Y0) + (1.5, 1.5), "east", pos="above right", color="mutedtext")
    c.text(f(X1, Y0) + (-1.5, 1.5), "west", pos="above left", color="mutedtext")
    c.text(f(X0, Y1) + (0, 2.5), "angle up from the south point", pos="right", gap=4)
    c.segment(f(X0, 90), f(X1, 90), color="muted", width=0.5, dash="dashed")
    c.text(f(X1, 90), "zenith", pos="above left", color="mutedtext", gap=2)
    c.segment(f(0, Y0), f(0, Y1), color="muted", width=0.5)
    c.text(f(0, 55), "meridian", pos="right", color="mutedtext", gap=2)
    c.curve(f.pts(np.r_[PTS[:, 0], PTS[0, 0]], np.r_[PTS[:, 1], PTS[0, 1]]), color="accent")
    for m, i in enumerate(FIRST):
        x, y = PTS[i]
        c.point(f(x, y), r=2.0)
        c.text(f(x, y), NAMES[m], pos=("below left" if m == 0 else "left") if x < 0.3 else "right", gap=3.5)
