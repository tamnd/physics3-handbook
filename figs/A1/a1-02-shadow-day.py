"""A1, Chapter 2, fig:ems-shadow-day. The tip of the shadow of a vertical stick 1.00 m tall in Hanoi (21.0285 N,
105.8542 E), seen from above with north up and east to the right, every 2 minutes from 08:00 to 16:00 (UTC+7), with
a dot each hour. 20 March 2027 (series1, solid): the tip runs on a nearly straight line from west to east, and the
shortest shadow, 0.390 m toward the north, comes at 12:04. 15 October 2027 (series2, dashed): the tip draws a curve
open to the north, and the shortest shadow, 0.565 m, comes at 11:42. The Sun is placed by the formulas of Meeus
(sun_altaz of _a1_01, no refraction), and the shortest shadows and their times are checked against the noon rows of
sims/A1/skychart/out/days.csv.
"""

import math

import numpy as np

import _a1_02 as k
from phb.figlib import WIDE, figure, style

LAT, LON = k.PLACES["Hanoi"]
H = 1.00                      # the height of the stick, m
DATES = ((3, 20), (10, 15))
T0, T1 = 8 * 60, 16 * 60      # 08:00 to 16:00, in minutes of the clock


def tip(m: int, d: int, minute: float) -> np.ndarray:
    """The tip of the shadow (x east, y north, in m) at a clock time in minutes on the day d of the month m, 2027."""
    alt, az = k.sun_altaz(k.jd(2027, m, d, 0, minute), LAT, LON)
    s = H / math.tan(math.radians(alt))
    a = math.radians(az)
    return np.array([-s * math.sin(a), -s * math.cos(a)])


def shortest(m: int, d: int) -> tuple[float, float]:
    """The clock time (minutes) and the length (m) of the shortest shadow of the day, to 5 s."""
    ts = np.arange(T0, T1, 1 / 12)
    ls = [float(np.hypot(*tip(m, d, t))) for t in ts]
    i = int(np.argmin(ls))
    return float(ts[i]), ls[i]


TRACKS = {md: np.array([tip(*md, t) for t in range(T0, T1 + 1, 2)]) for md in DATES}
SHORT = {md: shortest(*md) for md in DATES}

# the shortest shadows: 0.390 m at 12:04 and 0.565 m at 11:42, and the noon rows of skychart
NOON = {r["date"]: r for r in k.days()}
for (m, d), (length, clock) in zip(DATES, ((0.390, "12:04"), (0.565, "11:42"))):
    t, s = SHORT[(m, d)]
    assert round(s, 3) == length, (m, d, s)
    assert f"{int(t // 60):02d}:{int(t % 60):02d}" == clock, (m, d, t)
    row = NOON[f"2027-{m:02d}-{d:02d}"]
    hh, mm, ss = (int(v) for v in row["noon_local"].split(":"))
    assert abs(hh * 60 + mm + ss / 60 - t) < 0.5, (row, t)
    assert round(H / math.tan(math.radians(float(row["noon_alt_deg"]))), 3) == length, row
    assert abs(tip(m, d, t)[0]) < 0.005          # the shortest shadow points due north
# on 20 March the tip stays within 1 cm of a straight line from 08:00 to 16:00
assert np.ptp(TRACKS[(3, 20)][:, 1]) < 0.01

ALT = ("A view from above of the ground around a vertical stick 1.00 metre tall in Hanoi, with north up and east to "
       "the right, and a scale bar of 1 metre. Two tracks show the tip of its shadow from 08:00 to 16:00, with a dot "
       "each hour. On 20 March 2027 (solid line) the tip runs on a nearly straight line from west to east, about 0.39 "
       "metre north of the stick: the shadow is long and points west in the morning, short at noon and long toward "
       "the east in the afternoon. The shortest shadow, 0.390 metre due north, comes at 12:04. On 15 October 2027 "
       "(dashed line) the track lies further north and curves, bending north at both ends; the shortest shadow, "
       "0.565 metre, comes at 11:42.")

LEGEND = (((3, 20), "series1", "solid", "20 March 2027, shortest shadow 0.390 m at 12:04"),
          ((10, 15), "series2", "dashed", "15 October 2027, shortest shadow 0.565 m at 11:42"))


@figure("a1-02-shadow-day", size=(WIDE, 1.75), alt=ALT)
def shadow_day(c):
    c.view(-2.45, 2.85, -0.78, 1.08)
    # the tracks of the tip, with a dot each hour
    for (md, col, dash, _) in LEGEND:
        c.path(TRACKS[md], color=col, width=style.CURVE, dash=dash)
        for h in range(8, 17):
            c.point(tip(*md, h * 60), r=1.8, color=col)
    # the hours: below the March line, above the October curve
    for h in (8, 10, 14, 16):
        c.text(tip(3, 20, h * 60), f"{h:02d}:00", pos="below", gap=3.5, color="mutedtext")
    for h in (8, 10, 12, 14, 16):
        c.text(tip(10, 15, h * 60), f"{h:02d}:00", pos="above", gap=3.5, color="mutedtext")
    # the shortest shadows, both due north of the stick
    for md, col, _, _ in LEGEND:
        p = tip(*md, SHORT[md][0])
        c.segment((0, 0), p, color="ink", width=0.6)
        c.point(p, r=2.6, color=col, hollow=True)
    c.point((0, 0), r=2.4, color="ink")
    c.text((0, 0), "stick", pos="below", gap=3)
    # north and east
    o = np.array([2.35, 0.0])
    c.arrow(o, o + (0, 0.36), width=0.6)
    c.arrow(o, o + (0.36, 0), width=0.6)
    c.text(o + (0, 0.36), "N", pos="above", gap=1.5)
    c.text(o + (0.36, 0), "E", pos="right", gap=1.5)
    # the legend and a scale bar of 1 m, below the drawing
    for j, (_, col, dash, name) in enumerate(LEGEND):
        y = -0.42 - 0.24 * j
        c.path([(-2.4, y), (-2.05, y)], color=col, width=style.CURVE, dash=dash)
        c.text((-2.05, y), name, pos="right", gap=3)
    yb = -0.54
    c.path([(1.6, yb), (2.6, yb)], color="ink", width=0.6)
    for x in (1.6, 2.6):
        c.path([(x, yb - 0.04), (x, yb + 0.04)], color="ink", width=0.6)
    c.text((2.1, yb), "1 m", pos="above", gap=2)
