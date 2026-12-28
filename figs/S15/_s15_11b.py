"""S15, Chapter 11 (Moment of inertia), sections 03 and 04: the numbers of the text, checked, and the shapes that
the figures of these sections share. Run this file to print the numbers.

The cases (g = 9.81 m/s^2; angles of turn in radians; the slope of a board in degrees, with its sine in degrees):

- ex:moi-pulley (fig:moi-pulley, the still of the moving figure moi-pulley; fig:moi-pulley-a): a mass of 0.20 kg
  hangs from a light string wound on the rim of a solid disc of 1.0 kg and radius 0.10 m, on a fixed axle with no
  friction (PUL_*). These are the start numbers of moi-pulley;
- ex:moi-ball: a solid ball rolls from rest down 0.50 m of height; a block slides down the same height with no
  friction (BALL_*); fig:moi-speed draws the speed at the bottom against I/(m r^2) for this height;
- ex:moi-board: a ring and a solid disc roll from rest down a board 1.5 m long at 10 degrees (BRD_*);
- ex:moi-two-cans: cans of 400 g and 200 g of the same shape (both of thick soup, 0.5) on that board (CAN_*);
- fig:moi-energy-bars and fig:moi-race (the still of the moving figure moi-race): the four bodies of the opening
  on that board (RACE_*). I/(m r^2) is about 0.04 for the full can (a rough value: a thin liquid that does not
  turn, a short run), 0.4 for the ball, about 0.9 for the empty can (its two ends hold about a fifth of its metal,
  and an end is a disc, 0.5) and 1 for the ring. These are the start numbers of moi-race;
- fig:moi-rolling-wheel: a wheel that rolls without slipping, with the velocities of its top, centre and bottom;
- the answers of chk:moi-second-law and chk:moi-rolling.
"""

import math

try:
    import numpy as np
    from phb.figlib import style
    from phb.figlib.style import tint
except ImportError:  # the numbers below need neither
    np = style = tint = None

G = 9.81                      # m/s^2, \const{g}


def sind(a):
    return math.sin(math.radians(a))


def roll_speed(h, k):
    """eq:moi-rolling-speed: the speed after a body rolls from rest down a height h, with k = I/(m r^2)."""
    return math.sqrt(2 * G * h / (1 + k))


def slope_acc(theta, k):
    """eq:moi-slope-a: the acceleration along a board at theta degrees, with k = I/(m r^2)."""
    return G * sind(theta) / (1 + k)


# ------------------------------------------------------------------------------------------- section 03
# the second law for turning: the short case in the text, a net torque of 0.60 N m on I = 0.040 kg m^2
assert f"{0.30 / 0.060:.1f}" == "5.0"
# fig:moi-pulley-a: a wheel with I/R^2 equal to the hanging mass halves g
assert abs(0.20 * G / (0.20 + 0.20) - G / 2) < 1e-12

# ex:moi-pulley and the still of moi-pulley (start numbers)
PUL_M = 0.20                  # kg, the hanging mass
PUL_MW = 1.0                  # kg, the disc
PUL_R = 0.10                  # m
PUL_I = 0.5 * PUL_MW * PUL_R ** 2
PUL_IR2 = PUL_I / PUL_R ** 2  # kg
PUL_A = PUL_M * G / (PUL_M + PUL_IR2)
PUL_T = PUL_M * (G - PUL_A)   # N, the tension
PUL_ALPHA = PUL_A / PUL_R
PUL_W = PUL_M * G             # N, the weight of the hanging mass
PUL_WW = PUL_MW * G           # N, the weight of the disc
PUL_AXLE = PUL_WW + PUL_T     # N, the push of the axle (the disc does not move as a whole)
assert f"{PUL_I:.4f}" == "0.0050" and f"{PUL_IR2:.2f}" == "0.50"
assert f"{PUL_A:.2f}" == "2.80" and f"{PUL_A:.3f}" == "2.803"
assert f"{PUL_T:.2f}" == "1.40" and f"{PUL_T:.3f}" == "1.401"
assert abs(PUL_T - PUL_IR2 * PUL_A) < 1e-12                     # F_T = (I/R^2) a, from the wheel
assert f"{PUL_ALPHA:.0f}" == "28" and f"{PUL_ALPHA:.1f}" == "28.0"
assert f"{PUL_W:.2f}" == "1.96" and f"{PUL_W:.3f}" == "1.962"
assert f"{PUL_AXLE:.1f}" == "11.2" and f"{PUL_WW:.2f}" == "9.81"
assert f"{0.20 * 9.81 / 0.70:.2f}" == "2.80"                     # from the printed inputs
assert f"{0.20 * (9.81 - 2.803):.2f}" == "1.40" and f"{0.50 * 2.803:.2f}" == "1.40"
assert f"{2.803 / 0.10:.0f}" == "28"
assert f"{0.20 * 9.81 / 0.20:.2f}" == "9.81"                     # I -> 0 gives a = g
# the estimate: a is g times 0.2/0.7, about a third of 10
assert 2.5 < 10 * 0.2 / 0.7 < 3.0
# fig:moi-pulley-a: a against I/R^2 for m = 0.20 kg
PUL_CURVE_X = (0.0, 2.0)      # kg
assert f"{PUL_M * G / (PUL_M + 2.0):.2f}" == "0.89"

# ------------------------------------------------------------------------------------------- section 04
# the rolling wheel: top 2v, centre v, bottom 0 (no numbers in the figure)
assert f"{6.0 / 0.30:.0f}" == "20"                                # a check question: 6.0 m/s, r = 0.30 m

# the energy split, 1/2 m v^2 (1 + I/(m r^2)); the share of K_rot is k/(1 + k)
def rot_share(k):
    return k / (1 + k)


assert f"{rot_share(0.4):.3f}" == "0.286" and f"{100 * rot_share(0.4):.0f}" == "29"
assert rot_share(1.0) == 0.5

# ex:moi-ball
BALL_H = 0.50                 # m
BALL_K = 0.4
BALL_V = roll_speed(BALL_H, BALL_K)
BALL_VSLIDE = math.sqrt(2 * G * BALL_H)
assert f"{BALL_V:.2f}" == "2.65" and f"{BALL_V:.3f}" == "2.647"
assert f"{BALL_VSLIDE:.2f}" == "3.13"
assert f"{math.sqrt(2 * 9.81 * 0.50 / 1.4):.2f}" == "2.65"
assert f"{2 * G * BALL_H:.2f}" == "9.81" and f"{2 * G * BALL_H / 1.4:.2f}" == "7.01"
assert f"{BALL_V / BALL_VSLIDE:.3f}" == "0.845" and f"{math.sqrt(1 / 1.4):.3f}" == "0.845"
# the estimate: sqrt(10/1.4) = sqrt(7), a little under 3
assert 2.6 < math.sqrt(7) < 2.7

# ex:moi-board
BRD_L = 1.5                   # m
BRD_TH = 10.0                 # degrees
BRD_S = sind(BRD_TH)
BRD_H = BRD_L * BRD_S
assert f"{BRD_S:.4f}" == "0.1736" and f"{BRD_H:.3f}" == "0.260" and f"{BRD_H:.4f}" == "0.2605"
BRD_A_RING = slope_acc(BRD_TH, 1.0)
BRD_A_DISC = slope_acc(BRD_TH, 0.5)
BRD_T_RING = math.sqrt(2 * BRD_L / BRD_A_RING)
BRD_T_DISC = math.sqrt(2 * BRD_L / BRD_A_DISC)
assert f"{G * BRD_S:.3f}" == "1.703"
assert f"{BRD_A_RING:.3f}" == "0.852" and f"{BRD_A_DISC:.3f}" == "1.136"
assert f"{BRD_T_RING:.2f}" == "1.88" and f"{BRD_T_DISC:.2f}" == "1.63"
assert f"{math.sqrt(2 * 1.5 / 0.852):.2f}" == "1.88" and f"{math.sqrt(2 * 1.5 / 1.136):.2f}" == "1.63"
assert f"{9.81 * 0.1736 / 2:.3f}" == "0.852" and f"{9.81 * 0.1736 / 1.5:.2f}" == "1.14"
assert f"{math.sqrt(2 * 1.5 / 1.135):.2f}" == "1.63"                  # the sine to four places gives 1.135
assert f"{BRD_T_RING / BRD_T_DISC:.3f}" == "1.155" and f"{math.sqrt(2 / 1.5):.3f}" == "1.155"
BRD_V_RING = roll_speed(BRD_H, 1.0)
BRD_V_DISC = roll_speed(BRD_H, 0.5)
assert abs(BRD_V_RING - BRD_A_RING * BRD_T_RING) < 1e-12           # the check: v = a t
assert f"{BRD_V_RING:.2f}" == "1.60" and f"{BRD_V_DISC:.2f}" == "1.85"
assert f"{0.852 * 1.88:.2f}" == "1.60" and f"{1.136 * 1.63:.2f}" == "1.85"
# a block sliding down with no friction (I = 0): a = g sin 10 deg, t = 1.33 s
assert f"{math.sqrt(2 * BRD_L / slope_acc(BRD_TH, 0.0)):.2f}" == "1.33"
# the estimate: g sin 10 deg is about 1.7, half of it about 0.85; 2 x 1.5 / 0.85 is about 3.5, root about 1.9
assert 1.8 < math.sqrt(3.5) < 1.9

# the text of ex:moi-board, from the printed sine 0.1736: a disc 1.135, times, the check of the ring
assert f"{9.81 * 0.1736 / 1.5:.3f}" == "1.135" and f"{math.sqrt(2 * 1.5 / 1.135):.2f}" == "1.63"
assert f"{1.5 * 0.1736:.3f}" == "0.260" and f"{math.sqrt(2 * 9.81 * 0.260 / 2):.2f}" == "1.60"
assert f"{math.sqrt(3 / 0.85):.2f}" == "1.88"                     # the estimate
# K_rot of the disc of ex:moi-pulley at 40 rad/s (the short case in the text)
assert f"{0.5 * PUL_I * 40.0 ** 2:.1f}" == "4.0"

# ex:moi-two-cans: same shape (thick soup, 0.5), 400 g and 200 g, the board of ex:moi-board
CAN_M = (0.400, 0.200)        # kg
CAN_K = 0.5
CAN_V = roll_speed(BRD_H, CAN_K)
CAN_E = tuple(m * G * BRD_H for m in CAN_M)
assert f"{CAN_V:.2f}" == "1.85"                                    # from the full h, 0.2605 m
assert f"{math.sqrt(2 * 9.81 * 0.260 / 1.5):.2f}" == "1.84"          # the text, from the printed h = 0.260 m
assert f"{0.5 * 0.400 * 1.84 ** 2 * 1.5:.2f}" == "1.02"
assert [f"{e:.2f}" for e in CAN_E] == ["1.02", "0.51"]
assert f"{0.400 * 9.81 * 0.260:.2f}" == "1.02" and f"{0.200 * 9.81 * 0.260:.2f}" == "0.51"
assert f"{0.5 * 0.400 * CAN_V ** 2 * 1.5:.2f}" == "1.02"

# fig:moi-energy-bars and fig:moi-race: the four bodies of the opening (start numbers of moi-race)
RACE_NAMES = ("full can", "ball", "empty can", "ring")
RACE_K = (0.04, 0.4, 0.9, 1.0)
assert f"{15 / (15 + 330):.3f}" == "0.043"                        # the rough value of the full can, W1's 02
assert f"{0.8 * 1.0 + 0.2 * 0.5:.1f}" == "0.9"                     # the empty can: wall 4/5, ends 1/5
RACE_TRANS = tuple(1 / (1 + k) for k in RACE_K)                      # share of 1/2 m v^2 in m g h
RACE_ROT = tuple(rot_share(k) for k in RACE_K)                       # share of K_rot
assert [f"{100 * s:.0f}" for s in RACE_ROT] == ["4", "29", "47", "50"]
RACE_T = tuple(math.sqrt(2 * BRD_L / slope_acc(BRD_TH, k)) for k in RACE_K)
assert [f"{t:.2f}" for t in RACE_T] == ["1.35", "1.57", "1.83", "1.88"]
assert f"{math.sqrt(2 * 1.5 * 1.04 / (9.81 * 0.1736)):.2f}" == "1.35"   # the full can, from the printed sine
RACE_TWIN = RACE_T[0]
RACE_D = tuple(0.5 * slope_acc(BRD_TH, k) * RACE_TWIN ** 2 for k in RACE_K)  # m along the board, at the win
assert [f"{d:.2f}" for d in RACE_D] == ["1.50", "1.11", "0.82", "0.78"]
assert all(abs(d - BRD_L * (1 + RACE_K[0]) / (1 + k)) < 1e-12 for d, k in zip(RACE_D, RACE_K))
assert f"{1.5 * 1.04 / 1.4:.2f}" == "1.11" and f"{1.5 * 1.04 / 1.9:.2f}" == "0.82" and f"{1.5 * 1.04 / 2:.2f}" == "0.78"
RACE_V = tuple(roll_speed(BRD_H, k) for k in RACE_K)
assert [f"{v:.2f}" for v in RACE_V] == ["2.22", "1.91", "1.64", "1.60"]
# fig:moi-speed: v against I/(m r^2) for h = 0.50 m
SPD_V = tuple(roll_speed(BALL_H, k) for k in RACE_K)
assert [f"{v:.2f}" for v in SPD_V] == ["3.07", "2.65", "2.27", "2.21"]

# ------------------------------------------------------------------------------------------- the checks
CHK_SL = {
    1: f"{0.60 / 0.040:.0f}",                                   # 0.60 N m on 0.040 kg m^2
    2: f"{0.60 / 0.080:.1f}",                                   # twice the moment of inertia
    3: (f"{0.5 * 2.0 * 0.10 ** 2:.3f}", f"{0.050 / 0.010:.1f}"),  # grinding wheel: I, then alpha
    5: (f"{1.0 * 0.10 ** 2:.3f}", f"{0.20 * G / (0.20 + 1.0):.2f}"),  # a ring in place of the disc
}
assert CHK_SL == {1: "15", 2: "7.5", 3: ("0.010", "5.0"), 5: ("0.010", "1.64")}
CHK_RO = {
    1: (f"{6.0 / 0.30:.0f}", f"{2 * 6.0:.0f}"),                 # 6.0 m/s, r = 0.30 m: omega, top speed
    2: f"{0.5 * 0.020 * 10.0 ** 2:.1f}",                         # K_rot of 0.020 kg m^2 at 10 rad/s
    3: f"{roll_speed(0.50, 2 / 3):.2f}",                         # hollow sphere down 0.50 m
    5: f"{rot_share(1.0):.1f}",                                  # the ring: half
}
assert CHK_RO == {1: ("20", "12"), 2: "1.0", 3: "2.43", 5: "0.5"}


# ------------------------------------------------------------------------------------------- shapes
def unit(a):
    return np.array([math.cos(math.radians(a)), math.sin(math.radians(a))])


def axis_mark(c, p, r):
    """The axis of a turn, seen end on: a small white circle (radius r, units of the drawing) with a dot."""
    c.circle(tuple(p), r, color="ink", width=style.VECTOR, fill="white")
    c.point(tuple(p), r=1.1)


def turn_arrow(c, p, r, a0, a1, ccw=True, color="ink"):
    """A curved arrow round p on the circle of radius r, from a0 to a1 degrees (counterclockwise from a0). ccw
    puts the head at a1, else at a0."""
    c.arc(tuple(p), r, a0, a1, arrow="->" if ccw else "<-", color=color, width=style.VECTOR)


def body(c, kind, p, r):
    """One of the four bodies of the race, seen end on, radius r, drawn as in the opening of the chapter (the
    glyphs of _s15_11a.py, copied here): 'full can' (the wall, and the drink in a light tint of the accent), 'ball'
    (a grey disc with a light spot), 'empty can' (the wall, the rim of the end and the tab, white inside) and 'ring'
    (a roll of tape: a grey band, empty in the middle)."""
    q = np.asarray(p, float)
    if kind == "full can":
        c.circle(tuple(q), r, color=None, fill=tint("accent", 0.75))
        c.circle(tuple(q), r, color="ink", width=style.CURVE)
        c.circle(tuple(q), 0.86 * r, color="ink", width=style.CTRL)
    elif kind == "ball":
        c.circle(tuple(q), r, color=None, fill=tint("muted", 0.55))
        c.circle(tuple(q + (-0.32 * r, 0.32 * r)), 0.28 * r, color=None, fill=tint("muted", 0.85))
        c.circle(tuple(q), r, color="ink", width=style.CURVE)
    elif kind == "empty can":
        c.circle(tuple(q), r, color="ink", width=style.CURVE, fill="white")
        c.circle(tuple(q), 0.86 * r, color="ink", width=style.CTRL)
        c.rounded_rect(q[0] - 0.22 * r, q[1] + 0.2 * r, q[0] + 0.22 * r, q[1] + 0.55 * r, 0.08 * r, color="ink",
                       width=style.CTRL)
    elif kind == "ring":
        k = 0.78
        t = np.radians(np.linspace(0, 360, 97))
        outer = [tuple(q + r * np.array([math.cos(a), math.sin(a)])) for a in t]
        inner = [tuple(q + k * r * np.array([math.cos(a), math.sin(a)])) for a in t[::-1]]
        c.path(outer + inner, color=None, closed=True, fill=tint("muted", 0.55))
        c.circle(tuple(q), r, color="ink", width=style.CURVE)
        c.circle(tuple(q), k * r, color="ink", width=style.VECTOR, fill="white")
    else:
        raise ValueError(kind)


if __name__ == "__main__":
    print(f"pulley: I = {PUL_I:.5f} kg m^2, I/R^2 = {PUL_IR2:.3f} kg, a = {PUL_A:.4f} m/s^2, F_T = {PUL_T:.4f} N, "
          f"alpha = {PUL_ALPHA:.3f} rad/s^2, mg = {PUL_W:.4f} N, axle = {PUL_AXLE:.3f} N")
    print(f"ball: v = {BALL_V:.4f} m/s, slide {BALL_VSLIDE:.4f} m/s, ratio {BALL_V / BALL_VSLIDE:.4f}")
    print(f"board: sin = {BRD_S:.5f}, h = {BRD_H:.5f} m, a ring {BRD_A_RING:.4f}, disc {BRD_A_DISC:.4f} m/s^2; "
          f"t ring {BRD_T_RING:.4f}, disc {BRD_T_DISC:.4f} s; v ring {BRD_V_RING:.4f}, disc {BRD_V_DISC:.4f} m/s")
    print(f"cans: v = {CAN_V:.4f} m/s, m g h = {CAN_E[0]:.4f}, {CAN_E[1]:.4f} J")
    for n, k, tr, ro, t, d, v, s in zip(RACE_NAMES, RACE_K, RACE_TRANS, RACE_ROT, RACE_T, RACE_D, RACE_V, SPD_V):
        print(f"  {n:10} k {k:4.2f} trans {tr:.3f} rot {ro:.3f} t {t:.4f} s d {d:.4f} m v(board) {v:.4f} "
              f"v(0.50 m) {s:.4f}")
    print("checks:", CHK_SL, CHK_RO)
