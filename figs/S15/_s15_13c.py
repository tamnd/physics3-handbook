"""S15, Chapter 13 (Fluids in motion), end matter: the numbers of the solutions, checked, and the data of the two
problem figures. Run this file to print the numbers.

g = 9.81 m/s^2; fresh water 1000 kg/m^3; the air 101 kPa. Densities from College Physics 2e, Table 11.1 (Section
11.2): sea water 1025, ice 917, gold 19 320, copper 8800 and blood 1050 kg/m^3. Every printed string is asserted.
Where a solution works on with a rounded result, the rounded value is checked too.

- the answers of the five check boxes (chk:flu-ready, chk:flu-pressure, chk:flu-buoyancy, chk:flu-continuity,
  chk:flu-bernoulli), computed again here and compared with CHK_* of _s15_13a.py and _s15_13b.py;
- exr:flu-heel: a person of 55 kg on one heel of 1.5 cm^2, and an elephant of 5000 kg on four feet of 0.12 m^2
  each (HL_*);
- exr:flu-tower: a water tower with its surface 25 m above a tap on the ground and 16 m above a tap 9.0 m up;
  the height for 150 kPa above the air (TW_*);
- exr:flu-iceberg (fig:flu-exr-iceberg): ice in sea water; an iceberg of 2.0e4 m^3 (IB_*);
- exr:flu-statue: a statue that reads 4.83 N in air and 4.58 N in fresh water, read to 0.01 N (SG_*);
- exr:flu-nozzle: a hose 1.6 cm across at 1.2 m/s, a nozzle 0.50 cm across, and a can of 8.0 L (NZ_*);
- exr:flu-stream: a stream from a tap 1.2 cm across at 0.40 m/s, 5.0 cm and 20 cm below the tap (TS_*);
- exr:flu-artery: blood at 0.30 m/s in an artery 4.0 mm across that narrows to 2.0 mm (AR_*);
- exr:flu-best-hole (fig:flu-exr-best-hole): a tank on the floor with water 1.00 m deep and holes 0.25 m,
  0.50 m and 0.75 m above the floor (BH_*).
"""

import math

from _s15_13a import CHK_BUOYANCY, CHK_PRESSURE, CHK_READY, P0, RHO_W, buoyant, depth_p
from _s15_13b import CHK_BERN, CHK_CONT, RHO, area

G = 9.81
assert RHO == RHO_W == 1000.0 and P0 == 101e3

RHO_SEA = 1025.0              # kg/m^3, sea water (Table 11.1: 1.025e3)
RHO_ICE = 917.0               # kg/m^3, ice at 0 C (Table 11.1: 0.917e3)
RHO_GOLD = 19.32e3            # kg/m^3 (Table 11.1)
RHO_CU = 8.8e3                # kg/m^3, copper (Table 11.1)
RHO_BLOOD = 1050.0            # kg/m^3, whole blood (Table 11.1: 1.05e3)


def s(x, fmt):
    return format(x, fmt)


# ------------------------------------------------------------------------------------------- check boxes
# chk:flu-ready
assert s(2.0 * G, ".1f") == "19.6" == CHK_READY[1]
assert (s(0.30 * 0.20, ".3f"), s(math.pi * 0.10 ** 2, ".4f")) == ("0.060", "0.0314") == CHK_READY[2]
assert (s(0.5 * 0.50 * 4.0 ** 2, ".1f"), s(0.50 * G * 2.0, ".2f")) == ("4.0", "9.81") == CHK_READY[3]
assert s(math.sqrt(2 * G * 5.0), ".2f") == "9.90" == CHK_READY[4]
RD_T = math.sqrt(2 * 0.80 / G)
assert s(RD_T, ".3f") == "0.404" and s(2.0 * RD_T, ".2f") == "0.81" == CHK_READY[5]
assert s(2.0 * 0.404, ".2f") == "0.81"                                   # the printed time
assert (s(math.sqrt(0.49), ".2f"), s(math.sqrt(19.6), ".2f")) == ("0.70", "4.43") == CHK_READY[6]
# chk:flu-pressure
assert (s(20 / 1.0e-4, ".1e"), s(20 / 1.0e-7, ".1e")) == ("2.0e+05", "2.0e+08") == CHK_PRESSURE[1]
assert (s(RHO * G * 2.0 / 1e3, ".1f"), s(depth_p(2.0) / 1e3, ".0f")) == ("19.6", "121") == CHK_PRESSURE[2]
assert s(101 + 19.6, ".0f") == "121"
assert s(2 * P0 / (RHO * G), ".1f") == "20.6" == CHK_PRESSURE[3]
assert s(202e3 / (1000 * 9.81), ".1f") == "20.6"
assert s(RHO * G * 0.50 / 1e3, ".1f") == "4.9"                           # chk:flu-pressure 4, both bottoms
# chk:flu-buoyancy
assert s(buoyant(2.0e-3), ".1f") == "19.6" == CHK_BUOYANCY[1]
assert s(600 / RHO, ".2f") == "0.60" == CHK_BUOYANCY[2]
assert (s(2.70 - 1.70, ".2f"), s(RHO * 2.70 / (2.70 - 1.70), ".0f")) == ("1.00", "2700") == CHK_BUOYANCY[3]
# chk:flu-continuity
assert s(0.80 * 5.0 / 2.0, ".1f") == "2.0" == s(CHK_CONT["1"], ".1f")
assert s(5.0e-4 * 0.80, ".1e") == "4.0e-04" == s(CHK_CONT["2"], ".1e")
assert s(4.0e-4 * 1000 * 60, ".0f") == "24" == s(CHK_CONT["2L"], ".0f")
assert abs(CHK_CONT["3"] - 1 / 9) < 1e-12
assert s(10e-3 / 40, ".1e") == "2.5e-04" == s(CHK_CONT["4"], ".1e")
# chk:flu-bernoulli
assert s(0.5 * RHO * (3.0 ** 2 - 1.0 ** 2), ".0f") == "4000" == s(CHK_BERN["1"], ".0f")
assert s(math.sqrt(2 * G * 0.80), ".2f") == "3.96" == s(CHK_BERN["3"], ".2f")
assert CHK_BERN["4"] == 4

# ------------------------------------------------------------------------------------------- exr:flu-heel
HL_M, HL_A = 55.0, 1.5e-4     # kg; m^2, the heel (1.5 cm^2)
HL_ME, HL_AE = 5000.0, 0.12   # kg; m^2, each of the four feet
HL_F = HL_M * G
HL_P = HL_F / HL_A
HL_FE = HL_ME * G
HL_PE = HL_FE / (4 * HL_AE)
assert s(1.5 / 1e4, ".1e") == "1.5e-04"
assert s(HL_F, ".2f") == "539.55" and s(HL_F, ".0f") == "540"
assert s(HL_P, ".2e") == "3.60e+06" and s(540 / 1.5e-4, ".1e") == "3.6e+06"
assert s(HL_FE, ".0f") == "49050" and s(HL_FE, ".1e") == "4.9e+04" and s(4 * HL_AE, ".2f") == "0.48"
assert s(HL_PE, ".3e") == "1.022e+05" and s(4.9e4 / 0.48, ".2e") == "1.02e+05"
assert s(HL_P / HL_PE, ".0f") == "35" and s(3.6e6 / 1.02e5, ".0f") == "35"
assert s(1.02e5 / P0, ".2f") == "1.01"                                    # the elephant's foot and the air

# ------------------------------------------------------------------------------------------- exr:flu-tower
TW_H1, TW_UP, TW_NEED = 25.0, 9.0, 150e3   # m; m; Pa above the air
TW_H2 = TW_H1 - TW_UP
TW_X1 = RHO * G * TW_H1
TW_X2 = RHO * G * TW_H2
TW_HN = TW_NEED / (RHO * G)
assert s(TW_H2, ".0f") == "16"
assert s(TW_X1, ".0f") == "245250" and s(TW_X1 / 1e3, ".0f") == "245" and s(depth_p(TW_H1) / 1e3, ".0f") == "346"
assert s(101 + 245, ".0f") == "346"
assert s(TW_X2, ".0f") == "156960" and s(TW_X2 / 1e3, ".0f") == "157" and s(depth_p(TW_H2) / 1e3, ".0f") == "258"
assert s(101 + 157, ".0f") == "258"
assert s(TW_X1 - TW_X2, ".0f") == "88290" and s(245 - 157, ".0f") == "88"
assert s(TW_HN, ".1f") == "15.3"

# ------------------------------------------------------------------------------------------- exr:flu-iceberg
IB_V = 2.0e4                  # m^3, the whole iceberg
IB_FR = RHO_ICE / RHO_SEA     # the part under the surface
IB_M = RHO_ICE * IB_V
IB_W = IB_M * G
IB_VU = IB_W / (RHO_SEA * G)
assert s(IB_FR, ".4f") == "0.8946" and s(IB_FR, ".3f") == "0.895" and s(1 - IB_FR, ".3f") == "0.105"
assert s(IB_M, ".3e") == "1.834e+07" and s(IB_M, ".2e") == "1.83e+07"
assert s(IB_W, ".2e") == "1.80e+08" and s(1.83e7 * G, ".2e") == "1.80e+08"
assert s(IB_VU, ".0f") == "17893" and s(IB_VU, ".2e") == "1.79e+04" and s(0.895 * IB_V, ".2e") == "1.79e+04"
assert s(1.80e8 / (RHO_SEA * G), ".2e") == "1.79e+04"
assert s(IB_V - IB_VU, ".0f") == "2107" and s(2.0e4 - 1.79e4, ".1e") == "2.1e+03"
assert s(RHO_ICE / RHO, ".3f") == "0.917"                                 # in fresh water
# the figure: the outline of the iceberg, a block of unit width, with the water line at y = 0
IB_TOP = 1 - IB_FR            # the height above the water, for a total height of 1

# ------------------------------------------------------------------------------------------- exr:flu-statue
SG_AIR, SG_WAT, SG_ERR = 4.83, 4.58, 0.01   # N, the readings and their reading step
SG_FB = SG_AIR - SG_WAT
SG_RHO = RHO * SG_AIR / SG_FB
SG_V = SG_FB / (RHO * G)
SG_M = SG_AIR / G
assert s(SG_FB, ".2f") == "0.25"
assert s(SG_RHO, ".0f") == "19320" and s(SG_RHO, ".1e") == "1.9e+04"
assert s(SG_V, ".3e") == "2.548e-05" and s(SG_V, ".1e") == "2.5e-05" and s(SG_V * 1e6, ".0f") == "25"
assert s(SG_M, ".3f") == "0.492" and s(SG_M / SG_V, ".0f") == "19320"
SG_LO = RHO * SG_AIR / (SG_FB + SG_ERR)
SG_HI = RHO * SG_AIR / (SG_FB - SG_ERR)
assert s(SG_FB + SG_ERR, ".2f") == "0.26" and s(SG_FB - SG_ERR, ".2f") == "0.24"
assert s(SG_LO, ".3e") == "1.858e+04" and s(SG_LO, ".2e") == "1.86e+04"
assert s(SG_HI, ".2e") == "2.01e+04"
assert s(RHO_GOLD / 1e3, ".2f") == "19.32" and s(SG_AIR * RHO / RHO_GOLD, ".2f") == "0.25"
SG_FB_CU = SG_AIR * RHO / RHO_CU
assert s(SG_FB_CU, ".3f") == "0.549" and s(SG_AIR - SG_FB_CU, ".2f") == "4.28" and s(4.83 - 0.549, ".2f") == "4.28"

# ------------------------------------------------------------------------------------------- exr:flu-nozzle
NZ_D1, NZ_V1, NZ_D2, NZ_CAN = 0.016, 1.2, 0.0050, 8.0e-3   # m, m/s, m, m^3
NZ_A1, NZ_A2 = area(NZ_D1), area(NZ_D2)
NZ_Q = NZ_A1 * NZ_V1
NZ_V2 = NZ_Q / NZ_A2
assert s(NZ_A1, ".4e") == "2.0106e-04" and s(NZ_A1, ".2e") == "2.01e-04"
assert s(NZ_Q, ".2e") == "2.41e-04" and s(2.01e-4 * 1.2, ".2e") == "2.41e-04"
assert s(NZ_Q * 6e4, ".1f") == "14.5" and s(2.41e-4 * 6e4, ".1f") == "14.5"
assert s(NZ_A2, ".2e") == "1.96e-05"
assert s(NZ_V2, ".3f") == "12.288" and s(NZ_V2, ".1f") == "12.3" and s(2.41e-4 / 1.96e-5, ".1f") == "12.3"
assert s((NZ_D1 / NZ_D2) ** 2, ".2f") == "10.24"
assert s(NZ_CAN / NZ_Q, ".0f") == "33" and s(8.0e-3 / 2.41e-4, ".0f") == "33"

# ------------------------------------------------------------------------------------------- exr:flu-stream
TS_D0, TS_V0 = 0.012, 0.40    # m, m/s at the tap
TS_Y = (0.050, 0.20)          # m, the two falls
TS_A0 = area(TS_D0)
TS_Q = TS_A0 * TS_V0
TS_V = tuple(math.sqrt(TS_V0 ** 2 + 2 * G * y) for y in TS_Y)
TS_D = tuple(TS_D0 * math.sqrt(TS_V0 / v) for v in TS_V)
assert s(TS_A0, ".2e") == "1.13e-04" and s(TS_Q, ".2e") == "4.52e-05" and s(1.13e-4 * 0.40, ".2e") == "4.52e-05"
assert s(TS_Q * 6e4, ".2f") == "2.71" and s(4.52e-5 * 6e4, ".2f") == "2.71"
assert s(TS_V0 ** 2 + 2 * G * TS_Y[0], ".3f") == "1.141" and s(TS_V0 ** 2 + 2 * G * TS_Y[1], ".3f") == "4.084"
assert tuple(s(v, ".2f") for v in TS_V) == ("1.07", "2.02")
assert tuple(s(d * 100, ".2f") for d in TS_D) == ("0.73", "0.53")
assert s(1.2 * math.sqrt(0.40 / 1.07), ".2f") == "0.73" and s(1.2 * math.sqrt(0.40 / 2.02), ".2f") == "0.53"
assert s(1.2 - 0.73, ".2f") == "0.47" and s(0.73 - 0.53, ".2f") == "0.20"

# ------------------------------------------------------------------------------------------- exr:flu-artery
AR_D1, AR_D2, AR_V1 = 4.0e-3, 2.0e-3, 0.30   # m, m, m/s
AR_V2 = AR_V1 * (AR_D1 / AR_D2) ** 2
AR_DP = 0.5 * RHO_BLOOD * (AR_V2 ** 2 - AR_V1 ** 2)
assert s(AR_V2, ".1f") == "1.2"
assert s(AR_DP, ".2f") == "708.75" and s(AR_DP, ".0f") == "709" and s(AR_DP / 1e3, ".2f") == "0.71"
assert s(0.5 * 1050 * (1.2 ** 2 - 0.30 ** 2), ".0f") == "709" and s(1.2 ** 2 - 0.30 ** 2, ".2f") == "1.35"

# ------------------------------------------------------------------------------------------- exr:flu-best-hole
BH_D = 1.00                   # m, the water above the floor
BH_H = (0.25, 0.50, 0.75)     # m, the holes above the floor
BH_R = tuple(2 * math.sqrt((BH_D - hh) * hh) for hh in BH_H)
assert tuple(s(r, ".3f") for r in BH_R) == ("0.866", "1.000", "0.866")
assert tuple(s(r, ".2f") for r in BH_R) == ("0.87", "1.00", "0.87")
assert s(0.75 * 0.25, ".4f") == "0.1875" and s(0.50 * 0.50, ".2f") == "0.25"
BH_V = math.sqrt(2 * G * 0.50)
BH_T = math.sqrt(2 * 0.50 / G)
assert s(BH_V, ".2f") == "3.13" and s(BH_T, ".3f") == "0.319" and s(3.13 * 0.319, ".2f") == "1.00"
for hh in (0.1, 0.2, 0.3, 0.4, 0.6, 0.8, 0.9):   # hH = ((h + H)^2 - (h - H)^2)/4 is largest at h = H
    h = BH_D - hh
    assert abs(h * hh - ((h + hh) ** 2 - (h - hh) ** 2) / 4) < 1e-12 and h * hh < 0.25

if __name__ == "__main__":
    print(f"heel: F = {HL_F:.2f} N, p = {HL_P:.4e} Pa; elephant F = {HL_FE:.0f} N, p = {HL_PE:.4e} Pa, "
          f"ratio {HL_P / HL_PE:.2f}")
    print(f"tower: {TW_X1:.0f} Pa and {TW_X2:.0f} Pa above the air; {TW_HN:.3f} m for 150 kPa")
    print(f"iceberg: part under {IB_FR:.4f}, m = {IB_M:.4e} kg, W = {IB_W:.4e} N, V under {IB_VU:.1f} m^3")
    print(f"statue: F_B = {SG_FB:.3f} N, rho = {SG_RHO:.1f}, V = {SG_V:.4e} m^3, m = {SG_M:.4f} kg, "
          f"range {SG_LO:.0f} to {SG_HI:.0f}; copper F_B {SG_FB_CU:.4f} N")
    print(f"nozzle: A1 = {NZ_A1:.4e}, Q = {NZ_Q:.4e} m^3/s = {NZ_Q * 6e4:.3f} L/min, A2 = {NZ_A2:.4e}, "
          f"v2 = {NZ_V2:.3f} m/s, can {NZ_CAN / NZ_Q:.2f} s")
    print(f"stream: Q = {TS_Q:.4e} m^3/s = {TS_Q * 6e4:.3f} L/min, v = {TS_V[0]:.4f}, {TS_V[1]:.4f} m/s, "
          f"d = {TS_D[0] * 100:.4f}, {TS_D[1] * 100:.4f} cm")
    print(f"artery: v2 = {AR_V2:.2f} m/s, drop {AR_DP:.2f} Pa")
    print(f"best hole: R = {', '.join(f'{r:.4f}' for r in BH_R)} m; middle v = {BH_V:.4f}, t = {BH_T:.4f}")
