"""S15, Chapter 9 (Torque and equilibrium), sections 05 and 06: the numbers of the text, checked, and the shapes of
their figures. Run this file to print the numbers.

The cases (counterclockwise is positive, seen with the wall or the low side on the right):

- fig:trq-ladder, the still of the moving figure trq-ladder: a uniform ladder at 70 degrees to the floor against a
  smooth wall, drawn by itself with its four forces and the axis at the foot. The start numbers of the moving
  version are the plain constants LAD_* below (the angle 70 degrees, a uniform ladder with nobody on it, the length
  3.0 m and the mass 12 kg of ex:trq-ladder, and a floor with mu_s = 0.30, so the ladder stands at the start);
- der:trq-ladder and eq:trq-ladder: mu_s >= 1/(2 tan theta), the least value MU(theta);
- fig:trq-ladder-mu: MU(theta) from 40 to 85 degrees, the point of ex:trq-ladder and the 75 degree rule;
- ex:trq-ladder: L = 3.0 m, m = 12 kg, 70 degrees: F_g, tan 70, F_W and the least mu_s;
- the Predict of the opening: 75 against 55 degrees, a painter at the middle;
- ex:trq-ladder-climber: L = 4.0 m, m = 15 kg, 75 degrees, a person of 75 kg at d = 1.0 m and 3.0 m (checks at
  2.0 m and 4.0 m);
- the 75 degree rule: cos theta = 1/4 (OSHA, a quarter of the length) and tan theta = 4 (one out for four up);
- ex:trq-box-tip (fig:trq-box-tip): a uniform box 0.40 m wide, 1.0 m high, of 20 kg; its tipping angle, the level
  push at its top edge that tips it, and the friction that stops it from sliding first;
- fig:trq-bus-tilt: the tilt test at 28 degrees, wheels 2.0 m apart (a model value), the highest centre of
  gravity; the drawing puts the centre of gravity lower (BUS_HDRAW), so the line of the weight meets the platform
  inside the lower wheels;
- the answers of chk:trq-ladder and chk:trq-stability.
"""

import math

try:
    import numpy as np
    from phb.figlib import style
    from phb.figlib import physics as ph
except ImportError:  # the numbers below need neither
    np = style = ph = None

G = 9.81                      # \const{g}, N/kg


def tand(a):
    return math.tan(math.radians(a))


def MU(theta):
    """The least coefficient of static friction of a uniform ladder at theta degrees on a smooth wall (eq:trq-ladder)."""
    return 1.0 / (2.0 * tand(theta))


def mu_climber(m, M, L, d, theta):
    """The least mu_s with a person of mass M at the distance d along the ladder (ex:trq-ladder-climber)."""
    return (m * L / 2 + M * d) / ((m + M) * L * tand(theta))


# ------------------------------------------------------------------------------------------- section 05
# the still of trq-ladder: the start numbers of the moving version
LAD_THETA = 70.0              # degrees, the angle of the ladder to the floor
LAD_LEN = 3.0                 # m, the length (ex:trq-ladder)
LAD_MASS = 12.0               # kg, the mass of the uniform ladder (ex:trq-ladder)
LAD_MU = 0.30                 # the coefficient of static friction of the floor at the start
LAD_CLIMBER = 0.0             # kg, nobody on the ladder: a uniform ladder
assert LAD_MU >= MU(LAD_THETA)                                    # it stands at the start
LAD_SLIP = math.degrees(math.atan(1 / (2 * LAD_MU)))              # it slips below this angle
assert f"{LAD_SLIP:.1f}" == "59.0"

# ex:trq-ladder
EX_FG = LAD_MASS * G
EX_TAN = tand(LAD_THETA)
EX_FW = EX_FG / (2 * EX_TAN)
assert f"{EX_FG:.1f}" == "117.7" and f"{EX_TAN:.3f}" == "2.747" and f"{EX_FW:.1f}" == "21.4"
assert f"{117.7 / (2 * 2.747):.1f}" == "21.4"                     # with the printed numbers
assert f"{1 / (2 * 2.747):.3f}" == "0.182" and f"{MU(LAD_THETA):.3f}" == "0.182" and f"{MU(70):.2f}" == "0.18"
assert 1 / 6 < MU(70) and abs(MU(70) - 0.17) < 0.02 and 2.5 < EX_TAN < 3   # the estimate
assert MU(89.999) < 1e-4 and MU(0.5) > 50                         # the check: upright, and nearly flat

# the Predict of the opening: a painter at the middle of a uniform ladder
assert (f"{MU(75):.3f}", f"{MU(55):.3f}", f"{MU(55) / MU(75):.1f}") == ("0.134", "0.350", "2.6")

# ex:trq-ladder-climber
CL_L, CL_M, CL_P, CL_TH = 4.0, 15.0, 75.0, 75.0
CL_BOTTOM = (CL_M + CL_P) * CL_L * tand(CL_TH)
assert f"{tand(75):.3f}" == "3.732" and f"{CL_BOTTOM:.0f}" == "1344"
assert [f"{CL_M * CL_L / 2 + CL_P * d:.0f}" for d in (1.0, 3.0)] == ["105", "255"]
CL_MU = {d: mu_climber(CL_M, CL_P, CL_L, d, CL_TH) for d in (1.0, 2.0, 3.0, 4.0)}
assert [f"{CL_MU[d]:.3f}" for d in (1.0, 2.0, 3.0, 4.0)] == ["0.078", "0.134", "0.190", "0.246"]
assert f"{105 / 1344:.3f}" == "0.078" and f"{255 / 1344:.3f}" == "0.190"
assert abs(CL_MU[2.0] - MU(75)) < 1e-12                            # at the middle: the uniform ladder

# the 75 degree rule
RULE_OSHA = math.degrees(math.acos(0.25))                         # a quarter of the length out
RULE_FOUR = math.degrees(math.atan(4.0))                          # one out for every four up
assert f"{RULE_OSHA:.1f}" == "75.5" and f"{RULE_FOUR:.1f}" == "76.0"
assert f"{MU(RULE_OSHA):.2f}" == "0.13"
assert f"{mu_climber(CL_M, CL_P, CL_L, CL_L, RULE_OSHA):.2f}" == "0.24"

# fig:trq-ladder-mu
MU_RANGE = (40.0, 85.0)
assert f"{MU(40):.2f}" == "0.60" and f"{MU(85):.3f}" == "0.044"

# chk:trq-ladder
CHK_LADDER = {
    1: f"{MU(60):.2f}",                                            # 60 degrees
    3: f"{math.degrees(math.atan(1 / (2 * 0.40))):.0f}",           # the smallest angle for mu_s = 0.40
}
assert CHK_LADDER == {1: "0.29", 3: "51"} and f"{1 / (2 * 0.40):.2f}" == "1.25"

# ------------------------------------------------------------------------------------------- section 06
# ex:trq-box-tip
BOX_W, BOX_H, BOX_M = 0.40, 1.0, 20.0
BOX_TAN = (BOX_W / 2) / (BOX_H / 2)
BOX_DEG = math.degrees(math.atan(BOX_TAN))
BOX_FG = BOX_M * G
BOX_F = BOX_FG * (BOX_W / 2) / BOX_H                              # the torques about the edge balance
BOX_MU = BOX_F / BOX_FG
assert f"{BOX_TAN:.2f}" == "0.40" and f"{BOX_DEG:.1f}" == "21.8" and f"{BOX_DEG:.0f}" == "22"
assert f"{BOX_FG:.1f}" == "196.2" and f"{BOX_F:.0f}" == "39" and f"{BOX_F:.1f}" == "39.2"
assert f"{196.2 * 0.20 / 1.0:.0f}" == "39" and f"{BOX_MU:.2f}" == "0.20"
assert f"{math.degrees(math.atan(0.5 / 0.5)):.0f}" == "45" and f"{BOX_FG * 0.5 / 1.0:.0f}" == "98"   # the cube

# fig:trq-bus-tilt
BUS_TILT = 28.0               # degrees, the platform (SI 1981/257, regulation 6)
BUS_TRACK = 2.0               # m, the left and right wheels apart (a model value)
BUS_HMAX = (BUS_TRACK / 2) / tand(BUS_TILT)
assert f"{BUS_HMAX:.1f}" == "1.9"
BUS_HDRAW = 1.5               # m, the centre of gravity in the drawing, below the highest
BUS_WIDE, BUS_TALL = 2.55, 4.4                                     # m, the body of the bus in the drawing
assert BUS_HDRAW < BUS_HMAX
assert BUS_HDRAW * math.sin(math.radians(BUS_TILT)) < BUS_TRACK / 2 * math.cos(math.radians(BUS_TILT))

# chk:trq-stability
CHK_STAB = {
    1: f"{math.degrees(math.atan(0.30 / 0.60)):.0f}",              # a crate 0.60 m wide, 1.2 m high
    3: f"{30 * G * 0.25 / 1.5:.0f}",                               # a cabinet of 30 kg, 0.50 m by 1.5 m
}
assert CHK_STAB == {1: "27", 3: "49"} and f"{30 * G * 0.25 / 1.5:.2f}" == "49.05"


# ------------------------------------------------------------------------------------------- shapes
def turn(p, deg, about=(0.0, 0.0)):
    """The point p turned by deg degrees (counterclockwise) about the point `about`."""
    c, s = math.cos(math.radians(deg)), math.sin(math.radians(deg))
    x, y = p[0] - about[0], p[1] - about[1]
    return (about[0] + c * x - s * y, about[1] + s * x + c * y)


if __name__ == "__main__":
    print(f"start of trq-ladder: theta = {LAD_THETA:.0f} deg, L = {LAD_LEN} m, m = {LAD_MASS:.0f} kg, "
          f"mu_s = {LAD_MU:.2f}, slips below {LAD_SLIP:.1f} deg")
    print(f"ex ladder: F_g = {EX_FG:.2f} N, tan 70 = {EX_TAN:.4f}, F_W = {EX_FW:.2f} N, mu = {MU(70):.4f}")
    print(f"predict: 75 deg {MU(75):.4f}, 55 deg {MU(55):.4f}, ratio {MU(55) / MU(75):.3f}")
    print("climber:", {d: round(v, 4) for d, v in CL_MU.items()}, f"bottom {CL_BOTTOM:.1f} kg m")
    print(f"rule: acos 1/4 = {RULE_OSHA:.3f} deg (mu {MU(RULE_OSHA):.4f}, climber at top "
          f"{mu_climber(CL_M, CL_P, CL_L, CL_L, RULE_OSHA):.4f}); atan 4 = {RULE_FOUR:.3f} deg")
    print(f"box: {BOX_DEG:.3f} deg, F_g = {BOX_FG:.1f} N, F = {BOX_F:.2f} N, mu = {BOX_MU:.3f}")
    print(f"bus: H max = {BUS_HMAX:.4f} m, drawn {BUS_HDRAW} m")
    print("chk ladder", CHK_LADDER, "stability", CHK_STAB)
