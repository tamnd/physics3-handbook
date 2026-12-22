"""F2, Chapter 6: the numbers of the propagation chapter, shared by its figures.

Every number the text prints is computed here from unrounded inputs and checked by an assert. The lab readings are
simulated readings, as the text and the captions say: a tree whose top is 15.00 m above the phone, sighted from three
distances with an inclination that scatters by 0.6 degrees, drawn with random.Random(20261306).
"""

import math
import random

PI = math.pi
R3 = math.sqrt(3)
DEG = PI / 180

# ---- one input: the square tile (ex:prp-tile) ----
A_SIDE, U_SIDE = 300.0, 0.5                     # mm
TILE = A_SIDE ** 2                              # mm^2
U_TILE = 2 * A_SIDE * U_SIDE
TILE_UP, TILE_DN = (A_SIDE + U_SIDE) ** 2 - TILE, TILE - (A_SIDE - U_SIDE) ** 2

# ---- the pendulum, g = 4 pi^2 L / T^2 (ex:prp-pendulum) ----
L, U_L = 0.800, 0.002                           # m
T, U_T = 1.794, 0.002                           # s
G = 4 * PI ** 2 * L / T ** 2
C_L = 4 * PI ** 2 / T ** 2                      # dg/dL, 1/s^2
C_T = -8 * PI ** 2 * L / T ** 3                 # dg/dT, m/s^3
UL_G, UT_G = abs(C_L) * U_L, abs(C_T) * U_T
UC_G = math.hypot(UL_G, UT_G)
REL_L, REL_T, REL_G = U_L / L, 2 * U_T / T, UC_G / G
SHARE_L = UL_G ** 2 / UC_G ** 2

# ---- the sphere, V = pi D^3 / 6 (ex:prp-sphere) ----
D_BALL, U_DBALL = 25.40, 0.02                   # mm
V_BALL = PI * D_BALL ** 3 / 6
U_VBALL = 3 * U_DBALL / D_BALL * V_BALL

# ---- timing n periods (ex:prp-n-periods) ----
U_CLICK = 0.05                                  # s, one press of a stopwatch
U_RUN = math.sqrt(2) * U_CLICK                  # one timing: start and stop
N_MIN = math.ceil(U_RUN / (T * REL_L / 2))      # 2 u(T)/T <= u(L)/L

# ---- the tree, H = d tan(theta) (ex:prp-tree) ----
D_TREE, U_DTREE = 20.00, 0.02                   # m
TH_TREE, U_TH = 40.0 * DEG, 0.5 * DEG           # rad
H_TREE = D_TREE * math.tan(TH_TREE)
C_D = math.tan(TH_TREE)
C_TH = D_TREE / math.cos(TH_TREE) ** 2          # m/rad
UD_H, UTH_H = C_D * U_DTREE, C_TH * U_TH
UC_H = math.hypot(UD_H, UTH_H)


def rel_theta(th, u=U_TH):
    """The relative contribution of the angle to u(H)/H, 2 u / sin(2 theta)."""
    return 2 * u / math.sin(2 * th)


D45 = H_TREE                                    # the distance at 45 degrees for the same tree
UC_H45 = math.hypot(U_DTREE, D45 * 2 * U_TH)    # c_d = 1, c_theta = d / cos^2 45 = 2 d

# ---- the tower at 85 degrees (ex:prp-tower) ----
D_TOW, TH_TOW = 5.00, 85.0 * DEG
H_TOW = D_TOW * math.tan(TH_TOW)
U_TOW_LIN = D_TOW / math.cos(TH_TOW) ** 2 * U_TH
H_TOW_UP = D_TOW * math.tan(TH_TOW + U_TH) - H_TOW
H_TOW_DN = H_TOW - D_TOW * math.tan(TH_TOW - U_TH)
SEC2 = 1 / math.cos(TH_TOW) ** 2
F1 = D_TOW * SEC2
F2 = 2 * D_TOW * SEC2 * math.tan(TH_TOW)
F3 = 2 * D_TOW * SEC2 * (2 * math.tan(TH_TOW) ** 2 + SEC2)
SHIFT_TOW = 0.5 * F2 * U_TH ** 2
U_TOW_2 = math.sqrt(F1 ** 2 * U_TH ** 2 + (0.5 * F2 ** 2 + F1 * F3) * U_TH ** 4)

# the simulated histogram of the tower: theta normal about 85 degrees with u = 0.5 degree
_rng = random.Random(20261305)
SIM_TOW = [D_TOW * math.tan(_rng.gauss(TH_TOW, U_TH)) for _ in range(100000)]
SIM_MEAN = sum(SIM_TOW) / len(SIM_TOW)
SIM_SD = math.sqrt(sum((h - SIM_MEAN) ** 2 for h in SIM_TOW) / (len(SIM_TOW) - 1))
_srt = sorted(SIM_TOW)
SIM_MED = _srt[len(_srt) // 2]

# ---- 1/x near zero: a speed from a short time (ex:prp-speed) ----
S_RUN, T_RUN, U_TRUN = 1.00, 0.050, 0.010
V_RUN = S_RUN / T_RUN
U_V_LIN = S_RUN / T_RUN ** 2 * U_TRUN
V_UP, V_DN = S_RUN / (T_RUN - U_TRUN) - V_RUN, V_RUN - S_RUN / (T_RUN + U_TRUN)

# ---- G from Cavendish (sec:prp-cavendish-g) ----
RHO_REL, U_RHO_REL = 5.4835, 0.0397             # 23 values of the second wire (sec:rep-cavendish)
RHO_W = 1000.0                                  # kg/m^3
RHO, U_RHO = RHO_REL * RHO_W, U_RHO_REL * RHO_W
G_SURF, U_GSURF = 9.82, 0.01 / R3              # m/s^2: the pull without the spin, 9.81 to 9.83 as a rectangle
R_E, U_RE = 6.371e6, 10.5e3 / R3                # m: 6357 to 6378 km as a rectangle
G_CAV = 3 * G_SURF / (4 * PI * R_E * RHO)
REL_RHO, REL_GS, REL_RE = U_RHO / RHO, U_GSURF / G_SURF, U_RE / R_E
REL_GCAV = math.sqrt(REL_RHO ** 2 + REL_GS ** 2 + REL_RE ** 2)
U_GCAV = REL_GCAV * G_CAV
G_CODATA, U_GCODATA = 6.67430e-11, 0.00015e-11
Z_CAV = (G_CAV - G_CODATA) / math.hypot(U_GCAV, U_GCODATA)

if __name__ == "__main__":
    for k, v in sorted(globals().items()):
        if k.isupper() and isinstance(v, (int, float)):
            print(f"{k:12s} {v!r}")

# ---- the lab: simulated readings of a tree (lab:prp-tree-height) ----
TOP_TRUE, HE_TRUE = 16.50, 1.50                 # m, the simulated truth
LAB_D = (8.00, 15.00, 40.00)                    # m, the three distances as read on the tape
U_LAB_D = 0.05 / R3                             # m: the tape on grass, +-5 cm
HE, U_HE = 1.50, 0.02                           # m: the height of the phone at the eye
U_CAL = 0.3 / R3 * DEG                          # rad: the zero of the inclination, +-0.3 degree
_rl = random.Random(20261306)
LAB_TH = [[round(math.degrees(math.atan((TOP_TRUE - HE_TRUE) / d)) + _rl.gauss(0, 0.6), 1) for _ in range(5)]
          for d in LAB_D]                       # degrees, five sightings at each distance
LAB = []
for d, ths in zip(LAB_D, LAB_TH):
    m = sum(ths) / 5
    s = math.sqrt(sum((x - m) ** 2 for x in ths) / 4)
    u_th = math.sqrt((s / math.sqrt(5) * DEG) ** 2 + U_CAL ** 2)
    th = m * DEG
    h = HE + d * math.tan(th)
    c_d, c_th = math.tan(th), d / math.cos(th) ** 2
    parts = (U_HE, c_d * U_LAB_D, c_th * u_th)
    LAB.append(dict(d=d, th=m, s=s, u_th=u_th, H=h, c_d=c_d, c_th=c_th, parts=parts,
                    u=math.sqrt(sum(p * p for p in parts))))

if __name__ == "__main__":
    print(LAB_TH)
    for r in LAB:
        print({k: (round(v, 5) if isinstance(v, float) else v) for k, v in r.items() if k != "parts"},
              [round(p, 4) for p in r["parts"]])

# ---- the best length of a pendulum (sec:prp-design): tape 2 mm, 20 periods timed by hand ----
N_SWING = 20


def rel_pendulum(length, g=9.81):
    """u_c(g)/g from u(L) = 2 mm and one hand timing of 20 periods, and its two parts."""
    period = 2 * PI * math.sqrt(length / g)
    a, b = U_L / length, 2 * U_RUN / (N_SWING * period)
    return math.hypot(a, b), a, b


DESIGN_L = (0.25, 0.5, 0.8, 1.5, 2.5)
DESIGN = [rel_pendulum(x) for x in DESIGN_L]

# the derivative check of ex:prp-pendulum: steps of +u in L and in T
G_LSTEP = 4 * PI ** 2 * (L + U_L) / T ** 2 - G
G_TSTEP = 4 * PI ** 2 * L / (T + U_T) ** 2 - G

if __name__ == "__main__":
    print([[round(100 * v, 3) for v in r] for r in DESIGN], G_LSTEP, G_TSTEP)


# ---- the numbers the text prints, each at its printed precision ----
def _is(x, printed, nd):
    assert round(x, nd) == printed, (x, printed)


_is(G, 9.81307, 5); _is(C_L, 12.2663, 4); _is(C_T, -10.9399, 4)
_is(UL_G, 0.024533, 6); _is(UT_G, 0.021880, 6); _is(UC_G, 0.032872, 6); _is(100 * SHARE_L, 55.7, 1)
_is(V_BALL, 8580.247, 3); _is(U_VBALL, 20.268, 3)
assert N_MIN == 32
_is(H_TREE, 16.7820, 4); _is(C_D, 0.83910, 5); _is(C_TH, 34.0818, 4); _is(UC_H, 0.29789, 5); _is(UC_H45, 0.29358, 5)
_is(H_TOW, 57.1503, 4); _is(F1, 658.230, 3); _is(U_TOW_LIN, 5.7441, 4)
_is(H_TOW_UP, 6.3808, 4); _is(H_TOW_DN, 5.2233, 4)
_is(F2, 15047.2, 1); _is(F3, 517288, 0); _is(SHIFT_TOW, 0.573, 3); _is(U_TOW_2, 5.969, 3)
_is(SIM_MEAN, 57.708, 3); _is(SIM_SD, 6.006, 3); _is(SIM_MED, 57.113, 3)
_is(V_RUN, 20.0, 1); _is(U_V_LIN, 4.0, 1); _is(V_UP, 5.0, 1); _is(V_DN, 3.3, 1)
_is(G_CAV * 1e11, 6.7105, 4); _is(U_GCAV * 1e11, 0.0492, 4); _is(100 * REL_GCAV, 0.7326, 4); _is(Z_CAV, 0.74, 2)
for _r, (_h, _u) in zip(LAB, ((16.803, 0.169), (16.595, 0.143), (16.328, 0.269))):
    _is(_r["H"], _h, 3); _is(_r["u"], _u, 3)
for _x, _row in ((0.25, (0.800, 0.705, 1.066)), (2.5, (0.080, 0.223, 0.237))):
    _c, _a, _b = rel_pendulum(_x)
    _is(100 * _a, _row[0], 3); _is(100 * _b, _row[1], 3); _is(100 * _c, _row[2], 3)
