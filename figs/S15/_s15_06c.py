"""S15, Chapter 6 (Impulse), part W3: the numbers of the end matter, the answers of the check blocks in solutions.md
and every number of the problems in exercises.md (exr:imp-...), with the ten 10 ms means of the crash pulse of
exr:imp-strips (from data/M1/nhtsa-crash-pulse, channel a_right_primary_m_s2, NHTSA test 10146) and the shapes of the
exercise figures. The numbers need no phb and no numpy, so `python3 _s15_06c.py` prints them all. g is \\const{g},
9.81 m/s^2. The masses, speeds, times and forces of the problems are made-up but typical values; each result is worked
from unrounded intermediates, and the asserts hold the printed values. A sign on a line: each problem states its
positive direction.
"""

import csv
import math
import os

G = 9.81
HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(os.path.dirname(os.path.dirname(HERE)), "data", "M1", "nhtsa-crash-pulse", "extract", "pulse.csv")

# ---- check blocks (the answers of W1 and W2, recomputed) ----
assert (25 - 10) / 5.0 == 3.0 and 1200 * 3.0 == 3600                       # chk:imp-ready 2, 3
assert 0.5 * 6.0 * 4.0 == 12 and 6.0 * 2.0 == 12 and 0.5 * 0.50 * 6.0 ** 2 == 9.0   # 4, 5
assert 60 * 5.0 == 300 and f"{0.40 * -10:.1f}" == "-4.0"                    # chk:imp-momentum 1, 2
assert f"{80 * 6.0 / 1200:.2f}" == "0.40" and 12 / 3.0 == 4.0               # 3, 5
assert 50 * 0.20 == 10                                                      # chk:imp-impulse 1
assert f"{0.5 * 600 * 0.010:.1f}" == "3.0" and round(0.5 * 600 * 0.010 / 0.010) == 300   # 3
assert f"{0.20 * 20:.1f}" == "4.0" and f"{0.20 * 10:.1f}" == "2.0"          # 4
assert round(3.0 / 0.010) == 300 and round(3.0 / 0.10) == 30                # 5
CC1 = -10 / 0.080                                                           # chk:imp-crashes 1
assert CC1 == -125 and f"{-CC1 / G:.1f}" == "12.7"
CC2 = 57.09 / 3.6 + 2.465                                                   # 2: 15.86 + 2.5 (W2's numbers)
assert f"{CC2:.2f}" == "18.32"
CC3 = -70 * (57.09 / 3.6) / 0.20                                            # 3
assert f"{CC3:.0f}" == "-5550" and f"{70 * 15.86 / 0.20:.0f}" == "5551"     # from the printed 1110 kg m/s: 5550 N

# ---- exr:imp-rink: north positive ----
SK_M, SK_V = 60.0, 3.0          # a skater, north
PK_M, PK_V = 0.17, -40.0        # a puck, south
ST_M, ST_V = 20.0, -2.0         # a curling stone, south
SK_P, PK_P, ST_P = SK_M * SK_V, PK_M * PK_V, ST_M * ST_V
SK_K, PK_K, ST_K = (0.5 * m * v * v for m, v in ((SK_M, SK_V), (PK_M, PK_V), (ST_M, ST_V)))
assert SK_P == 180 and f"{PK_P:.1f}" == "-6.8" and ST_P == -40
assert SK_K == 270 and f"{PK_K:.0f}" == "136" and ST_K == 40
assert abs(ST_P) > abs(PK_P) and PK_K > ST_K
assert f"{abs(ST_P / PK_P):.1f}" == "5.9" and f"{PK_K / ST_K:.1f}" == "3.4"

# ---- exr:imp-tram: positive the way the tram moves ----
TR_M, TR_V0, TR_V1, TR_T = 40000.0, 15.0, 5.0, 20.0
TR_DP = TR_M * (TR_V1 - TR_V0)
TR_F = TR_DP / TR_T
TR_A = (TR_V1 - TR_V0) / TR_T
TR_P1 = TR_M * TR_V1
TR_TSTOP = (0 - TR_P1) / TR_F
assert TR_DP == -400000 and TR_F == -20000 and TR_A == -0.5 and TR_M * TR_A == TR_F
assert TR_P1 == 200000 and TR_TSTOP == 10

# ---- exr:imp-p-and-k ----
CY_M, CY_V0, CY_V1 = 75.0, 4.0, 8.0
CY = [(CY_M * v, 0.5 * CY_M * v * v) for v in (CY_V0, CY_V1)]
assert CY == [(300, 600), (600, 2400)]
assert all(abs(k - p * p / (2 * CY_M)) < 1e-9 for p, k in CY)               # K = p^2 / (2 m)
KK = 16.0
PK2 = [math.sqrt(2 * m * KK) for m in (0.50, 2.0)]
assert [f"{p:.1f}" for p in PK2] == ["4.0", "8.0"]
assert [f"{p / m:.1f}" for p, m in zip(PK2, (0.50, 2.0))] == ["8.0", "4.0"]

# ---- exr:imp-hose: positive from the hose to the wall ----
HO_Q, HO_V = 0.40, 12.0         # kg of water each second, m/s
HO_F = -HO_Q * HO_V             # the mean force of the wall on the water, stopped
HO_FB = -HO_Q * 2 * HO_V        # sent straight back at the same speed
HO_F2 = -(2 * HO_Q) * (2 * HO_V)  # the same nozzle at twice the speed: twice the mass each second
assert f"{HO_F:.1f}" == "-4.8" and f"{HO_FB:.1f}" == "-9.6" and f"{HO_F2:.1f}" == "-19.2"
_dt = 0.5                       # any time: m = 0.40 kg/s x dt, delta p = -m v, F = delta p / dt
assert abs((-(HO_Q * _dt) * HO_V) / _dt - HO_F) < 1e-12

# ---- exr:imp-golf: positive the way the ball flies ----
GO_M, GO_F, GO_T = 0.046, 6000.0, 0.00050
GO_J = GO_F * GO_T
GO_V = GO_J / GO_M
GO_W = GO_M * G
assert f"{GO_J:.1f}" == "3.0" and f"{GO_V:.1f}" == "65.2" and round(GO_V) == 65
assert f"{GO_W:.2f}" == "0.45" and GO_F / GO_W > 10000

# ---- exr:imp-push (fig:imp-exr-push): a trolley of 12 kg from rest, the push of the hands ----
PU_M, PU_F, PU_T1, PU_T2 = 12.0, 60.0, 0.40, 0.60   # rises 0 to 60 N in 0.40 s, then 60 N for 0.60 s
PU_JTRI = 0.5 * PU_T1 * PU_F
PU_JREC = PU_T2 * PU_F
PU_J = PU_JTRI + PU_JREC
PU_T = PU_T1 + PU_T2
PU_FAVG = PU_J / PU_T
PU_V = PU_J / PU_M
PU_V1 = PU_JTRI / PU_M
PU_PEAK = 2 * PU_J / PU_T                            # a triangle over the same 1.0 s with the same impulse
assert f"{PU_JTRI:.1f}" == "12.0" and f"{PU_JREC:.1f}" == "36.0" and f"{PU_J:.1f}" == "48.0"
assert f"{PU_FAVG:.1f}" == "48.0" and f"{PU_V:.2f}" == "4.00" and f"{PU_V1:.2f}" == "1.00"
assert f"{PU_PEAK:.0f}" == "96"

# ---- exr:imp-drop (fig:imp-exr-drop): up positive ----
DR_M, DR_VI = 0.060, -5.0
DR_VB, DR_TB = 4.0, 0.0050      # the rubber ball: back up at 4.0 m/s, 5.0 ms on the floor
DR_TC = 0.010                   # the clay ball: stops, 10 ms
DR_DPB = DR_M * (DR_VB - DR_VI)
DR_DPC = DR_M * (0 - DR_VI)
DR_FB, DR_FC = DR_DPB / DR_TB, DR_DPC / DR_TC
DR_W = DR_M * G
assert f"{DR_M * DR_VI:.2f}" == "-0.30" and f"{DR_M * DR_VB:.2f}" == "0.24"
assert f"{DR_DPB:.2f}" == "0.54" and f"{DR_DPC:.2f}" == "0.30"
assert f"{DR_FB:.0f}" == "108" and f"{DR_FC:.0f}" == "30"
assert f"{DR_W:.2f}" == "0.59" and f"{DR_FB + DR_W:.1f}" == "108.6" and f"{DR_FC + DR_W:.1f}" == "30.6"
assert f"{100 * DR_W / DR_FB:.1f}" == "0.5" and f"{100 * DR_W / DR_FC:.0f}" == "2"
assert f"{DR_DPB / DR_DPC:.1f}" == "1.8" and f"{DR_FB / DR_FC:.1f}" == "3.6"

# ---- exr:imp-header: positive the way the ball leaves the head ----
HE_M, HE_VI, HE_F, HE_T = 0.43, -12.0, 900.0, 0.012
HE_PI = HE_M * HE_VI
HE_J = HE_F * HE_T
HE_PF = HE_PI + HE_J
HE_VF = HE_PF / HE_M
HE_F2 = 400.0
HE_J2 = HE_F2 * HE_T
HE_PF2 = HE_PI + HE_J2
HE_VF2 = HE_PF2 / HE_M
HE_W = HE_M * G
assert f"{HE_PI:.2f}" == "-5.16" and f"{HE_J:.1f}" == "10.8" and f"{HE_PF:.2f}" == "5.64"
assert f"{HE_VF:.1f}" == "13.1"
assert f"{HE_J2:.1f}" == "4.8" and f"{HE_PF2:.2f}" == "-0.36" and f"{HE_VF2:.2f}" == "-0.84"
assert f"{-HE_PI / HE_T:.0f}" == "430"           # the force that would only stop the ball
assert f"{HE_W:.1f}" == "4.2"

# ---- exr:imp-crumple: forward positive, a steady force, delta t = 2 d / v ----
CR_V = 72 / 3.6
CR_M = 75.0
CR_D = {"zone": 0.60, "stiff": 0.15, "belt": 0.75}
CR_T = {k: 2 * d / CR_V for k, d in CR_D.items()}
CR_P = CR_M * CR_V
CR_F = {k: -CR_P / t for k, t in CR_T.items()}
CR_W = CR_M * G
assert f"{CR_V:.1f}" == "20.0" and f"{CR_P:.0f}" == "1500"
assert [f"{CR_T[k]:.3f}" for k in ("zone", "stiff", "belt")] == ["0.060", "0.015", "0.075"]
assert [round(CR_F[k]) for k in ("zone", "stiff", "belt")] == [-25000, -100000, -20000]
assert f"{CR_W:.2f}" == "735.75"
assert [f"{-CR_F[k] / CR_W:.0f}" for k in ("zone", "stiff", "belt")] == ["34", "136", "27"]

# ---- exr:imp-helmet: up positive, a steady force ----
HM_M, HM_VI, HM_FMAX, HM_VB = 5.0, -6.0, 2500.0, 2.0
HM_DP = HM_M * (0 - HM_VI)
HM_T = HM_DP / HM_FMAX
HM_D = 0.5 * -HM_VI * HM_T
HM_DPB = HM_M * (HM_VB - HM_VI)
HM_FB = HM_DPB / HM_T
HM_W = HM_M * G
assert HM_DP == 30 and f"{HM_T:.3f}" == "0.012" and f"{100 * HM_D:.1f}" == "3.6"
assert HM_DPB == 40 and f"{HM_FB:.0f}" == "3333" and f"{HM_W:.1f}" == "49.1"
assert f"{100 * HM_W / HM_FMAX:.0f}" == "2"

# ---- exr:imp-strips (fig:imp-exr-strips): the crash pulse in strips of 10 ms ----
with open(DATA, newline="", encoding="utf-8") as fh:
    _rows = list(csv.DictReader(fh))
_t = [float(r["t_s"]) for r in _rows]
_a = [float(r["a_right_primary_m_s2"]) for r in _rows]
I0 = _t.index(0.0)
T_MS = [1000 * t for t in _t[I0:I0 + 101]]          # 0 to 100 ms, for the figure
A_MS = _a[I0:I0 + 101]
MEANS_RAW = [sum(_a[I0 + 10 * k:I0 + 10 * k + 10]) / 10 for k in range(10)]   # each reading holds 1 ms
MEANS = [round(m) for m in MEANS_RAW]
assert MEANS == [-32, -162, -169, -143, -271, -301, -370, -274, -112, -8]
ST_V0 = 15.86                                        # the printed impact speed
ST_DV = sum(MEANS) * 0.010
assert sum(MEANS) == -1842 and f"{ST_DV:.2f}" == "-18.42"
assert f"{sum(MEANS_RAW) * 0.010:.2f}" == "-18.40"   # the unrounded means
ST_VS = []
_v = ST_V0
for m in MEANS:
    _v += m * 0.010
    ST_VS.append(_v)
assert [f"{v:.2f}" for v in ST_VS] == ["15.54", "13.92", "12.23", "10.80", "8.09", "5.08", "1.38", "-1.36",
                                       "-2.48", "-2.56"]
assert ST_VS[6] > 0 > ST_VS[7]                       # zero between 0.070 s and 0.080 s (0.074 s in the text)
ST_MID = sum(MEANS[4:7]) / 3
assert f"{ST_MID:.0f}" == "-314" and f"{-ST_MID / G:.1f}" == "32.0"
assert max(abs(m) for m in MEANS) == 370 and 370 < 388.2
assert f"{ST_DV - (-18.32):.2f}" == "-0.10" and f"{100 * 0.10 / 18.32:.1f}" == "0.5"

if __name__ == "__main__":
    print(f"chk crashes: a = {CC1:.0f} m/s^2 = {CC1 / G:.2f} g; |dv| = {CC2:.3f}; F = {CC3:.1f} N")
    print(f"rink: p = {SK_P:.0f}, {PK_P:.2f}, {ST_P:.0f} kg m/s; K = {SK_K:.0f}, {PK_K:.1f}, {ST_K:.0f} J")
    print(f"tram: dp = {TR_DP:.0f} kg m/s, F = {TR_F:.0f} N, a = {TR_A} m/s^2, stop in {TR_TSTOP:.1f} s")
    print(f"p and K: cyclist {CY}; balls of 16 J: p = {PK2[0]:.2f}, {PK2[1]:.2f} kg m/s")
    print(f"hose: F = {HO_F:.2f} N, back {HO_FB:.2f} N, twice the speed {HO_F2:.2f} N")
    print(f"golf: J = {GO_J:.2f} N s, v = {GO_V:.3f} m/s, weight {GO_W:.4f} N")
    print(f"push: J = {PU_JTRI:.1f} + {PU_JREC:.1f} = {PU_J:.1f} N s, F_avg = {PU_FAVG:.1f} N, v = {PU_V:.3f} m/s, "
          f"v(0.40 s) = {PU_V1:.3f} m/s, triangle peak {PU_PEAK:.1f} N")
    print(f"drop: dp = {DR_DPB:.3f}, {DR_DPC:.3f} kg m/s; F_net = {DR_FB:.2f}, {DR_FC:.2f} N; weight {DR_W:.4f} N; "
          f"floor {DR_FB + DR_W:.2f}, {DR_FC + DR_W:.2f} N")
    print(f"header: p_i = {HE_PI:.3f}, J = {HE_J:.2f}, p_f = {HE_PF:.3f}, v_f = {HE_VF:.3f}; 400 N: p_f = "
          f"{HE_PF2:.3f}, v_f = {HE_VF2:.3f}; weight {HE_W:.3f} N")
    print(f"crumple: v = {CR_V:.3f}, p = {CR_P:.1f}; t = {CR_T}; F = {CR_F}; weight {CR_W:.2f} N")
    print(f"helmet: dp = {HM_DP}, t = {HM_T:.4f} s, d = {HM_D:.4f} m, bounce dp = {HM_DPB}, F = {HM_FB:.1f} N, "
          f"weight {HM_W:.2f} N")
    print("strips: means", MEANS, f"(raw {[round(m, 1) for m in MEANS_RAW]})")
    print(f"  dv = {ST_DV:.3f} m/s (raw {sum(MEANS_RAW) * 0.010:.3f}); v: {[round(v, 3) for v in ST_VS]}; "
          f"mid mean {ST_MID:.2f} m/s^2 = {ST_MID / G:.2f} g")
