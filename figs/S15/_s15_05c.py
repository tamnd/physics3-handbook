"""S15, Chapter 5 (Power), part W3: the numbers of the end matter, the answers of the check blocks in solutions.md
and every number of the problems in exercises.md (exr:pwr-...), with the simulated readings of exr:pwr-long-climb.
The numbers need no phb and no numpy, so `python3 _s15_05c.py` prints them all. g is \\const{g}, 9.81 m/s^2, and
g_n is \\const{g_n}, 9.80665 m/s^2, in the old definition of the metric horsepower. The machines, the prices and the
efficiencies in the problems are made-up but typical values; the splits of Bolt come from graubner2011, Table A, in
the data set berlin-2009-100m (data/S14/berlin-2009-100m/extract/splits_10m.csv), and his mass, 94 kg, is the
estimate of S14 (ex:snd-bolt). Every result is worked from unrounded intermediates; the asserts hold the printed
values.
"""

import math
import random

G = 9.81
G_N = 9.80665

# ---- check blocks ----
assert 50 * 4.0 == 200                                   # chk:pwr-ready 1, J
assert f"{50 * G * 3.0:.1f}" == "1471.5"                 # 2
assert 0.5 * 1000 * 20 ** 2 == 200000                    # 3
assert f"{0.40 * 20 ** 2:.0f}" == "160"                  # 4
assert 6000 / 20 == 300                                  # chk:pwr-energy-per-time 1
assert f"{75000 / 746:.1f}" == "100.5"                   # 3 (1 hp = 746 W, urone2022)
assert f"{1.5 * 2.0:.1f}" == "3.0" and f"{1.5 * 2.0 * 3.6:.1f}" == "10.8"   # 4
assert 500 * 2.0 == 1000                                 # chk:pwr-force-times-velocity 1
assert f"{100 * math.cos(math.radians(30)) * 1.5:.1f}" == "129.9"           # 2
assert 30000 / 10 == 3000 and 30000 / 30 == 1000         # 3
assert f"{0.40 * 40 ** 3:.0f}" == "25600"                # 4
assert 3 ** 3 == 27                                      # 5
assert 400 / 500 == 0.80 and 2.0 / 10 == 0.20 and 10 - 2.0 == 8.0   # chk:pwr-efficiency 1, 2
assert f"{0.50 * 0.80:.2f}" == "0.40" and f"{0.8 / 4.0:.2f}" == "0.20"  # 4, 5
assert f"{50 * G * 3.0 / 5.0:.1f}" == "294.3"            # chk:pwr-stairs-lab 1
CK_T = [6.1, 6.6, 6.0, 6.4, 6.4]                         # 2
assert f"{sum(CK_T) / 5:.2f}" == "6.30" and f"{(max(CK_T) - min(CK_T)) / 2:.2f}" == "0.30"
assert 9.0 / 6.0 == 1.5                                  # 5

# ---- exr:pwr-lift: a lift car of 800 kg rises 24 m at a steady speed in 16 s ----
LI_M, LI_H, LI_T = 800.0, 24.0, 16.0
LI_E = LI_M * G * LI_H
LI_P = LI_E / LI_T
LI_HP = LI_P / 746
LI_V = LI_H / LI_T
assert f"{LI_E:.0f}" == "188352" and f"{LI_P:.0f}" == "11772" and f"{LI_HP:.1f}" == "15.8"
assert LI_V == 1.5 and abs(LI_M * G * LI_V - LI_P) < 1e-9      # the same power as F v

# ---- exr:pwr-bill: three devices in one home, a price of 20 cents for each kW h ----
BI = [("kettle", 2.0, 0.25), ("fridge", 0.150, 8.0), ("TV", 0.120, 5.0)]   # kW, hours a day
BI_E = [p * h for _, p, h in BI]
BI_DAY = sum(BI_E)
BI_MONTH = 30 * BI_DAY
BI_MJ = 3.6 * BI_MONTH
BI_COST = 20 * BI_MONTH
BI_MEAN = 1000 * BI_DAY / 24
assert [f"{e:.2f}" for e in BI_E] == ["0.50", "1.20", "0.60"]
assert f"{BI_DAY:.2f}" == "2.30" and f"{BI_MONTH:.1f}" == "69.0" and f"{BI_MJ:.1f}" == "248.4"
assert f"{BI_COST:.0f}" == "1380" and f"{BI_MEAN:.1f}" == "95.8"
# the fridge, with the smallest-but-one power, uses the most energy
assert max(BI_E) == BI_E[1]

# ---- exr:pwr-horsepower: the metric horsepower and the horsepower ----
PS = 75 * G_N * 1.0                    # lifts 75 kg at 1 m/s
HP = 550 * 0.3048 * 4.448              # 550 foot pound-force each second
assert f"{PS:.2f}" == "735.50" and f"{HP:.1f}" == "745.7" and round(HP) == 746
HP_DIFF = (HP - PS) / PS
assert f"{100 * HP_DIFF:.1f}" == "1.4"
CAR = 90e3
assert f"{CAR / PS:.1f}" == "122.4" and f"{CAR / HP:.1f}" == "120.7" and round(CAR / 746) == 121
assert round(CAR / PS, -1) == round(CAR / HP, -1) == 120         # the same to two figures

# ---- exr:pwr-phone: a phone battery of about 15 W h, charged once a day, 80 % from the socket ----
PH_WH, PH_ETA, PH_DAYS, PH_PRICE = 15.0, 0.80, 365, 20
PH_DAY = PH_WH / PH_ETA                # W h from the socket each day
PH_YEAR = PH_DAY * PH_DAYS / 1000      # kW h
PH_COST = PH_PRICE * PH_YEAR
PH_KETTLE = PH_YEAR / 0.10
PH_J = PH_WH * 3600
PH_MEAN = PH_DAY / 24
assert f"{PH_J:.0f}" == "54000" and f"{PH_DAY:.2f}" == "18.75" and f"{PH_YEAR:.2f}" == "6.84"
assert f"{PH_COST:.0f}" == "137" and round(PH_KETTLE) == 68 and f"{PH_MEAN:.2f}" == "0.78"

# ---- exr:pwr-bolt-splits: Bolt in Berlin 2009 (graubner2011, Table A), gun times; push-off 0.146 s after the gun ----
BO_M, BO_REACT = 94.0, 0.146
BO_SPL = {10: 1.88, 20: 2.88, 30: 3.78, 50: 5.47, 60: 6.29, 70: 7.10}
BO_K0 = 0.5 * BO_M * (10 / (BO_SPL[10] - BO_REACT)) ** 2            # ex:pwr-bolt, 1563 J
BO_M0 = (BO_SPL[10] - BO_REACT) / 2                                 # 0.867 s after the push
assert round(BO_K0) == 1563 and f"{BO_M0:.3f}" == "0.867"
BO_TA, BO_TB = BO_SPL[20] - BO_SPL[10], BO_SPL[30] - BO_SPL[20]
BO_VA, BO_VB = 10 / BO_TA, 10 / BO_TB
BO_KA, BO_KB = 0.5 * BO_M * BO_VA ** 2, 0.5 * BO_M * BO_VB ** 2
BO_MA = (BO_SPL[10] + BO_SPL[20]) / 2 - BO_REACT                    # middles, after the push
BO_MB = (BO_SPL[20] + BO_SPL[30]) / 2 - BO_REACT
assert f"{BO_TA:.2f}" == "1.00" and f"{BO_TB:.2f}" == "0.90"
assert f"{BO_VA:.2f}" == "10.00" and f"{BO_VB:.2f}" == "11.11" and round(BO_KA) == 4700 and round(BO_KB) == 5802
assert f"{BO_MA:.3f}" == "2.234" and f"{BO_MB:.3f}" == "3.184"
BO_PA = (BO_KA - BO_K0) / (BO_MA - BO_M0)
BO_PB = (BO_KB - BO_KA) / (BO_MB - BO_MA)
assert f"{BO_MA - BO_M0:.3f}" == "1.367" and f"{BO_MB - BO_MA:.2f}" == "0.95"
assert round(BO_PA) == 2295 and round(BO_PB) == 1160
assert f"{BO_PA / 1000:.1f}" == "2.3" and f"{BO_PB / 1000:.1f}" == "1.2"
# the same with the printed rounded values: (4700 - 1563) / 1.367 and (5802 - 4700) / 0.95
assert round((4700 - 1563) / 1.367) == 2295 and round((5802 - 4700) / 0.95) == 1160
BO_T1, BO_T2 = BO_SPL[60] - BO_SPL[50], BO_SPL[70] - BO_SPL[60]
assert f"{BO_T1:.2f}" == "0.82" and f"{BO_T2:.2f}" == "0.81"
BO_V1, BO_V2 = 10 / BO_T1, 10 / BO_T2
BO_K1, BO_K2 = 0.5 * BO_M * BO_V1 ** 2, 0.5 * BO_M * BO_V2 ** 2
BO_DK = BO_K2 - BO_K1
assert f"{BO_V1:.2f}" == "12.20" and f"{BO_V2:.2f}" == "12.35"
assert round(BO_K1) == 6990 and round(BO_K2, -1) == 7160 and round(BO_DK) == 174
# each split to 0.02 s (graubner2011), so a 10 m time to 0.04 s at worst; K goes as v^2, so twice the percentage
BO_REL_T = 0.04 / BO_T2
BO_REL_K = 2 * BO_REL_T
BO_DKUNC = BO_REL_K * BO_K2
assert f"{100 * BO_REL_T:.1f}" == "4.9" and round(100 * BO_REL_K) == 10 and round(BO_DKUNC, -2) == 700
assert BO_DK < BO_DKUNC / 3
# the power against drag, with an assumed b = 0.30 kg/m (the upright cyclist of S14 sec:drg-air-pushes)
BO_B = 0.30
BO_FD = BO_B * BO_V2 ** 2
BO_PD = BO_B * BO_V2 ** 3
assert f"{BO_FD:.1f}" == "45.7" and round(BO_PD) == 565 and round(BO_PD, -1) == 560
BO_START = 1.8e3                       # ex:pwr-bolt, mean power in the first 10 m
assert f"{BO_START / BO_PD:.1f}" == "3.2"

# ---- exr:pwr-crane: a crane lifts 1200 kg at a steady 0.50 m/s ----
CR_M, CR_V, CR_H, CR_ETA = 1200.0, 0.50, 30.0, 0.80
CR_T = CR_M * G
CR_P = CR_T * CR_V
CR_TIME = CR_H / CR_V
CR_W = CR_P * CR_TIME
CR_IN = CR_P / CR_ETA
assert f"{CR_T:.0f}" == "11772" and f"{CR_P:.0f}" == "5886" and CR_TIME == 60
assert f"{CR_W:.0f}" == "353160" and abs(CR_W - CR_M * G * CR_H) < 1e-6 and f"{CR_IN:.1f}" == "7357.5"
CR_V2 = CR_P / (600 * G)
assert f"{CR_V2:.2f}" == "1.00"

# ---- exr:pwr-tow: a rope tow pulls a skier of 70 kg up a slope of 15 deg at a steady 2.5 m/s ----
TO_M, TO_SL, TO_F, TO_TH, TO_V = 70.0, 15.0, 250.0, 20.0, 2.5
TO_P = TO_F * TO_V * math.cos(math.radians(TO_TH))
TO_UG = TO_M * G * TO_V * math.sin(math.radians(TO_SL))      # U_g gained each second
TO_TH_P = TO_P - TO_UG
assert f"{TO_P:.1f}" == "587.3" and f"{TO_UG:.1f}" == "444.3" and round(TO_TH_P) == 143
TO_FF = TO_TH_P / TO_V                                       # the friction force that this needs
assert f"{TO_FF:.1f}" == "57.2"
TO_TIME = 400 / TO_V                                         # a tow 400 m long
TO_E = TO_P * TO_TIME
assert TO_TIME == 160 and round(TO_E / 1000) == 94

# ---- exr:pwr-rolling: rolling resistance F_r = 300 N with b = 0.40 kg/m ----
RO_FR, RO_B = 300.0, 0.40
def ro_p(v):
    return RO_FR * v + RO_B * v ** 3
assert ro_p(25) == 13750 and ro_p(50) == 65000
assert f"{RO_B * 25 ** 3:.0f}" == "6250" and f"{RO_B * 50 ** 3:.0f}" == "50000"
RO_D25, RO_D50 = RO_B * 25 ** 3 / ro_p(25), RO_B * 50 ** 3 / ro_p(50)
assert round(100 * RO_D25) == 45 and round(100 * RO_D50) == 77
RO_EQ = math.sqrt(RO_FR / RO_B)
assert f"{RO_EQ:.1f}" == "27.4"
lo, hi = 0.0, 100.0
for _ in range(60):                    # the top speed for 50 kW at the wheels, by halving
    mid = (lo + hi) / 2
    lo, hi = (mid, hi) if ro_p(mid) < 50e3 else (lo, mid)
RO_TOP = lo
assert f"{RO_TOP:.2f}" == "45.02" and round(ro_p(45)) == 49950 and round(ro_p(46)) == 52734
assert f"{(50e3 / RO_B) ** (1 / 3):.1f}" == "50.0"            # without rolling, as ex:pwr-topspeed
RO_SHARE = RO_FR * RO_TOP / 50e3
assert round(100 * RO_SHARE) == 27

# ---- exr:pwr-pump: a pump of efficiency 0.60 takes in 400 W and lifts 1500 kg of water 12 m ----
PU_ETA, PU_IN, PU_M, PU_H = 0.60, 400.0, 1500.0, 12.0
PU_E = PU_M * G * PU_H
PU_OUT = PU_ETA * PU_IN
PU_T = PU_E / PU_OUT
PU_EIN = PU_IN * PU_T
PU_KWH = PU_EIN / 3.6e6
assert f"{PU_E:.0f}" == "176580" and PU_OUT == 240 and f"{PU_T:.2f}" == "735.75" and f"{PU_T / 60:.1f}" == "12.3"
assert f"{PU_EIN:.0f}" == "294300" and f"{PU_KWH:.4f}" == "0.0818" and f"{PU_EIN - PU_E:.0f}" == "117720"

# ---- exr:pwr-ebike: charger 0.90, battery 0.95, motor 0.80, for each 1000 J from the socket ----
EB = [0.90, 0.95, 0.80]
EB_ETA = EB[0] * EB[1] * EB[2]
assert f"{EB_ETA:.3f}" == "0.684"
EB_LOSS, keep = [], 1000.0
for e in EB:
    EB_LOSS.append(keep * (1 - e))
    keep *= e
EB_USE = keep
assert [round(x) for x in EB_LOSS] == [100, 45, 171] and round(EB_USE) == 684
assert abs(sum(EB_LOSS) + EB_USE - 1000) < 1e-9
EB_W = 50.0                            # mm, the width of the band that comes in
assert [round(EB_W * x / 1000, 2) for x in EB_LOSS + [EB_USE]] == [5.0, 2.25, 8.55, 34.2]
EB_BETTER = 0.95 * EB[1] * EB[2]       # a charger of 95 %
assert f"{EB_BETTER:.3f}" == "0.722"
EB_RIDE = 200 * 3600 / 3.6e6           # 200 W at the wheel for 1.0 h, in kW h
EB_SOCK = EB_RIDE / EB_ETA
assert EB_RIDE == 0.2 and f"{EB_SOCK:.3f}" == "0.292" and f"{20 * EB_SOCK:.1f}" == "5.8"

# ---- exr:pwr-perpetual: motor 0.90 drives a generator 0.85 that charges a battery 0.95 ----
PE = [0.90, 0.85, 0.95]
PE_ETA = PE[0] * PE[1] * PE[2]
assert f"{PE_ETA:.5f}" == "0.72675" and f"{PE_ETA:.2f}" == "0.73"
PE_LEFT = [1000 * PE_ETA ** n for n in range(1, 4)]
assert [round(x) for x in PE_LEFT] == [727, 528, 384]       # below half after the third trip
PE_TEN = 1000 * PE_ETA ** 10
assert round(PE_TEN) == 41

# ---- exr:pwr-long-climb: simulated readings, three flights ----
LC_SEED = 1
LC_M, LC_N, LC_STEP = 62.0, 48, 0.165
LC_DH = LC_N * LC_STEP
LC_TRUE, LC_SIG = 24.0, 0.4
_r = random.Random(LC_SEED)
LC_T = [round(_r.gauss(LC_TRUE, LC_SIG), 2) for _ in range(5)]
assert LC_T == [24.52, 24.58, 24.03, 23.69, 23.56]
LC_MEAN = sum(LC_T) / 5
LC_HALF = (max(LC_T) - min(LC_T)) / 2
assert f"{LC_DH:.2f}" == "7.92" and f"{sum(LC_T):.2f}" == "120.38" and f"{LC_MEAN:.3f}" == "24.076"
assert f"{LC_HALF:.2f}" == "0.51"
LC_TR, LC_DT = 24.1, 0.5
assert round(LC_HALF, 1) == LC_DT and round(LC_MEAN, 1) == LC_TR
LC_E = LC_M * G * LC_DH
LC_P = LC_E / LC_TR
LC_RT = LC_DT / LC_TR
LC_DP = LC_P * LC_RT
assert f"{LC_E:.1f}" == "4817.1" and f"{LC_P:.1f}" == "199.9" and f"{100 * LC_RT:.2f}" == "2.07"
assert round(LC_P) == 200 and round(LC_DP) == 4
LC_RM, LC_RH = 0.5 / LC_M, 0.001 / LC_STEP
assert f"{100 * LC_RM:.1f}" == "0.8" and f"{100 * LC_RH:.1f}" == "0.6"
LC_RALL = LC_RT + LC_RM + LC_RH
assert f"{100 * LC_RALL:.1f}" == "3.5" and round(LC_P * LC_RALL) == 7
LC_SHORT = 0.3 / 8.0                   # the time of the lab in sec:pwr-stairs-lab, 3.75 %
assert f"{100 * LC_SHORT:.2f}" == "3.75"
LC_BODY = LC_P / 0.20
assert round(LC_BODY, -1) == 1000

# ---- exr:pwr-claims ----
CL_PULL_OUT, CL_PULL_IN = 100 * G * 1.0, 250 * 4.0     # 100 kg up 1.0 m; 250 N over 4.0 m of rope
assert f"{CL_PULL_OUT:.0f}" == "981" and CL_PULL_IN == 1000 and f"{CL_PULL_OUT / CL_PULL_IN:.3f}" == "0.981"
CL_RUN = 55 * G * 0.20                 # she rises 0.20 m each second, so U_g grows by this many watts
assert f"{CL_RUN:.1f}" == "107.9"

if __name__ == "__main__":
    print(f"lift: E = {LI_E:.1f} J, P = {LI_P:.2f} W = {LI_HP:.3f} hp")
    print(f"bill: {BI_E} kW h a day, {BI_DAY:.3f} a day, {BI_MONTH:.2f} kW h = {BI_MJ:.2f} MJ, {BI_COST:.1f} cents,"
          f" mean {BI_MEAN:.2f} W")
    print(f"horsepower: PS = {PS:.4f} W, hp = {HP:.3f} W, diff {100 * HP_DIFF:.3f} %, 90 kW = {CAR / PS:.2f} PS"
          f" = {CAR / HP:.2f} hp")
    print(f"phone: {PH_J:.0f} J, {PH_DAY:.3f} W h a day, {PH_YEAR:.4f} kW h a year, {PH_COST:.2f} cents,"
          f" {PH_KETTLE:.2f} boils, mean {PH_MEAN:.3f} W")
    print(f"bolt: K0 {BO_K0:.2f} J, v {BO_VA:.4f}, {BO_VB:.4f}, K {BO_KA:.2f}, {BO_KB:.2f} J, middles {BO_MA:.3f},"
          f" {BO_MB:.3f} s, P {BO_PA:.1f}, {BO_PB:.1f} W")
    print(f"bolt: t {BO_T1:.2f}, {BO_T2:.2f} s, v {BO_V1:.4f}, {BO_V2:.4f} m/s, K {BO_K1:.1f}, {BO_K2:.1f} J,"
          f" dK {BO_DK:.1f} J, rel t {100 * BO_REL_T:.2f} %, rel K {100 * BO_REL_K:.2f} %, unc K {BO_DKUNC:.1f} J,"
          f" F_D {BO_FD:.2f} N, P_D {BO_PD:.1f} W, start/drag {BO_START / BO_PD:.3f}")
    print(f"crane: T {CR_T:.1f} N, P {CR_P:.1f} W, {CR_TIME} s, W {CR_W:.1f} J, in {CR_IN:.2f} W, v2 {CR_V2:.4f}")
    print(f"tow: P {TO_P:.3f} W, U_g rate {TO_UG:.3f} W, thermal {TO_TH_P:.3f} W, friction {TO_FF:.3f} N,"
          f" E {TO_E:.0f} J")
    print(f"rolling: P(25) {ro_p(25):.0f}, P(50) {ro_p(50):.0f}, equal at {RO_EQ:.4f} m/s, top {RO_TOP:.4f} m/s,"
          f" rolling share {100 * RO_SHARE:.2f} %")
    print(f"pump: E {PU_E:.1f} J, out {PU_OUT:.1f} W, t {PU_T:.3f} s = {PU_T / 60:.3f} min, in {PU_EIN:.1f} J"
          f" = {PU_KWH:.5f} kW h")
    print(f"ebike: eta {EB_ETA:.4f}, losses {[round(x, 2) for x in EB_LOSS]}, useful {EB_USE:.2f},"
          f" socket {EB_SOCK:.4f} kW h")
    print(f"perpetual: {PE_ETA:.5f}, left {[round(x, 1) for x in PE_LEFT]}, after 10 {PE_TEN:.1f} J")
    print(f"long climb: dh {LC_DH:.3f}, T {LC_T}, mean {LC_MEAN:.4f}, half {LC_HALF:.3f}, E {LC_E:.3f} J,"
          f" P {LC_P:.3f} W, rel {100 * LC_RT:.3f} %, dP {LC_DP:.3f} W, m {100 * LC_RM:.3f} %, h {100 * LC_RH:.3f} %,"
          f" all {100 * LC_RALL:.3f} % = {LC_P * LC_RALL:.2f} W, body {LC_BODY:.1f} W")
    print(f"claims: pulley out {CL_PULL_OUT:.1f} J, in {CL_PULL_IN:.0f} J; runner U_g rate {CL_RUN:.2f} W")
