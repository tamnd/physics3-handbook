"""S15, Chapter 11 (Moment of inertia), the lab (sec:moi-race-lab), the misconceptions (sec:moi-misconceptions)
and their end matter: every number, checked. Run this file to print the numbers.

g = 9.81 m/s^2. The slope of the board is in degrees, with its sine in degrees; angles of turn are in radians.

- the board of the lab: 1.50 m long, its top end 0.130 m above the floor, a run of 1.20 m from the ruler to the
  finish tape (LAB_*);
- the roll of tape, a thick ring between the radii 38 mm and 50 mm: I = m (r_in^2 + r_out^2)/2 [ling2016, Figure
  10.20], and it rolls on its outer edge, so I/(m r^2) = (1 + (r_in/r_out)^2)/2 (TAPE_*);
- the simulated race (tbl:moi-lab-times, tbl:moi-lab-ratio, fig:moi-lab-plot): the closed form of eq:moi-slope-a,
  each time 2 % longer for the small losses of rolling, a Gaussian scatter of 0.02 s with a fixed seed, then
  rounded to whole frames at 30 frames per second (LAB_*);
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


def simulate(seed, ks, t_of_k, lag, sigma, fps, n=3):
    """n timed runs for each k: the closed form times (1 + lag), plus a Gaussian scatter, rounded to whole frames."""
    rng = random.Random(seed)
    rows = []
    for k in ks:
        rows.append(tuple(round(round((t_of_k(k) * (1 + lag) + rng.gauss(0, sigma)) * fps) / fps, 2)
                          for _ in range(n)))
    return tuple(rows)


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
LAB_LAG, LAB_SIGMA, LAB_SEED = 0.02, 0.02, 11505
LAB_T0 = tuple(t_closed(k, LAB_D, LAB_GS) for k in LAB_K)
assert [s(t, ".2f") for t in LAB_T0] == ["1.71", "1.99", "2.25", "2.32"]
LAB_RUNS = ((1.77, 1.70, 1.77), (2.03, 2.03, 2.00), (2.30, 2.30, 2.27), (2.33, 2.40, 2.37))
assert simulate(LAB_SEED, LAB_K, lambda k: t_closed(k, LAB_D, LAB_GS), LAB_LAG, LAB_SIGMA, LAB_FPS) == LAB_RUNS
# every time is a whole number of frames, to 0.01 s
assert all(abs(t * LAB_FPS - round(t * LAB_FPS)) < 0.31 for r in LAB_RUNS for t in r)
LAB_MEAN = tuple(round(mean(r), 2) for r in LAB_RUNS)
assert LAB_MEAN == (1.75, 2.02, 2.29, 2.37)
LAB_KM = tuple(k_from_t(t, LAB_D, LAB_GS) for t in LAB_MEAN)
assert [s(k, ".2f") for k in LAB_KM] == ["0.08", "0.45", "0.86", "0.99"]
LAB_OVER = tuple(100 * (t / t0 - 1) for t, t0 in zip(LAB_MEAN, LAB_T0))
assert [s(p, ".1f") for p in LAB_OVER] == ["2.1", "1.6", "1.9", "2.3"]
assert all(km > k for km, k in zip(LAB_KM, LAB_K))           # every value comes out high
assert sorted(LAB_MEAN) == list(LAB_MEAN)                    # the order of the means is the order of I/(m r^2)
# the ball, the worked line of the text: 0.850 x 2.02^2 / 2.40 - 1
assert s(0.850 * 2.02 ** 2 / 2.40 - 1, ".2f") == "0.45" and s(2.02 ** 2, ".3f") == "4.080"
# the systematic part: 2 % in t is about 4 % in 1 + k
assert s(1.02 ** 2, ".2f") == "1.04"
# the races for the order: where the loser is when the winner reaches the finish (the lag scales both alike)
ORD_BALL = LAB_D * (1 + LAB_K[0]) / (1 + LAB_K[1])           # full can against ball
ORD_EMPTY = LAB_D * (1 + LAB_K[2]) / (1 + LAB_K[3])          # tape against empty can
assert s(LAB_D - ORD_BALL, ".2f") == "0.31" and s(LAB_D - ORD_EMPTY, ".2f") == "0.07"
# the masses of the cans (index.md): 330 g of drink in 15 g of metal
assert 330 + 15 == 345 and 345 / 15 == 23

# ------------------------------------------------------------------------------------------- the errors
# a time read 0.03 s late, for the ball and the empty can
ERR_BALL = k_from_t(2.05, LAB_D, LAB_GS) - k_from_t(2.02, LAB_D, LAB_GS)
ERR_EMPTY = k_from_t(2.40, LAB_D, LAB_GS) - k_from_t(2.37, LAB_D, LAB_GS)
assert s(ERR_BALL, ".2f") == "0.04" and s(ERR_EMPTY, ".2f") == "0.05"
assert s(2 * 1.45 * 0.03 / 2.02, ".2f") == "0.04"
# the height 1 mm off: 1 + k changes by 1/130
ERR_H = (1 + LAB_KM[3]) * 0.001 / LAB_H
assert s(100 * 0.001 / LAB_H, ".1f") == "0.8" and s(ERR_H, ".2f") == "0.02"
# the mean of three runs: the scatter of the runs of the empty can, 2.33 to 2.40
assert s(max(LAB_RUNS[3]) - min(LAB_RUNS[3]), ".2f") == "0.07"
# the systematic error is larger than the timing error for the empty can: 0.99 - 0.9 = 0.09 > 0.05
assert LAB_KM[3] - 0.9 > ERR_EMPTY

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

# exr:moi-lab-hollow-ball: a hollow plastic ball with a thin wall (2/3) on the board of the lab
HOL_K = 2 / 3
HOL_T0 = t_closed(HOL_K, LAB_D, LAB_GS)
HOL_SEED = 11520
HOL_RUNS = simulate(HOL_SEED, (HOL_K,), lambda k: t_closed(k, LAB_D, LAB_GS), LAB_LAG, LAB_SIGMA, LAB_FPS)[0]
HOL_MEAN = round(mean(HOL_RUNS), 2)
HOL_KM = k_from_t(HOL_MEAN, LAB_D, LAB_GS)
HOL_BEHIND = LAB_D - LAB_D * (1 + 0.4) / (1 + HOL_K)         # when the solid ball finishes
assert s(HOL_T0, ".2f") == "2.17"
assert HOL_RUNS == (2.20, 2.27, 2.17) and HOL_MEAN == 2.21 and s(HOL_KM, ".2f") == "0.73"
assert s(0.850 * 2.21 ** 2 / 2.40 - 1, ".2f") == "0.73" and s(2 / 3, ".2f") == "0.67"
assert s(HOL_BEHIND, ".2f") == "0.19"

# exr:moi-lab-tape: a new roll (55 mm) and a roll that is nearly used up (41 mm), inner radius 38 mm
TPR_NEW, TPR_OLD = thick_ring(0.038, 0.055), thick_ring(0.038, 0.041)
TPR_TN, TPR_TO = t_closed(TPR_NEW, LAB_D, LAB_GS), t_closed(TPR_OLD, LAB_D, LAB_GS)
TPR_TE = LAB_T0[3]
assert s(TPR_NEW, ".2f") == "0.74" and s(TPR_OLD, ".2f") == "0.93"
assert s(TPR_TN, ".2f") == "2.22" and s(TPR_TO, ".2f") == "2.33" and s(TPR_TE, ".2f") == "2.32"
assert TPR_TO - TPR_TE < LAB_FRAME

# exr:moi-lab-errors: the empty can, t = 2.37 s; t 0.03 s late; h 2 mm high
LER_DT = k_from_t(2.40, LAB_D, LAB_GS) - k_from_t(2.37, LAB_D, LAB_GS)
LER_DH = k_from_t(2.37, LAB_D, G * 0.132 / LAB_L) - k_from_t(2.37, LAB_D, LAB_GS)
assert s(LER_DT, ".3f") == "0.051" and s(LER_DH, ".3f") == "0.031"
assert s(2 * 1.99 * 0.03 / 2.37, ".3f") == "0.050" and s(1.99 * 2 / 130, ".3f") == "0.031"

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
    for n, k, t0, r, m, km, o in zip(LAB_NAMES, LAB_K, LAB_T0, LAB_RUNS, LAB_MEAN, LAB_KM, LAB_OVER):
        print(f"  {n:10} k {k:.3f} closed {t0:.4f} runs {r} mean {m:.2f} k from mean {km:.4f} over {o:.2f} %")
    print(f"order races: ball {LAB_D - ORD_BALL:.3f} m behind, empty can {LAB_D - ORD_EMPTY:.3f} m behind")
    print(f"errors: 0.03 s ball {ERR_BALL:.4f}, empty {ERR_EMPTY:.4f}; 1 mm of h {ERR_H:.4f}")
    print("check:", CHK)
    print(f"mis: v {MIS_V:.3f}; ring {MIS_RING:.3f} disc {MIS_DISC:.3f}; K {MIS_KC:.2f} + {MIS_KR:.2f}")
    print(f"hollow: closed {HOL_T0:.4f}, runs {HOL_RUNS}, mean {HOL_MEAN:.2f}, k {HOL_KM:.4f}, behind {HOL_BEHIND:.3f}")
    print(f"tape rolls: new {TPR_NEW:.4f} t {TPR_TN:.4f}, old {TPR_OLD:.4f} t {TPR_TO:.4f}, empty can {TPR_TE:.4f}")
    print(f"lab errors: dt {LER_DT:.4f}, dh {LER_DH:.4f}; tyre omega {TYR_W:.2f}; energy {MEN_KC:.2f} {MEN_K:.2f}")
