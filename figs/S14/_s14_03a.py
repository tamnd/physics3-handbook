"""S14, Chapter 3, sections 1 to 4 and their problems: the data and the drawing helpers shared by the figures of
fork A (s14-03-...). All the motions are made up for the text; none of them is a measurement.

CAR: a car leaves a red light from rest and speeds up at 2.5 m/s^2 to 20 m/s in 8 s (ex:acc-car), so it covers 80 m.
CYCLIST: a cyclist brakes from 8 m/s to rest in 2 s (ex:acc-cyclist): a = -4 m/s^2, 8 m.
TRIP: a car on a straight road: 0 to 12 m/s in 6 s, 12 m/s for 10 s, then to rest in 4 s (sec:acc-velocity-graphs,
ex:acc-trip-areas): slopes 2, 0 and -3 m/s^2, areas 36, 120 and 24 m, 180 m in all.
TRAP: v0 = 4 m/s, a = 2 m/s^2 for 6 s (sec:acc-area): v = 16 m/s, rectangle 24 m, triangle 36 m, 60 m in all.
BACK: a cart pushed up a slope, v0 = +3 m/s, a = -1 m/s^2, for 5 s: 4.5 m up, 2 m back, displacement 2.5 m.
"""

import math

import numpy as np

from _s14_02a import open_arrow

from phb.figlib import style

CAR_A, CAR_T = 2.5, 8.0
CAR_V = CAR_A * CAR_T
CAR_X = 0.5 * CAR_V * CAR_T
assert (CAR_V, CAR_X) == (20.0, 80.0)

CYC_V0, CYC_T = 8.0, 2.0
CYC_A = -CYC_V0 / CYC_T
CYC_X = 0.5 * CYC_V0 * CYC_T
assert (CYC_A, CYC_X) == (-4.0, 8.0)

TRIP = [(0, 0), (6, 12), (16, 12), (20, 0)]
TRIP_A = [(b[1] - a[1]) / (b[0] - a[0]) for a, b in zip(TRIP, TRIP[1:])]
TRIP_AREAS = [0.5 * (a[1] + b[1]) * (b[0] - a[0]) for a, b in zip(TRIP, TRIP[1:])]
assert TRIP_A == [2.0, 0.0, -3.0] and TRIP_AREAS == [36.0, 120.0, 24.0] and sum(TRIP_AREAS) == 180.0


def trip_v(t):
    """The velocity (m/s) of the trip at the time t (s), by straight lines between the corners of TRIP."""
    ts, vs = zip(*TRIP)
    return float(np.interp(t, ts, vs))


assert trip_v(3) == 6.0 and trip_v(18) == 6.0

TRAP_V0, TRAP_A, TRAP_T = 4.0, 2.0, 6.0
TRAP_V = TRAP_V0 + TRAP_A * TRAP_T
TRAP_RECT = TRAP_V0 * TRAP_T
TRAP_TRI = 0.5 * TRAP_A * TRAP_T ** 2
assert (TRAP_V, TRAP_RECT, TRAP_TRI) == (16.0, 24.0, 36.0)

BACK_V0, BACK_A, BACK_T = 3.0, -1.0, 5.0
BACK_TURN = -BACK_V0 / BACK_A
BACK_UP = 0.5 * BACK_V0 * BACK_TURN
BACK_DOWN = 0.5 * (BACK_V0 + BACK_A * BACK_T) * (BACK_T - BACK_TURN)
assert (BACK_TURN, BACK_UP, BACK_DOWN) == (3.0, 4.5, -2.0)


def acc_arrow(c, p, q, color="ink", label=None, pos="auto"):
    """An acceleration: a thin solid arrow with a full head, so that it differs from the open arrow of a velocity."""
    c.arrow(p, q, color=color, width=style.CURVE, label=label, pos=pos)


def kmh_angle(v, vmax=80.0, sweep=180.0, start=180.0):
    """The angle (radians) of the pointer of a dial at v km/h, for a dial from 0 to vmax over `sweep` degrees."""
    return math.radians(start - sweep * v / vmax)


def dial(c, centre, r, v, vmax=80, mark=10, number=40, words=True):
    """The dial of a speedometer in km/h at centre, of radius r, with its pointer at v km/h: a half circle of marks
    from 0 on the left to vmax on the right, a mark every `mark`, a number every `number`, and km/h written under the
    centre."""
    x0, y0 = centre
    c.circle(centre, 1.1 * r, color="ink", width=style.VECTOR, fill="white")
    for u in range(0, vmax + 1, mark):
        a = kmh_angle(u, vmax)
        long = u % number == 0
        r0 = r - (0.2 if long else 0.11) * r
        c.path([(x0 + r0 * math.cos(a), y0 + r0 * math.sin(a)), (x0 + r * math.cos(a), y0 + r * math.sin(a))],
               color="ink", width=style.VECTOR if long else style.AXIS)
        if long:
            c.label((x0 + 0.6 * r * math.cos(a), y0 + 0.6 * r * math.sin(a)), str(u), pos="center",
                    size="footnotesize", tick=True)
    a = kmh_angle(v, vmax)
    c.path([(x0 - 0.15 * r * math.cos(a), y0 - 0.15 * r * math.sin(a)),
            (x0 + 0.9 * r * math.cos(a), y0 + 0.9 * r * math.sin(a))], color="accent", width=style.CURVE * 1.4)
    c.point(centre, color="ink", r=2.2)
    if words:
        c.label((x0, y0 - 0.5 * r), r"\mathrm{km/h}", pos="center", size="footnotesize", tick=True)


def bicycle(c, p, s=1.0, color="accent"):
    """A bicycle of length s that stands on the point p (the middle under it) and faces right, with a rider."""
    x, y = p
    r = 0.2 * s
    back, front = (x - 0.3 * s, y + r), (x + 0.3 * s, y + r)
    for w in (back, front):
        c.circle(w, r, color="ink", width=style.CHILD)
    seat, bar, crank = (x - 0.08 * s, y + 0.52 * s), (x + 0.22 * s, y + 0.56 * s), (x, y + r)
    c.path([back, crank, bar, front], color=color, width=style.CHILD * 1.4)
    c.path([back, seat, crank], color=color, width=style.CHILD * 1.4)
    c.path([seat, bar], color=color, width=style.CHILD * 1.4)
    hip, shoulder, head = (x - 0.08 * s, y + 0.58 * s), (x + 0.06 * s, y + 0.86 * s), (x + 0.1 * s, y + 0.98 * s)
    c.path([crank, (x + 0.02 * s, y + 0.4 * s), hip, shoulder, bar], color="ink", width=style.CHILD)
    c.circle(head, 0.07 * s, color="ink", width=style.CHILD, fill="white")




# 02-acc-velocity-graphs and 03-acc-area: a car that speeds up hard at first and then less and less (made up),
# v = 24 (1 - exp(-t / 6)) in m/s. Its acceleration is 4 m/s^2 at the start and 4/e = 1.47 m/s^2 at 6 s.
SOFT_VMAX, SOFT_TAU = 24.0, 6.0


def soft_v(t):
    return SOFT_VMAX * (1.0 - math.exp(-t / SOFT_TAU))


def soft_a(t):
    return SOFT_VMAX / SOFT_TAU * math.exp(-t / SOFT_TAU)


assert soft_a(0) == 4.0 and f"{soft_a(6):.2f}" == "1.47" and f"{soft_v(6):.1f}" == "15.2"
