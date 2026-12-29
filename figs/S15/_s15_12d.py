"""S15, Chapter 12 (Angular momentum), the lab (sec:amo-chair-lab), the misconceptions (sec:amo-misconceptions)
and their end matter: every number, checked. Run this file to print the numbers.

Rates are in rad/s; a counterclockwise turn seen from above is positive. No value of g is needed.

- the chair model (fig:amo-chair, the still of the moving figure amo-chair; these are the start numbers of
  amo-chair): a person on a swivel chair, I = CH_I0 with the arms in and no bottles, plus CH_DI_ARMS more with the
  arms out (round values, an estimate: a rough rod model of the arms is checked below), plus two bottles of CH_M
  held at CH_R_IN or CH_R_OUT from the axis, start rate CH_W0 with the arms out (CH_*);
- the method: runs with bottles and runs without, the same arm motion, solved for I of the person and chair; the
  bottles-only method that leaves out the arms, and the uncertainty for readings good to 0.05 rad/s (MTH_*);
- the simulated lab (tbl:amo-lab-readings, fig:amo-lab-plot): the same model with a steady friction torque, a pull
  of CH_PULL s, readings 0.1 s before and 0.1 s after the pull, a Gaussian scatter of LAB_SIGMA, seed LAB_SEED;
  run 1 with bottles is also the trace of the plot (LAB_*);
- chk:amo-chair-lab (CHK_*), the quick tests of the four misconceptions (MIS_*), and the new problems (EXR_*).
"""

import math
import random

try:
    from phb.figlib import style
except ImportError:
    style = None


def s(x, fmt):
    return format(x, fmt)


# ------------------------------------------------------------------------------------------- the chair model
CH_I0 = 3.0                   # kg m^2, the person and the chair, arms in, no bottles (round value, an estimate)
CH_DI_ARMS = 1.2              # kg m^2, more when the arms are out (round value, an estimate)
CH_M = 0.52                   # kg, one bottle of 0.5 L of water with its plastic
CH_R_OUT = 0.70               # m, a bottle from the axis, arms out
CH_R_IN = 0.20                # m, a bottle from the axis, arms in (hands at the chest)
CH_W0 = 1.5                   # rad/s, the start rate with the arms and bottles out
CH_W_MAX = 3.0                # rad/s, the fast rate must stay below this


def chair_i(r, bottles=True):
    """I of the person, the chair and (if bottles) two bottles, with the hands at r from the axis. Between r_in and
    r_out the arm term grows in step with r^2, like the bottles; it is 0 at r_in and CH_DI_ARMS at r_out."""
    arms = CH_DI_ARMS * (r ** 2 - CH_R_IN ** 2) / (CH_R_OUT ** 2 - CH_R_IN ** 2)
    return CH_I0 + arms + (2 * CH_M * r ** 2 if bottles else 0.0)


CH_B_OUT = 2 * CH_M * CH_R_OUT ** 2           # the two bottles out
CH_B_IN = 2 * CH_M * CH_R_IN ** 2             # the two bottles in
CH_I_OUT = chair_i(CH_R_OUT)
CH_I_IN = chair_i(CH_R_IN)
CH_L = CH_I_OUT * CH_W0
CH_W_IN = CH_L / CH_I_IN
CH_K_OUT = CH_L ** 2 / (2 * CH_I_OUT)          # eq:amo-krot
CH_K_IN = CH_L ** 2 / (2 * CH_I_IN)
CH_WORK = CH_K_IN - CH_K_OUT                   # the work of the arms
CH_K1 = CH_I_OUT / CH_I_IN                     # the ratio w_in / w_out with bottles
CH_K0 = chair_i(CH_R_OUT, False) / chair_i(CH_R_IN, False)   # and without
assert abs(CH_I_OUT - (CH_I0 + CH_DI_ARMS + CH_B_OUT)) < 1e-12 and abs(CH_I_IN - (CH_I0 + CH_B_IN)) < 1e-12
assert CH_W_IN < CH_W_MAX and CH_K_IN > CH_K_OUT
assert CH_DI_ARMS > 2 * (CH_B_OUT - CH_B_IN)  # the arms change I more than the bottles do

# a rough check of CH_DI_ARMS: each arm a rod of 3.5 kg from the shoulder, 0.18 m from the axis, to the hand at
# r_out (I = m (a^2 + a b + b^2)/3 for a rod from a to b off its end axis); arms in, the mass at about 0.2 m
ARM_M, ARM_SH = 3.5, 0.18
_arm_out = 2 * ARM_M * (ARM_SH ** 2 + ARM_SH * CH_R_OUT + CH_R_OUT ** 2) / 3
_arm_in = 2 * ARM_M * 0.2 ** 2
assert 1.0 < _arm_out - _arm_in < 1.4         # 1.2 is a fair round value
# a rough check of CH_I0: torso and head 40 kg as a solid cylinder of radius 0.16 m whose axis is 0.10 m behind
# the axis of the chair; each thigh 7 kg as a rod from -0.10 m to 0.35 m; each shin and foot 5 kg at 0.35 m; the
# arms in; a seat and back of about 0.3 kg m^2
_i0 = (0.5 * 40 * 0.16 ** 2 + 40 * 0.10 ** 2 + 2 * 7 * (0.01 - 0.035 + 0.35 ** 2) / 3 + 2 * 5 * 0.35 ** 2
       + _arm_in + 0.3)
assert 2.0 < _i0 < 4.0 and abs(_i0 - CH_I0) < 0.5

# ------------------------------------------------------------------------------------------- the method
def i_from_ratios(k1, k0):
    """I of the person and chair, arms in, from the ratio with bottles k1 and without k0 (the same arm motion):
    (I + dI + B_out) = k1 (I + B_in) and I + dI = k0 I give I = (B_out - k1 B_in) / (k1 - k0)."""
    return (CH_B_OUT - k1 * CH_B_IN) / (k1 - k0)


def i_bottles_only(k1):
    """The bottles-only method, which leaves out the arms: I + B_out = k1 (I + B_in)."""
    return (CH_B_OUT - k1 * CH_B_IN) / (k1 - 1)


assert abs(i_from_ratios(CH_K1, CH_K0) - CH_I0) < 1e-12
MTH_NAIVE = i_bottles_only(CH_K1)
MTH_DK = 0.05                 # rad/s, how good one reading is
MTH_W_IN0 = CH_W0 * CH_K0
MTH_ERR1 = CH_K1 * math.hypot(MTH_DK / CH_W0, MTH_DK / CH_W_IN)     # one ratio, with bottles
MTH_ERR0 = CH_K0 * math.hypot(MTH_DK / CH_W0, MTH_DK / MTH_W_IN0)   # one ratio, without
MTH_ERR3 = max(MTH_ERR1, MTH_ERR0) / math.sqrt(3)                   # the mean of three runs
MTH_ERRD = math.hypot(MTH_ERR1, MTH_ERR0) / math.sqrt(3)            # the difference of two such means
MTH_SHARE = MTH_ERRD / (CH_K1 - CH_K0)                              # the share of I
MTH_SHARE10 = MTH_SHARE * math.sqrt(3 / 10)                         # ten runs of each

# ------------------------------------------------------------------------------------------- the simulated lab
CH_TAU_F = 0.10               # N m, the steady friction torque of the chair (a model value)
CH_PULL = 0.6                 # s, the time of a pull or a push
LAB_SIGMA = 0.04              # rad/s, the scatter of one reading
LAB_SEED = 12051
LAB_DT = 0.1                  # s, the step of the trace
LAB_T_IN, LAB_T_OUT, LAB_T_END = 4.0, 9.0, 14.0   # s: the pull starts, the push starts, the trace ends


def model_w(t, w0, bottles=True):
    """The true rate at time t of a run that starts at w0 with the arms out at t = 0, pulls in at LAB_T_IN and
    pushes out at LAB_T_OUT; L falls by CH_TAU_F each second, and r moves at a steady speed in a pull."""
    r_lo, r_hi = CH_R_IN, CH_R_OUT
    if t < LAB_T_IN:
        r = r_hi
    elif t < LAB_T_IN + CH_PULL:
        r = r_hi + (r_lo - r_hi) * (t - LAB_T_IN) / CH_PULL
    elif t < LAB_T_OUT:
        r = r_lo
    elif t < LAB_T_OUT + CH_PULL:
        r = r_lo + (r_hi - r_lo) * (t - LAB_T_OUT) / CH_PULL
    else:
        r = r_hi
    lt = chair_i(r_hi, bottles) * w0 - CH_TAU_F * t
    return lt / chair_i(r, bottles)


def simulate(seed):
    """Three runs with bottles and three without, each a trace of LAB_DT steps with a scatter of LAB_SIGMA; the
    start rates scatter between 1.4 and 1.6 rad/s. Gives the traces and the readings 0.1 s before the pull and 0.1
    s after it, rounded to 0.01 rad/s."""
    rng = random.Random(seed)
    n = round(LAB_T_END / LAB_DT) + 1
    ts = tuple(round(LAB_DT * i, 1) for i in range(n))
    runs = []
    for bottles in (True, True, True, False, False, False):
        w0 = round(rng.uniform(1.4, 1.6), 2)
        ws = tuple(round(model_w(t, w0, bottles) + rng.gauss(0, LAB_SIGMA), 2) for t in ts)
        i_b = ts.index(round(LAB_T_IN - 0.1, 1))
        i_a = ts.index(round(LAB_T_IN + CH_PULL + 0.1, 1))
        runs.append((bottles, w0, ws, ws[i_b], ws[i_a]))
    return ts, runs


LAB_TS, _runs = simulate(LAB_SEED)
LAB_TRACE = _runs[0][2]
LAB_WITH = tuple((r[3], r[4]) for r in _runs[:3])
LAB_WITHOUT = tuple((r[3], r[4]) for r in _runs[3:])
LAB_W0S = tuple(r[1] for r in _runs)


def ratio_txt(wo, wi):
    return s(wi / wo, ".2f")


LAB_R1 = tuple(float(ratio_txt(*p)) for p in LAB_WITH)
LAB_R0 = tuple(float(ratio_txt(*p)) for p in LAB_WITHOUT)
LAB_K1 = float(s(sum(LAB_R1) / 3, ".2f"))
LAB_K0 = float(s(sum(LAB_R0) / 3, ".2f"))
LAB_I = i_from_ratios(LAB_K1, LAB_K0)
LAB_NAIVE = i_bottles_only(LAB_K1)
LAB_WMAX = max(LAB_TRACE)
# friction in the 0.8 s between the two readings takes tau t of L
LAB_FRIC = CH_TAU_F * (CH_PULL + 0.2) / CH_L


# ------------------------------------------------------------------------------------------- the printed numbers
# sec:amo-chair-lab, "The phone on your lap": a tilt of 10 degrees reads omega cos 10 deg; friction in 0.8 s
assert s(100 * (1 - math.cos(math.radians(10))), ".1f") == "1.5"
assert s(100 * LAB_FRIC, ".0f") == "1"
# "The arms move too"
assert (s(CH_B_OUT, ".2f"), s(CH_B_IN, ".3f"), s(CH_B_OUT - CH_B_IN, ".2f")) == ("0.51", "0.042", "0.47")
assert s(ARM_M / CH_M, ".1f") == "6.7" and s(_arm_out - _arm_in, ".1f") == "1.2" and CH_DI_ARMS > 2 * 0.47
assert s(CH_K1, ".2f") == "1.55" and s(MTH_NAIVE, ".2f") == "0.81"
assert s((0.51 - 1.55 * 0.042) / (1.55 - 1), ".2f") == "0.81"          # from the printed numbers
assert s(CH_K1 - CH_K0, ".2f") == "0.15"
assert (s(MTH_ERR1, ".2f"), s(MTH_ERR0, ".2f"), s(MTH_ERR3, ".2f"), s(MTH_ERRD, ".2f")) == ("0.06", "0.06", "0.04",
                                                                                              "0.05")
assert abs(MTH_SHARE - 1 / 3) < 0.02 and abs(MTH_SHARE10 - 1 / 5) < 0.025
# the lab: a turn in 4 s is near the start rates; a turn in 2 s is the most the safety box allows
assert 1.4 < 2 * math.pi / 4 < 1.6 + 0.01 and LAB_WMAX < 2 * math.pi / 2 and CH_W_IN < 2 * math.pi / 2
# "Results", tbl:amo-lab-readings
LAB_TABLE = (("1.56", "2.26", "1.45"), ("1.53", "2.26", "1.48"), ("1.38", "2.17", "1.57"),
             ("1.32", "1.83", "1.39"), ("1.39", "1.91", "1.37"), ("1.40", "2.03", "1.45"))
assert tuple((s(a, ".2f"), s(b, ".2f"), ratio_txt(a, b)) for a, b in LAB_WITH + LAB_WITHOUT) == LAB_TABLE
assert (s(LAB_K1, ".2f"), s(LAB_K0, ".2f"), s(LAB_K1 - LAB_K0, ".2f")) == ("1.50", "1.40", "0.10")
assert s(LAB_I, ".1f") == "4.5" and s((0.51 - 1.50 * 0.042) / 0.10, ".1f") == "4.5"
assert s(LAB_NAIVE, ".2f") == "0.89" and s((0.51 - 1.50 * 0.042) / 0.50, ".2f") == "0.89"
assert min(LAB_W0S) >= 1.4 and max(LAB_W0S) <= 1.6
# "What the lab shows": the difference 0.10 good to 0.05, so 0.05 to 0.15; I = 0.447/difference, about 3 to 9
LAB_SHARE = MTH_ERRD / (LAB_K1 - LAB_K0)
assert abs(LAB_SHARE - 0.5) < 0.03
assert s(0.51 - 1.50 * 0.042, ".3f") == "0.447" and round(0.447 / 0.15) == 3 and round(0.447 / 0.05) == 9
_lab_lo = LAB_I * (LAB_K1 - LAB_K0) / (LAB_K1 - LAB_K0 + MTH_ERRD)
_lab_hi = LAB_I * (LAB_K1 - LAB_K0) / (LAB_K1 - LAB_K0 - MTH_ERRD)
assert round(_lab_lo) == 3 and round(_lab_hi) == 9 and abs(_lab_lo - CH_I0) < 0.1 and LAB_NAIVE < _lab_lo
# friction lowers each ratio by about LAB_FRIC, and the difference by far less
_f1 = CH_TAU_F * (CH_PULL + 0.2)
_bias1 = CH_K1 * _f1 / (CH_I_OUT * CH_W0)
_bias0 = CH_K0 * _f1 / (chair_i(CH_R_OUT, False) * CH_W0)
assert 0.01 < _bias1 < 0.02 and abs(_bias1 - _bias0) < 0.002
# the energy, from the printed numbers: L = 4.71 x 1.50 = 7.06; K = L^2/(2 I)
assert (s(CH_I_OUT, ".2f"), s(CH_I_IN, ".2f"), s(CH_L, ".2f"), s(CH_W_IN, ".2f")) == ("4.71", "3.04", "7.06", "2.32")
assert s(7.06 ** 2 / (2 * 4.71), ".1f") == "5.3" and s(7.06 ** 2 / (2 * 3.04), ".1f") == "8.2"
assert s(CH_K_OUT, ".1f") == "5.3" and s(CH_K_IN, ".1f") == "8.2" and s(CH_WORK, ".1f") == "2.9"

# chk:amo-chair-lab
CHK_LAB = {
    2: (s(2.20 / 1.48, ".2f"), s(1.48 / 2.20, ".3f")),     # the ratio; I_after / I_before = w_before / w_after
    3: s(2 * 0.52 * (0.70 ** 2 - 0.20 ** 2), ".2f"),        # kg m^2
    5: s(2.3 / 1.5, ".2f"),                                  # K = L w / 2 with L the same
}
assert CHK_LAB == {2: ("1.49", "0.673"), 3: "0.47", 5: "1.53"}


# the quick tests of sec:amo-misconceptions
MIS = {
    "torque": (s(0.40 * 5.0, ".1f"), 0.0),                   # L in kg m^2/s; no torque is needed
    "star": s(30 * 86400 / 100 ** 2, ".0f"),                 # s: I falls to 1/10 000, so T does too
    "wheels": (s(6.0 ** 2 / (2 * 0.50), ".0f"), s(6.0 ** 2 / (2 * 2.0), ".1f")),   # J
    "pellet": s(2.0e-3 * 150 * 0.80, ".2f"),                 # kg m^2/s
}
assert MIS == {"torque": ("2.0", 0.0), "star": "259", "wheels": ("36", "9.0"), "pellet": "0.24"}


# ------------------------------------------------------------------------------------------- the problems
# exr:amo-lab-tilt: the phone at a tilt of 15 degrees reads omega cos 15 deg
_c15 = math.cos(math.radians(15))
EXR_TILT = (s(2.0 * _c15, ".2f"), s(1.45 / _c15, ".2f"), s(2.10 / _c15, ".2f"), s(2.10 / 1.45, ".2f"),
            s(2.17 / 1.50, ".2f"))
assert EXR_TILT == ("1.93", "1.50", "2.17", "1.45", "1.45")

# exr:amo-lab-friction: I 4.0 -> 2.6 kg m^2, 1.60 rad/s immediately before a pull of 0.50 s, friction 0.12 N m
FR_I1, FR_I2, FR_W, FR_TAU, FR_PULL = 4.0, 2.6, 1.60, 0.12, 0.50
FR_L = FR_I1 * FR_W
FR_LB = FR_L + FR_TAU * 2.0                       # 2.0 s before the pull
FR_LA = FR_L - FR_TAU * (FR_PULL + 2.0)           # 2.0 s after it
FR_R2 = (FR_LA / FR_LB) * (FR_I1 / FR_I2)
FR_LB1 = FR_L + FR_TAU * 0.1
FR_LA1 = FR_L - FR_TAU * (FR_PULL + 0.1)
FR_R1 = (FR_LA1 / FR_LB1) * (FR_I1 / FR_I2)
assert (s(FR_L, ".2f"), s(FR_L / FR_I2, ".2f"), s(FR_I1 / FR_I2, ".2f")) == ("6.40", "2.46", "1.54")
assert (s(FR_LB, ".2f"), s(FR_LB / FR_I1, ".2f"), s(FR_LA, ".2f"), s(FR_LA / FR_I2, ".2f")) == ("6.64", "1.66",
                                                                                                 "6.10", "2.35")
assert (s(FR_LA / FR_LB, ".3f"), s(FR_R2, ".2f"), s(100 * (1 - FR_LA / FR_LB), ".0f")) == ("0.919", "1.41", "8")
assert (s(FR_LB1, ".3f"), s(FR_LA1, ".3f"), s(FR_LA1 / FR_LB1, ".3f"), s(FR_R1, ".2f"),
        s(100 * (1 - FR_LA1 / FR_LB1), ".1f")) == ("6.412", "6.328", "0.987", "1.52", "1.3")

# exr:amo-lab-second: simulated readings for another person (said so in the problem): I 2.4 kg m^2 with the
# arms in, 1.0 kg m^2 more with the arms out, the same bottles at 0.65 m and 0.20 m; no friction; scatter 0.04
SC_I0, SC_DI, SC_RO, SC_RI, SC_SEED = 2.4, 1.0, 0.65, 0.20, 12052
SC_BO, SC_BI = 2 * CH_M * SC_RO ** 2, 2 * CH_M * SC_RI ** 2
SC_K1 = (SC_I0 + SC_DI + SC_BO) / (SC_I0 + SC_BI)
SC_K0 = (SC_I0 + SC_DI) / SC_I0


def simulate_second(seed):
    rng = random.Random(seed)
    rows = []
    for k in (SC_K1, SC_K1, SC_K1, SC_K0, SC_K0, SC_K0):
        w0 = round(rng.uniform(1.4, 1.6), 2)
        rows.append((round(w0 + rng.gauss(0, LAB_SIGMA), 2), round(w0 * k + rng.gauss(0, LAB_SIGMA), 2)))
    return tuple(rows)


SC_ROWS = simulate_second(SC_SEED)
SC_R = tuple(float(ratio_txt(a, b)) for a, b in SC_ROWS)
SC_MK1 = float(s(sum(SC_R[:3]) / 3, ".2f"))
SC_MK0 = float(s(sum(SC_R[3:]) / 3, ".2f"))
SC_BO_T, SC_BI_T = float(s(SC_BO, ".2f")), float(s(SC_BI, ".3f"))
SC_I = (SC_BO_T - SC_MK1 * SC_BI_T) / (SC_MK1 - SC_MK0)
SC_NAIVE = (SC_BO_T - SC_MK1 * SC_BI_T) / (SC_MK1 - 1)

# exr:amo-lab-one-bottle: k_b - k_0 = (B_out - k_0 B_in)/(I + B_in), the model I = 3.0, k_0 = 1.40
def kdiff(b_out, b_in, i=CH_I0, k0=CH_K0):
    return (b_out - k0 * b_in) / (i + b_in)


assert abs(kdiff(CH_B_OUT, CH_B_IN) - (CH_K1 - CH_K0)) < 1e-12
OB_TWO = (0.51 - 1.40 * 0.042) / (3.0 + 0.042)
OB_ONE = (0.255 - 1.40 * 0.021) / (3.0 + 0.021)
assert (s(OB_TWO, ".3f"), s(OB_ONE, ".3f"), s(CH_B_OUT / 2, ".3f"), s(CH_B_IN / 2, ".3f")) == ("0.148", "0.075",
                                                                                                "0.255", "0.021")
assert (s(0.05 / 0.148, ".2f"), s(0.05 / 0.075, ".2f")) == ("0.34", "0.67")
# a share of a tenth needs k_b - k_0 = 0.50: 2 m (0.70^2 - 1.40 x 0.20^2) = 0.50 (3.0 + 2 m 0.20^2)
OB_M = 0.50 * 3.0 / (2 * (0.70 ** 2 - 1.40 * 0.20 ** 2) - 0.50 * 2 * 0.20 ** 2)
assert s(OB_M, ".1f") == "1.8" and abs(kdiff(2 * OB_M * 0.49, 2 * OB_M * 0.04) - 0.50) < 1e-9
assert s(1.5 * (1.40 + 0.50), ".2f") == "2.85" and 1.5 * 1.90 < 2 * math.pi / 2

# exr:amo-mis-skaters: two skaters of 60 kg pass at 2.0 m/s on lines 1.5 m apart, join hands, pull in to 0.50 m
SKP = {
    "L": s(2 * 60 * 2.0 * 0.75, ".0f"),
    "w1": s(2.0 / 0.75, ".2f"), "I1": s(2 * 60 * 0.75 ** 2, ".1f"),
    "I2": s(2 * 60 * 0.50 ** 2, ".0f"), "w2": s(180 / (2 * 60 * 0.50 ** 2), ".1f"),
    "K1": s(2 * 0.5 * 60 * 2.0 ** 2, ".0f"), "K2": s(180 ** 2 / (2 * 30), ".0f"),
}
assert SKP == {"L": "180", "w1": "2.67", "I1": "67.5", "I2": "30", "w2": "6.0", "K1": "240", "K2": "540"}
assert s(67.5 * 2.67, ".0f") == "180"

# exr:amo-mis-wheel: a wheel of 0.10 kg m^2 on a stand runs down steadily from 12 rad/s to rest in 90 s
WH = {"L": s(0.10 * 12, ".1f"), "tau": s(1.2 / 90, ".4f"), "L30": s(1.2 - 1.2 / 90 * 30, ".2f"),
      "w30": s((1.2 - 1.2 / 90 * 30) / 0.10, ".1f")}
assert WH == {"L": "1.2", "tau": "0.0133", "L30": "0.80", "w30": "8.0"}


SC_TABLE = (("1.60", "2.45", "1.53"), ("1.51", "2.36", "1.56"), ("1.44", "2.38", "1.65"),
            ("1.57", "2.17", "1.38"), ("1.49", "2.07", "1.39"), ("1.41", "2.13", "1.51"))
assert tuple((s(a, ".2f"), s(b, ".2f"), ratio_txt(a, b)) for a, b in SC_ROWS) == SC_TABLE
assert (s(SC_MK1, ".2f"), s(SC_MK0, ".2f"), s(SC_MK1 - SC_MK0, ".2f"), s(SC_BO_T, ".2f")) == ("1.58", "1.43",
                                                                                               "0.15", "0.44")
assert s(SC_I, ".1f") == "2.5" and s(SC_NAIVE, ".2f") == "0.64" and s(0.05 / 0.15 * 2.5, ".1f") == "0.8"
assert abs(SC_I - SC_I0) < 0.05 / 0.15 * SC_I


# numbers printed only in the solutions of the lab and misconception problems
assert (s(FR_TAU * 2.0, ".2f"), s(FR_TAU * (FR_PULL + 2.0), ".2f"), s(FR_LB1 / FR_I1, ".2f"),
        s(FR_LA1 / FR_I2, ".2f")) == ("0.24", "0.30", "1.60", "2.43")
assert (s(0.44 - 1.58 * 0.042, ".2f"), s((0.44 - 1.58 * 0.042) / 0.15, ".1f"), s((0.44 - 1.58 * 0.042) / 0.20, ".1f"),
        s((0.44 - 1.58 * 0.042) / 0.10, ".1f"), s(0.37 / 0.58, ".2f")) == ("0.37", "2.5", "1.9", "3.7", "0.64")
assert (SC_BO_T - SC_MK1 * 0.042) / 0.20 < SC_I0 < (SC_BO_T - SC_MK1 * 0.042) / 0.10
assert (s(0.51 - 1.40 * 0.042, ".3f"), s(0.255 - 1.40 * 0.021, ".3f")) == ("0.451", "0.226")
assert (s(2 * (0.70 ** 2 - 1.40 * 0.20 ** 2), ".3f"), s(2 * (0.70 ** 2 - 1.40 * 0.20 ** 2) - 0.50 * 2 * 0.20 ** 2, ".3f"),
        s(2 * math.pi / 2, ".2f")) == ("0.868", "0.828", "3.14")
assert s(60 * 2.0 * 0.75, ".0f") == "90" and s(540 - 240, ".0f") == "300"
assert s(1.2 / 90 * 30, ".2f") == "0.40"
assert s(_c15, ".3f") == "0.966" and s(100 * (1 - _c15), ".0f") == "3" and s(FR_PULL + 2.0, ".1f") == "2.5"
assert s(180 ** 2 / (2 * 30), ".0f") == "540" and s(2.0 / 0.75, ".2f") == "2.67"
if __name__ == "__main__":
    print(f"model: B_out {CH_B_OUT:.4f}, B_in {CH_B_IN:.4f}, I_out {CH_I_OUT:.4f}, I_in {CH_I_IN:.4f}, "
          f"L {CH_L:.4f}, w_in {CH_W_IN:.4f}, K {CH_K_OUT:.3f} -> {CH_K_IN:.3f} J, work {CH_WORK:.3f} J")
    print(f"ratios: k1 {CH_K1:.4f}, k0 {CH_K0:.4f}, diff {CH_K1 - CH_K0:.4f}; arms rod {_arm_out - _arm_in:.3f}, "
          f"I0 estimate {_i0:.3f}")
    print(f"method: naive I {MTH_NAIVE:.3f}; one ratio +- {MTH_ERR1:.4f} / {MTH_ERR0:.4f}, mean of 3 {MTH_ERR3:.4f},"
          f" diff {MTH_ERRD:.4f}, share {MTH_SHARE:.3f}, ten runs {MTH_SHARE10:.3f}")
    print(f"lab: w0s {LAB_W0S}; with {LAB_WITH} ratios {LAB_R1} mean {LAB_K1}; without {LAB_WITHOUT} ratios "
          f"{LAB_R0} mean {LAB_K0}")
    print(f"lab: I {LAB_I:.3f}, naive {LAB_NAIVE:.3f}, trace max {LAB_WMAX}, friction share {LAB_FRIC:.4f}")
    print("trace at 0, 3.9, 4.7, 8.9, 9.7, 14:", [LAB_TRACE[LAB_TS.index(t)] for t in (0.0, 3.9, 4.7, 8.9, 9.7, 14.0)])
    print(f"second: rows {SC_ROWS}, ratios {SC_R}, means {SC_MK1} {SC_MK0}, B {SC_BO_T} {SC_BI_T}, I {SC_I:.3f}, "
          f"naive {SC_NAIVE:.3f}; true k1 {SC_K1:.4f} k0 {SC_K0:.4f}")
    print(f"one bottle: two {OB_TWO:.4f}, one {OB_ONE:.4f}, mass for a tenth {OB_M:.3f} kg")
    print("chk lab", CHK_LAB, "mis", MIS)
