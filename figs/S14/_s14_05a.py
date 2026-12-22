"""S14, Chapter 5, sections 1 to 3 and their problems: the numbers and the drawing helpers shared by the figures of
fork A (s14-05-...). All the numbers are made up for the text; none of them is a measurement.

TABLE: a ball rolls off a table h = 0.80 m high at v = 1.5 m/s (the opening), with no air and g = 9.81 m/s^2. It falls
for sqrt(2h/g) = 0.4039 s and lands 0.6058 m from the foot of the edge. The strobe pictures are 0.1 s apart.
MAP: a walk along streets, 200 m east, 300 m north, 200 m east (sec:tdm-vectors): the distance is 700 m, the
displacement 400 m east and 300 m north, 500 m long.
HT: the vectors A = (3, 1) and B = (1, 2) squares; the sum (4, 3) is 5 squares long, while |A| + |B| = 3.162 + 2.236
= 5.398 squares.
TURN: a car turns a corner at a steady 10 m/s, from east to north: dv = v2 - v1 = (-10, 10) m/s, 14.14 m/s.
WALK: 3.0 km east, then 4.0 km north (ex:tdm-walk): 7.0 km walked, a displacement of 5.0 km, 53.13 degrees from east.
DRONE: the parts (8, 6) m/s give 10 m/s; the parts (-4, -3) m/s give 5 m/s (sec:tdm-pythagoras).
DIR: the triangles (4, 3), (8, 6) and (12, 9), with the long sides 5, 10 and 15.
BOAT: 3.0 m/s across relative to the water, a current of 2.0 m/s, a river 60 m wide (ex:tdm-boat): 20 s, 40 m down
the river, sqrt(13) = 3.606 m/s over the ground, a straight path of 72.11 m.
PLANE: 250 km/h north relative to the air, a wind of 60 km/h toward the east (ex:tdm-plane): 257.1 km/h over the
ground; pointed a little west to go due north, sqrt(250^2 - 60^2) = 242.7 km/h.
RAIN: drops fall straight down at 6.0 m/s, a car moves at 15 m/s: relative to the car the drops move 15 m/s back and
6.0 m/s down, 16.16 m/s.

The problems (exr-A): EXA, EXB = (3, 2) and (1, -3) km, with the sum (4, -1), 4.123 km, and the difference (2, 5),
5.385 km. ORIENT: the legs 600 m north, 800 m east, 200 m south: 1600 m walked, the displacement (800, 400) m,
894.4 m. STREAK: a car at 9.0 m/s, streaks 2 down for 3 back, so the rain falls at 6.0 m/s, 10.82 m/s relative to the
car. SWIM: 1.0 m/s relative to the water, a river 80 m wide, a current of 0.6 m/s, a walk at 1.5 m/s: aimed up the
river, 0.8 m/s across and 100 s; straight across, 80 s, 48 m of drift and 32 s of walking, 112 s in all.
"""

import math

import numpy as np

from _s14_02a import open_arrow  # noqa: F401  (re-exported for the figures of the chapter)

from phb.figlib import style

G = 9.81

# ------------------------------------------------------------------------------------------------ the opening
TABLE_H, TABLE_V = 0.80, 1.5
TABLE_T = math.sqrt(2 * TABLE_H / G)
TABLE_R = TABLE_V * TABLE_T
STROBE_DT = 0.1
STROBE_TS = [round(k * STROBE_DT, 1) for k in range(5)]
assert STROBE_TS[-1] < TABLE_T
assert f"{TABLE_T:.4f} {TABLE_R:.4f}" == "0.4039 0.6058"


def table_xy(t):
    """The place (m) of the ball, from the foot of the edge of the table, at the time t after it leaves the edge."""
    return TABLE_V * t, TABLE_H - 0.5 * G * t * t


# ------------------------------------------------------------------------------------------------ section 1
MAP_LEGS = [(200, 0), (0, 300), (200, 0)]
MAP_DIST = sum(abs(a) + abs(b) for a, b in MAP_LEGS)
MAP_DISP = (sum(a for a, _ in MAP_LEGS), sum(b for _, b in MAP_LEGS))
assert MAP_DIST == 700 and MAP_DISP == (400, 300) and math.hypot(*MAP_DISP) == 500

HT_A, HT_B = (3, 1), (1, 2)
HT_SUM = (HT_A[0] + HT_B[0], HT_A[1] + HT_B[1])
assert HT_SUM == (4, 3) and math.hypot(*HT_SUM) == 5
assert f"{math.hypot(*HT_A):.1f} {math.hypot(*HT_B):.1f} {math.hypot(*HT_A) + math.hypot(*HT_B):.1f}" == "3.2 2.2 5.4"

TURN_V = 10.0
TURN_V1, TURN_V2 = (TURN_V, 0.0), (0.0, TURN_V)
TURN_DV = (TURN_V2[0] - TURN_V1[0], TURN_V2[1] - TURN_V1[1])
assert f"{math.hypot(*TURN_DV):.2f}" == "14.14"

WALK_E, WALK_N = 3.0, 4.0
WALK_DISP = math.hypot(WALK_E, WALK_N)
WALK_ANGLE = math.degrees(math.atan2(WALK_N, WALK_E))     # what a protractor reads on the drawing
assert WALK_DISP == 5.0 and WALK_E + WALK_N == 7.0 and round(WALK_ANGLE) == 53

# ------------------------------------------------------------------------------------------------ section 2
DRONE_A, DRONE_B = (8, 6), (-4, -3)
assert math.hypot(*DRONE_A) == 10 and math.hypot(*DRONE_B) == 5
DIR_TRIS = [(4, 3), (8, 6), (12, 9)]
assert [math.hypot(*p) for p in DIR_TRIS] == [5, 10, 15]

# ------------------------------------------------------------------------------------------------ section 3
BOAT_V, RIVER_V, RIVER_W = 3.0, 2.0, 60.0
BOAT_T = RIVER_W / BOAT_V
BOAT_DRIFT = RIVER_V * BOAT_T
BOAT_VG = math.hypot(BOAT_V, RIVER_V)
BOAT_PATH = math.hypot(RIVER_W, BOAT_DRIFT)
assert BOAT_T == 20 and BOAT_DRIFT == 40
assert f"{BOAT_VG:.3f} {BOAT_PATH:.2f}" == "3.606 72.11" and abs(BOAT_VG * BOAT_T - BOAT_PATH) < 1e-9

PLANE_V, WIND_V = 250.0, 60.0
PLANE_GROUND = math.hypot(PLANE_V, WIND_V)
PLANE_NORTH = math.sqrt(PLANE_V ** 2 - WIND_V ** 2)
assert f"{PLANE_GROUND:.1f} {PLANE_NORTH:.1f}" == "257.1 242.7"

RAIN_V, CAR_V = 6.0, 15.0
RAIN_REL = math.hypot(RAIN_V, CAR_V)
assert f"{RAIN_REL:.2f}" == "16.16"

# ------------------------------------------------------------------------------------------------ the problems
EXA, EXB = (3, 2), (1, -3)
EX_SUM = (EXA[0] + EXB[0], EXA[1] + EXB[1])
EX_DIFF = (EXA[0] - EXB[0], EXA[1] - EXB[1])
assert EX_SUM == (4, -1) and EX_DIFF == (2, 5)
assert f"{math.hypot(*EX_SUM):.3f} {math.hypot(*EX_DIFF):.3f}" == "4.123 5.385"

ORIENT_LEGS = [(0, 600), (800, 0), (0, -200)]
ORIENT_DIST = sum(abs(a) + abs(b) for a, b in ORIENT_LEGS)
ORIENT_DISP = (sum(a for a, _ in ORIENT_LEGS), sum(b for _, b in ORIENT_LEGS))
assert ORIENT_DIST == 1600 and ORIENT_DISP == (800, 400) and f"{math.hypot(*ORIENT_DISP):.1f}" == "894.4"

STREAK_CAR, STREAK_DOWN, STREAK_BACK = 9.0, 2, 3
STREAK_RAIN = STREAK_CAR * STREAK_DOWN / STREAK_BACK
STREAK_REL = math.hypot(STREAK_CAR, STREAK_RAIN)
assert f"{STREAK_RAIN:.1f} {STREAK_REL:.2f}" == "6.0 10.82"

SWIM_V, SWIM_W, SWIM_CURRENT, SWIM_WALK = 1.0, 80.0, 0.6, 1.5
SWIM_ACROSS = math.sqrt(SWIM_V ** 2 - SWIM_CURRENT ** 2)
SWIM_T_AIM = SWIM_W / SWIM_ACROSS
SWIM_T_STRAIGHT = SWIM_W / SWIM_V
SWIM_DRIFT = SWIM_CURRENT * SWIM_T_STRAIGHT
SWIM_T_WALK = SWIM_DRIFT / SWIM_WALK
assert f"{SWIM_ACROSS:.2f} {SWIM_T_AIM:.1f} {SWIM_DRIFT:.1f} {SWIM_T_WALK:.1f}" == "0.80 100.0 48.0 32.0"
assert SWIM_T_STRAIGHT + SWIM_T_WALK > SWIM_T_AIM


# ------------------------------------------------------------------------------------------------ drawing helpers
def disp_arrow(c, p, q, color="ink", label=None, pos="auto", mid=False, gap=3):
    """A displacement or a vector with no unit: a solid arrow of the vector width. The label goes at the head, or
    with mid=True beside the middle of the arrow."""
    if not mid:
        c.arrow(p, q, color=color, width=style.VECTOR, label=label, pos=pos)
        return
    c.arrow(p, q, color=color, width=style.VECTOR)
    if label:
        c.label(((p[0] + q[0]) / 2, (p[1] + q[1]) / 2), label, pos=pos, color=color, gap=gap)


def squared_paper(c, x0, x1, y0, y1, step):
    """Squared paper: light grid lines every `step` units of the drawing."""
    c.grid(x0, x1, y0, y1, step=step)


def north(c, p, length=0.35):
    """A north arrow at p: a thin arrow up with the letter N at its tip."""
    x, y = p
    c.path([(x, y), (x, y + length)], color="ink", width=style.AXIS, arrow="->")
    c.text((x, y + length), "N", pos="above")


def scale_bar(c, p, length, words):
    """A scale bar from p to the right, `length` units of the drawing long, with its words under it."""
    x, y = p
    c.path([(x, y), (x + length, y)], color="ink", width=style.VECTOR)
    for xx in (x, x + length):
        c.path([(xx, y - 0.04), (xx, y + 0.04)], color="ink", width=style.VECTOR)
    c.text((x + length / 2, y - 0.04), words, pos="below")


def axes(c, origin, xlen, ylen, xneg=0.0, yneg=0.0, xname="x", yname="y"):
    """The axes x and y as thin arrows through origin, with their letters at the tips."""
    x, y = origin
    c.path([(x - xneg, y), (x + xlen, y)], color="ink", width=style.AXIS, arrow="->")
    c.label((x + xlen, y), xname, pos="right", gap=2)
    c.path([(x, y - yneg), (x, y + ylen)], color="ink", width=style.AXIS, arrow="->")
    c.label((x, y + ylen), yname, pos="above", gap=2)


def boat(c, p, heading=(0.0, 1.0), s=0.22, color="accent!40"):
    """A small boat seen from above at p, its bow toward `heading`, s long."""
    p = np.asarray(p, float)
    u = np.asarray(heading, float)
    u = u / np.hypot(*u)
    n = np.array([-u[1], u[0]])
    pts = [p + 0.5 * s * u, p + 0.15 * s * u + 0.2 * s * n, p - 0.5 * s * u + 0.16 * s * n,
           p - 0.5 * s * u - 0.16 * s * n, p + 0.15 * s * u - 0.2 * s * n]
    c.path([tuple(q) for q in pts], color="ink", width=style.CTRL, closed=True, fill=color)


def plane(c, p, heading=(0.0, 1.0), s=0.32, color="muted!40"):
    """A small plane seen from above at p, its nose toward `heading`, s long."""
    p = np.asarray(p, float)
    u = np.asarray(heading, float)
    u = u / np.hypot(*u)
    n = np.array([-u[1], u[0]])
    body = [0.5 * u, 0.1 * u + 0.45 * n, -0.05 * u + 0.45 * n, 0.0 * u + 0.06 * n, -0.35 * u + 0.06 * n,
            -0.42 * u + 0.2 * n, -0.5 * u + 0.2 * n, -0.5 * u - 0.2 * n, -0.42 * u - 0.2 * n, -0.35 * u - 0.06 * n,
            0.0 * u - 0.06 * n, -0.05 * u - 0.45 * n, 0.1 * u - 0.45 * n]
    c.path([tuple(p + s * q) for q in body], color="ink", width=style.CTRL, closed=True, fill=color)


def car_side(c, x0, y0, w=1.1, h=0.42, color="accent!25"):
    """A car seen from the side, its lower left corner of the body at (x0, y0), w long, facing right."""
    body = [(x0, y0), (x0 + w, y0), (x0 + w, y0 + 0.45 * h), (x0 + 0.78 * w, y0 + 0.55 * h),
            (x0 + 0.62 * w, y0 + h), (x0 + 0.22 * w, y0 + h), (x0 + 0.08 * w, y0 + 0.55 * h), (x0, y0 + 0.5 * h)]
    c.path(body, color="ink", width=style.VECTOR, closed=True, fill=color)
    c.path([(x0 + 0.27 * w, y0 + 0.58 * h), (x0 + 0.27 * w, y0 + 0.9 * h), (x0 + 0.58 * w, y0 + 0.9 * h),
            (x0 + 0.68 * w, y0 + 0.58 * h)], color="ink", width=style.CTRL, closed=True, fill="white")
    for xx in (x0 + 0.22 * w, x0 + 0.78 * w):
        c.circle((xx, y0), 0.1 * w, color="ink", width=style.VECTOR, fill="ink!70")
