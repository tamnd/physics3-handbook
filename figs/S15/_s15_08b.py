"""S15, Chapter 8 (Centre of mass), sections 02 and 03: the numbers of the text, checked, and the shapes that the
figures share. Run this file to print the numbers.

The cases:

- ex:cmo-skaters (fig:cmo-skaters): skaters of 55 kg and 45 kg at rest on ice push off each other; the second moves
  off at 1.1 m/s, the positive direction to the right;
- ex:cmo-shell (fig:cmo-firework): a shell launched at 20 m/s at 60 degrees bursts at the top of its path into two
  equal parts; one part stops and falls straight down. Flat ground, no air drag;
- the gymnast of fig:cmo-gymnast: a front somersault in a tuck, launched at 4.0 m/s along and 4.2 m/s up (round
  model values for the drawing, not a measured jump);
- ex:cmo-box (fig:cmo-box): a uniform cabinet 0.40 m wide and 1.20 m tall tipped about one bottom edge;
- the person of fig:cmo-lean, who leans forward as a rigid body about the ankles;
- the model of the Fosbury flop of fig:cmo-flop: a stick body with round shares of the mass, arched over the bar;
- the answers of chk:cmo-motion and chk:cmo-balance.

The body model: five parts of a body seen from the side, each with its share of the mass at its middle (the head at
its centre). The shares are round model values chosen for the drawings, not a table of measured segment masses:
head 0.08, trunk 0.50, the two arms 0.10, the two thighs 0.20, the two shanks 0.12.
"""

import math

try:
    import numpy as np
    from _s15_03a import open_arrow
    from phb.figlib import physics as ph
    from phb.figlib import style
except ImportError:  # the numbers below need none of them
    np = ph = style = open_arrow = None

G = 9.81


def f2(x):
    return f"{x:.2f}"


# ---------------------------------------------------------------------------------------------- section 02
SK_M1, SK_M2 = 55.0, 45.0                          # ex:cmo-skaters
SK_V2 = 1.1                                        # the second skater after the push, m/s
SK_M = SK_M1 + SK_M2
SK_V1 = -SK_M2 * SK_V2 / SK_M1                     # eq:mom-recoil
assert f"{SK_V1:.2f}" == "-0.90" and f"{SK_M:.0f}" == "100"
SK_P2 = SK_M2 * SK_V2
SK_P1 = SK_M1 * SK_V1
assert f"{SK_P2:.1f}" == "49.5" and f"{SK_P1:.1f}" == "-49.5"
assert f"{SK_M1 * -0.90:.1f}" == "-49.5"           # from the printed, rounded v1'
SK_VCM = (SK_P1 + SK_P2) / SK_M                    # eq:cmo-momentum after the push
assert abs(SK_VCM) < 1e-12
SK_X1, SK_X2 = -0.45, 0.55                         # the hips before the push: the centre of mass at x = 0
assert abs(SK_M1 * SK_X1 + SK_M2 * SK_X2) < 1e-12
SK_T = 2.0                                         # the drawing of panel (b), 2.0 s after the push
SK_X1T, SK_X2T = SK_X1 + SK_V1 * SK_T, SK_X2 + SK_V2 * SK_T
assert f"{SK_X1T:.2f}" == "-2.25" and f"{SK_X2T:.2f}" == "2.75"
assert abs(SK_M1 * SK_X1T + SK_M2 * SK_X2T) < 1e-12

SH_V0, SH_DEG = 20.0, 60.0                         # ex:cmo-shell
SH_VX = SH_V0 * math.cos(math.radians(SH_DEG))
SH_VY = SH_V0 * math.sin(math.radians(SH_DEG))
SH_R = SH_V0 ** 2 * math.sin(math.radians(2 * SH_DEG)) / G      # eq:fan-range
SH_H = SH_VY ** 2 / (2 * G)                                       # eq:fan-height
SH_TT = SH_VY / G                                                 # the time to the top
SH_TF = 2 * SH_TT                                                 # eq:fan-flight-time
assert f"{SH_VX:.1f}" == "10.0" and f"{SH_R:.1f}" == "35.3" and f"{SH_H:.1f}" == "15.3"
assert f"{SH_TT:.2f}" == "1.77" and f"{SH_TF:.2f}" == "3.53"
SH_XTOP = SH_R / 2
assert f"{SH_XTOP:.1f}" == "17.7"
SH_X2 = 2 * SH_R - SH_XTOP                         # x_cm = (x1 + x2)/2 = R with x1 = R/2
assert f"{SH_X2:.0f}" == "53" and abs(SH_X2 - 1.5 * SH_R) < 1e-12
assert f"{2 * 35.3 - 17.7:.1f}" == "52.9" and f"{1.5 * 35.3:.0f}" == "53"   # from the printed, rounded R
SH_VB = 2 * SH_VX                                  # the moving part after the burst, by momentum along x
SH_FALL = math.sqrt(2 * SH_H / G)                  # both parts fall from the top with no vertical velocity
assert abs(SH_FALL - SH_TT) < 1e-12
assert abs(SH_XTOP + SH_VB * SH_FALL - SH_X2) < 1e-9   # the same landing point, worked from the motion
assert f"{SH_VB:.0f}" == "20"

GY_VX, GY_VY = 4.0, 4.2                            # the gymnast of fig:cmo-gymnast (model values)
GY_T = 2 * GY_VY / G
GY_R = GY_VX * GY_T


def shell_at(t):
    """The two parts of the shell (or the whole shell before the burst) at the time t after the launch."""
    if t <= SH_TT:
        x, y = SH_VX * t, SH_VY * t - 0.5 * G * t * t
        return (x, y), (x, y)
    tau = t - SH_TT
    y = SH_H - 0.5 * G * tau * tau
    return (SH_XTOP, y), (SH_XTOP + SH_VB * tau, y)


for _t in (2.2, 2.8, 3.3):
    (_xa, _ya), (_xb, _yb) = shell_at(_t)
    _xc, _yc = (_xa + _xb) / 2, (_ya + _yb) / 2
    assert abs(_xc - SH_VX * _t) < 1e-9 and abs(_yc - (SH_VY * _t - 0.5 * G * _t * _t)) < 1e-9

# ---------------------------------------------------------------------------------------------- section 03
BX_W, BX_H = 0.40, 1.20                            # ex:cmo-box
BX_TAN = (BX_W / 2) / (BX_H / 2)
BX_DEG = math.degrees(math.atan(BX_TAN))
assert f"{BX_TAN:.3f}" == "0.333" and f"{BX_DEG:.1f}" == "18.4"
assert f"{math.degrees(math.atan(0.20 / 0.60)):.1f}" == "18.4"
assert math.degrees(math.atan(1.0)) == 45.0        # a cube


# ---------------------------------------------------------------------------------------------- the body model
SHARE = {"head": 0.08, "trunk": 0.50, "arms": 0.10, "thighs": 0.20, "shanks": 0.12}
assert abs(sum(SHARE.values()) - 1.0) < 1e-12
L_TRUNK, L_HEAD, R_HEAD, L_ARM, L_THIGH, L_SHANK = 0.52, 0.15, 0.11, 0.62, 0.44, 0.46


def u(deg):
    return (math.cos(math.radians(deg)), math.sin(math.radians(deg)))


def joints(trunk, arm, thigh, shank):
    """The joints of the body for the directions (degrees) of the trunk (hip to neck), the arms, the thighs and the
    shanks, with the hip at the origin, and the centre of mass of the five parts."""
    def add(p, d, length):
        e = u(d)
        return (p[0] + length * e[0], p[1] + length * e[1])
    hip = (0.0, 0.0)
    neck = add(hip, trunk, L_TRUNK)
    head = add(neck, trunk, L_HEAD)
    hand = add(neck, arm, L_ARM)
    knee = add(hip, thigh, L_THIGH)
    foot = add(knee, shank, L_SHANK)
    mid = lambda p, q: ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
    parts = {"head": head, "trunk": mid(hip, neck), "arms": mid(neck, hand), "thighs": mid(hip, knee),
             "shanks": mid(knee, foot)}
    cm = (sum(SHARE[k] * parts[k][0] for k in SHARE), sum(SHARE[k] * parts[k][1] for k in SHARE))
    return {"hip": hip, "neck": neck, "head": head, "hand": hand, "knee": knee, "foot": foot, "cm": cm,
            "trunk": trunk}


POSE_UP = (90.0, 90.0, -90.0, -90.0)               # straight, the arms above the head
POSE_STAND = (90.0, -80.0, -90.0, -90.0)           # straight, the arms down
POSE_TUCK = (60.0, -45.0, 30.0, -120.0)           # knees to the chest, hands on the shins
FLOP_GAP = 0.15                                    # the bar below the hip joint (half the thickness and a gap)
POSE_FLOP = (-30.0, -80.0, 205.0, 260.0)           # on the back over the bar, moving right, head first

_up = joints(*POSE_UP)
_st = joints(*POSE_STAND)
UP_CM = _up["cm"][1] - _up["foot"][1]              # the centre of mass above the soles, arms up
ST_CM = _st["cm"][1] - _st["foot"][1]              # the same, arms down
assert 0.95 < ST_CM < 1.05 and UP_CM > ST_CM
TOE, HEEL = 0.20, 0.06                             # the foot in front of and behind the ankle
LEAN_TIP = math.degrees(math.asin(TOE / math.hypot(*(_st["cm"][0] - _st["foot"][0], ST_CM))))
LEAN_DEG = (0.0, 7.0, 17.0)                        # the three panels of fig:cmo-lean
assert LEAN_DEG[1] < LEAN_TIP < LEAN_DEG[2]

_fl = joints(*POSE_FLOP)
FLOP_BAR = (0.0, -FLOP_GAP)
FLOP_BELOW = FLOP_BAR[1] - _fl["cm"][1]            # how far the centre of mass is below the bar


def _dist(p, a, b):
    ax, ay, bx, by = a[0], a[1], b[0], b[1]
    t = max(0.0, min(1.0, ((p[0] - ax) * (bx - ax) + (p[1] - ay) * (by - ay)) / ((bx - ax) ** 2 + (by - ay) ** 2)))
    return math.hypot(p[0] - ax - t * (bx - ax), p[1] - ay - t * (by - ay))


for _a, _b in (("hip", "neck"), ("neck", "hand"), ("hip", "knee"), ("knee", "foot")):
    assert _dist(FLOP_BAR, _fl[_a], _fl[_b]) > 0.12          # the body clears the bar with its thickness
assert 0.03 < FLOP_BELOW < 0.10                    # in this model the centre of mass passes below the bar


def place(pose, at, rot=0.0, about="cm"):
    """The joints of a pose turned by rot degrees (counterclockwise) about its centre of mass (about="cm") or its
    foot (about="foot"), which is moved to the point at."""
    j = joints(*pose)
    o = j[about]
    c, s = math.cos(math.radians(rot)), math.sin(math.radians(rot))
    out = {}
    for k, p in j.items():
        if k == "trunk":
            out[k] = p + rot
            continue
        dx, dy = p[0] - o[0], p[1] - o[1]
        out[k] = (at[0] + c * dx - s * dy, at[1] + s * dx + c * dy)
    return out


def draw_body(c, j, color="ink"):
    """A stick body from placed joints: the head, the trunk, the arms and the legs (both of a pair as one line)."""
    e = u(j["trunk"])
    top = (j["head"][0] - R_HEAD * e[0], j["head"][1] - R_HEAD * e[1])
    c.circle(j["head"], R_HEAD, color=color, width=style.VECTOR, fill="white")
    c.path([top, j["neck"], j["hip"], j["knee"], j["foot"]], color=color, width=style.CURVE)
    c.path([j["neck"], j["hand"]], color=color, width=style.CURVE)


def weight(c, p, length=0.45, label="F_g", side="right"):
    """The weight: a solid arrow in the accent straight down from p, the centre of gravity, with its label."""
    tip = (p[0], p[1] - length)
    c.arrow(p, tip, color="accent", width=style.VECTOR)
    if label:
        c.label((p[0], p[1] - 0.6 * length), label, pos=side, gap=4, color="accent")
    return tip


def floor(c, x0, x1, y=0.0):
    """A floor: a thin line with short light strokes below (as the ice of Chapter 7)."""
    c.path([(x0, y), (x1, y)], color="ink", width=0.6)
    x = x0 + 0.05
    while x < x1 - 0.08:
        c.path([(x, y - 0.03), (x + 0.07, y - 0.1)], color="muted", width=0.4)
        x += 0.12


# ---------------------------------------------------------------------------------------------- the checks
CK1_M1, CK1_M2, CK1_V2 = 2.0, 1.0, 0.60            # chk:cmo-motion 1
CK1_V1 = -CK1_M2 * CK1_V2 / CK1_M1
assert f"{CK1_V1:.2f}" == "-0.30"
CK2_V = 3.0 * 2.0 / (3.0 + 1.0)                    # chk:cmo-motion 2
assert f"{CK2_V:.1f}" == "1.5"
CK4_X2 = 2 * 60.0 - 30.0                           # chk:cmo-motion 4
assert CK4_X2 == 90.0
CK5_P, CK5_F = 4.0 * 0.50, 4.0 * 2.0               # chk:cmo-motion 5
assert f"{CK5_P:.1f}" == "2.0" and f"{CK5_F:.1f}" == "8.0"
CHK_MOTION = {1: "v_cm = 0 before and after; v1' = -0.30 m/s", 2: "v_cm = 1.5 m/s before and after",
              3: "false: only the weight acts, so the parabola of the centre of mass is fixed at takeoff",
              4: "90 m", 5: "p_total = 2.0 kg m/s; F_net = 8.0 N"}
CK3_DEG = math.degrees(math.atan(0.50 / 1.00))     # chk:cmo-balance 2
assert f"{CK3_DEG:.1f}" == "26.6"
CHK_BALANCE = {1: "yes: g is the same over the body, so the weights are in proportion to the masses",
               2: "tan(theta) = 0.25/0.50 = 0.50, theta = 26.6 degrees, about 27 degrees",
               3: "a wider base: the vertical line through the centre of gravity must move further to leave it",
               4: "the heavy top drawer: the centre of gravity is higher, so a smaller tilt takes it past the edge",
               5: "the same peak of the centre of mass; she lowers some parts as others pass the bar (an arch)"}


if __name__ == "__main__":
    print(f"skaters: v1' = {SK_V1:.4f} m/s, p1' = {SK_P1:.2f}, p2' = {SK_P2:.2f} kg m/s, v_cm = {SK_VCM:.4f} m/s; "
          f"after {SK_T} s x1 = {SK_X1T:.3f}, x2 = {SK_X2T:.3f} m, "
          f"x_cm = {(SK_M1 * SK_X1T + SK_M2 * SK_X2T) / SK_M:.4f} m")
    print(f"shell: vx = {SH_VX:.4f}, vy = {SH_VY:.4f} m/s, R = {SH_R:.4f} m, H = {SH_H:.4f} m, t_top = {SH_TT:.4f} s, "
          f"T = {SH_TF:.4f} s; x_top = {SH_XTOP:.4f} m, x2 = {SH_X2:.4f} m, v_part = {SH_VB:.2f} m/s")
    print(f"gymnast (model): T = {GY_T:.4f} s, range = {GY_R:.4f} m, height = {GY_VY ** 2 / (2 * G):.4f} m")
    print(f"box: tan = {BX_TAN:.4f}, theta = {BX_DEG:.4f} deg")
    print(f"body: cm above the soles, arms down {ST_CM:.4f} m, arms up {UP_CM:.4f} m; lean tips at {LEAN_TIP:.2f} deg")
    print(f"flop: cm {FLOP_BELOW * 100:.2f} cm below the bar (bar {FLOP_GAP} m below the hip joint)")
    print("chk:cmo-motion", CHK_MOTION)
    print("chk:cmo-balance", CHK_BALANCE)
