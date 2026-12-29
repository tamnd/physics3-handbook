"""S15, Chapter 10 (Rotational motion), the opening and section 01: the numbers of the text, checked, and the shapes
that the figures share. Run this file to print the numbers.

The cases (counterclockwise is positive, seen from the side that each case names):

- fig:rot-opening: a drill in its fast gear at about 1500 rpm, the drum of a washing machine at 1200 rpm while it
  spins, and a bicycle wheel of diameter 0.67 m at 25 km/h, about 200 rpm. Typical values, said to be typical;
- fig:rot-predict: a bicycle wheel with a point A near the hub and a point B on the rim (no numbers);
- fig:rot-radian, the still of the moving figure rot-radian: a circle with one radian marked, the arc equal to the
  radius. The start numbers of the moving version are RAD_R (the radius, in units of the drawing) and RAD_THETA
  (the angle, 1 rad);
- ex:rot-convert (fig:rot-dial): 45 degrees and 2.5 revolutions in radians; on the dial, the marks every 45 degrees
  in degrees and in radians, and the spiral of 2.5 turns;
- the arc s = r theta: a wheel of radius 0.335 m (half of 0.67 m) turns 1 and 2.5 turns; a door opened by a
  quarter turn (fig:rot-arcs), with the middle 0.40 m and the handle 0.75 m from the hinge (the door of Chapter 9);
- the answers of chk:rot-ready and chk:rot-angle.
"""

import math

try:
    import numpy as np
    from phb.figlib import style
except ImportError:  # the numbers below need neither
    np = style = None

PI = math.pi


def deg_to_rad(d):
    """eq:rot-turn: 360 degrees is 2 pi rad."""
    return d * 2 * PI / 360


def rev_to_rad(n):
    return n * 2 * PI


# ------------------------------------------------------------------------------------------- the opening
DRILL_RPM = 1500              # a drill in its fast gear, typical
DRUM_RPM = 1200               # the drum of a washing machine while it spins, typical
BIKE_V_KMH = 25.0             # km/h
BIKE_D = 0.67                 # m, the diameter of the wheel with its tyre
BIKE_RPM = (BIKE_V_KMH * 1000 / 60) / (PI * BIKE_D)    # turns in each minute, if the tyre does not slip
assert f"{BIKE_RPM:.1f}" == "198.0" and f"{round(BIKE_RPM, -2):.0f}" == "200"

# ------------------------------------------------------------------------------------------- section 01
ONE_RAD_DEG = 360 / (2 * PI)
assert f"{ONE_RAD_DEG:.1f}" == "57.3" and f"{ONE_RAD_DEG:.2f}" == "57.30"
assert f"{2 * PI:.2f}" == "6.28" and f"{PI / 2:.2f}" == "1.57"

# the still of rot-radian: the start numbers
RAD_R = 1.0                   # the radius in the drawing
RAD_THETA = 1.0               # rad: the arc equals the radius

# ex:rot-convert
CV_DEG, CV_REV = 45.0, 2.5
CV_RAD1 = deg_to_rad(CV_DEG)
CV_RAD2 = rev_to_rad(CV_REV)
assert abs(CV_RAD1 - PI / 4) < 1e-12 and f"{CV_RAD1:.3f}" == "0.785"
assert abs(CV_RAD2 - 5 * PI) < 1e-12 and f"{CV_RAD2:.1f}" == "15.7"
assert f"{CV_DEG / ONE_RAD_DEG:.2f}" == "0.79"                  # the estimate: a little less than 1 rad
assert abs(deg_to_rad(90) - PI / 2) < 1e-12 and abs(deg_to_rad(360) - 2 * PI) < 1e-12

# the wheel: s = r theta
WH_R = BIKE_D / 2
assert f"{WH_R:.3f}" == "0.335"
WH_TURN = WH_R * 2 * PI                                         # one turn: the circumference
assert f"{WH_TURN:.2f}" == "2.10" and f"{PI * BIKE_D:.2f}" == "2.10"
WH_S = WH_R * CV_RAD2                                           # 2.5 turns
assert f"{WH_S:.2f}" == "5.26" and f"{0.335 * 15.7:.2f}" == "5.26"    # with the printed 15.7 too
assert f"{2.5 * WH_TURN:.2f}" == "5.26"

# the door of Chapter 9 opened by a quarter turn, counterclockwise seen from above
DOOR_W = 0.80                 # m
DOOR_R = (0.40, 0.75)         # m from the hinge: the middle, the handle
DOOR_TH = PI / 2
DOOR_S = tuple(r * DOOR_TH for r in DOOR_R)
assert [f"{s:.2f}" for s in DOOR_S] == ["0.63", "1.18"]
assert [f"{r * 1.57:.2f}" for r in DOOR_R] == ["0.63", "1.18"]        # with the printed 1.57
assert f"{DOOR_S[1] / DOOR_S[0]:.2f}" == "1.88" and f"{DOOR_R[1] / DOOR_R[0]:.4f}" == "1.8750"

# ------------------------------------------------------------------------------------------- the checks
CHK_READY = {
    1: f"{2 * PI * 0.30:.2f}",                                 # the circumference of a circle of radius 0.30 m
    2: f"{1200 / (4.0 * 60):.1f}",                             # 1.2 km in 4.0 min, in m/s
    3: f"{(0 - 12) / -3.0:.1f}",                               # 12 m/s to rest at -3.0 m/s^2: t = (v - v0)/a
    4: f"{math.cos(math.radians(60)):.1f}",                    # cos 60 degrees
}
assert CHK_READY == {1: "1.88", 2: "5.0", 3: "4.0", 4: "0.5"}
CHK_ANGLE = {
    1: f"{deg_to_rad(60):.2f}",                                # 60 degrees: pi/3
    2: f"{3.0 * ONE_RAD_DEG:.0f}",                             # 3.0 rad in degrees (171.9)
    3: f"{rev_to_rad(4):.1f}",                                 # 4 turns: 8 pi
    4: f"{0.20 * 2.0:.2f}",                                    # 0.20 m from the axis, 2.0 rad
    5: f"{-PI / 2:.2f}",                                       # a quarter turn clockwise
}
assert CHK_ANGLE == {1: "1.05", 2: "172", 3: "25.1", 4: "0.40", 5: "-1.57"}
assert f"{3.0 * ONE_RAD_DEG:.1f}" == "171.9"


# ------------------------------------------------------------------------------------------- shapes
def unit(a):
    """The unit vector at a degrees."""
    return np.array([math.cos(math.radians(a)), math.sin(math.radians(a))])


def axis_mark(c, p, r):
    """The axis of a turn, seen end on: a small white circle (radius r, units of the drawing) with a dot."""
    c.circle(tuple(p), r, color="ink", width=style.VECTOR, fill="white")
    c.point(tuple(p), r=1.1)


def turn_arrow(c, p, r, a0, a1, color="ink"):
    """A curved arrow round p on the circle of radius r, counterclockwise from a0 to a1 degrees, head at a1."""
    c.arc(tuple(p), r, a0, a1, arrow="->", color=color, width=style.VECTOR)


def wheel(c, p, r, spokes=16, hub=0.06):
    """A bicycle wheel seen from the side: a tyre (two circles), straight spokes from the hub to the rim, and the
    axle end on at the centre p."""
    p = np.asarray(p, float)
    c.circle(tuple(p), r, color="ink", width=style.CURVE)
    c.circle(tuple(p), 0.9 * r, color="ink", width=style.VECTOR)
    for k in range(spokes):
        u = unit(360 * k / spokes + 5)
        c.path([tuple(p + hub * u), tuple(p + 0.9 * r * u)], color="muted", width=style.CTRL)
    c.circle(tuple(p), hub, color="ink", width=style.VECTOR, fill="light")
    axis_mark(c, p, 0.4 * hub)


if __name__ == "__main__":
    print(f"bicycle: {BIKE_V_KMH} km/h, d = {BIKE_D} m: {BIKE_RPM:.2f} turns/min (about 200)")
    print(f"1 rad = {ONE_RAD_DEG:.4f} deg; 2 pi = {2 * PI:.4f}; pi/2 = {PI / 2:.4f}")
    print(f"convert: 45 deg = {CV_RAD1:.4f} rad; 2.5 rev = {CV_RAD2:.4f} rad")
    print(f"wheel r = {WH_R:.3f} m: one turn {WH_TURN:.4f} m; 2.5 turns {WH_S:.4f} m (0.335 x 15.7 = {0.335 * 15.7:.4f})")
    print(f"door: arcs {DOOR_S[0]:.4f} m and {DOOR_S[1]:.4f} m for pi/2; ratio {DOOR_S[1] / DOOR_S[0]:.4f}")
    print("chk ready", CHK_READY, "angle", CHK_ANGLE)
