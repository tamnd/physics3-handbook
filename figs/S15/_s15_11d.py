"""S15, Chapter 11 (Moment of inertia), the lab (sec:moi-race-lab), the misconceptions (sec:moi-misconceptions)
and their end matter: every number, checked. Run this file to print the numbers.

g = 9.81 m/s^2. The slope of the board is in degrees, with its sine in degrees; angles of turn are in radians.

- the board of the lab: 1.50 m long, its top end 0.130 m above the floor, a run of 1.20 m from the ruler to the
  finish tape (LAB_*);
- the roll of tape, a thick ring between the radii 38 mm and 50 mm: I = m (r_in^2 + r_out^2)/2 [ling2016, Figure
  10.20], and it rolls on its outer edge, so I/(m r^2) = (1 + (r_in/r_out)^2)/2 (TAPE_*);
- the simulated race (tbl:moi-lab-times, tbl:moi-lab-ratio, fig:moi-lab-plot): the motion of each body,
  integrated step by step (RK4) from m (1 + k) dv/dt = m g sin(theta) - c_r m g cos(theta) - rho C_d A v^2 / 2,
  with a rolling loss c_r and the drag of the air, the mass, frontal area and drag coefficient of each body stated
  in LAB_BODY; then a Gaussian scatter of 0.02 s with a fixed seed, and rounding to whole frames at 30 frames per
  second (LAB_*);
- the errors of the timing and of the height (ERR_*);
- chk:moi-race-lab, computed again (CHK_*);
- the quick tests of the four misconceptions (MIS_*);
- the problems exr:moi-lab-frames (FRM_*), exr:moi-lab-hollow-ball (HOL_*), exr:moi-lab-tape (TPR_*),
  exr:moi-lab-errors (LER_*), exr:moi-mis-tyre (TYR_*) and exr:moi-mis-energy (MEN_*).
"""

import math
import random

G = 9.81                      # m/s^2, \const{g}


def s(x, fmt):
    return format(x, fmt)


def t_closed(k, d, gs):
    """From rest, d = a t^2 / 2 with a = g sin(theta)/(1 + k) (eq:moi-slope-a): the time to roll the distance d."""
    return math.sqrt(2 * d * (1 + k) / gs)


def k_from_t(t, d, gs):
    """eq:moi-lab-ratio: I/(m r^2) = g sin(theta) t^2 / (2 d) - 1."""
    return gs * t * t / (2 * d) - 1


def thick_ring(r_in, r_out):
    """I/(m r^2) of a thick ring that rolls on its outer edge."""
    return 0.5 * (1 + (r_in / r_out) ** 2)


RHO = 1.2                     # kg/m^3, the density of the air


def roll(k, m, area, cd, cr, d, sin_th, dt=1e-4):
    """The time and the speed at the distance d, from rest, with a rolling loss and the drag of the air.

    m (1 + k) dv/dt = m g sin(theta) - c_r m g cos(theta) - rho C_d A v^2 / 2, integrated with RK4 in steps of dt,
    and the last step interpolated to the distance d.
    """
    cos_th = math.sqrt(1 - sin_th ** 2)

    def acc(v):
        return (m * G * sin_th - cr * m * G * cos_th - 0.5 * RHO * cd * area * v * v) / (m * (1 + k))

    t = x = v = 0.0
    while True:
        k1 = acc(v)
        k2 = acc(v + 0.5 * dt * k1)
        k3 = acc(v + 0.5 * dt * k2)
        k4 = acc(v + dt * k3)
        nx = x + dt * (v + dt * (k1 + k2 + k3) / 6)
        nv = v + dt * (k1 + 2 * k2 + 2 * k3 + k4) / 6
        if nx >= d:
            f = (d - x) / (nx - x)
            return t + f * dt, v + f * (nv - v)
        t, x, v = t + dt, nx, nv


def drag(area, cd, v):
    """The drag of the air, rho C_d A v^2 / 2, in N."""
    return 0.5 * RHO * cd * area * v * v


def simulate(seed, times, sigma, fps, n=3):
    """n timed runs for each model time: a Gaussian scatter, then rounded to whole frames (to 0.01 s)."""
    rng = random.Random(seed)
    return tuple(tuple(round(round((t + rng.gauss(0, sigma)) * fps) / fps, 2) for _ in range(n)) for t in times)


def gap(t_win, t_lose, d):
    """How far the loser is behind when the winner finishes, from the two mean times (constant accelerations)."""
    return d * (1 - (t_win / t_lose) ** 2)


def mean(xs):
    return sum(xs) / len(xs)


# ------------------------------------------------------------------------------------------- the board
LAB_L, LAB_H, LAB_D = 1.50, 0.130, 1.20      # m: the board, the height of its top end, the run
LAB_S = LAB_H / LAB_L
LAB_TH = math.degrees(math.asin(LAB_S))
LAB_GS = G * LAB_S
assert s(LAB_S, ".4f") == "0.0867" and s(LAB_TH, ".1f") == "5.0" and s(LAB_TH, ".2f") == "4.97"
assert s(LAB_GS, ".3f") == "0.850" and s(9.81 * 0.0867, ".3f") == "0.851"
LAB_FPS = 30
LAB_FRAME = 1 / LAB_FPS
assert s(LAB_FRAME, ".3f") == "0.033" and s(2 * LAB_FRAME, ".2f") == "0.07"

# ------------------------------------------------------------------------------------------- the roll of tape
TAPE_RIN, TAPE_ROUT = 0.038, 0.050           # m
TAPE_Q = (TAPE_RIN / TAPE_ROUT) ** 2
TAPE_K = thick_ring(TAPE_RIN, TAPE_ROUT)
assert s(TAPE_RIN / TAPE_ROUT, ".2f") == "0.76" and s(TAPE_Q, ".2f") == "0.58" and s(TAPE_K, ".2f") == "0.79"
assert s(0.5 * (1 + 0.58), ".2f") == "0.79"
assert 0.5 < TAPE_K < 0.9                    # between the disc and the empty can

# ------------------------------------------------------------------------------------------- the simulated race
LAB_NAMES = ("full can", "ball", "tape", "empty can")
LAB_K = (0.04, 0.4, TAPE_K, 0.9)             # rough values of sec:moi-rolling, and the thick ring
# the can: 66 mm across, 115 mm long, 330 g of drink in 15 g of metal (index.md); the solid rubber ball: 65 mm
# across, 160 g; the roll of masking tape: 100 mm across, 25 mm wide, 80 g. Frontal areas: the can rolls on its
# wall, so 66 mm x 115 mm; the ball pi (32.5 mm)^2; the tape 100 mm x 25 mm.
CAN_A = 0.066 * 0.115
BALL_A = math.pi * 0.0325 ** 2
TAPE_A = 0.100 * 0.025
assert [s(1e4 * a, ".0f") for a in (CAN_A, BALL_A, TAPE_A)] == ["76", "33", "25"]
LAB_M = (0.345, 0.160, 0.080, 0.015)         # kg
LAB_A = (CAN_A, BALL_A, TAPE_A, CAN_A)       # m^2
LAB_CD = (0.8, 0.5, 0.8, 0.8)                # a short cylinder across the flow, and a sphere
LAB_CR = (0.002, 0.004, 0.002, 0.002)        # the rolling loss, as a share of the weight: rubber loses more
LAB_BODY = tuple(zip(LAB_K, LAB_M, LAB_A, LAB_CD, LAB_CR))
LAB_SIGMA, LAB_SEED = 0.02, 11505
LAB_T0 = tuple(t_closed(k, LAB_D, LAB_GS) for k in LAB_K)
assert [s(t, ".2f") for t in LAB_T0] == ["1.71", "1.99", "2.25", "2.32"]
LAB_TV = tuple(roll(*b, LAB_D, LAB_S) for b in LAB_BODY)       # the model: time and speed at the finish
LAB_TM = tuple(t for t, _ in LAB_TV)
LAB_VF = tuple(v for _, v in LAB_TV)
# the rolling loss alone, and the drag on top of it
LAB_TR = tuple(roll(k, m, a, 0.0, cr, LAB_D, LAB_S)[0] for k, m, a, cd, cr in LAB_BODY)
LAB_ROLLPC = tuple(100 * (tr / t0 - 1) for tr, t0 in zip(LAB_TR, LAB_T0))
LAB_DRAGPC = tuple(100 * (tm / tr - 1) for tm, tr in zip(LAB_TM, LAB_TR))
assert [s(p, ".1f") for p in LAB_ROLLPC] == ["1.2", "2.4", "1.2", "1.2"]
assert [s(p, ".1f") for p in LAB_DRAGPC] == ["0.2", "0.1", "0.2", "2.6"]
assert [s(t, ".3f") for t in LAB_TM] == ["1.737", "2.037", "2.277", "2.403"]
# the empty can: the pull of the slope, and the drag near the finish
EMPTY_PULL = LAB_M[3] * LAB_GS
EMPTY_DRAG = drag(CAN_A, 0.8, LAB_VF[3])
assert s(EMPTY_PULL, ".3f") == "0.013" and s(LAB_VF[3], ".2f") == "0.95" and s(EMPTY_DRAG, ".4f") == "0.0033"
assert s(EMPTY_DRAG / EMPTY_PULL, ".2f") == "0.26"          # about a quarter of the pull
assert s(drag(CAN_A, 0.8, 1.0), ".4f") == "0.0036"           # at 1 m/s
LAB_RUNS = ((1.77, 1.70, 1.77), (2.07, 2.03, 2.00), (2.27, 2.30, 2.27), (2.37, 2.43, 2.43))
assert simulate(LAB_SEED, LAB_TM, LAB_SIGMA, LAB_FPS) == LAB_RUNS
# every time is a whole number of frames, to 0.01 s
assert all(abs(t * LAB_FPS - round(t * LAB_FPS)) < 0.31 for r in LAB_RUNS for t in r)
LAB_MEAN = tuple(round(mean(r), 2) for r in LAB_RUNS)
assert LAB_MEAN == (1.75, 2.03, 2.28, 2.41)
LAB_KM = tuple(k_from_t(t, LAB_D, LAB_GS) for t in LAB_MEAN)
assert [s(k, ".2f") for k in LAB_KM] == ["0.08", "0.46", "0.84", "1.06"]
assert [s(km - k, ".2f") for km, k in zip(LAB_KM, LAB_K)] == ["0.04", "0.06", "0.05", "0.16"]
LAB_OVER = tuple(100 * (t / t0 - 1) for t, t0 in zip(LAB_MEAN, LAB_T0))
assert [s(p, ".1f") for p in LAB_OVER] == ["2.1", "2.1", "1.5", "4.1"]
assert all(km > k for km, k in zip(LAB_KM, LAB_K))           # every value comes out high
assert LAB_KM[3] > 1                                         # more than a thin ring: a systematic error shows
assert sorted(LAB_MEAN) == list(LAB_MEAN)                    # the order of the means is the order of I/(m r^2)
# the tape and the empty can: 0.22 apart in the lab, 0.11 in the prediction
assert s(LAB_KM[3] - LAB_KM[2], ".2f") == "0.22" and s(LAB_K[3] - LAB_K[2], ".2f") == "0.11"
# the ball, the worked line of the text: 0.850 x 2.03^2 / 2.40 - 1
assert s(0.850 * 2.03 ** 2 / 2.40 - 1, ".2f") == "0.46" and s(2.03 ** 2, ".3f") == "4.121"
# the systematic part: 2 % in t is about 4 % in 1 + k
assert s(1.02 ** 2, ".2f") == "1.04"
# the races for the order, from the mean times: where the loser is when the winner reaches the finish
ORD_BALL = gap(LAB_MEAN[0], LAB_MEAN[1], LAB_D)              # full can against ball
ORD_EMPTY = gap(LAB_MEAN[2], LAB_MEAN[3], LAB_D)             # tape against empty can
assert s(ORD_BALL, ".2f") == "0.31" and s(ORD_EMPTY, ".2f") == "0.13"
# the masses of the cans (index.md): 330 g of drink in 15 g of metal
assert 330 + 15 == 345 and 345 / 15 == 23

# ------------------------------------------------------------------------------------------- the errors
# a time read 0.03 s late, for the ball and the empty can
ERR_BALL = k_from_t(2.06, LAB_D, LAB_GS) - k_from_t(2.03, LAB_D, LAB_GS)
ERR_EMPTY = k_from_t(2.44, LAB_D, LAB_GS) - k_from_t(2.41, LAB_D, LAB_GS)
assert s(ERR_BALL, ".2f") == "0.04" and s(ERR_EMPTY, ".2f") == "0.05"
assert s(2 * 1.46 * 0.03 / 2.03, ".2f") == "0.04"
# the height 1 mm off: 1 + k changes by 1/130
ERR_H = (1 + LAB_KM[3]) * 0.001 / LAB_H
assert s(100 * 0.001 / LAB_H, ".1f") == "0.8" and s(ERR_H, ".2f") == "0.02"
# the mean of three runs: the scatter of the runs of the empty can, 2.37 to 2.43
assert s(max(LAB_RUNS[3]) - min(LAB_RUNS[3]), ".2f") == "0.06"
# the systematic error is larger than the timing error for the empty can: 1.06 - 0.9 = 0.16 > 0.05
assert LAB_KM[3] - 0.9 > 3 * ERR_EMPTY

# ------------------------------------------------------------------------------------------- the check
CHK = {
    2: s(k_from_t(1.95, 1.20, G * 0.100), ".2f"),     # a solid cylinder, sin = 0.100, 1.20 m in 1.95 s
    3: (s(1 / 30, ".3f"), s(2 / 30, ".2f")),           # 30 frames per second
    4: s(thick_ring(0.038, 0.060), ".2f"),             # a roll of 38 mm and 60 mm
}
assert CHK == {2: "0.55", 3: ("0.033", "0.07"), 4: "0.70"}
assert s(0.981 * 1.95 ** 2 / 2.40, ".3f") == "1.554"

# ------------------------------------------------------------------------------------------- misconceptions
# 1. heavy wins: a steel ball of 0.50 kg and a glass marble of 5 g, both solid (0.4), down 0.20 m of height
MIS_V = math.sqrt(2 * G * 0.20 / 1.4)
assert s(MIS_V, ".2f") == "1.67"
# 2. only the mass: a ring and a disc, each 2.0 kg and 0.20 m
MIS_RING, MIS_DISC = 2.0 * 0.20 ** 2, 0.5 * 2.0 * 0.20 ** 2
assert s(MIS_RING, ".3f") == "0.080" and s(MIS_DISC, ".3f") == "0.040"
# 3. only the centre: a solid ball of 0.60 kg at 2.0 m/s
MIS_KC = 0.5 * 0.60 * 2.0 ** 2
MIS_KR = 0.4 * MIS_KC
assert s(MIS_KC, ".1f") == "1.2" and s(MIS_KR, ".2f") == "0.48" and s(MIS_KC + MIS_KR, ".2f") == "1.68"
# 4. the bottom fastest: a bicycle wheel at 5.0 m/s
assert s(2 * 5.0, ".0f") == "10"

# ------------------------------------------------------------------------------------------- problems
# exr:moi-lab-frames: 120 frames per second
FRM_DT = 1 / 120
assert s(FRM_DT, ".4f") == "0.0083" and round(2.0 * 120) == 240
assert s(2 * FRM_DT, ".3f") == "0.017" and s(100 * 2 * FRM_DT / 2.0, ".1f") == "0.8"

# exr:moi-lab-hollow-ball: a hollow plastic ball with a thin wall (2/3) on the board of the lab, 70 mm across and
# 20 g, C_d 0.5, the rolling loss 0.002 of the weight; it feels the air as well
HOL_K, HOL_M, HOL_A, HOL_CD, HOL_CR = 2 / 3, 0.020, math.pi * 0.035 ** 2, 0.5, 0.002
assert s(1e4 * HOL_A, ".0f") == "38"
HOL_T0 = t_closed(HOL_K, LAB_D, LAB_GS)
HOL_TM, HOL_VF = roll(HOL_K, HOL_M, HOL_A, HOL_CD, HOL_CR, LAB_D, LAB_S)
HOL_SEED = 11520
HOL_RUNS = simulate(HOL_SEED, (HOL_TM,), LAB_SIGMA, LAB_FPS)[0]
HOL_MEAN = round(mean(HOL_RUNS), 2)
HOL_KM = k_from_t(HOL_MEAN, LAB_D, LAB_GS)
HOL_BEHIND = LAB_D - LAB_D * (1 + 0.4) / (1 + HOL_K)         # when the solid ball finishes, closed form
assert s(HOL_T0, ".2f") == "2.17" and s(HOL_TM, ".2f") == "2.21"
assert s(drag(HOL_A, HOL_CD, HOL_VF) / (HOL_M * LAB_GS), ".2f") == "0.08"   # the drag near the finish, of the pull
assert HOL_RUNS == (2.20, 2.23, 2.17) and HOL_MEAN == 2.20 and s(HOL_KM, ".2f") == "0.71"
assert s(0.850 * 2.20 ** 2 / 2.40 - 1, ".2f") == "0.71" and s(2 / 3, ".2f") == "0.67"
assert s(HOL_BEHIND, ".2f") == "0.19"

# exr:moi-lab-tape: a new roll (55 mm) and a roll that is nearly used up (41 mm), inner radius 38 mm
TPR_NEW, TPR_OLD = thick_ring(0.038, 0.055), thick_ring(0.038, 0.041)
TPR_TN, TPR_TO = t_closed(TPR_NEW, LAB_D, LAB_GS), t_closed(TPR_OLD, LAB_D, LAB_GS)
TPR_TE = LAB_T0[3]
assert s(TPR_NEW, ".2f") == "0.74" and s(TPR_OLD, ".2f") == "0.93"
assert s(TPR_TN, ".2f") == "2.22" and s(TPR_TO, ".2f") == "2.33" and s(TPR_TE, ".2f") == "2.32"
assert TPR_TO - TPR_TE < LAB_FRAME

# exr:moi-lab-errors: the empty can, t = 2.41 s; t 0.03 s late; h 2 mm high
LER_T = LAB_MEAN[3]
assert LER_T == 2.41
LER_K = k_from_t(LER_T, LAB_D, LAB_GS)
LER_DT = k_from_t(LER_T + 0.03, LAB_D, LAB_GS) - LER_K
LER_DH = k_from_t(LER_T, LAB_D, G * 0.132 / LAB_L) - LER_K
assert s(LER_K, ".2f") == "1.06" and s(0.850 * 2.41 ** 2 / 2.40, ".3f") == "2.057"
assert s(k_from_t(2.44, LAB_D, LAB_GS), ".2f") == "1.11" and s(0.850 * 2.44 ** 2 / 2.40 - 1, ".3f") == "1.109"
assert s(LER_DT, ".2f") == "0.05" and s(LER_DH, ".3f") == "0.032"
assert s(2 * 2.06 * 0.03 / 2.41, ".2f") == "0.05" and s(2.057 * 132 / 130, ".3f") == "2.089"
assert s(1 + LER_K + LER_DH - 1, ".2f") == "1.09"

# exr:moi-mis-tyre: r = 0.30 m at 20 m/s
TYR_W = 20 / 0.30
assert s(TYR_W, ".1f") == "66.7" and s(math.hypot(20, 20), ".1f") == "28.3"

# exr:moi-mis-energy: a solid ball of 0.20 kg at 3.0 m/s rolls up a slope
MEN_KC = 0.5 * 0.20 * 3.0 ** 2
MEN_K = 1.4 * MEN_KC
assert s(MEN_KC, ".2f") == "0.90" and s(MEN_K, ".2f") == "1.26"
assert s(MEN_KC / (0.20 * G), ".3f") == "0.459" and s(MEN_K / (0.20 * G), ".3f") == "0.642"
assert s(3.0 ** 2 * 1.4 / (2 * G), ".3f") == "0.642"

if __name__ == "__main__":
    print(f"board: sin {LAB_S:.5f}, angle {LAB_TH:.3f} deg, g sin {LAB_GS:.4f} m/s^2; tape k {TAPE_K:.4f}")
    for n, k, t0, tm, r, m, km, o in zip(LAB_NAMES, LAB_K, LAB_T0, LAB_TM, LAB_RUNS, LAB_MEAN, LAB_KM, LAB_OVER):
        print(f"  {n:10} k {k:.3f} closed {t0:.4f} model {tm:.4f} runs {r} mean {m:.2f} k {km:.4f} over {o:.2f} %")
    print(f"rolling loss %: {[round(p, 2) for p in LAB_ROLLPC]}, drag on top %: {[round(p, 2) for p in LAB_DRAGPC]}")
    print(f"empty can: pull {EMPTY_PULL:.4f} N, v {LAB_VF[3]:.3f} m/s, drag {EMPTY_DRAG:.4f} N")
    print(f"order races: ball {ORD_BALL:.3f} m behind, empty can {ORD_EMPTY:.3f} m behind")
    print(f"errors: 0.03 s ball {ERR_BALL:.4f}, empty {ERR_EMPTY:.4f}; 1 mm of h {ERR_H:.4f}")
    print("check:", CHK)
    print(f"mis: v {MIS_V:.3f}; ring {MIS_RING:.3f} disc {MIS_DISC:.3f}; K {MIS_KC:.2f} + {MIS_KR:.2f}")
    print(f"hollow: closed {HOL_T0:.4f}, model {HOL_TM:.4f}, runs {HOL_RUNS}, mean {HOL_MEAN:.2f}, k {HOL_KM:.4f}, "
          f"behind {HOL_BEHIND:.3f}")
    print(f"tape rolls: new {TPR_NEW:.4f} t {TPR_TN:.4f}, old {TPR_OLD:.4f} t {TPR_TO:.4f}, empty can {TPR_TE:.4f}")
    print(f"lab errors: k {LER_K:.4f}, dt {LER_DT:.4f}, dh {LER_DH:.4f}")
    print(f"tyre {TYR_W:.2f}; energy {MEN_KC:.2f} {MEN_K:.2f}")
