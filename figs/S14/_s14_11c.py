"""S14, Chapter 11, the problems and the solutions (part W3): the numbers of exercises.md and solutions.md, shared by
the figures s14-11-exr-... Every body, reading and value of the problems is made up but close to a real one, except the
raindrop speeds of Gunn and Kinzer (data/M1/gunn-kinzer-1949, quoted from the file) and the simulated readings of the
lab of sec:drg-cases-lab (_s14_11b.py). Run this file to print every number that the problems and the solutions give;
each assert holds the printed digits. g is \\const{g}, 9.81 m/s^2.

WIND (exr:drg-wind, fig:drg-exr-wind): a cyclist at 9.0 m/s on a level road, b = 0.20 kg/m (crouched, as in
fig:drg-cyclist); still air, a head wind of 3.0 m/s, a tail wind of 3.0 m/s, a tail wind of 12 m/s.
TUNNEL (exr:drg-tunnel, fig:drg-exr-tunnel): a volleyball of 0.27 kg held still in a wind tunnel; air at 15.0 m/s gives
a drag of 1.40 N (made up); the ball then flies at 25 m/s through still air.
PING (exr:drg-table-tennis): a table-tennis ball, m = 2.7 g, b = 3.8e-4 kg/m (about 1/2 C_D rho A with C_D 0.5, rho
1.20 kg/m^3 and a ball 40 mm across, which gives 3.77e-4); at half its terminal speed; thrown down at 12 m/s.
STEPS (exr:drg-steps-ball, fig:drg-exr-steps): the same ball from rest, four steps of 0.2 s by hand, each speed rounded
to 0.01 m/s and each force to 0.01 mN as the table of the solution prints them; steps of 0.1 s and of 0.001 s, in
full precision, give the speed at 0.8 s that the problem states.
FORMATION (exr:drg-formation): two skydivers belly down with b = 0.25 kg/m, of 55 kg and 85 kg (with the gear).
DESCENT (exr:drg-descent, fig:drg-exr-descent): a cyclist who coasts down a straight hill that drops 1.0 m for each
20 m along the road (h/L = 0.05), 80 kg with the bicycle, b = 0.20 kg/m crouched and 0.30 kg/m upright; a rider of
100 kg in all. No rolling resistance.
RAIN (exr:drg-rain-data) and DRIZZLE (exr:drg-drizzle): rows of raindrops.csv, and the model of a ball of
ex:drg-raindrop, 6.60 m/s at 2.0 mm, with v_t in proportion to the square root of the diameter.
CARGO (exr:drg-cargo, fig:drg-exr-cargo): a crate of supplies of 150 kg, b = 0.60 kg/m without a canopy and 40 kg/m
under the open canopy; a load of 300 kg under the same canopy.
SCALE (exr:drg-scale): hailstones as balls of ice, 900 kg/m^3, 2.0 cm and 4.0 cm across, b = 0.30 kg/m^3 times the
cross-section (as in ex:drg-raindrop); a toy skydiver at 1/10 of the size of the skydiver of ex:drg-skydiver.
FILTERS (exr:drg-filters, fig:drg-exr-filters): coffee filters of 1.32 g each (a pack of 100 reads 132 g on a scale
that reads to 1 g); mean terminal speeds of 1 to 4 filters and half their ranges (made up, near b = 0.010 kg/m), and a
stack of eight at 2.98 m/s; a drop of 1.50 m, the fit below the 0.70 m mark.
SLOMO (exr:drg-frame-rate): the lab of sec:drg-cases-lab filmed at 240 frames per second and played at 30.
"""

import csv
import math
import os

G = 9.81                 # m/s^2, \const{g}


def f(x, d):
    return f"{x:.{d}f}"


# ------------------------------------------------------------------------------------------------ 01: drag and speed
WD_V, WD_B = 9.0, 0.20
WD_REL = {"still": WD_V, "head": WD_V + 3.0, "tail": WD_V - 3.0, "gale": WD_V - 12.0}
WD_F = {k: WD_B * v * v for k, v in WD_REL.items()}
assert (f(WD_F["still"], 1), f(WD_F["head"], 1), f(WD_F["tail"], 1), f(WD_F["gale"], 1)) == \
    ("16.2", "28.8", "7.2", "1.8")
assert (f((12 / 9) ** 2, 2), f((6 / 9) ** 2, 2), f(WD_F["head"] / WD_F["still"], 2)) == ("1.78", "0.44", "1.78")

TN_V, TN_F, TN_M, TN_V2 = 15.0, 1.40, 0.27, 25.0
TN_B = TN_F / TN_V ** 2
TN_F2 = TN_B * TN_V2 ** 2
TN_W = TN_M * G
TN_VT = math.sqrt(TN_W / TN_B)
assert (f(TN_B, 6), f(TN_F2, 2), f((TN_V2 / TN_V) ** 2, 2), f(TN_W, 3), f(TN_VT, 1)) == \
    ("0.006222", "3.89", "2.78", "2.649", "20.6")
assert f(1.40 * 2.78, 2) == "3.89"

# ------------------------------------------------------------------------------------------------ 02: terminal speed
PG_M, PG_B, PG_V3 = 2.7e-3, 3.8e-4, 12.0
PG_W = PG_M * G
PG_VT = math.sqrt(PG_W / PG_B)
PG_D2 = PG_B * (PG_VT / 2) ** 2           # the drag at half the terminal speed: a quarter of the weight
PG_A2 = (PG_W - PG_D2) / PG_M
PG_D3 = PG_B * PG_V3 ** 2
PG_A3 = (PG_D3 - PG_W) / PG_M             # up, while it moves down faster than v_t
assert (f(PG_W * 1e3, 2), f(PG_VT, 2), f(PG_D2 * 1e3, 2), f((PG_W - PG_D2) * 1e3, 2), f(PG_A2, 2)) == \
    ("26.49", "8.35", "6.62", "19.87", "7.36")
assert (f(PG_D3 * 1e3, 2), f((PG_D3 - PG_W) * 1e3, 2), f(PG_A3, 1)) == ("54.72", "28.23", "10.5")
assert f(0.5 * 0.5 * 1.20 * math.pi * 0.020 ** 2, 6) == "0.000377"

ST_DT, ST_N = 0.2, 4


def hand_steps(m=PG_M, b=PG_B, dt=ST_DT, n=ST_N):
    """The table of exr:drg-steps-ball as a learner computes it: forces in mN to 0.01, a and v to 0.01. Each row is
    (t, v at the start, drag, net force, a, v at the end)."""
    w = round(m * G * 1e3, 2)
    rows, v = [], 0.0
    for i in range(n):
        fd = round(b * v * v * 1e3, 2)
        fn = round(w - fd, 2)
        a = round(fn / (m * 1e3), 2)
        v1 = round(v + a * dt, 2)
        rows.append((round(i * dt, 1), v, fd, fn, a, v1))
        v = v1
    return rows


def fall(m, b, dt, t_end):
    """A fall from rest with the drag b v^2, step by step in full precision; the lists t and v."""
    n = int(round(t_end / dt))
    t, v = [0.0], [0.0]
    for i in range(n):
        v.append(v[-1] + (m * G - b * v[-1] ** 2) / m * dt)
        t.append((i + 1) * dt)
    return t, v


ST_ROWS = hand_steps()
assert [tuple(f(x, 2) for x in r[1:]) for r in ST_ROWS] == [
    ("0.00", "0.00", "26.49", "9.81", "1.96"),
    ("1.96", "1.46", "25.03", "9.27", "3.81"),
    ("3.81", "5.52", "20.97", "7.77", "5.36"),
    ("5.36", "10.92", "15.57", "5.77", "6.51")]
ST_FULL = fall(PG_M, PG_B, ST_DT, 0.8)[1][-1]
ST_V01 = fall(PG_M, PG_B, 0.1, 0.8)[1][-1]
ST_V0001 = fall(PG_M, PG_B, 0.001, 0.8)[1][-1]
ST_NOAIR = G * 0.8
assert (f(ST_FULL, 2), f(ST_V01, 2), f(ST_V0001, 2), f(ST_NOAIR, 2)) == ("6.52", "6.32", "6.14", "7.85")
assert f(6.51 / PG_VT * 100, 0) == "78" and f(6.14 / 8.35, 3) == "0.735" and f(6.14 / 8.349, 2) == "0.74"

FM_B, FM_A, FM_BB = 0.25, 55.0, 85.0
FM_VA = math.sqrt(FM_A * G / FM_B)
FM_VB = math.sqrt(FM_BB * G / FM_B)
FM_B_B = FM_B * FM_BB / FM_A               # the drag factor that B needs to fall with A
FM_B_A = FM_B * FM_A / FM_BB               # the drag factor that A needs to fall with B
FM_WB = FM_BB * G
FM_NET = FM_WB - FM_B * FM_VA ** 2         # B pulls in to b = 0.25 at the speed of A
assert (f(FM_VA, 1), f(FM_VB, 1), f(FM_B_B, 3), f(FM_B_A, 3), f(FM_WB, 0), f(FM_B * FM_VA ** 2, 1)) == \
    ("46.5", "57.8", "0.386", "0.162", "834", "539.6")
assert (f(FM_NET, 0), f(FM_NET / FM_BB, 2), f(FM_A * G, 1)) == ("294", "3.46", "539.6")
assert f(0.386 * 46.46 ** 2, 0) == "833"

DS_K, DS_M, DS_B, DS_B2, DS_M2 = 1.0 / 20.0, 80.0, 0.20, 0.30, 100.0


def descent(m, b, k=DS_K):
    """The terminal speed of a cyclist who coasts down a hill with h/L = k: b v^2 = m g h / L."""
    return math.sqrt(m * G * k / b)


DS_PAR = DS_M * G * DS_K
DS_V = descent(DS_M, DS_B)
DS_V2 = descent(DS_M, DS_B2)
DS_V3 = descent(DS_M2, DS_B)
assert (f(DS_PAR, 2), f(DS_V, 1), f(DS_V * 3.6, 0), f(DS_V2, 1), f(DS_V2 * 3.6, 0), f(DS_V3, 1), f(DS_V3 * 3.6, 0)) \
    == ("39.24", "14.0", "50", "11.4", "41", "15.7", "56")
assert f(math.sqrt(100 / 80), 3) == "1.118" and f(DS_M2 * G * DS_K, 2) == "49.05"

# ------------------------------------------------------------------------------------------------ 03: rain and parachutes
HERE = os.path.dirname(os.path.abspath(__file__))
GK_CSV = os.path.join(HERE, "..", "..", "data", "M1", "gunn-kinzer-1949", "extract", "raindrops.csv")
with open(GK_CSV, newline="") as _f:
    GK = {float(r["d_mm"]): float(r["v_t_m_s"]) for r in csv.DictReader(_f)}
RN_V2 = 6.60                                # m/s, the model of ex:drg-raindrop at 2.0 mm, as printed


def model(d):
    """The model of a ball at the diameter d (mm), scaled from 6.60 m/s at 2.0 mm."""
    return RN_V2 * math.sqrt(d / 2.0)


RN_D = (1.0, 2.0, 3.0, 4.0, 5.0)
assert [GK[d] for d in RN_D] == [4.03, 6.49, 8.06, 8.83, 9.09]
assert [f(model(d), 2) for d in RN_D] == ["4.67", "6.60", "8.08", "9.33", "10.44"]
assert [f(100 * (model(d) / GK[d] - 1), 0) for d in RN_D] == ["16", "2", "0", "6", "15"]
assert (f(GK[5.0] / GK[4.0], 3), f((5 / 4) ** 3, 2), f(1000 / GK[1.0], 0), f(1000 / GK[5.0], 0)) == \
    ("1.029", "1.95", "248", "110")
assert f(100 * (model(2.0) / GK[2.0] - 1), 1) == "1.7" and f(math.sqrt(5 / 4), 3) == "1.118"

DZ_D = (0.1, 0.2, 0.5)
assert [GK[d] for d in DZ_D] == [0.27, 0.72, 2.06]
assert [f(model(d), 2) for d in DZ_D] == ["1.48", "2.09", "3.30"]
assert [f(GK[d] / model(d), 2) for d in DZ_D] == ["0.18", "0.34", "0.62"]
DZ_H, DZ_WIND = 500.0, 5.0
assert (f(GK[0.2] / GK[0.1], 2), f(math.sqrt(2), 2), f(DZ_H / GK[0.2], 0), f(DZ_H / GK[0.2] / 60, 1),
        f(DZ_H / GK[0.2] * DZ_WIND / 1000, 1), f(DZ_H / GK[2.0], 0)) == \
    ("2.67", "1.41", "694", "11.6", "3.5", "77")
assert f((model(0.2) / GK[0.2]) ** 2, 1) == "8.4" and f((GK[0.2] / model(0.2)) ** 2, 2) == "0.12"
assert f(DZ_H / GK[2.0] * DZ_WIND, 0) == "385"

CG_M, CG_B0, CG_B1, CG_M2 = 150.0, 0.60, 40.0, 300.0
CG_W = CG_M * G
CG_V0 = math.sqrt(CG_W / CG_B0)
CG_V1 = math.sqrt(CG_W / CG_B1)
CG_H = CG_V1 ** 2 / (2 * G)
CG_JUMP = CG_B1 * CG_V0 ** 2               # the drag if the canopy filled at once at the old speed
CG_V2 = math.sqrt(CG_M2 * G / CG_B1)
assert (f(CG_W, 1), f(CG_V0, 1), f(CG_V1, 2), f(CG_H, 2), f(CG_JUMP / CG_W, 1), f(CG_JUMP / 1000, 1),
        f(CG_V2, 2), f(CG_V2 / CG_V1, 3)) == \
    ("1471.5", "49.5", "6.07", "1.88", "66.7", "98.1", "8.58", "1.414")

SC_RHO, SC_K = 900.0, 0.30


def ball_vt(d, rho):
    """The terminal speed of a ball of diameter d (m) and density rho, with b = SC_K times its cross-section."""
    m = rho * math.pi / 6 * d ** 3
    b = SC_K * math.pi * d ** 2 / 4
    return m, b, math.sqrt(m * G / b)


SC_H2 = ball_vt(0.020, SC_RHO)
SC_H4 = ball_vt(0.040, SC_RHO)
SC_TOY_M, SC_TOY_B = 80.0 / 1000, 0.25 / 100
SC_TOY = math.sqrt(SC_TOY_M * G / SC_TOY_B)
SC_SKY = math.sqrt(80.0 * G / 0.25)
SC_SMALL = (5.0 / SC_SKY) ** 2              # the scale at which the same shape lands at 5.0 m/s
assert (f(SC_H2[0] * 1e3, 2), f(SC_H2[1] * 1e5, 2), f(SC_H2[2], 1), f(SC_H4[2], 1), f(SC_H4[2] / SC_H2[2], 3)) == \
    ("3.77", "9.42", "19.8", "28.0", "1.414")
assert f(6.60 * math.sqrt(10) * math.sqrt(0.9), 1) == "19.8"
assert (f(SC_TOY, 1), f(SC_SKY / math.sqrt(10), 1), f(SC_SMALL, 4), f(1 / (5.0 / 56.0) ** 2, 0), f(1.8 * SC_SMALL * 100, 1)) \
    == ("17.7", "17.7", "0.0080", "125", "1.4")
assert f(1.8 / 125 * 100, 1) == "1.4" and f(56.0 / math.sqrt(10), 1) == "17.7"

# ------------------------------------------------------------------------------------------------ 04: the lab
FL_M1 = 1.32e-3          # kg, one filter: 132 g / 100
FL_MU = 1e-3 / 100       # kg, the scale reads to 1 g
FL_N = (1, 2, 3, 4)
FL_MASS = [n * FL_M1 for n in FL_N]
FL_V = (1.15, 1.60, 1.98, 2.27)            # m/s, the mean terminal speeds (made up)
FL_H = (0.03, 0.04, 0.05, 0.05)            # m/s, half the ranges (made up)
FL_V2 = [v * v for v in FL_V]
FL_U = [2 * v * h for v, h in zip(FL_V, FL_H)]
FL_K = sum(m * y for m, y in zip(FL_MASS, FL_V2)) / sum(m * m for m in FL_MASS)
FL_KHI = min((y + u) / m for m, y, u in zip(FL_MASS, FL_V2, FL_U))
FL_KLO = max((y - u) / m for m, y, u in zip(FL_MASS, FL_V2, FL_U))
FL_B = G / FL_K
FL_BHI, FL_BLO = G / FL_KLO, G / FL_KHI
FL_ONE = FL_M1 * G / FL_V[0] ** 2
FL_V8, FL_H8 = 2.98, 0.04                  # m/s, eight filters (made up)
FL_M8 = 8 * FL_M1
FL_PRED8 = math.sqrt(FL_K * FL_M8)         # the line says
FL_VT8 = math.sqrt(FL_M8 * G / FL_B)
FL_99 = [2 * FL_N_ * FL_M1 / FL_B for FL_N_ in (1, 4, 8)]   # about 2 m/b, from the lab: 0.2 m per 0.5 g at 0.0050
assert [f(x * 1e3, 2) for x in FL_MASS] == ["1.32", "2.64", "3.96", "5.28"]
assert [f(x, 2) for x in FL_V2] == ["1.32", "2.56", "3.92", "5.15"]
assert [f(x, 2) for x in FL_U] == ["0.07", "0.13", "0.20", "0.23"]
assert (f(FL_K, 0), f(FL_KHI, 0), f(FL_KLO, 0), f(FL_B, 4), f(FL_BLO, 4), f(FL_BHI, 4)) == \
    ("980", "1018", "950", "0.0100", "0.0096", "0.0103")
assert (f((FL_BHI - FL_BLO) / 2, 5), f(FL_ONE, 5), f(FL_MU / FL_M1 * 100, 1)) == ("0.00035", "0.00979", "0.8")
assert (f(FL_M8 * 1e3, 2), f(FL_V8 ** 2, 2), f(FL_K * FL_M8, 1), f(FL_PRED8, 2), f(FL_VT8, 2)) == \
    ("10.56", "8.88", "10.4", "3.22", "3.22")
assert [f(x, 1) for x in FL_99] == ["0.3", "1.1", "2.1"]
assert f(980 * 10.56e-3, 2) == "10.35" and f(math.sqrt(10.35), 2) == "3.22"
assert f(9.81 / 980, 4) == "0.0100" and f(9.81 / 1018, 4) == "0.0096" and f(9.81 / 950, 4) == "0.0103"
# the lab of _s14_11b: 99 percent after about 0.2 m for one case of 0.50 g with b = 0.0050 kg/m, so about 2 m/b
assert f(2 * 0.50e-3 / 0.0050, 1) == "0.2"


def fall_dist(m, b, frac=0.99, dt=0.0005):
    v = s = 0.0
    vt = math.sqrt(m * G / b)
    while v < frac * vt:
        v1 = v + (m * G - b * v * v) / m * dt
        s += 0.5 * (v + v1) * dt
        v = v1
    return s


assert f(fall_dist(FL_M8, FL_B), 1) == "2.1" and f(fall_dist(FL_M1, FL_B), 2) == "0.26"

SM_FPS, SM_PLAY = 240, 30
SM_K = SM_FPS / SM_PLAY                     # Tracker takes each time 8 times too long
LAB_V = (0.996, 1.420, 1.722, 1.970)        # the mean speeds of the lab (_s14_11b, MEAN_P)
LAB_B1 = 0.50e-3 * G / LAB_V[0] ** 2
assert (f(SM_K, 0), f(LAB_V[0] / SM_K, 4), f(LAB_V[3] / SM_K, 3), f(LAB_B1, 5), f(LAB_B1 * SM_K ** 2, 3)) == \
    ("8", "0.1245", "0.246", "0.00494", "0.316")
assert f(0.50e-3 * G / (0.996 / 8) ** 2, 3) == "0.316" and f(1963 / 64, 1) == "30.7" and f(G / (1963 / 64), 3) == "0.320"
SM_T = 1.5                                 # s, about: 1.50 m at near 1 m/s
assert f(1.50 / 0.996, 1) == "1.5" and f(SM_T * SM_K, 0) == "12"

# ------------------------------------------------------------------------------------------------ check yourself
# chk:drg-ready, chk:drg-air-pushes, chk:drg-terminal, chk:drg-raindrops, chk:drg-cases-lab
assert (f(2.5 * G, 1), f(0.20 / 0.050, 1), f(2.0 * 0.10, 2)) == ("24.5", "4.0", "0.20")
assert (f((60 / 20) ** 2, 0), f(0.0020 * 20 ** 2, 2), f(8 + 2, 0)) == ("9", "0.80", "10")
assert (f(0.20 * G, 2), f(math.sqrt(0.10 * G / 0.010), 2), f(math.sqrt(4), 0)) == ("1.96", "9.90", "2")
assert (f(math.sqrt(9), 0), f(math.sqrt(60 * G / 25), 2)) == ("3", "4.85")
assert (f(3 * 0.996, 2), f(9 * 0.2, 1), f(0.60e-3 * G / 1.10 ** 2, 5)) == ("2.99", "1.8", "0.00486")


if __name__ == "__main__":
    print("wind:", {k: round(v, 3) for k, v in WD_F.items()}, "N")
    print(f"tunnel: b {TN_B:.6f} kg/m, F(25) {TN_F2:.4f} N, weight {TN_W:.4f} N, v_t {TN_VT:.3f} m/s")
    print(f"table tennis: W {PG_W * 1e3:.3f} mN, v_t {PG_VT:.4f}, at v_t/2 drag {PG_D2 * 1e3:.3f} mN "
          f"a {PG_A2:.4f}; at 12 m/s drag {PG_D3 * 1e3:.3f} mN, net up {(PG_D3 - PG_W) * 1e3:.3f} mN, a up {PG_A3:.3f}")
    print("steps by hand (t, v, F_D mN, F_net mN, a, v end):")
    for r in ST_ROWS:
        print("  ", r)
    print(f"  at 0.8 s: dt 0.2 full {ST_FULL:.4f}, dt 0.1 {ST_V01:.4f}, dt 0.001 {ST_V0001:.4f}, no air {ST_NOAIR:.3f}")
    print(f"formation: v_A {FM_VA:.3f}, v_B {FM_VB:.3f}, b_B {FM_B_B:.4f}, b_A {FM_B_A:.4f}, W_B {FM_WB:.2f}, "
          f"net {FM_NET:.2f} N, a {FM_NET / FM_BB:.3f}")
    print(f"descent: F_par {DS_PAR:.2f} N, v {DS_V:.3f} ({DS_V * 3.6:.1f} km/h), upright {DS_V2:.3f}, 100 kg {DS_V3:.3f}")
    print("rain:", [(d, GK[d], round(model(d), 3), round(100 * (model(d) / GK[d] - 1), 1)) for d in RN_D])
    print("drizzle:", [(d, GK[d], round(model(d), 3), round(GK[d] / model(d), 3)) for d in DZ_D],
          f"t(500 m) {DZ_H / GK[0.2]:.1f} s, drift {DZ_H / GK[0.2] * DZ_WIND:.0f} m")
    print(f"cargo: v0 {CG_V0:.3f}, v1 {CG_V1:.4f}, h {CG_H:.4f}, at once {CG_JUMP:.0f} N = {CG_JUMP / CG_W:.2f} W, "
          f"300 kg {CG_V2:.4f}")
    print(f"scale: hail 2 cm m {SC_H2[0]:.4e} b {SC_H2[1]:.4e} v {SC_H2[2]:.3f}; 4 cm v {SC_H4[2]:.3f}; toy {SC_TOY:.3f};"
          f" scale for 5 m/s {SC_SMALL:.5f} (1/{1 / SC_SMALL:.1f})")
    print(f"filters: v2 {[round(x, 4) for x in FL_V2]}, u {[round(x, 4) for x in FL_U]}, slope {FL_K:.2f} "
          f"({FL_KLO:.2f} to {FL_KHI:.2f}), b {FL_B:.5f} ({FL_BLO:.5f} to {FL_BHI:.5f}), one {FL_ONE:.5f}; eight: "
          f"line {FL_PRED8:.3f}, 99 % after {fall_dist(FL_M8, FL_B):.3f} m")
    print(f"slow motion: x{SM_K:.0f}, one case {LAB_V[0] / SM_K:.4f} m/s, b {LAB_B1 * SM_K ** 2:.4f} kg/m")
