"""S15, Chapter 6 (Impulse), the opening and sections 01 and 02: the numbers of the text, checked, and the shapes
that the figures share. Run this file to print the numbers.

The cases:

- the opening (fig:imp-opening): the 2018 Toyota Camry of NHTSA test 10146 (data/M1/nhtsa-crash-pulse), 1719 kg,
  57.09 km/h into a rigid barrier, 4.896 m long, a static crush of 0.518 m;
- ex:imp-car: a car of 1500 kg at 20 m/s;
- ex:imp-signs (fig:imp-line): that car and a car of 1200 kg that moves the other way at 15 m/s;
- ex:imp-truck-bullet (fig:imp-truck-bullet): a loaded truck of 12000 kg at 1.5 m/s and a bullet of 10 g at
  400 m/s (typical values, not measured ones);
- ex:imp-newton: a car of 1200 kg that speeds up from 10 m/s to 25 m/s in 6.0 s;
- ex:imp-racket (fig:imp-racket): a tennis ball of 0.057 kg that comes in at 30 m/s and leaves at 40 m/s the
  other way after 4.0 ms on the strings;
- ex:imp-kick (fig:imp-area): a football of 0.43 kg at rest, kicked with a force that rises in a straight line to
  2000 N and falls back to zero, 8.0 ms in all;
- ex:imp-bounce (fig:imp-bounce): a ball of 0.50 kg that hits a wall at 6.0 m/s and stops, or bounces back at
  4.0 m/s;
- the answers of chk:imp-ready, chk:imp-momentum and chk:imp-impulse.

A sign on a line: the positive direction is stated in each case.
"""

try:
    import numpy as np
    from phb.figlib import style
except ImportError:  # the numbers below need neither
    np = style = None

G = 9.81

# ---------------------------------------------------------------------------------------------- the opening
CAMRY_M = 1719.0           # kg, test.json
CAMRY_KMH = 57.09          # km/h, test.json and the report
CAMRY_L = 4.896            # m, the length of the car
CAMRY_CRUSH = 0.518        # m, the static crush
CAMRY_V = round(CAMRY_KMH / 3.6, 2)
assert f"{CAMRY_V:.2f}" == "15.86"
CAMRY_P = CAMRY_M * CAMRY_V                       # from the printed 15.86 m/s
assert round(CAMRY_P) == 27263 and round(CAMRY_P, -3) == 27000
CRUSH_FRAC = CAMRY_CRUSH / CAMRY_L
assert f"{CRUSH_FRAC:.3f}" == "0.106"            # about a tenth of the length

# ---------------------------------------------------------------------------------------------- section 01
CAR_M, CAR_V = 1500.0, 20.0
CAR_P = CAR_M * CAR_V
assert CAR_P == 30000

CAR2_M, CAR2_V = 1200.0, -15.0                    # positive to the right; this car moves to the left
CAR2_P = CAR2_M * CAR2_V
assert CAR2_P == -18000

TRUCK_M, TRUCK_V = 12000.0, 1.5
BULLET_M, BULLET_V = 0.010, 400.0
TRUCK_P, BULLET_P = TRUCK_M * TRUCK_V, BULLET_M * BULLET_V
assert TRUCK_P == 18000 and f"{BULLET_P:.1f}" == "4.0"
assert round(TRUCK_P / BULLET_P) == 4500
TRUCK_K, BULLET_K = 0.5 * TRUCK_M * TRUCK_V ** 2, 0.5 * BULLET_M * BULLET_V ** 2
assert TRUCK_K == 13500 and round(BULLET_K) == 800

NEW_M, NEW_V0, NEW_V1, NEW_T = 1200.0, 10.0, 25.0, 6.0
NEW_DP = NEW_M * (NEW_V1 - NEW_V0)
NEW_F = NEW_DP / NEW_T
NEW_A = (NEW_V1 - NEW_V0) / NEW_T
assert NEW_DP == 18000 and NEW_F == 3000 and NEW_A == 2.5 and NEW_M * NEW_A == NEW_F

# ---------------------------------------------------------------------------------------------- section 02
BALL_M, BALL_VI, BALL_VF, BALL_T = 0.057, -30.0, 40.0, 0.0040   # positive: the way the ball leaves
BALL_PI, BALL_PF = BALL_M * BALL_VI, BALL_M * BALL_VF
BALL_DP = BALL_PF - BALL_PI
BALL_F = BALL_DP / BALL_T
BALL_W = BALL_M * G
assert f"{BALL_PI:.2f}" == "-1.71" and f"{BALL_PF:.2f}" == "2.28" and f"{BALL_DP:.2f}" == "3.99"
assert f"{BALL_F:.1f}" == "997.5" and round(BALL_F, -2) == 1000
assert f"{BALL_W:.2f}" == "0.56" and BALL_F / BALL_W > 1000
BALL_EST = 0.06 * 70 / 0.004                      # the estimate: 0.06 kg, 70 m/s, 4 ms
assert round(BALL_EST) == 1050

KICK_M, KICK_FMAX, KICK_T = 0.43, 2000.0, 0.0080
KICK_J = 0.5 * KICK_FMAX * KICK_T
KICK_FAVG = KICK_J / KICK_T
KICK_V = KICK_J / KICK_M
assert f"{KICK_J:.1f}" == "8.0" and KICK_FAVG == 1000 and f"{KICK_V:.1f}" == "18.6" and round(KICK_V) == 19

BNC_M, BNC_VI, BNC_VF = 0.50, -6.0, 4.0           # positive: away from the wall
BNC_DP_STOP = BNC_M * (0 - BNC_VI)
BNC_DP_BOUNCE = BNC_M * (BNC_VF - BNC_VI)
BNC_DP_FULL = BNC_M * (6.0 - BNC_VI)              # the limit: back at the same speed
assert BNC_DP_STOP == 3.0 and BNC_DP_BOUNCE == 5.0 and BNC_DP_FULL == 6.0
assert f"{BNC_M * BNC_VI:.1f}" == "-3.0" and f"{BNC_M * BNC_VF:.1f}" == "2.0"

# ---------------------------------------------------------------------------------------------- the checks
CHK_READY = {
    1: -4.0,                                      # m/s, west at 4.0 m/s with east positive
    2: (25 - 10) / 5.0,                           # 3.0 m/s^2
    3: 1200 * 3.0,                                # 3600 N
    4: (0.5 * 6.0 * 4.0, 6.0 * 2.0),              # 12 cm^2 and 12 cm^2
    5: 0.5 * 0.50 * 6.0 ** 2,                     # 9.0 J
}
assert CHK_READY[2] == 3.0 and CHK_READY[3] == 3600 and CHK_READY[4] == (12.0, 12.0) and CHK_READY[5] == 9.0

CHK_MOM = {
    1: 60 * 5.0,                                  # 300 kg m/s
    2: 0.40 * -10,                                # -4.0 kg m/s
    3: 80 * 6.0 / 1200,                           # 0.40 m/s
    4: (0.5, 2.0),                                # the heavy ball has half the speed; the light ball twice the K
    5: 12 / 3.0,                                  # 4.0 N
}
assert CHK_MOM[1] == 300 and f"{CHK_MOM[2]:.1f}" == "-4.0" and f"{CHK_MOM[3]:.2f}" == "0.40" and CHK_MOM[5] == 4.0
_m, _v = 1.0, 1.0                                 # the same p: (m, 2v) against (2m, v)
assert (0.5 * _m * (2 * _v) ** 2) / (0.5 * 2 * _m * _v ** 2) == 2.0

CHK_IMP = {
    1: 50 * 0.20,                                 # 10 N s
    3: (0.5 * 600 * 0.010, 0.5 * 600 * 0.010 / 0.010),   # 3.0 N s and 300 N
    4: (0.20 * (10 - -10), 0.20 * 10),            # 4.0 kg m/s, and 2.0 kg m/s for a stop
    5: (3.0 / 0.010, 3.0 / 0.10),                 # 300 N and 30 N
}
assert CHK_IMP[1] == 10 and f"{CHK_IMP[3][0]:.1f}" == "3.0" and round(CHK_IMP[3][1]) == 300
assert f"{CHK_IMP[4][0]:.1f}" == "4.0" and f"{CHK_IMP[4][1]:.1f}" == "2.0"
assert round(CHK_IMP[5][0]) == 300 and round(CHK_IMP[5][1]) == 30


# ---------------------------------------------------------------------------------------------- shapes
def mom_arrow(c, p, q, color="accent", head=0.15, w=None):
    """A momentum: an arrow from p to q with a hollow head (a white triangle outlined in `color`) and a solid
    shaft, in a second colour beside the open ink arrows of velocity."""
    w = style.CURVE if w is None else w
    p, q = np.asarray(p, float), np.asarray(q, float)
    d = q - p
    u = d / np.hypot(*d)
    n = np.array([-u[1], u[0]])
    b = q - head * u
    c.path([tuple(p), tuple(b)], color=color, width=w)
    tri = [b + 0.45 * head * n, q, b - 0.45 * head * n]
    c.path([tuple(x) for x in tri], color=color, width=style.VECTOR, closed=True, fill="white")


# The side of a car in units of its length, facing right, the front at 0 and the rear at -1 (as car() of
# _s15_03a.py). The front part, from HOOD to 0, is the crumple zone of the drawing.
_BODY = [(-1.0, 0.1), (0.0, 0.1), (0.0, 0.25), (-0.08, 0.3), (-0.3, 0.33), (-0.42, 0.5), (-0.78, 0.5),
         (-0.9, 0.33), (-1.0, 0.3)]
_WIN = [(-0.45, 0.35), (-0.58, 0.46), (-0.76, 0.46), (-0.84, 0.35)]
HOOD = -0.3


def crash_car(c, rear, y, s=1.0, crush=0.0, zone="accent!30", facing=1, ghost=False):
    """A car seen from the side, s units long when whole, its rear at x = rear and its wheels on the line y, facing
    right (facing=1) or left (facing=-1). crush (a fraction of the length) shortens the front part, which then has
    a folded outline; zone is the fill of the front part (None: no fill). ghost=True adds the dashed outline of the
    whole front. Gives back the x of the front."""
    k = (-HOOD - crush) / -HOOD

    def X(a):
        if a >= HOOD:
            a = HOOD + (a - HOOD) * k
        return rear + facing * s * (a + 1.0)

    def P(a, b):
        return (X(a), y + s * b)

    front = X(0.0)
    if crush > 0:
        n = 6
        hood = [(-crush - (i / n) * (-HOOD - crush), 0.25 + (0.33 - 0.25) * i / n + (0.022 if i % 2 else -0.012))
                for i in range(1, n)]
        face = [(-crush, 0.1), (-crush - 0.015, 0.15), (-crush + 0.005, 0.2), (-crush - 0.01, 0.25)]
        body = [(-1.0, 0.1)] + face + hood + _BODY[4:]
        zpts = [(HOOD, 0.1)] + face + hood + [(HOOD, 0.33)]
        pts = [(rear + facing * s * (a + 1.0), y + s * b) for a, b in body]
        zp = [(rear + facing * s * (a + 1.0), y + s * b) for a, b in zpts]
    else:
        pts = [P(a, b) for a, b in _BODY]
        zp = [P(a, b) for a, b in [(HOOD, 0.1), (0.0, 0.1), (0.0, 0.25), (-0.08, 0.3), (HOOD, 0.33)]]
    if zone:
        c.path(zp, color=None, closed=True, fill=zone)
    c.path(pts, color="ink", width=style.VECTOR, closed=True)
    c.path([P(a, b) for a, b in _WIN], color="ink", width=style.CTRL, closed=True, fill="muted!20")
    for wx in (-0.78, -0.22 - 0.6 * crush):       # a crushed front pushes its wheel back
        c.circle(P(wx, 0.1), s * 0.1, color="ink", width=style.VECTOR, fill="white")
    if ghost:
        g = [(HOOD, 0.33), (-0.08, 0.3), (0.0, 0.25), (0.0, 0.1), (-crush, 0.1)]
        c.path([(rear + facing * s * (a + 1.0), y + s * b) for a, b in g], color="muted", width=style.CTRL,
               dash="dashed")
    return front


def truck(c, front, y, s=1.0, fill="white"):
    """A truck seen from the side, facing right, its front at x = front and its wheels on the line y, s units
    long: a cab and a box."""
    def P(a, b):
        return (front + s * a, y + s * b)
    box = [(-1.0, 0.07), (-0.27, 0.07), (-0.27, 0.42), (-1.0, 0.42)]
    cab = [(-0.25, 0.07), (0.0, 0.07), (0.0, 0.17), (-0.04, 0.27), (-0.1, 0.3), (-0.25, 0.3)]
    c.path([P(a, b) for a, b in box], color="ink", width=style.VECTOR, closed=True, fill=fill)
    c.path([P(a, b) for a, b in cab], color="ink", width=style.VECTOR, closed=True, fill=fill)
    c.path([P(a, b) for a, b in [(-0.06, 0.2), (-0.1, 0.27), (-0.18, 0.27), (-0.18, 0.2)]], color="ink",
           width=style.CTRL, closed=True, fill="muted!20")
    for wx in (-0.88, -0.74, -0.15):
        c.circle(P(wx, 0.065), s * 0.065, color="ink", width=style.VECTOR, fill="white")


def bullet(c, tip, y, s=0.3, fill="muted!40"):
    """A bullet pointing right, its tip at x = tip and its axis on the line y, s units long."""
    pts = [(tip - s, y - 0.17 * s), (tip - 0.45 * s, y - 0.17 * s), (tip - 0.15 * s, y - 0.1 * s), (tip, y),
           (tip - 0.15 * s, y + 0.1 * s), (tip - 0.45 * s, y + 0.17 * s), (tip - s, y + 0.17 * s)]
    c.path(pts, color="ink", width=style.VECTOR, closed=True, fill=fill)


def racket(c, x, y, h=1.0, squash=0.0):
    """A tennis racket seen edge on: its strings a vertical line at x, the head h high and centred at height y,
    the frame a thin arc on the left and the handle going down. squash bends the strings to the left by that many
    units at the middle (a ball pressed into them)."""
    t = np.linspace(-1.0, 1.0, 41)
    frame = [(x - 0.06 * h * np.sqrt(max(0.0, 1 - u * u)) - 0.03 * h, y + 0.5 * h * u) for u in t]
    c.path(frame, color="ink", width=style.CURVE)
    strings = [(x - squash * (1 - u * u) ** 2, y + 0.5 * h * u) for u in t]
    c.path(strings, color="ink", width=style.CTRL)
    c.path([(x - 0.03 * h, y - 0.5 * h), (x - 0.05 * h, y - 0.85 * h)], color="ink", width=2.2)


def positive(c, p, length=0.6, words="positive"):
    """The positive direction on a line: a thin arrow to the right from p, with the word above it."""
    p = np.asarray(p, float)
    c.path([tuple(p), tuple(p + (length, 0.0))], color="ink", width=style.AXIS, arrow="->")
    c.text(tuple(p + (length / 2, 0.0)), words, pos="above", gap=3)


if __name__ == "__main__":
    print(f"Camry: v = {CAMRY_KMH} km/h = {CAMRY_V:.2f} m/s, p = {CAMRY_P:.0f} kg m/s, crush/length = {CRUSH_FRAC:.3f}")
    print(f"car: p = {CAR_P:.0f} kg m/s; second car p = {CAR2_P:.0f} kg m/s")
    print(f"truck p = {TRUCK_P:.0f}, bullet p = {BULLET_P:.1f} kg m/s, ratio {TRUCK_P / BULLET_P:.0f}; "
          f"K truck {TRUCK_K:.0f} J, K bullet {BULLET_K:.0f} J")
    print(f"Newton: dp = {NEW_DP:.0f} kg m/s, F = {NEW_F:.0f} N, a = {NEW_A} m/s^2, ma = {NEW_M * NEW_A:.0f} N")
    print(f"racket: p_i = {BALL_PI:.2f}, p_f = {BALL_PF:.2f}, dp = {BALL_DP:.2f} kg m/s, F = {BALL_F:.1f} N, "
          f"weight {BALL_W:.3f} N, ratio {BALL_F / BALL_W:.0f}, estimate {BALL_EST:.0f} N")
    print(f"kick: J = {KICK_J:.1f} N s, F_avg = {KICK_FAVG:.0f} N, v = {KICK_V:.2f} m/s")
    print(f"bounce: dp stop = {BNC_DP_STOP:.1f}, bounce = {BNC_DP_BOUNCE:.1f}, full = {BNC_DP_FULL:.1f} kg m/s")
    print("chk ready", CHK_READY)
    print("chk momentum", CHK_MOM)
    print("chk impulse", CHK_IMP)
