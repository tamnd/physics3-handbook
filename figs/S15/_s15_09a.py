"""S15, Chapter 9 (Torque and equilibrium), the opening and sections 01 and 02: the numbers of the text, checked,
and the shapes that the figures share. Run this file to print the numbers.

The cases (counterclockwise is positive, seen from the side that each case names):

- fig:trq-opening and fig:trq-predict: a light ladder of 4.0 m leans on a smooth wall, with a painter on it about
  halfway up. The drawing uses a ladder 3.2 units long; no number of the ladder is in the text;
- fig:trq-door, the still of the moving figure trq-door: a door 0.80 m wide seen from above, pushed at right angles
  with 20 N at the handle (0.75 m from the hinge), at the middle (0.40 m) and at the hinge (0 m). These are the
  start numbers of the moving version (DOOR_*);
- ex:trq-spanner (fig:trq-spanner): a push of 40 N at right angles to a spanner, 0.25 m from the axis of the nut;
  then half the length;
- fig:trq-crank: a pedal crank pushed straight down, level and at the bottom;
- ex:trq-spanner-angle (fig:trq-angle, fig:trq-sine): the same push of 40 N at 0.25 m, at 60 degrees to the line from
  the axis, worked with the lever arm and with the part of the force across the line; then 90 and 0 degrees;
- the answers of chk:trq-ready, chk:trq-turning-effect and chk:trq-angle.
"""

import math

try:
    import numpy as np
    from phb.figlib import style
    from phb.figlib import physics as ph
except ImportError:  # the numbers below need neither
    np = style = ph = None

G = 9.81                      # \const{g}, N/kg


def sind(a):
    return math.sin(math.radians(a))


def tau(f, r, theta=90.0):
    """The torque rF sin(theta) (eq:trq-angle); theta = 90 gives F r_perp with r_perp = r (eq:trq-torque)."""
    return r * f * sind(theta)


# ------------------------------------------------------------------------------------------- the opening
LAD_L = 3.2                   # the length of the ladder in the drawing
LAD_ANGLE = 70.0              # the ladder of the opening, degrees above the ground
PRED_STEEP, PRED_SHALLOW = 75.0, 55.0
PAINTER_H = 1.4               # the height of the painter in the drawing (1.75 m next to a ladder of 4.0 m)
assert f"{1.75 / 4.0 * LAD_L:.1f}" == "1.4"

# ------------------------------------------------------------------------------------------- section 01
# the door, seen from above (the still of trq-door): the start numbers
DOOR_F = 20.0                 # N, the push, at right angles to the door
DOOR_W = 0.80                 # m, the width of the door
DOOR_R = (0.75, 0.40, 0.0)    # m, from the hinge: the handle, the middle, the hinge
DOOR_THETA = 90.0             # degrees, the angle of the push to the door
DOOR_TAU = tuple(tau(DOOR_F, r, DOOR_THETA) for r in DOOR_R)
assert [f"{t:.1f}" for t in DOOR_TAU] == ["15.0", "8.0", "0.0"]
assert abs(DOOR_R[1] - DOOR_W / 2) < 1e-12 and DOOR_R[0] < DOOR_W

# ex:trq-spanner: 40 N at right angles, 0.25 m from the axis
SP_F, SP_R = 40.0, 0.25
SP_TAU = tau(SP_F, SP_R)
assert f"{SP_TAU:.0f}" == "10" and f"{SP_TAU:.1f}" == "10.0"
assert f"{tau(SP_F, SP_R / 2):.1f}" == "5.0"                # half the length, half the torque
assert f"{SP_TAU / (SP_R / 2):.0f}" == "80"                  # the push that gives 10 N m at half the length

# the crank of a bicycle: no numbers in the text
CR_R = 0.17                   # m, the crank
CR_UP = 30.0                  # degrees, the crank above the level in panel (a)

# ------------------------------------------------------------------------------------------- section 02
SA_TH = 60.0
S60 = sind(SA_TH)
assert f"{S60:.3f}" == "0.866"
SA_RPERP = SP_R * S60                                        # eq:trq-lever-arm
SA_FPERP = SP_F * S60                                        # the part of the force across the line
assert f"{SA_RPERP:.3f}" == "0.217" and f"{SA_RPERP:.4f}" == "0.2165"
assert f"{SA_FPERP:.1f}" == "34.6" and f"{SA_FPERP:.2f}" == "34.64"
assert f"{SP_F * 0.217:.2f}" == "8.68" and f"{SP_F * 0.217:.1f}" == "8.7"     # way 1, with the printed 0.217
assert f"{34.6 * SP_R:.3f}" == "8.650" and f"{34.6 * SP_R:.1f}" == "8.7"      # way 2, with the printed 34.6
assert f"{tau(SP_F, SP_R, SA_TH):.2f}" == "8.66" and f"{tau(SP_F, SP_R, SA_TH):.1f}" == "8.7"
assert f"{100 * S60:.0f}" == "87"                            # 87 percent of the largest torque
assert f"{tau(SP_F, SP_R, 90):.1f}" == "10.0" and abs(tau(SP_F, SP_R, 0)) < 1e-12
assert abs(tau(SP_F, SP_R, 180)) < 1e-12 and abs(tau(SP_F, SP_R, 120) - tau(SP_F, SP_R, 60)) < 1e-12
assert f"{tau(SP_F, SP_R, 30):.1f}" == "5.0"                 # 30 degrees: half the largest

# ------------------------------------------------------------------------------------------- the checks
CHK_READY = {
    1: f"{70 * G:.1f}",                                      # the weight of a painter of 70 kg
    4: f"{0.50 * sind(30):.2f}",                             # the side opposite 30 degrees, hypotenuse 0.50 m
}
assert CHK_READY == {1: "686.7", 4: "0.25"}
CHK_TURN = {
    1: f"{tau(30, 0.20):.1f}",                               # 30 N at right angles, 0.20 m
    3: f"{12 / 0.30:.0f}",                                   # the force for 12 N m at 0.30 m
    4: f"{-tau(8.0, 0.50):.1f}",                             # clockwise, 8.0 N at 0.50 m
}
assert CHK_TURN == {1: "6.0", 3: "40", 4: "-4.0"}
CHK_ANGLE = {
    1: f"{tau(50, 0.40, 30):.1f}",                           # 50 N, 0.40 m, 30 degrees
    2: f"{0.40 * sind(30):.2f}",                             # its lever arm
    5: f"{tau(20, 0.75, 60):.2f}",                           # a pull of 20 N on a handle 0.75 m out, at 60 degrees
}
assert CHK_ANGLE == {1: "10.0", 2: "0.20", 5: "12.99"} and f"{tau(20, 0.75, 60):.0f}" == "13"
assert abs(sind(150) - sind(30)) < 1e-12 and f"{sind(150):.1f}" == "0.5"


# ------------------------------------------------------------------------------------------- shapes
def axis_mark(c, p, r):
    """The axis of a turn, seen end on: a small white circle (radius r, units of the drawing) with a dot."""
    c.circle(tuple(p), r, color="ink", width=style.VECTOR, fill="white")
    c.point(tuple(p), r=1.1)


def turn_arrow(c, p, r, a0, a1, ccw=True, label=None, pos=None, color="ink"):
    """A curved arrow round p, on the circle of radius r from a0 to a1 degrees (counterclockwise from a0). ccw
    puts the head at a1 (a counterclockwise turn), else at a0 (a clockwise turn). The label sits by the middle."""
    c.arc(tuple(p), r, a0, a1, arrow="->" if ccw else "<-", color=color, width=style.VECTOR)
    if label:
        m = math.radians((a0 + a1) / 2 if a1 >= a0 else (a0 + a1 + 360) / 2)
        q = np.asarray(p, float) + r * np.array([math.cos(m), math.sin(m)])
        c.label(tuple(q), label, pos=math.degrees(m) if pos is None else pos, gap=3)


def unit(a):
    return np.array([math.cos(math.radians(a)), math.sin(math.radians(a))])


def ladder(c, foot, angle, length, wide=0.09, step=0.28):
    """A ladder seen from the side, foot on the ground at `foot`, at `angle` degrees above the ground, leaning to
    the right: two rails and the rungs. Gives back (top, u): the end at the top and the unit vector up the ladder."""
    foot = np.asarray(foot, float)
    u = unit(angle)
    n = np.array([-u[1], u[0]])
    top = foot + length * u
    # the far rail: shifted by `wide` across the ladder, cut by the ground and by the wall (x of the top)
    a = foot + wide * n
    a = a - (a[1] / u[1]) * u
    b = a + ((top[0] - a[0]) / u[0]) * u
    c.path([tuple(a), tuple(b)], color="ink", width=style.CURVE)
    c.path([tuple(foot), tuple(top)], color="ink", width=style.CURVE)
    k = 1
    while k * step < length - 0.1:
        p = foot + k * step * u
        c.path([tuple(p), tuple(p + wide * n)], color="ink", width=style.VECTOR)
        k += 1
    return top, u


def painter(c, feet, h, hands, brush=None):
    """A stick painter of height h, standing with the feet at `feet` (on a rung), facing right. hands are the two
    points that the hands hold; brush, if given, is the hand that holds a brush against the wall."""
    feet = np.asarray(feet, float)
    hip = feet + np.array([0.02 * h, 0.46 * h])
    neck = hip + np.array([0.03 * h, 0.30 * h])
    c.circle(tuple(neck + (0.01 * h, 0.12 * h)), 0.1 * h, color="ink", width=style.VECTOR, fill="white")
    c.path([tuple(neck), tuple(hip)], color="ink", width=style.CURVE)
    for dx in (-0.05 * h, 0.05 * h):
        knee = hip + np.array([0.08 * h + dx / 2, -0.23 * h])
        c.path([tuple(hip), tuple(knee), tuple(feet + (dx, 0.0))], color="ink", width=style.CURVE)
    sh = neck - np.array([0.0, 0.04 * h])
    for q in hands:
        c.path([tuple(sh), tuple(q)], color="ink", width=style.CURVE)
    if brush is not None:
        q = np.asarray(brush, float)
        c.polygon([tuple(q + (-0.02, -0.05)), tuple(q + (0.04, -0.05)), tuple(q + (0.04, 0.05)),
                   tuple(q + (-0.02, 0.05))], fill="light", color="ink", width=style.VECTOR)


def ladder_scene(c, angle, length=LAD_L, h=PAINTER_H, brush=False, at=0.5):
    """A wall at x = 0 (solid on the right), the ground, a ladder leaning on the wall at `angle`, and a painter with
    the feet a fraction `at` of the way up. Gives back (foot, top, feet): the three points where forces act."""
    foot = np.array([-length * math.cos(math.radians(angle)), 0.0])
    top_y = length * math.sin(math.radians(angle))
    ph.wall(c, 0.0, 0.0, top_y + 0.35, side="right")
    ph.ground(c, foot[0] - 0.45, 0.0, 0.0)
    top, u = ladder(c, foot, angle, length)
    feet = foot + at * length * u
    ysh = feet[1] + 0.72 * h
    grip = foot + ((ysh - 0.12 * h) / u[1]) * u
    if brush:
        tip = np.array([-0.04, ysh + 0.12 * h])
        painter(c, feet, h, (grip, tip), brush=tip)
    else:
        grip2 = foot + ((ysh + 0.05 * h) / u[1]) * u
        painter(c, feet, h, (grip, grip2))
    return foot, top, feet


def spanner(c, axis, length, angle=180.0, head=0.032, wide=0.024):
    """A spanner seen from the front: a ring round a nut at `axis` and a handle `length` long (axis to the end) in
    the direction `angle` (degrees). Gives back the end of the handle, where the hand pushes."""
    o = np.asarray(axis, float)
    u = unit(angle)
    n = np.array([-u[1], u[0]])
    end = o + length * u
    s = o + 0.8 * head * u
    pts = [s + 0.5 * wide * n, end + 0.5 * wide * n + 0.012 * u, end - 0.5 * wide * n + 0.012 * u,
           s - 0.5 * wide * n]
    c.polygon([tuple(p) for p in pts], fill="light", color="ink", width=style.VECTOR)
    c.circle(tuple(o), head, color="ink", width=style.VECTOR, fill="light")
    hexa = [tuple(o + 0.62 * head * unit(30 + 60 * k)) for k in range(6)]
    c.polygon(hexa, fill="white", color="ink", width=style.VECTOR)
    return end


if __name__ == "__main__":
    print("door: F = %.0f N, r = %s m, tau = %s N m" % (DOOR_F, DOOR_R, [f"{t:.1f}" for t in DOOR_TAU]))
    print(f"spanner: tau = {SP_F:.0f} N x {SP_R} m = {SP_TAU:.1f} N m; half length {tau(SP_F, SP_R / 2):.1f} N m; "
          f"force for 10 N m at half length {SP_TAU / (SP_R / 2):.0f} N")
    print(f"angle 60: sin = {S60:.4f}; r_perp = {SA_RPERP:.4f} m; F_perp = {SA_FPERP:.3f} N; "
          f"40 x 0.217 = {40 * 0.217:.3f}; 34.6 x 0.25 = {34.6 * 0.25:.3f}; full {tau(SP_F, SP_R, SA_TH):.3f} N m")
    print(f"limits: 90 deg {tau(SP_F, SP_R, 90):.2f}, 0 deg {tau(SP_F, SP_R, 0):.2f}, 180 deg "
          f"{abs(tau(SP_F, SP_R, 180)):.2f} N m; ratio {S60:.3f}")
    print("chk ready", CHK_READY, "turn", CHK_TURN, "angle", CHK_ANGLE)
