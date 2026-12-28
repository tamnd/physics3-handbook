"""S15, Chapter 7 (Conservation of momentum), the end matter (W3, W8): the answers of the check blocks of sections 03
to 08 in solutions.md, recomputed, every number of the problems of sections 03 to 08 in exercises.md (exr:mom-...),
and the shapes of the exercise figures. The numbers need no phb and no numpy, so `python3 _s15_07c.py` prints them
all. g is \\const{g}, 9.81 m/s^2. The masses, speeds, heights and times of the problems are made-up but typical
values; the click times of exr:mom-clicks and the Tracker marks of exr:mom-tracker are simulated readings. Each
result is worked from unrounded intermediates, and the asserts hold the printed values. Each problem states its
positive direction (or its axes).
"""

import math

try:
    import numpy as np
    from phb.figlib import style
except ImportError:  # the numbers below need neither
    np = style = None

G = 9.81


def cosd(a):
    return math.cos(math.radians(a))


def sind(a):
    return math.sin(math.radians(a))


def kin(m, v):
    return 0.5 * m * v ** 2


def elastic(m1, m2, v1):
    """eq:mom-elastic-1 and eq:mom-elastic-2: the velocities after an elastic collision, body 2 at rest."""
    return (m1 - m2) / (m1 + m2) * v1, 2 * m1 / (m1 + m2) * v1


# ================================================================================ check blocks (W2, W4, W5)
# chk:mom-elastic
_u = elastic(1.0, 1.0, 2.0)
assert _u == (0.0, 2.0)
_u = elastic(3.0, 1.0, 2.0)
assert _u == (1.0, 3.0)
assert 3.0 * 2.0 == 6.0 and 3.0 * 1.0 + 1.0 * 3.0 == 6.0
assert kin(3.0, 2.0) == 6.0 and kin(3.0, 1.0) == 1.5 and kin(1.0, 3.0) == 4.5
_u = elastic(0.0027, 7.0, 5.0)                   # typical masses, only to show the limit m1 << m2
assert f"{_u[0]:.2f}" == "-5.00" and _u[1] < 0.01
# chk:mom-restitution
assert f"{4.0 / 5.0:.2f}" == "0.80" and f"{(0.40 - 0.10) / 0.60:.2f}" == "0.50"
assert f"{math.sqrt(1.28 / 2.0):.2f}" == "0.80" and f"{0.60 / 0.80:.2f}" == "0.75"
assert f"{G * 0.80 ** 2 / 8:.3f}" == "0.785" and f"{G * 0.80 ** 2 / 8:.2f}" == "0.78"
# chk:mom-recoil
assert f"{-0.010 * 400 / 4.0:.1f}" == "-1.0"
assert f"{-60 * 1.0 / 40:.1f}" == "-1.5" and kin(60, 1.0) == 30 and kin(40, 1.5) == 45
assert f"{-0.20 * 30 / 0.30:.0f}" == "-20"
D_PT = 579.4 * 6144.8 * cosd(14.05)              # kg m/s, the momentum of DART along the track (_s15_07d.py)
D_VOL = math.pi / 6 * 177.0 * 174.0 * 116.0      # m^3
D_M1500 = 1500 * D_VOL
D_DV1500 = D_PT / (D_M1500 + 579.4) * 1000       # mm/s
assert f"{D_PT:.3g}" == "3.45e+06" and f"{D_M1500:.2g}" == "2.8e+09"
assert f"{D_DV1500:.2f}" == "1.23" and f"{2.70 / D_DV1500:.1f}" == "2.2"
assert f"{3.45e6 / 2.8e9 * 1000:.2f}" == "1.23"  # from the printed, rounded inputs
# chk:mom-two-dimensions
assert f"{0.50 * 4.0 * cosd(30):.1f}" == "1.7" and f"{0.50 * 4.0 * sind(30):.1f}" == "1.0"
assert (3.0 - 1.0, -1.0 - 0.50) == (2.0, -1.5) and 90 - 40 == 50
assert f"{3.0 * cosd(60):.1f}" == "1.5" and f"{3.0 * cosd(30):.1f}" == "2.6"
assert abs((3.0 * cosd(60)) ** 2 + (3.0 * cosd(30)) ** 2 - 9.0) < 1e-12
assert f"{(3.0 * cosd(60)) ** 2:.2f}" == "2.25" and f"{(3.0 * cosd(30)) ** 2:.2f}" == "6.75"
assert cosd(70) > 0
# chk:mom-cars-lab
assert f"{0.960 / 30 * 1000:.0f}" == "32"
assert f"{0.20 * 10 / 30:.3f}" == "0.067"        # ten frames at 30 per second: friction of the bouncy run
assert f"{0.175 - 0.172:.3f}" == "0.003" and 0.006 + 0.010 == 0.016
DT20 = 20 / 240
assert f"{math.sqrt(2) * 0.001 / DT20:.3f}" == "0.017" and f"{0.25 * DT20:.3f}" == "0.021"
_e = [0.86, 0.85, 0.83, 0.86, 0.85]
assert f"{sum(_e):.2f}" == "4.25" and f"{sum(_e) / 5:.2f}" == "0.85" and f"{(max(_e) - min(_e)) / 2:.3f}" == "0.015"
assert f"{0.960 * 30 / 240:.3f}" == "0.120"

# ================================================================================ problems
# ---- exr:mom-magnet-carts (03): right positive, cart A 0.40 kg at 0.75 m/s on cart B 0.60 kg at rest, elastic
MC_MA, MC_MB, MC_V = 0.40, 0.60, 0.75
MC_UA, MC_UB = elastic(MC_MA, MC_MB, MC_V)
MC_P, MC_PP = MC_MA * MC_V, MC_MA * MC_UA + MC_MB * MC_UB
MC_K = kin(MC_MA, MC_V)
MC_KA, MC_KB = kin(MC_MA, MC_UA), kin(MC_MB, MC_UB)
assert f"{MC_UA:.2f}" == "-0.15" and f"{MC_UB:.2f}" == "0.60"
assert f"{MC_P:.2f}" == "0.30" and f"{MC_PP:.2f}" == "0.30" and f"{MC_MA * MC_UA:.3f}" == "-0.060"
assert f"{MC_MB * MC_UB:.2f}" == "0.36"
assert f"{MC_K:.4f}" == "0.1125" and f"{MC_KA:.4f}" == "0.0045" and f"{MC_KB:.3f}" == "0.108"
assert abs(MC_KA + MC_KB - MC_K) < 1e-12
assert f"{MC_UB - MC_UA:.2f}" == "0.75" and f"{MC_KB / MC_K:.2f}" == "0.96"

# ---- exr:mom-golf-club (03): the direction of the swing positive; head 0.20 kg at 40 m/s, ball 0.046 kg at rest
GC_MH, GC_MB, GC_V = 0.20, 0.046, 40.0
GC_UH, GC_UB = elastic(GC_MH, GC_MB, GC_V)
assert f"{GC_UH:.0f}" == "25" and f"{GC_UH:.1f}" == "25.0" and f"{GC_UB:.0f}" == "65" and f"{GC_UB:.1f}" == "65.0"
assert f"{GC_MH * GC_V:.1f}" == "8.0" and abs(GC_MH * GC_UH + GC_MB * GC_UB - 8.0) < 1e-12
assert 2 * GC_V == 80
GC_UB2 = elastic(2 * GC_MH, GC_MB, GC_V)[1]      # a head twice as heavy
assert f"{GC_UB2:.0f}" == "72" and f"{GC_UB2:.1f}" == "71.7" and f"{GC_UB2 / GC_UB - 1:.2f}" == "0.10"
assert f"{2 * GC_MH / (GC_MH + GC_MB):.3f}" == "1.626" and f"{2 * 0.40 / 0.446:.3f}" == "1.794"

# ---- exr:mom-basketball (04): up positive; dropped from 1.80 m, rises to 1.20 m, no air
BB_H0, BB_H1 = 1.80, 1.20
BB_V = math.sqrt(2 * G * BB_H0)
BB_U = math.sqrt(2 * G * BB_H1)
BB_E = BB_U / BB_V
assert f"{BB_V:.2f}" == "5.94" and f"{BB_U:.2f}" == "4.85"
assert f"{BB_E:.2f}" == "0.82" and abs(BB_E - math.sqrt(BB_H1 / BB_H0)) < 1e-12
assert f"{4.85 / 5.94:.2f}" == "0.82"           # from the printed speeds
BB_H2 = BB_E ** 2 * BB_H1
assert f"{BB_H2:.2f}" == "0.80" and f"{BB_E ** 2:.2f}" == "0.67"

# ---- exr:mom-clicks (04): simulated click times of a golf ball on a stone floor, no air
CL_T = [0.000, 0.660, 1.195, 1.627, 1.977]       # s, the clicks of the bounces
CL_D = [b - a for a, b in zip(CL_T, CL_T[1:])]
CL_R = [b / a for a, b in zip(CL_D, CL_D[1:])]
assert [f"{d:.3f}" for d in CL_D] == ["0.660", "0.535", "0.432", "0.350"]
assert [f"{r:.3f}" for r in CL_R] == ["0.811", "0.807", "0.810"]
CL_E = sum(CL_R) / 3
CL_HALF = (max(CL_R) - min(CL_R)) / 2
assert f"{CL_E:.3f}" == "0.809" and f"{CL_HALF:.3f}" == "0.002"
assert f"{(0.811 + 0.807 + 0.810) / 3:.3f}" == "0.809"
CL_H1 = G * CL_D[0] ** 2 / 8
assert f"{CL_H1:.3f}" == "0.534" and f"{CL_H1:.2f}" == "0.53"
CL_H0 = CL_H1 / CL_E ** 2
assert f"{CL_H0:.2f}" == "0.82" and f"{0.534 / 0.809 ** 2:.2f}" == "0.82"
CL_H4 = G * CL_D[3] ** 2 / 8
assert f"{CL_H4:.3f}" == "0.150" and f"{CL_H4 / CL_H1:.3f}" == "0.281" and f"{CL_E ** 6:.3f}" == "0.281"

# ---- exr:mom-e-squared (04): e = 0.80, dropped from 2.0 m; bounces until it rises less than 0.50 m
ES_E, ES_H0, ES_LIM = 0.80, 2.0, 0.50
ES_H = [ES_H0 * ES_E ** (2 * n) for n in range(1, 6)]
assert [f"{h:.3f}" for h in ES_H[:4]] == ["1.280", "0.819", "0.524", "0.336"]
ES_N = next(n for n, h in enumerate(ES_H, 1) if h < ES_LIM)
assert ES_N == 4 and f"{0.64 ** 3:.3f}" == "0.262" and f"{0.64 ** 4:.3f}" == "0.168"
assert 0.5 ** 2 == 0.25

# ---- exr:mom-boat-jump (05): positive toward the jetty; boat 120 kg, person 60 kg jumps at 3.0 m/s
BJ_MB, BJ_MP, BJ_V = 120.0, 60.0, 3.0
BJ_UB = -BJ_MP * BJ_V / BJ_MB                    # eq:mom-recoil
assert BJ_UB == -1.5 and kin(BJ_MP, BJ_V) == 270 and kin(BJ_MB, BJ_UB) == 135 and 270 + 135 == 405
BJ_V0 = 0.50                                     # the boat and the person drift toward the jetty first
BJ_P0 = (BJ_MB + BJ_MP) * BJ_V0
BJ_UB2 = (BJ_P0 - BJ_MP * BJ_V) / BJ_MB
assert BJ_P0 == 90 and BJ_MP * BJ_V == 180 and BJ_UB2 == -0.75

# ---- exr:mom-stage (05): positive along the motion; probe 2000 kg and stage 1000 kg at 3000 m/s, probe 3001.0
ST_MP, ST_MS, ST_V, ST_UP = 2000.0, 1000.0, 3000.0, 3001.0
ST_P = (ST_MP + ST_MS) * ST_V
ST_US = (ST_P - ST_MP * ST_UP) / ST_MS
assert ST_P == 9.0e6 and ST_US == 2998.0
assert ST_MP * (ST_UP - ST_V) == 2000 and ST_MS * (ST_US - ST_V) == -2000
ST_K = kin(ST_MP, ST_UP - ST_V) + kin(ST_MS, ST_US - ST_V)   # seen from a craft that moves on at 3000 m/s
assert ST_K == 3000 and kin(ST_MP, 1.0) == 1000 and kin(ST_MS, 2.0) == 2000
_dk = kin(ST_MP, ST_UP) + kin(ST_MS, ST_US) - kin(ST_MP + ST_MS, ST_V)
assert abs(_dk - ST_K) < 1e-3                    # the same gain of kinetic energy, seen from the start frame

# ---- exr:mom-crossroads (06): x east, y north; car A 1200 kg east, car B 1600 kg north, lock, 9.0 m/s at 35 deg
CR_MA, CR_MB, CR_V, CR_TH = 1200.0, 1600.0, 9.0, 35.0
CR_M = CR_MA + CR_MB
CR_PX, CR_PY = CR_M * CR_V * cosd(CR_TH), CR_M * CR_V * sind(CR_TH)
CR_VA, CR_VB = CR_PX / CR_MA, CR_PY / CR_MB
assert f"{CR_M * CR_V:.0f}" == "25200"
assert f"{CR_PX:.0f}" == "20643" and f"{CR_PY:.0f}" == "14454"
assert f"{CR_PX:.3g}" == "2.06e+04" and f"{CR_PY:.3g}" == "1.45e+04"
assert f"{CR_VA:.1f}" == "17.2" and f"{CR_VB:.2f}" == "9.03" and f"{CR_VB:.1f}" == "9.0"
assert f"{CR_VA * 3.6:.0f}" == "62" and f"{CR_VB * 3.6:.0f}" == "33"
CR_K = kin(CR_MA, CR_VA) + kin(CR_MB, CR_VB)
CR_KP = kin(CR_M, CR_V)
assert f"{kin(CR_MA, CR_VA) / 1000:.0f}" == "178" and f"{kin(CR_MB, CR_VB) / 1000:.0f}" == "65"
assert f"{CR_K / 1000:.0f}" == "243" and f"{CR_KP / 1000:.0f}" == "113" and f"{(CR_K - CR_KP) / 1000:.0f}" == "129"
assert f"{(CR_K - CR_KP) / CR_K:.2f}" == "0.53"

# ---- exr:mom-tracker (08): right positive; simulated Tracker marks of a bouncy run, frames 10 apart at 240 fps
TK_M1, TK_M2 = 0.150, 0.120
TK_MARKS = {1: (300, 336, 348, 356), 2: (380, 380, 386, 420)}   # mm, frames 108, 118, 124, 134
TK_DT = 10 / 240
TK_V1 = (TK_MARKS[1][1] - TK_MARKS[1][0]) / 1000 / TK_DT
TK_U1 = (TK_MARKS[1][3] - TK_MARKS[1][2]) / 1000 / TK_DT
TK_U2 = (TK_MARKS[2][3] - TK_MARKS[2][2]) / 1000 / TK_DT
TK_DV = math.sqrt(2) * 0.001 / TK_DT
assert f"{TK_DT:.5f}" == "0.04167" and f"{TK_DV:.3f}" == "0.034"
assert f"{TK_V1:.3f}" == "0.864" and f"{TK_U1:.3f}" == "0.192" and f"{TK_U2:.3f}" == "0.816"
TK_P = TK_M1 * TK_V1
TK_PP = TK_M1 * TK_U1 + TK_M2 * TK_U2
TK_DP, TK_DPP = TK_M1 * 0.034, (TK_M1 + TK_M2) * 0.034
assert f"{TK_P:.3f}" == "0.130" and f"{TK_M1 * TK_U1:.4f}" == "0.0288" and f"{TK_M2 * TK_U2:.4f}" == "0.0979"
assert f"{TK_PP:.3f}" == "0.127" and f"{TK_DP:.3f}" == "0.005" and f"{TK_DPP:.3f}" == "0.009"
assert abs(TK_P - TK_PP) < TK_DP + TK_DPP
TK_K = kin(TK_M1, TK_V1)
TK_KP = kin(TK_M1, TK_U1) + kin(TK_M2, TK_U2)
assert f"{TK_K * 1000:.1f}" == "56.0" and f"{kin(TK_M1, TK_U1) * 1000:.1f}" == "2.8"
assert f"{kin(TK_M2, TK_U2) * 1000:.1f}" == "40.0" and f"{TK_KP * 1000:.1f}" == "42.7"
assert f"{(TK_K - TK_KP) / TK_K:.2f}" == "0.24"
TK_DK, TK_DKP = TK_M1 * TK_V1 * 0.034, TK_M1 * TK_U1 * 0.034 + TK_M2 * TK_U2 * 0.034
assert f"{TK_DK * 1000:.1f}" == "4.4" and f"{TK_DKP * 1000:.1f}" == "4.3"
TK_E = (TK_U2 - TK_U1) / TK_V1
assert f"{TK_E:.2f}" == "0.72" and f"{TK_E:.3f}" == "0.722"
assert f"{0.25 * TK_DT:.3f}" == "0.010"

# ---- chk:mom-ballistic-pendulum (07, W6): ball 0.010 kg in a block of 1.99 kg, rise 0.050 m
_vp = math.sqrt(2 * G * 0.050)
assert G == 9.81 and f"{_vp:.3f}" == "0.990" and f"{(0.010 + 1.99) / 0.010:.0f}" == "200"
assert f"{200 * _vp:.0f}" == "198" and f"{200 * 0.990:.0f}" == "198"
assert f"{0.010 / 2.00:.3f}" == "0.005" and f"{math.sqrt(200) * 0.990:.1f}" == "14.0"
_r = (2 * 0.010 / 2.01) / (0.010 / 2.00)
assert f"{_r:.2f}" == "1.99" and f"{_r ** 2:.2f}" == "3.96"

# ---- exr:mom-ballistic (07): the flight of the ball positive; ball 0.0650 kg, catcher 0.250 kg,
# centre of the catcher 0.300 m below the pivot, chord 0.200 m read to 0.005 m
BP_M, BP_MC, BP_L, BP_C, BP_DC = 0.0650, 0.250, 0.300, 0.200, 0.005
BP_H = BP_C ** 2 / (2 * BP_L)
BP_VP = math.sqrt(2 * G * BP_H)
BP_F = (BP_M + BP_MC) / BP_M
BP_V = BP_F * BP_VP
BP_W = math.sqrt(BP_F) * BP_VP              # the wrong answer: kinetic energy kept across the hit
assert abs(BP_VP - BP_C * math.sqrt(G / BP_L)) < 1e-12
assert f"{BP_H:.4f}" == "0.0667" and f"{BP_VP:.3f}" == "1.144" and f"{BP_F:.3f}" == "4.846"
assert f"{BP_V:.2f}" == "5.54" and f"{4.846 * 1.144:.2f}" == "5.54"
assert f"{math.sqrt(2 * G * 0.0667):.3f}" == "1.144" and f"{0.315 / 0.0650:.3f}" == "4.846"
assert f"{BP_W:.2f}" == "2.52" and f"{math.sqrt(4.846) * 1.144:.2f}" == "2.52"
assert f"{math.sqrt(4.846):.2f}" == "2.20" and f"{BP_V / BP_W:.2f}" == "2.20"
assert f"{BP_DC / BP_C:.3f}" == "0.025" and f"{0.025 * 5.54:.2f}" == "0.14"
assert f"{5.54 - 0.14:.2f}" == "5.40" and f"{5.54 + 0.14:.2f}" == "5.68"
assert f"{BP_M / (BP_M + BP_MC):.2f}" == "0.21"

# ---- the printed intermediates of the solutions, recomputed from the printed values
GC_J = 200 * 0.0005                              # N s, the most that the shaft gives during the hit
assert f"{GC_J:.2f}" == "0.10" and f"{GC_MB * GC_UB:.1f}" == "3.0" and f"{GC_J / 3.0:.2f}" == "0.03"
assert f"{GC_MH * 25.0 + GC_MB * 65.0:.1f}" == "8.0" and f"{0.80 / 0.446 * 40:.0f}" == "72"
assert f"{71.7 / 65.0 - 1:.2f}" == "0.10"
assert f"{0.809 ** 6:.3f}" == "0.280" and f"{0.150 / 0.534:.3f}" == "0.281"
assert f"{G * 0.660 ** 2 / 8:.3f}" == "0.534" and f"{G * 0.350 ** 2 / 8:.3f}" == "0.150"
assert f"{(0.811 - 0.807) / 2:.3f}" == "0.002" and f"{math.sqrt(2 * G * 1.80):.2f}" == "5.94"
assert f"{1.20 / 1.80:.3f}" == "0.667" and f"{0.667 * 1.20:.2f}" == "0.80"
assert f"{CR_PX:.0f}"[:4] == "2064" and f"{CR_PY:.0f}"[:4] == "1445"
assert f"{20640 / 1200:.2f}" == "17.20" and f"{14450 / 1600:.3f}" == "9.031"
assert f"{17.2 * 3.6:.0f}" == "62" and f"{9.031 * 3.6:.0f}" == "33"
assert f"{0.5 * 1200 * 17.20 ** 2 / 1000:.1f}" == "177.5" and f"{0.5 * 1600 * 9.031 ** 2 / 1000:.1f}" == "65.2"
assert f"{177.5 + 65.2:.1f}" == "242.7" and f"{0.5 * 2800 * 9.0 ** 2 / 1000:.1f}" == "113.4"
assert f"{242.7 - 113.4:.1f}" == "129.3" and f"{129.3 / 242.7:.2f}" == "0.53"
assert f"{0.5 * 0.150 * 0.192 ** 2 * 1000:.2f}" == "2.76" and f"{0.5 * 0.120 * 0.816 ** 2 * 1000:.2f}" == "39.95"
assert f"{2.76 + 39.95:.1f}" == "42.7" and f"{(56.0 - 42.7) / 56.0:.2f}" == "0.24"
assert f"{0.150 * 0.864 * 0.034 * 1000:.1f}" == "4.4"
assert f"{(0.150 * 0.192 + 0.120 * 0.816) * 0.034 * 1000:.1f}" == "4.3"
assert f"{(0.816 - 0.192) / 0.864:.2f}" == "0.72" and f"{0.0288 + 0.0979:.3f}" == "0.127"
assert f"{3.0 * 3000.0:.0f}" == "9000" and 9.000e6 - 6.002e6 == 2.998e6
assert f"{-90 / 120:.2f}" == "-0.75" and f"{-60 / 120 * 3.0:.1f}" == "-1.5"
assert f"{1500 / 2400 * 4.5e9:.2g}" == "2.8e+09" and f"{2.70 / 1.23:.1f}" == "2.2"


# ================================================================================ shapes of the exercise figures
def water(c, x0, x1, y=0.0, depth=0.22):
    """Water from x0 to x1 with its surface on the line y: a light blue region and the surface line."""
    c.region([(x0, y), (x1, y), (x1, y - depth), (x0, y - depth)], color="series1")
    c.path([(x0, y), (x1, y)], color="series1", width=style.CTRL)


def boat(c, x0, x1, y=0.0, top=0.17, keel=0.12):
    """A rowing boat seen from the side, from x0 to x1, floating with its waterline on y: a white hull with a
    sloping bow and stern."""
    c.path([(x0, y + top), (x1, y + top), (x1 - 0.18, y - keel), (x0 + 0.14, y - keel)], color="ink",
           width=style.VECTOR, closed=True, fill="white")


def jetty(c, x0, x1, deck=0.32, y=0.0, depth=0.22):
    """A jetty from x0 to the edge of the figure at x1: a deck at the height deck above the water line y, on two
    posts that go down into the water."""
    c.path([(x0, y + deck), (x1, y + deck), (x1, y + deck - 0.07), (x0, y + deck - 0.07)], color="ink",
           width=style.VECTOR, closed=True, fill="muted!35")
    for x in (x0 + 0.06, x1 - 0.1):
        c.path([(x, y + deck - 0.07), (x, y - depth)], color="ink", width=style.CURVE)


def road(c, x0, x1, y0, y1, w):
    """Two roads that cross at the origin, seen from above: one along x from x0 to x1 and one along y from y0 to
    y1, each w wide, grey, with their edges and dashed centre lines."""
    h = w / 2
    pts = [(x0, -h), (-h, -h), (-h, y0), (h, y0), (h, -h), (x1, -h), (x1, h), (h, h), (h, y1), (-h, y1), (-h, h),
           (x0, h)]
    c.region(pts, color="muted", k=0.8)
    for a, b in ((0, 1), (1, 2), (3, 4), (4, 5), (6, 7), (7, 8), (9, 10), (10, 11)):
        c.path([pts[a], pts[b]], color="ink", width=style.CTRL)
    for seg in (((x0, 0), (-h, 0)), ((h, 0), (x1, 0)), ((0, y0), (0, -h)), ((0, h), (0, y1))):
        c.path(list(seg), color="muted", width=style.CONSTR, dash="dashed")


def top_car(c, centre, facing="east", length=0.46, width=0.24, name=None):
    """A car seen from above, its middle at centre, facing east or north: a rounded body and a windscreen, with
    its name in the middle."""
    x, y = centre
    if facing == "east":
        a, b = length / 2, width / 2
        c.rounded_rect(x - a, y - b, x + a, y + b, 0.05, color="ink", width=style.VECTOR, fill="white")
        c.path([(x + 0.12, y - b + 0.03), (x + 0.17, y), (x + 0.12, y + b - 0.03)], color="ink", width=style.CTRL)
    else:
        a, b = width / 2, length / 2
        c.rounded_rect(x - a, y - b, x + a, y + b, 0.05, color="ink", width=style.VECTOR, fill="white")
        c.path([(x - a + 0.03, y + 0.12), (x, y + 0.17), (x + a - 0.03, y + 0.12)], color="ink", width=style.CTRL)
    if name:
        c.text((x - 0.04, y) if facing == "east" else (x, y - 0.04), name)


if __name__ == "__main__":
    print(f"chk recoil 5: M(1500) = {D_M1500:.3g} kg, dv = {D_DV1500:.3f} mm/s, factor {2.70 / D_DV1500:.2f}")
    print(f"magnet carts: uA {MC_UA:.3f}, uB {MC_UB:.3f} m/s; p {MC_P:.3f} -> {MC_PP:.3f}; K {MC_K:.4f} -> "
          f"{MC_KA:.4f} + {MC_KB:.4f} J; share {MC_KB / MC_K:.3f}")
    print(f"golf: head {GC_UH:.2f}, ball {GC_UB:.2f} m/s; heavy head ball {GC_UB2:.2f} m/s")
    print(f"basketball: v {BB_V:.3f}, u {BB_U:.3f} m/s, e {BB_E:.4f}, h2 {BB_H2:.3f} m, e^2 {BB_E ** 2:.3f}")
    print(f"clicks: gaps {[round(d, 3) for d in CL_D]}, ratios {[round(r, 4) for r in CL_R]}, e {CL_E:.4f} "
          f"+- {CL_HALF:.4f}, h1 {CL_H1:.4f} m, h0 {CL_H0:.3f} m")
    print(f"e squared: heights {[round(h, 3) for h in ES_H]}, first below {ES_LIM} m after {ES_N} bounces")
    print(f"boat: {BJ_UB} m/s; drifting first {BJ_UB2} m/s")
    print(f"stage: {ST_US} m/s, K from springs {ST_K} J (check {_dk:.3f} J)")
    print(f"crossroads: px {CR_PX:.1f}, py {CR_PY:.1f}; vA {CR_VA:.3f} ({CR_VA * 3.6:.1f} km/h), vB {CR_VB:.3f} "
          f"({CR_VB * 3.6:.1f} km/h); K {CR_K:.0f} -> {CR_KP:.0f} J, lost {(CR_K - CR_KP) / CR_K:.3f}")
    print(f"tracker: v1 {TK_V1:.4f}, u1 {TK_U1:.4f}, u2 {TK_U2:.4f}; p {TK_P:.4f} +- {TK_DP:.4f} -> {TK_PP:.4f} "
          f"+- {TK_DPP:.4f}; K {TK_K * 1000:.2f} +- {TK_DK * 1000:.2f} -> {TK_KP * 1000:.2f} +- {TK_DKP * 1000:.2f} "
          f"mJ; e {TK_E:.4f}")
