"""S15, Chapter 3 (Kinetic and potential energy), part 3: the numbers of the problems (exercises.md and
solutions.md) and the paths of the problem figures s15-03-exr-... The numbers need no phb and no numpy, so
`python3 _s15_03c.py` prints every number that the problems and their solutions give. g is \\const{g}, 9.81 m/s^2.
All bodies, springs and buildings are made-up cases, and the foam-ball readings are simulated. Each number below is
computed from unrounded inputs; the asserts pin the rounded values that the text prints.

EVERYDAY (exr:kpe-everyday): K of a tennis ball of 58 g at 50 m/s, a cyclist with her bike (75 kg) at 6.0 m/s and a
lorry of 40 t at 80 km/h; the speed at which the ball would hold the cyclist's energy.
CRATE (exr:kpe-crate): a crate of 40 kg pushed 5.0 m along a level floor with 150 N, mu_k = 0.25; the net work, the
speed, the slide after the push stops, and the work of friction over the whole trip (minus the work of the push).
OVERTAKE (exr:kpe-overtake, fig:kpe-exr-overtake): a car of 1500 kg. 0 to 60 km/h and 80 to 100 km/h need the same
net work, since 100^2 - 80^2 = 60^2; the same work again from 100 km/h gives sqrt(100^2 + 60^2) = 116.6 km/h.
PUSH (exr:kpe-same-push): a steady net force of 2.0 N on carts of 0.25 kg and 1.00 kg. Over the same 0.50 m both get
K = F d = 1.0 J; over the same time (the light cart's 0.354 s) K = F^2 t^2 / (2 m).
HC (exr:kpe-hc-force): the braking distances of the Highway Code (HC_* of _s15_03a.py) for a car of 1500 kg: K at each
speed and the braking force K / d, nearly the same in every row; d from the 20 mph row scaled by (v / v_20)^2.
WET (exr:kpe-wet): a car of 1300 kg at 30 m/s; braking force 9.0 kN dry, 4.5 kN wet.
TOWER (exr:kpe-tower, fig:kpe-exr-tower): a person of 55 kg; car park 3.0 m below the ground floor, a flat 15.0 m
above it, the roof 21.0 m above it; U_g with three levels of zero.
CLIMB (exr:kpe-climb): 60 kg up 20 storeys of 3.0 m; a biscuit of 200 kJ; K of the same person at 6.0 m/s.
SPRING (exr:kpe-spring-energy): a car spring of 30 000 N/m pressed 4.0 cm, a pen spring of 200 N/m pressed 5.0 mm.
DART (exr:kpe-dart): a level toy launcher of 300 N/m and a dart of 12 g.
TRAMP (exr:kpe-trampoline, fig:kpe-exr-trampoline): a person of 50 kg falls from 1.5 m above the bed, which sinks
0.50 m; the bed as a Hooke spring; from 3.0 m the bed would need to store more than she has at a sink of 1.0 m.
WINDOW (exr:kpe-window, fig:kpe-exr-window): a ball of 0.30 kg thrown at 7.0 m/s from a window 6.0 m above the yard,
straight up, level and 30 degrees below the level. The paths of the figure are the parabolas of S15 ch1.
HAND (exr:kpe-hand-throw, fig:kpe-exr-hand): a ball of 0.40 kg pushed up from rest by a hand with a steady 15 N over
0.50 m; then free, no drag.
SWING (exr:kpe-swing, fig:kpe-exr-swing): a child of 30 kg on a swing of 2.5 m pulled back to 40 degrees.
FOAM (exr:kpe-foam, fig:kpe-exr-foam): simulated readings of a soft foam ball of 20 g and radius 4.5 cm, made as the
LAB_* readings of _s15_03b.py (drag b v^2 with b = 0.30 kg/m^3 x pi r^2, scatter 3 mm, seed FOAM_SEED, heights to
1 mm, a mark every 0.050 s, +-5 mm per height), from 2.000 m above the floor.
"""

import math
import random

from _s15_03a import G, HC_BRAKE, HC_MPH, HC_V

KMH = 1 / 3.6


def kin(m, v):
    return 0.5 * m * v * v


def f(x, fmt):
    return format(x, fmt)


# ---- EVERYDAY ----
EV_BALL = kin(0.058, 50.0)
EV_BIKE = kin(75.0, 6.0)
EV_LORRY = kin(40000.0, 80 * KMH)
EV_VBALL = math.sqrt(2 * EV_BIKE / 0.058)
assert f(EV_BALL, ".1f") == "72.5" and f(EV_BIKE, ".0f") == "1350"
assert f(EV_LORRY / 1e6, ".2f") == "9.88" and f(EV_VBALL, ".0f") == "216"

# ---- CRATE ----
CR_M, CR_F, CR_D, CR_MU = 40.0, 150.0, 5.0, 0.25
CR_FN = CR_M * G
CR_FF = CR_MU * CR_FN
CR_WP = CR_F * CR_D
CR_WF = -CR_FF * CR_D
CR_WNET = CR_WP + CR_WF
CR_V = math.sqrt(2 * CR_WNET / CR_M)
CR_SLIDE = CR_WNET / CR_FF
CR_WFALL = -CR_FF * (CR_D + CR_SLIDE)
assert (f(CR_FN, ".1f"), f(CR_FF, ".1f"), f(CR_WP, ".0f"), f(CR_WF, ".1f")) == ("392.4", "98.1", "750", "-490.5")
assert f(CR_WNET, ".1f") == "259.5" and f(CR_V, ".2f") == "3.60" and f(CR_SLIDE, ".2f") == "2.65"
assert abs(CR_WFALL + CR_WP) < 1e-9

# ---- OVERTAKE ----
OV_M = 1500.0
OV_K = {v: kin(OV_M, v * KMH) for v in (60, 80, 100)}
OV_D1 = OV_K[60]
OV_D2 = OV_K[100] - OV_K[80]
OV_V3 = math.sqrt(100**2 + 60**2)
assert abs(OV_D1 - OV_D2) < 1e-6 and f(OV_D1, ".0f") == "208333"
assert (f(OV_K[80], ".0f"), f(OV_K[100], ".0f")) == ("370370", "578704") and f(OV_V3, ".1f") == "116.6"

# the rise of K for the first and the last 20 km/h (part d)
OV_FIRST20 = kin(OV_M, 20 * KMH)
OV_LAST20 = kin(OV_M, 120 * KMH) - OV_K[100]
assert (f(OV_FIRST20 / 1000, ".1f"), f(OV_LAST20 / 1000, ".1f")) == ("23.1", "254.6")

# ---- PUSH ----
PU_F, PU_D, PU_M1, PU_M2 = 2.0, 0.50, 0.25, 1.00
PU_K = PU_F * PU_D
PU_V1, PU_V2 = math.sqrt(2 * PU_K / PU_M1), math.sqrt(2 * PU_K / PU_M2)
PU_T = math.sqrt(2 * PU_D / (PU_F / PU_M1))
PU_D2 = 0.5 * (PU_F / PU_M2) * PU_T**2
PU_K2 = PU_F**2 * PU_T**2 / (2 * PU_M2)
PU_VT2 = PU_F / PU_M2 * PU_T
assert (f(PU_V1, ".3f"), f(PU_V2, ".3f"), f(PU_T, ".3f")) == ("2.828", "1.414", "0.354")
assert abs(PU_K2 - PU_F * PU_D2) < 1e-12 and abs(PU_K2 - kin(PU_M2, PU_VT2)) < 1e-12
assert (f(PU_D2, ".3f"), f(PU_K2, ".2f"), f(PU_VT2, ".3f")) == ("0.125", "0.25", "0.707")

# ---- HC ----
HC_M = 1500.0
HC_K = [kin(HC_M, v) for v in HC_V]
HC_F = [k / d for k, d in zip(HC_K, HC_BRAKE, strict=True)]
HC_V2 = [v * v for v in HC_V]
HC_PRED = [HC_BRAKE[0] * (m / HC_MPH[0]) ** 2 for m in HC_MPH]
assert [f(k / 1000, ".0f") for k in HC_K] == ["60", "135", "240", "375", "540", "734"]
assert [f(x / 1000, ".1f") for x in HC_F] == ["10.0", "9.6", "10.0", "9.9", "9.8", "9.8"]
assert [f(p, ".1f") for p in HC_PRED] == ["6.0", "13.5", "24.0", "37.5", "54.0", "73.5"]
# the 20 mph row could be 5.5 to 6.5 m: the 70 mph prediction then runs from 67.4 to 79.6 m
HC_LOHI = [d * (70 / 20) ** 2 for d in (5.5, 6.5)]
assert [f(x, ".1f") for x in HC_LOHI] == ["67.4", "79.6"]

# with the speeds of the table, rounded to 0.01 m/s, the forces round the same
_vr = [8.94, 13.41, 17.88, 22.35, 26.82, 31.29]
assert [f(kin(HC_M, v) / d / 1000, ".1f") for v, d in zip(_vr, HC_BRAKE)] == ["10.0", "9.6", "10.0", "9.9", "9.8", "9.8"]

# ---- WET ----
WE_M, WE_V, WE_DRY, WE_WET = 1300.0, 30.0, 9000.0, 4500.0
WE_K = kin(WE_M, WE_V)
WE_DD, WE_DW = WE_K / WE_DRY, WE_K / WE_WET
WE_KLEFT = WE_K - WE_WET * WE_DD
WE_VLEFT = math.sqrt(2 * WE_KLEFT / WE_M)
WE_VMAX = math.sqrt(2 * WE_WET * WE_DD / WE_M)
assert (f(WE_K, ".0f"), f(WE_DD, ".0f"), f(WE_DW, ".0f")) == ("585000", "65", "130")
assert f(WE_KLEFT, ".0f") == "292500" and f(WE_VLEFT, ".1f") == "21.2" and f(WE_VLEFT / KMH, ".0f") == "76"
assert abs(WE_VMAX - WE_VLEFT) < 1e-12

# ---- TOWER ----
TW_M = 55.0
TW_H = {"car park": -3.0, "ground": 0.0, "flat": 15.0, "roof": 21.0}
TW_U = {z: (TW_M * G * (TW_H["car park"] - TW_H[z]), TW_M * G * (TW_H["flat"] - TW_H[z]))
        for z in ("ground", "car park", "roof")}
TW_DU = TW_M * G * (TW_H["flat"] - TW_H["car park"])
assert {z: (f(a, ".0f"), f(b, ".0f")) for z, (a, b) in TW_U.items()} == {
    "ground": ("-1619", "8093"), "car park": ("0", "9712"), "roof": ("-12949", "-3237")}
assert f(TW_DU, ".0f") == "9712" and all(abs(b - a - TW_DU) < 1e-9 for a, b in TW_U.values())

# ---- CLIMB ----
CL_M, CL_H = 60.0, 20 * 3.0
CL_DU = CL_M * G * CL_H
CL_N = 200e3 / CL_DU
CL_K = kin(CL_M, 6.0)
assert f(CL_DU, ".0f") == "35316" and f(CL_N, ".1f") == "5.7" and f(CL_K, ".0f") == "1080"
assert f(CL_DU / CL_K, ".0f") == "33"

# ---- SPRING ----
SP_CAR = 0.5 * 30000 * 0.040**2
SP_PEN = 0.5 * 200 * 0.0050**2
SP_XPEN = math.sqrt(2 * SP_CAR / 200)
SP_XCAR = math.sqrt(2 * 54 / 30000)
assert (f(SP_CAR, ".1f"), f(SP_PEN * 1000, ".1f"), f(SP_XPEN, ".2f"), f(SP_XCAR * 100, ".1f")) == (
    "24.0", "2.5", "0.49", "6.0")

# ---- DART ----
DA_K, DA_M = 300.0, 0.012
DA_U4 = kin(DA_M, 4.0)
DA_X4 = math.sqrt(2 * DA_U4 / DA_K)
DA_U3 = 0.5 * DA_K * 0.030**2
DA_V3 = math.sqrt(2 * DA_U3 / DA_M)
DA_F3 = DA_K * 0.030
assert (f(DA_U4, ".3f"), f(DA_X4 * 100, ".2f")) == ("0.096", "2.53")
assert (f(DA_U3, ".3f"), f(DA_V3, ".2f"), f(DA_F3, ".1f")) == ("0.135", "4.74", "9.0")
assert abs(math.sqrt(2 * 0.5 * DA_K * 0.060**2 / DA_M) / DA_V3 - 2) < 1e-12

# ---- TRAMP ----
TR_M, TR_H, TR_X = 50.0, 1.5, 0.50
TR_W = TR_M * G
TR_U = TR_W * (TR_H + TR_X)               # level of zero at the lowest point
TR_K = 2 * TR_U / TR_X**2
TR_FMAX = TR_K * TR_X
TR_VTOUCH = math.sqrt(2 * G * TR_H)
TR_U2 = TR_W * (3.0 + 1.0)                # from 3.0 m, if the bed sank 1.0 m
TR_US2 = 0.5 * TR_K * 1.0**2
# the true sink from 3.0 m: k x^2 / 2 = m g (3.0 + x)
_a, _b, _c = TR_K / 2, -TR_W, -TR_W * 3.0
TR_X2 = (-_b + math.sqrt(_b * _b - 4 * _a * _c)) / (2 * _a)
assert (f(TR_U, ".0f"), f(TR_K, ".0f"), f(TR_FMAX, ".0f"), f(TR_FMAX / TR_W, ".1f")) == ("981", "7848", "3924", "8.0")
assert f(TR_VTOUCH, ".2f") == "5.42" and (f(TR_U2, ".0f"), f(TR_US2, ".0f")) == ("1962", "3924")
assert f(TR_X2, ".2f") == "0.68"

# ---- WINDOW ----
WI_M, WI_V, WI_H = 0.30, 7.0, 6.0
WI_K = kin(WI_M, WI_V)
WI_U = WI_M * G * WI_H
WI_S = WI_K + WI_U
WI_TOP = WI_S / (WI_M * G)
WI_VY = math.sqrt(2 * WI_S / WI_M)
assert (f(WI_K, ".2f"), f(WI_U, ".2f"), f(WI_S, ".2f")) == ("7.35", "17.66", "25.01")
assert f(WI_TOP, ".2f") == "8.50" and f(WI_VY, ".1f") == "12.9"
assert abs(WI_VY - math.sqrt(WI_V**2 + 2 * G * WI_H)) < 1e-12


def wi_path(theta, n=60):
    """The path of the WINDOW ball thrown at theta degrees above the level, from (0, WI_H) to the yard."""
    vx, vy = WI_V * math.cos(math.radians(theta)), WI_V * math.sin(math.radians(theta))
    t_end = (vy + math.sqrt(vy * vy + 2 * G * WI_H)) / G
    return [(vx * t, WI_H + vy * t - 0.5 * G * t * t) for t in (i * t_end / n for i in range(n + 1))]


for _th in (90.0, 0.0, -30.0):
    _x, _y = wi_path(_th)[-1]
    assert abs(_y) < 1e-9
assert abs(max(y for _, y in wi_path(90.0, 2000)) - WI_TOP) < 1e-3

# ---- HAND ----
HA_M, HA_F, HA_D = 0.40, 15.0, 0.50
HA_WH = HA_F * HA_D
HA_WG = -HA_M * G * HA_D
HA_K = HA_WH + HA_WG
HA_V = math.sqrt(2 * HA_K / HA_M)
HA_RISE = HA_K / (HA_M * G)
HA_TOP = HA_D + HA_RISE
assert (f(HA_WH, ".1f"), f(HA_WG, ".3f"), f(HA_K, ".3f"), f(HA_V, ".2f")) == ("7.5", "-1.962", "5.538", "5.26")
assert (f(HA_RISE, ".2f"), f(HA_TOP, ".2f")) == ("1.41", "1.91") and abs(HA_TOP - HA_WH / (HA_M * G)) < 1e-12

# ---- SWING ----
SW_M, SW_L, SW_T = 30.0, 2.5, 40.0
SW_H = SW_L * (1 - math.cos(math.radians(SW_T)))
SW_U = SW_M * G * SW_H
SW_V = math.sqrt(2 * G * SW_H)
SW_H20 = SW_L * (1 - math.cos(math.radians(20.0)))
SW_V20 = math.sqrt(2 * G * (SW_H - SW_H20))
assert (f(SW_H, ".3f"), f(SW_U, ".0f"), f(SW_V, ".2f")) == ("0.585", "172", "3.39")
assert (f(SW_H20, ".3f"), f(SW_V20, ".2f")) == ("0.151", "2.92")

# ---- FOAM (simulated) ----
FO_M, FO_R, FO_Y0, FO_CUSHION = 0.020, 0.045, 2.000, 0.150
FO_DT = 0.050
FO_B = 0.30 * math.pi * FO_R**2
FO_VT = math.sqrt(FO_M * G / FO_B)
FO_SIGMA, FO_SEED = 0.003, 3153


def fo_fallen(t):
    return FO_VT**2 / G * math.log(math.cosh(G * t / FO_VT))


def fo_speed(t):
    return FO_VT * math.tanh(G * t / FO_VT)


_lo, _hi = 0.4, 1.0
for _ in range(60):
    _mid = (_lo + _hi) / 2
    if FO_Y0 - fo_fallen(_mid) > FO_CUSHION + FO_R:
        _lo = _mid
    else:
        _hi = _mid
FO_THIT = _lo
FO_N = int(FO_THIT / FO_DT) + 1             # marks t = 0 .. (N - 1) dt, all in the air
FO_T = tuple(round(i * FO_DT, 10) for i in range(FO_N))
_rng = random.Random(FO_SEED)
FO_Y = tuple(round(FO_Y0 - fo_fallen(t) + _rng.gauss(0.0, FO_SIGMA), 3) for t in FO_T)
FO_TV = FO_T[1:-1]
FO_YV = FO_Y[1:-1]
FO_V = tuple(round((FO_Y[i - 1] - FO_Y[i + 1]) / (2 * FO_DT), 2) for i in range(1, FO_N - 1))  # speed, 0.01 m/s
FO_U0 = FO_M * G * FO_Y0
FO_ROWS = [(t, y, v, round(kin(FO_M, v), 3), round(FO_M * G * y, 3)) for t, y, v in zip(FO_TV, FO_YV, FO_V)]
FO_ROWS = [r + (round(r[3] + r[4], 3),) for r in FO_ROWS]
FO_DY = 0.005
FO_DV = math.sqrt(2) * FO_DY / (2 * FO_DT)
FO_DSUM = [FO_M * v * FO_DV + FO_M * G * FO_DY for _, _, v, *_ in FO_ROWS]
FO_LOSS_HIT = FO_M * G * fo_fallen(FO_THIT) - kin(FO_M, fo_speed(FO_THIT))
assert f(FO_VT, ".1f") == "10.1" and f(FO_U0, ".3f") == "0.392"

# the six rows of the problem, and the sum at 0.55 s with its uncertainty
FO_SHOW = [r for r in FO_ROWS if round(r[0] * 100) % 10 == 5]
assert [(r[1], r[2]) for r in FO_SHOW] == [(1.989, 0.57), (1.889, 1.4), (1.7, 2.45), (1.411, 3.29), (1.037, 4.16),
                                           (0.578, 4.94)]
assert [f(r[5], ".3f") for r in FO_SHOW] == ["0.393", "0.391", "0.394", "0.385", "0.376", "0.357"]
FO_DK_END = FO_M * FO_SHOW[-1][2] * FO_DV
FO_DU_END = FO_M * G * FO_DY
assert (f(FO_DK_END, ".3f"), f(FO_DU_END, ".3f"), f(FO_DK_END + FO_DU_END, ".3f")) == ("0.007", "0.001", "0.008")
FO_BM = FO_B / FO_M                                   # drag constant over mass, per metre
TEN_BM = 0.30 * math.pi * 0.0335**2 / 0.0576          # the tennis ball of the lab
assert f(FO_BM, ".4f") == "0.0954" and f(TEN_BM, ".4f") == "0.0184" and f(FO_BM / TEN_BM, ".1f") == "5.2"


if __name__ == "__main__":
    print(f"everyday: ball {EV_BALL:.4f} J, bike {EV_BIKE:.4f} J, lorry {EV_LORRY:.2f} J, ball speed {EV_VBALL:.4f} m/s")
    print(f"crate: F_N {CR_FN:.3f}, F_f {CR_FF:.4f} N, W_push {CR_WP}, W_f {CR_WF:.4f}, W_net {CR_WNET:.4f} J, "
          f"v {CR_V:.5f} m/s, slide {CR_SLIDE:.5f} m, friction all trip {CR_WFALL:.4f} J")
    print("overtake K (J):", {k: round(v, 3) for k, v in OV_K.items()}, f"rises {OV_D1:.3f} {OV_D2:.3f}, "
          f"next {OV_V3:.4f} km/h")
    print(f"push: K {PU_K} J, v {PU_V1:.5f} {PU_V2:.5f} m/s, t {PU_T:.5f} s, heavy d {PU_D2:.5f} m, "
          f"K {PU_K2:.5f} J, v {PU_VT2:.5f} m/s")
    print("hc v^2:", [round(x, 2) for x in HC_V2], "K (J):", [round(x) for x in HC_K])
    print("hc F (N):", [round(x) for x in HC_F], "pred (m):", [round(x, 2) for x in HC_PRED], "70 mph range:",
          [round(x, 2) for x in HC_LOHI])
    print(f"wet: K {WE_K:.1f} J, dry {WE_DD:.3f} m, wet {WE_DW:.3f} m, K left {WE_KLEFT:.1f} J, v {WE_VLEFT:.4f} m/s "
          f"= {WE_VLEFT / KMH:.3f} km/h")
    print("tower (car park, flat) by zero (J):", {z: (round(a, 2), round(b, 2)) for z, (a, b) in TW_U.items()},
          f"change {TW_DU:.2f}")
    print(f"climb: {CL_DU:.2f} J, biscuits {CL_N:.4f}, K at 6 m/s {CL_K:.1f} J, ratio {CL_DU / CL_K:.3f}")
    print(f"spring: car {SP_CAR:.4f} J, pen {SP_PEN:.6f} J, pen x {SP_XPEN:.5f} m, car x {SP_XCAR:.5f} m")
    print(f"dart: U(4 m/s) {DA_U4:.5f} J, x {DA_X4:.6f} m; at 3 cm U {DA_U3:.5f} J, v {DA_V3:.5f} m/s, F {DA_F3:.3f} N")
    print(f"trampoline: U {TR_U:.3f} J, k {TR_K:.3f} N/m, F {TR_FMAX:.3f} N = {TR_FMAX / TR_W:.4f} weights, "
          f"v touch {TR_VTOUCH:.5f} m/s; from 3 m: has {TR_U2:.2f} J, 1 m needs {TR_US2:.2f} J, true sink {TR_X2:.5f} m")
    print(f"window: K {WI_K:.4f}, U {WI_U:.4f}, sum {WI_S:.4f} J, top {WI_TOP:.5f} m, yard {WI_VY:.5f} m/s")
    print(f"hand: W_hand {HA_WH}, W_g {HA_WG:.4f}, K {HA_K:.4f} J, v {HA_V:.5f} m/s, rise {HA_RISE:.5f}, "
          f"top {HA_TOP:.5f} m")
    print(f"swing: h {SW_H:.5f} m, U {SW_U:.4f} J, v {SW_V:.5f}; h20 {SW_H20:.5f} m, v20 {SW_V20:.5f} m/s")
    print(f"foam: b {FO_B:.6f} kg/m, vt {FO_VT:.4f} m/s, U0 {FO_U0:.5f} J, hits at {FO_THIT:.4f} s, marks {FO_N}, "
          f"loss at hit {FO_LOSS_HIT:.5f} J, dv {FO_DV:.5f}")
    for r, d in zip(FO_ROWS, FO_DSUM, strict=True):
        print("   ", r, f"+-{d:.4f}")
    print(f"overtake: first 20 km/h {OV_FIRST20:.1f} J, 100 to 120 km/h {OV_LAST20:.1f} J")
    print(f"foam at 0.55 s: dK {FO_DK_END:.5f}, dU {FO_DU_END:.5f} J; b/m foam {FO_BM:.5f}, tennis {TEN_BM:.5f} per m")
