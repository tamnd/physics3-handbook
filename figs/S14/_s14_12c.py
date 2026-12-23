"""S14, Chapter 12, problems (part W3): the numbers of exercises.md and solutions.md, shared by the figures
s14-12-exr-... . Run this file to print every number that the problems and solutions give; the asserts check the
numbers as printed in the text. g is \\const{g}, 9.81 m/s^2. Values marked MADE UP are made up for a problem.

SCALE (exr:spr-scale-design): a spring is 11.9 cm long under 0.100 kg and 21.7 cm long under 0.300 kg (MADE UP).
k = 1.962 N / 0.098 m = 20.0 N/m, natural length 7.0 cm. Scale 5.0 cm per newton, marks of 0.1 N 0.50 cm apart,
15.0 cm for 0 to 3.0 N. Pointer 8.4 cm below zero: 1.68 N, 0.171 kg. Limit of proportionality 3.6 N (MADE UP).
Two springs side by side: 40 N/m, 2.5 cm per newton, up to 7.2 N.

TABLE (exr:spr-table, fig:spr-exr-table, MADE UP): a spring of natural length 15.0 cm and k = 30 N/m with 0 to 7 loads
of 100 g. Model: x = F/k up to 5.0 N, plus 0.01 m/N^2 (F - 5.0 N)^2 past it. Lengths read to 0.1 cm. After seven
loads come off it is 16.2 cm long.

UNEQUAL (exr:spr-unequal, fig:spr-exr-unequal): springs of 50 and 150 N/m, a load of 0.600 kg.

BED (exr:spr-bed): 160 springs of 250 N/m (MADE UP); a man of 80 kg, a child of 25 kg on one foot over 10 springs;
a topper that acts as a spring of 20 000 N/m in series with the springs.

TROLLEY (exr:spr-trolley): 40 kg, a resisting force of 30 N.

ROOF (exr:spr-roof, fig:spr-exr-roof): a bucket of mortar of 12 kg on a rope over a pulley at the roof edge; the rope
leaves the pulley level toward the builder.

TEAMS (exr:spr-teams, fig:spr-exr-teams): left team Chi (end) 150 N, Binh 250 N, Anh (front) 200 N; right team
350 N (front) and 250 N (end).

SLACKLINE (exr:spr-slackline, fig:spr-exr-slackline): walker 60 kg at the middle, each half 5.00 m, sag 0.50 m.

TWO WIRES (exr:spr-two-wires): steel A 1.0 m, 0.50 mm above steel B 2.0 m, 1.00 mm, load 30 N, E = 200 GPa.

LIFT (exr:spr-lift-cable): car 900 kg plus 8 people of 75 kg, 4 steel cables as solid steel 10 mm across, 40 m long.

ZERO (exr:spr-lab-zero, fig:spr-exr-zero, MADE UP): nylon line L = 1.80 +- 0.01 m, d = 0.50 +- 0.01 mm, E = 3.6 GPa
(the made-up true value), bucket 0.20 kg, zero read with no bucket. Readings rounded to the millimetre.

COPPER (exr:spr-copper-lab): copper wire 2.00 m, 0.60 mm (and 0.30 mm), 5 bags of 0.500 kg, E = 110 GPa.
"""
import math

G = 9.81

# ---------------------------------------------------------------- scale
SC_M = (0.100, 0.300)
SC_L = (0.119, 0.217)
SC_W = tuple(m * G for m in SC_M)
SC_K = (SC_W[1] - SC_W[0]) / (SC_L[1] - SC_L[0])
SC_L0 = SC_L[0] - SC_W[0] / SC_K
SC_PTR = 0.084
SC_READ = SC_PTR * SC_K
SC_MASS = SC_READ / G
SC_FP = 3.6
SC_BAG = 0.50 * G

# ---------------------------------------------------------------- table
TB_L0 = 15.0            # cm
TB_K = 30.0             # N/m
TB_FP = 5.0             # N
TB_BEND = 0.01          # m/N^2
TB_W = 0.100 * G
TB_F = [n * TB_W for n in range(8)]
TB_LEN = [15.0, 18.3, 21.5, 24.8, 28.1, 31.4, 35.4, 41.4]   # cm, as printed
TB_AFTER = 16.2         # cm


def tb_model(F):
    x = F / TB_K + (TB_BEND * (F - TB_FP) ** 2 if F > TB_FP else 0.0)
    return TB_L0 + 100 * x


TB_X = [round(l - TB_L0, 1) for l in TB_LEN]
TB_KFIT = TB_F[4] / (TB_X[4] / 100)
TB_NEW = 0.250 * G
TB_NEWLEN = TB_L0 + 100 * TB_NEW / TB_KFIT

# ---------------------------------------------------------------- unequal
UN_KA, UN_KB = 50.0, 150.0
UN_W = 0.600 * G
UN_KS = 1 / (1 / UN_KA + 1 / UN_KB)
UN_XA, UN_XB = UN_W / UN_KA, UN_W / UN_KB
UN_KP = UN_KA + UN_KB
UN_XP = UN_W / UN_KP
UN_FA, UN_FB = UN_KA * UN_XP, UN_KB * UN_XP

# ---------------------------------------------------------------- bed
BD_K1, BD_N = 250.0, 160
BD_KALL = BD_K1 * BD_N
BD_MAN = 80 * G
BD_SINK = BD_MAN / BD_KALL
BD_CHILD = 25 * G
BD_K10 = 10 * BD_K1
BD_CSINK = BD_CHILD / BD_K10
BD_TOP = 20000.0
BD_KT = 1 / (1 / BD_KALL + 1 / BD_TOP)
BD_TSINK = BD_MAN / BD_KT

# ---------------------------------------------------------------- trolley
TR_M, TR_R = 40.0, 30.0
TR_A1 = (70 - TR_R) / TR_M
TR_F2 = TR_R + TR_M * 0.50

# ---------------------------------------------------------------- roof
RF_M = 12.0
RF_T = RF_M * G
RF_SUP = math.sqrt(2) * RF_T
RF_PULL = 130.0
RF_A = (RF_PULL - RF_T) / RF_M

# ---------------------------------------------------------------- teams
TM_LEFT = {"Chi": 150.0, "Binh": 250.0, "Anh": 200.0}
TM_RIGHT = (350.0, 250.0)
TM_MID = sum(TM_LEFT.values())
TM_AB = TM_LEFT["Chi"] + TM_LEFT["Binh"]
TM_BC = TM_LEFT["Chi"]

# ---------------------------------------------------------------- slackline
SL_M, SL_L, SL_H = 60.0, 5.00, 0.50
SL_W = SL_M * G
SL_T = SL_W * SL_L / (2 * SL_H)
SL_RUN = math.sqrt(SL_L ** 2 - SL_H ** 2)
SL_SIDE = SL_T * SL_RUN / SL_L
SL_T90 = 90 * G * SL_L / (2 * SL_H)

# ---------------------------------------------------------------- two wires
E_ST, E_CU, E_NY = 200e9, 110e9, 3.6e9
SIG_BREAK = 2.0e9


def area(d):
    return math.pi * (d / 2) ** 2


TW_F = 30.0
TW_AA, TW_AB = area(0.50e-3), area(1.00e-3)
TW_KA, TW_KB = E_ST * TW_AA / 1.0, E_ST * TW_AB / 2.0
TW_SA, TW_SB = TW_F / TW_AA, TW_F / TW_AB
TW_EA, TW_EB = TW_SA / E_ST, TW_SB / E_ST
TW_XA, TW_XB = TW_F / TW_KA, TW_F / TW_KB
TW_K = 1 / (1 / TW_KA + 1 / TW_KB)
TW_BREAK = SIG_BREAK * TW_AA

# ---------------------------------------------------------------- lift
LF_M = 900 + 8 * 75
LF_A = area(10e-3)
LF_F1 = LF_M * G / 4
LF_S = LF_F1 / LF_A
LF_RATIO = SIG_BREAK / LF_S
LF_EPS = LF_S / E_ST
LF_DL = LF_EPS * 40
LF_PEOPLE = 600 * G / 4 * 40 / (E_ST * LF_A)
LF_FA = LF_M * (G + 1.2) / 4
LF_SA = LF_FA / LF_A

# ---------------------------------------------------------------- zero
ZR_L, ZR_D = 1.80, 0.50e-3
ZR_A = area(ZR_D)
ZR_K = E_NY * ZR_A / ZR_L
ZR_BUCKET = 0.20 * G / ZR_K
ZR_BAG = 0.500 * G
ZR_F = [n * ZR_BAG for n in range(6)]
ZR_TRUE = [1000 * (ZR_BUCKET + F / ZR_K) for F in ZR_F]
ZR_READ = [5, 17, 30, 43, 55, 67]     # mm, as printed (MADE UP)


def fit(xs, ys):
    n = len(xs)
    mx, my = sum(xs) / n, sum(ys) / n
    s = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sum((x - mx) ** 2 for x in xs)
    return s, my - s * mx


ZR_S, ZR_B = fit(ZR_F, ZR_READ)                     # mm/N, mm
ZR_E = ZR_L / (ZR_A * ZR_S * 1e-3)
ZR_S0 = sum(x * y for x, y in zip(ZR_F, ZR_READ)) / sum(x * x for x in ZR_F)   # through the origin
ZR_E0 = ZR_L / (ZR_A * ZR_S0 * 1e-3)
ZR_MBUCKET = ZR_B / ZR_S / G
ZR_PCT = 2 * 0.01 / 0.50 * 100 + 0.01 / 1.80 * 100 + 2.0

# ---------------------------------------------------------------- copper
CU_F = 5 * 0.500 * G
CU_A = area(0.60e-3)
CU_DL = CU_F * 2.00 / (E_CU * CU_A)
CU_EPS = CU_DL / 2.00
CU_DL3 = CU_F * 2.00 / (E_CU * area(0.30e-3))
CU_EPS3 = CU_DL3 / 2.00
CU_NY = CU_F * 2.00 / (5e9 * CU_A)

if __name__ == "__main__":
    print(f"SCALE k={SC_K:.3f} L0={100*SC_L0:.3f}cm  per N {100/SC_K:.3f}cm  read {SC_READ:.4f}N mass {SC_MASS:.4f}kg"
          f"  bag {SC_BAG:.3f}N  pair {2*SC_K:.2f}N/m {100/(2*SC_K):.3f}cm/N")
    print("TABLE model", [round(tb_model(F), 2) for F in TB_F], "x", TB_X, f"k4={TB_KFIT:.3f}",
          f"k5={TB_F[5]/(TB_X[5]/100):.3f} newlen={TB_NEWLEN:.3f}", "F", [round(F, 3) for F in TB_F])
    print("TABLE steps", [round(TB_LEN[i+1]-TB_LEN[i], 1) for i in range(7)])
    print(f"UNEQUAL W={UN_W:.4f} ks={UN_KS:.3f} xa={UN_XA:.5f} xb={UN_XB:.5f} tot={UN_XA+UN_XB:.5f} "
          f"chk={UN_W/UN_KS:.5f} kp={UN_KP} xp={UN_XP:.5f} Fa={UN_FA:.4f} Fb={UN_FB:.4f}")
    print(f"BED kall={BD_KALL} man={BD_MAN:.2f} sink={BD_SINK:.5f} child={BD_CHILD:.4f} csink={BD_CSINK:.5f} "
          f"kt={BD_KT:.1f} tsink={BD_TSINK:.5f} springs={BD_MAN/BD_KALL:.5f} top={BD_MAN/BD_TOP:.5f}")
    print(f"TROLLEY a1={TR_A1} F2={TR_F2}")
    print(f"ROOF T={RF_T:.3f} sup={RF_SUP:.3f} a={RF_A:.4f}")
    print(f"TEAMS mid={TM_MID} ab={TM_AB} bc={TM_BC} right={sum(TM_RIGHT)}")
    print(f"SLACK W={SL_W:.2f} T={SL_T:.2f} run={SL_RUN:.4f} side={SL_SIDE:.2f} T90={SL_T90:.2f} "
          f"T at 1.00 m={SL_W*SL_L/2:.2f} up per half={SL_T*SL_H/SL_L:.2f}")
    print(f"WIRES Aa={TW_AA:.4e} Ab={TW_AB:.4e} ka={TW_KA:.1f} kb={TW_KB:.1f} sa={TW_SA:.4e} sb={TW_SB:.4e} "
          f"ea={TW_EA:.4e} eb={TW_EB:.4e} xa={1000*TW_XA:.4f}mm xb={1000*TW_XB:.4f}mm tot={1000*(TW_XA+TW_XB):.4f} "
          f"k={TW_K:.1f} break={TW_BREAK:.2f}N")
    print(f"LIFT m={LF_M} A={LF_A:.4e} F1={LF_F1:.3f} s={LF_S:.4e} ratio={LF_RATIO:.2f} eps={LF_EPS:.4e} "
          f"dl={1000*LF_DL:.3f}mm people={1000*LF_PEOPLE:.3f}mm Fa={LF_FA:.3f} sa={LF_SA:.4e} "
          f"up {100*(LF_SA/LF_S-1):.2f}%")
    print(f"ZERO A={ZR_A:.4e} k={ZR_K:.2f} bucket={1000*ZR_BUCKET:.3f}mm bag={1000*ZR_BAG/ZR_K:.3f}mm true",
          [round(v, 2) for v in ZR_TRUE], "F", [round(F, 3) for F in ZR_F])
    print(f"ZERO fit s={ZR_S:.4f}mm/N b={ZR_B:.4f}mm E={ZR_E:.4e} s0={ZR_S0:.4f} E0={ZR_E0:.4e} "
          f"mbucket={ZR_MBUCKET:.4f}kg pct={ZR_PCT:.2f} dE={ZR_E*ZR_PCT/100:.3e} "
          f"twopt={(67-5)/ZR_F[5]:.4f} E2={ZR_L/(ZR_A*(67-5)/ZR_F[5]*1e-3):.4e} "
          f"stress={(0.20+2.5)*G/ZR_A:.3e}")
    print(f"COPPER F={CU_F:.3f} A={CU_A:.4e} dl={1000*CU_DL:.4f}mm eps={CU_EPS:.4e} pct={100*1/(1000*CU_DL):.1f} "
          f"dl3={1000*CU_DL3:.4f} eps3={CU_EPS3:.4e} nylon5={1000*CU_NY:.3f}mm L for 20mm at 0.001: 20 m")
    assert abs(SC_K - 20.0) < 0.05 and abs(SC_L0 - 0.070) < 5e-4
    assert abs(UN_KS - 37.5) < 1e-9 and abs(RF_T - 117.72) < 1e-9 and abs(SL_T - 2943) < 1e-6
    assert all(abs(tb_model(F) - l) <= 0.051 for F, l in zip(TB_F, TB_LEN)), "table off the model"
