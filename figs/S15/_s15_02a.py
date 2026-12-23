"""S15, Chapter 2 (Work): the numbers of the text, shared by the figures s15-02-... of index.md and the sections
sec:wrk-force-and-distance to sec:wrk-ramp-lab. It imports nothing from phb, so `python3 _s15_02a.py` prints every
number that the text gives. g is \\const{g}, 9.81 m/s^2. All bodies, pulls, ramps and springs are made-up cases.

PORTER (fig:wrk-opening, fig:wrk-predict, fig:wrk-stairs): a porter carries a bag of 15 kg at a steady speed along a
level platform 40 m long, then up a flight of stairs that rises 6.0 m over a run of 9.0 m. On the flat the hand pushes
up with m g = 147.15 N at 90 degrees to the displacement, so the work is 0. On the stairs the displacement is
sqrt(9^2 + 6^2) = 10.817 m at 56.31 degrees to the upward push, and the work is m g h = 882.9 J.
APPLE (sec:wrk-force-and-distance): an apple of about 100 g has a weight of about 1 N (0.981 N), so to lift it by 1 m
takes about 1 J.
LIFT (ex:wrk-lift, fig:wrk-ex-lift): a bag of 12 kg lifted at a steady speed by 0.80 m: F = 117.72 N, W = 94.176 J.
SLEDGE (ex:wrk-sledge, fig:wrk-sledge-fbd, fig:wrk-sledge-bars): the sledge of ex:fan-sledge (25 kg, rope 120 N at
30 degrees, mu_k = 0.10) pulled 50 m. F_g = 245.25 N, F_N = 185.25 N, F_f = 18.525 N. Works: tension +5196.15 J,
friction -926.25 J, weight 0, normal 0; sum 4269.90 J = F_net d with F_net = 85.398 N.
SLIDE (ex:wrk-slide, fig:wrk-ex-slide): a box of 5.0 kg slides 2.4 m to rest on a floor with mu_k = 0.30:
F_f = 14.715 N, W_f = -35.316 J.
RAMPS (ex:wrk-ramps, fig:wrk-ramps, the still of the moving figure wrk-ramps): the bag of 12 kg pushed at a steady
speed up smooth ramps of height 0.80 m at 15, 30 and 60 degrees, and lifted straight up (90 degrees). The push along
the ramp is m g sin(alpha), the length h / sin(alpha), and the work 94.176 J each time.
SPRING (ex:wrk-spring, fig:wrk-spring, the still of the moving figure wrk-area): k = 200 N/m stretched from its
natural length by 0.10 m: the hand pulls with 20 N at the end, and W = k x^2 / 2 = 1.0 J. The next 0.10 m, to 0.20 m,
takes 4.0 - 1.0 = 3.0 J.
PUSH (ex:wrk-push, fig:wrk-ex-push): a push that grows from 0 to 40 N over the first 0.50 m and then stays at 40 N to
2.00 m: the area is 10 J (triangle) + 60 J (rectangle) = 70 J.
LAB (sec:wrk-ramp-lab, fig:wrk-lab-setup, fig:wrk-lab-plot): simulated readings. A bag of books of 1.80 kg
(weight 17.658 N) and a board with its mark at L = 1.200 m from its lower end. The computer took mu_k = 0.30 for the
bag on the bare board and mu_k = 0.12 on a smooth plastic sheet taped along the board, and a steady pull F = m g (sin(alpha) +
mu_k cos(alpha)) with sin(alpha) = h / L. It added a scatter of about 2 mm to each height and of about 0.15 N to each
scale reading, and rounded the readings to 0.1 N as a luggage scale shows them.
"""

import math

G = 9.81


def cosd(t):
    return math.cos(math.radians(t))


def sind(t):
    return math.sin(math.radians(t))


def work(f, d, t):
    """The work of a constant force f along a straight displacement d, at the angle t (degrees) between them."""
    return f * d * cosd(t)


# PORTER
PORTER_M, PORTER_FLAT, PORTER_RISE, PORTER_RUN = 15.0, 40.0, 6.0, 9.0
PORTER_F = PORTER_M * G
PORTER_D = math.hypot(PORTER_RUN, PORTER_RISE)
PORTER_ANGLE = math.degrees(math.atan2(PORTER_RUN, PORTER_RISE))
PORTER_W_FLAT = work(PORTER_F, PORTER_FLAT, 90.0)
PORTER_W_STAIRS = work(PORTER_F, PORTER_D, PORTER_ANGLE)
assert abs(PORTER_W_FLAT) < 1e-9 and abs(PORTER_W_STAIRS - PORTER_F * PORTER_RISE) < 1e-9

# LIFT
LIFT_M, LIFT_H = 12.0, 0.80
LIFT_F = LIFT_M * G
LIFT_W = LIFT_F * LIFT_H
assert f"{LIFT_W:.1f}" == "94.2"

# SLEDGE (ex:fan-sledge)
SL_M, SL_F, SL_MU, SL_T, SL_D = 25.0, 120.0, 0.10, 30.0, 50.0
SL_FG = SL_M * G
SL_FN = SL_FG - SL_F * sind(SL_T)
SL_FF = SL_MU * SL_FN
SL_W = {"tension": work(SL_F, SL_D, SL_T), "friction": work(SL_FF, SL_D, 180.0),
        "weight": work(SL_FG, SL_D, 90.0), "normal": work(SL_FN, SL_D, 90.0)}
SL_FNET = SL_F * cosd(SL_T) - SL_FF
SL_WSUM = sum(SL_W.values())
assert abs(SL_WSUM - SL_FNET * SL_D) < 1e-9

# SLIDE
SLIDE_M, SLIDE_MU, SLIDE_D = 5.0, 0.30, 2.4
SLIDE_FF = SLIDE_MU * SLIDE_M * G
SLIDE_W = work(SLIDE_FF, SLIDE_D, 180.0)

# RAMPS
RAMP_H = LIFT_H
RAMP_ANGLES = (15.0, 30.0, 60.0, 90.0)


def ramp(a, m=LIFT_M, h=RAMP_H):
    """Push along a smooth ramp at steady speed, the length of the ramp, and the work of the push."""
    push, length = m * G * sind(a), h / sind(a)
    return push, length, push * length


for _a in RAMP_ANGLES:
    assert abs(ramp(_a)[2] - LIFT_W) < 1e-9

# SPRING
SPRING_K, SPRING_X1, SPRING_X2 = 200.0, 0.10, 0.20
SPRING_W1 = 0.5 * SPRING_K * SPRING_X1**2
SPRING_W12 = 0.5 * SPRING_K * SPRING_X2**2 - SPRING_W1
assert abs(SPRING_W1 - 1.0) < 1e-12 and abs(SPRING_W12 - 3.0) < 1e-12

# PUSH
PUSH_F, PUSH_X1, PUSH_X2 = 40.0, 0.50, 2.00
PUSH_W = 0.5 * PUSH_X1 * PUSH_F + (PUSH_X2 - PUSH_X1) * PUSH_F
assert abs(PUSH_W - 70.0) < 1e-12

# LAB (simulated readings)
LAB_M, LAB_L = 1.80, 1.200
LAB_W = LAB_M * G
LAB_MU = {"board": 0.30, "cloth": 0.12}
LAB_LIFT = 17.7  # the scale reading for a slow steady lift, N
LAB_H = (0.200, 0.301, 0.398, 0.502)  # the measured heights of the mark, m
LAB_F = {"board": (8.3, 9.4, 11.0, 12.1), "cloth": (5.1, 6.3, 7.9, 9.4)}  # scale readings up the board, N


def lab_true(h, mu):
    sa = h / LAB_L
    return LAB_W * (sa + mu * math.sqrt(1 - sa * sa))


assert abs(LAB_LIFT - LAB_W) < 0.15
for _k, _row in LAB_F.items():
    for _h, _f in zip(LAB_H, _row, strict=True):
        assert abs(_f - lab_true(_h, LAB_MU[_k])) < 0.35
LAB_WLIFT = tuple(LAB_LIFT * h for h in LAB_H)
LAB_WBOARD = {k: tuple(f * LAB_L for f in row) for k, row in LAB_F.items()}
LAB_EXTRA = {k: tuple(wb - wl for wb, wl in zip(row, LAB_WLIFT, strict=True)) for k, row in LAB_WBOARD.items()}

if __name__ == "__main__":
    print("porter", PORTER_F, PORTER_D, PORTER_ANGLE, PORTER_W_FLAT, PORTER_W_STAIRS)
    print("lift", LIFT_F, LIFT_W)
    print("sledge", SL_FG, SL_FN, SL_FF, SL_W, SL_WSUM, SL_FNET)
    print("slide", SLIDE_FF, SLIDE_W)
    for _a in RAMP_ANGLES:
        print("ramp", _a, ramp(_a))
    print("spring", SPRING_W1, SPRING_W12)
    print("push", PUSH_W)
    print("lab weight", LAB_W, "true", [[round(lab_true(h, mu), 3) for h in LAB_H] for mu in LAB_MU.values()])
    print("lab angles", [round(math.degrees(math.asin(h / LAB_L)), 2) for h in LAB_H])
    print("lab sin", [round(h / LAB_L, 4) for h in LAB_H])
    print("lab wlift", [round(w, 3) for w in LAB_WLIFT])
    for _k in LAB_F:
        print("lab", _k, [round(w, 3) for w in LAB_WBOARD[_k]], [round(w, 3) for w in LAB_EXTRA[_k]],
              "mean extra", sum(LAB_EXTRA[_k]) / 4)
