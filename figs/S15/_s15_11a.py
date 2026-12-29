"""S15, Chapter 11 (Moment of inertia), the opening and sections 01 and 02: the numbers of the text, checked, and
the shapes that the figures share. Run this file to print the numbers.

The cases:

- fig:moi-opening: four bodies at the top of a board, each in its own lane: a full can of drink, an empty can, a
  solid ball and a ring (a roll of tape). The drawing gives them one radius; the race does not depend on it;
- fig:moi-point: one small body of mass m on a light rod at a distance r from the axis, pushed along its path by
  F. Then a_t = F/m, alpha = a_t/r, tau = F r, so alpha = tau/(m r^2) (no numbers);
- ex:moi-dumbbell (fig:moi-dumbbell, the still of the moving figure moi-dumbbell): two masses of 1.0 kg at the
  ends of a light rod 0.60 m long, about the middle (0.18 kg m^2) and about one end (0.36 kg m^2). The start
  numbers of the moving version are DB_M, DB_L, DB_X (the distance of each mass from the middle) and DB_TAU, a
  fixed torque of 0.10 N m, with the time of a quarter turn from rest, t = sqrt(2 (pi/2) I / tau);
- the tightrope walker (fig:moi-walker), a rough estimate with round values: the walker as 70 kg at about 1.0 m
  above the rope; a pole of 10 kg and 10 m, each half of 5 kg counted at about 3 m from the rope (the rms
  distance of a half rod about its end is 5/sqrt(3) = 2.9 m, if the height of the pole is left out);
- ex:moi-ratio: a solid disc and a thin ring, each of 2.0 kg and radius 0.15 m;
- the full can (fig:moi-cans): a can of about 15 g that holds about 330 g of a thin drink; only the wall turns,
  so I/(m r^2) is about 15/345 = 0.04 (a rough value: a thin liquid, a short run, the ends of the can left out);
- the answers of chk:moi-ready, chk:moi-mass-and-place and chk:moi-shapes.
"""

import math

try:
    import numpy as np
    from phb.figlib import style
    from phb.figlib.tikz import tint   # a TikZ tint of a palette colour, accent!25
except ImportError:  # the numbers below need neither
    np = style = tint = None

PI = math.pi
G = 9.81                      # m/s^2, \const{g}

# ------------------------------------------------------------------------------------------- the table of shapes
# I/(m r^2) for each shape about its axis of symmetry (a rod: I/(m L^2) about the axis across it)
RATIO = {"ring": 1.0, "disc": 0.5, "sphere": 0.4, "hollow sphere": 2 / 3}
ROD_MID, ROD_END = 1 / 12, 1 / 3
assert f"{RATIO['hollow sphere']:.2f}" == "0.67" and ROD_END / ROD_MID == 4.0


def i_point(m, r):
    """eq:moi-point: one small body of mass m at a distance r from the axis."""
    return m * r ** 2


def i_sum(parts):
    """eq:moi-sum: the sum of m r^2 over the parts (m, r)."""
    return sum(i_point(m, r) for m, r in parts)


# ------------------------------------------------------------------------------------------- 01: ex:moi-dumbbell
DB_M = 1.0                    # kg, each mass
DB_L = 0.60                   # m, the rod (light)
DB_X = DB_L / 2               # m, each mass from the middle at the start of the moving figure
DB_MID = i_sum([(DB_M, DB_L / 2), (DB_M, DB_L / 2)])
DB_END = i_sum([(DB_M, 0.0), (DB_M, DB_L)])
assert f"{DB_MID:.2f}" == "0.18" and f"{DB_END:.2f}" == "0.36" and abs(DB_END / DB_MID - 2) < 1e-12
assert f"{2 * 0.3 ** 2:.2f}" == "0.18"                          # the estimate: 0.3^2 is about 0.1, two give 0.2
assert abs(i_point(DB_M, DB_L) / i_point(DB_M, DB_L / 2) - 4) < 1e-12   # twice as far, four times as much

DB_TAU = 0.10                 # N m, the fixed torque of the moving figure


def quarter_turn_time(i, tau=DB_TAU):
    """The time of a quarter turn from rest under a constant torque: pi/2 = alpha t^2 / 2, alpha = tau / I."""
    return math.sqrt(2 * (PI / 2) * i / tau)


DB_T_MID, DB_T_END = quarter_turn_time(DB_MID), quarter_turn_time(DB_END)
assert f"{DB_T_MID:.2f}" == "2.38" and f"{DB_T_END:.2f}" == "3.36"

# ------------------------------------------------------------------------------------------- 01: the walker
WK_M, WK_H = 70.0, 1.0        # kg, m: the walker as one mass about 1.0 m above the rope
POLE_M, POLE_L = 10.0, 10.0   # kg, m
POLE_R = 3.0                  # m: each half counted at about 3 m from the rope
WK_I = i_point(WK_M, WK_H)
POLE_I = i_sum([(POLE_M / 2, POLE_R), (POLE_M / 2, POLE_R)])
assert f"{WK_I:.0f}" == "70" and f"{POLE_I:.0f}" == "90"
assert f"{(POLE_L / 2) / math.sqrt(3):.1f}" == "2.9"           # a half rod about its end: 5 m / sqrt 3
assert f"{ROD_MID * POLE_M * POLE_L ** 2:.0f}" == "83"          # the rod of the table, about its middle
WK_GAIN = (WK_I + POLE_I) / WK_I
assert WK_GAIN > 2 and f"{WK_GAIN:.1f}" == "2.3"                # more than doubles; alpha less than half

# ------------------------------------------------------------------------------------------- 02: ex:moi-ratio
RT_M, RT_R = 2.0, 0.15        # kg, m
RT_RING = RATIO["ring"] * RT_M * RT_R ** 2
RT_DISC = RATIO["disc"] * RT_M * RT_R ** 2
assert f"{RT_RING:.3f}" == "0.045" and f"{RT_DISC:.4f}" == "0.0225"
assert f"{RT_RING / (RT_M * RT_R ** 2):.1f}" == "1.0" and f"{RT_DISC / (RT_M * RT_R ** 2):.1f}" == "0.5"
assert f"{2 * 0.02:.2f}" == "0.04"                              # the estimate: 0.15^2 is about 0.02

# ------------------------------------------------------------------------------------------- 02: the full can
CAN_M, DRINK_M = 15.0, 330.0  # g, rough values
CAN_RATIO = CAN_M / (CAN_M + DRINK_M)
assert f"{CAN_RATIO:.3f}" == "0.043" and f"{CAN_RATIO:.2f}" == "0.04"
assert f"{(CAN_M + DRINK_M) / CAN_M:.0f}" == "23"               # the full can is more than twenty times as heavy

# ------------------------------------------------------------------------------------------- the checks
CHK_READY = {
    1: f"{12 * 0.25:.1f}",                                     # 12 N at right angles, 0.25 m: N m
    "2v": f"{4.0 * 0.30:.1f}",                                 # v = omega r
    "2a": f"{2.0 * 0.30:.2f}",                                 # a_t = alpha r
    "3K": f"{0.50 * G * 0.80:.2f}",                            # K = m g h at the bottom
    "3v": f"{math.sqrt(2 * G * 0.80):.2f}",                    # v = sqrt(2 g h)
    4: f"{6.0 / 2.0:.1f}",                                     # a = F_net / m
    "5a": f"{math.sqrt(0.36):.1f}",                            # x^2 = 0.36
    "5b": f"{math.sqrt(12 / 3):.1f}",                          # 3 x^2 = 12
}
assert CHK_READY == {1: "3.0", "2v": "1.2", "2a": "0.60", "3K": "3.92", "3v": "3.96", 4: "3.0", "5a": "0.6",
                     "5b": "2.0"}
CHK_PLACE = {
    1: f"{i_point(0.20, 0.50):.3f}",                           # 0.20 kg at 0.50 m
    2: f"{i_point(0.20, 1.0) / i_point(0.20, 0.50):.0f}",      # moved to 1.0 m: the factor
    3: f"{i_sum([(2.0, 0.10), (1.0, 0.20), (0.50, 0.0)]):.3f}",
    "4mid": f"{0.090 / DB_MID:.2f}",                           # alpha = tau / I, about the middle
    "4end": f"{0.090 / DB_END:.2f}",                           # about one end
}
assert CHK_PLACE == {1: "0.050", 2: "4", 3: "0.060", "4mid": "0.50", "4end": "0.25"}
CHK_SHAPES = {
    1: f"{RATIO['disc'] * 4.0 * 0.20 ** 2:.3f}",               # a solid disc of 4.0 kg, radius 0.20 m
    2: f"{RATIO['sphere'] * 6.0 * 0.11 ** 2:.3f}",             # a solid ball of 6.0 kg, radius 0.11 m
    "3mid": f"{ROD_MID * 0.50 * 1.2 ** 2:.3f}",                # a rod of 0.50 kg, 1.2 m, about its middle
    "3end": f"{ROD_END * 0.50 * 1.2 ** 2:.2f}",                # about one end
    4: ", ".join(sorted(RATIO, key=RATIO.get, reverse=True)),  # from the largest I to the smallest
    5: f"{(2 ** 2):.0f}",                                      # same mass, twice the radius: the factor
}
assert CHK_SHAPES == {1: "0.080", 2: "0.029", "3mid": "0.060", "3end": "0.24",
                      4: "ring, hollow sphere, disc, sphere", 5: "4"}
assert f"{RATIO['sphere'] * 6.0 * 0.11 ** 2:.4f}" == "0.0290"


# ------------------------------------------------------------------------------------------- shapes
# The four bodies of the race, seen end on, for fig:moi-opening (and for 03 and 04, which may import them). The axis
# mark and unit() are those of Chapter 10 (_s15_10a).
def full_can(c, p, r):
    """A full can of drink seen end on: the wall in ink and the drink inside in a light tint of the accent."""
    c.circle(tuple(p), r, color=None, fill=tint("accent", 0.6))
    c.circle(tuple(p), r, color="ink", width=style.CURVE)
    c.circle(tuple(p), 0.86 * r, color="ink", width=style.CTRL)


def empty_can(c, p, r):
    """An empty can seen end on: the wall, the rim of the end and the tab of the lid, all white inside."""
    c.circle(tuple(p), r, color="ink", width=style.CURVE, fill="white")
    c.circle(tuple(p), 0.86 * r, color="ink", width=style.CTRL)
    q = np.asarray(p, float)
    c.rounded_rect(q[0] - 0.22 * r, q[1] + 0.2 * r, q[0] + 0.22 * r, q[1] + 0.55 * r, 0.08 * r, color="ink",
                   width=style.CTRL)


def solid_ball(c, p, r):
    """A solid ball: a disc in a grey tint with a light spot."""
    q = np.asarray(p, float)
    c.circle(tuple(q), r, color=None, fill=tint("muted", 0.55))
    c.circle(tuple(q + (-0.32 * r, 0.32 * r)), 0.28 * r, color=None, fill=tint("muted", 0.85))
    c.circle(tuple(q), r, color="ink", width=style.CURVE)


def ring(c, p, r, k=0.78):
    """A ring (a roll of tape) seen end on: a band between k r and r in a grey tint, empty in the middle."""
    q = np.asarray(p, float)
    t = np.radians(np.linspace(0, 360, 97))
    outer = [tuple(q + r * np.array([math.cos(a), math.sin(a)])) for a in t]
    inner = [tuple(q + k * r * np.array([math.cos(a), math.sin(a)])) for a in t[::-1]]
    c.path(outer + inner, color=None, closed=True, fill=tint("muted", 0.55))
    c.circle(tuple(q), r, color="ink", width=style.CURVE)
    c.circle(tuple(q), k * r, color="ink", width=style.VECTOR, fill="white")


if __name__ == "__main__":
    print(f"dumbbell: I = {DB_MID:.4f} kg m^2 about the middle, {DB_END:.4f} about one end, ratio {DB_END / DB_MID:.3f}")
    print(f"  quarter turn under {DB_TAU} N m: {DB_T_MID:.3f} s (middle), {DB_T_END:.3f} s (end)")
    print(f"walker: {WK_I:.1f} + pole {POLE_I:.1f} kg m^2 (rod of the table about the middle "
          f"{ROD_MID * POLE_M * POLE_L ** 2:.1f}); gain {WK_GAIN:.3f}")
    print(f"ratio: ring {RT_RING:.4f}, disc {RT_DISC:.4f} kg m^2")
    print(f"full can: {CAN_M:.0f}/{CAN_M + DRINK_M:.0f} = {CAN_RATIO:.4f}")
    print("chk ready", CHK_READY)
    print("chk place", CHK_PLACE)
    print("chk shapes", CHK_SHAPES)
