"""S14, Chapter 10, sections 4 to 6 (part W2): the numbers of 04-frc-roads, 05-frc-tilt-lab and 06-frc-misconceptions,
shared by the figures s14-10-... of these sections, and the drawing helpers of these figures. Run this file to print
every number that the text gives.

HIGHWAY CODE (ex:frc-highway-code): the row of 70 mph of data/S14/highway-code-stopping gives the braking distance
75 m. 70 mph = 70 x 0.44704 = 31.29 m/s. On a level road with the same deceleration all the way,
a = v^2 / (2 s) = 6.528 m/s^2 (printed 6.53), and mu = a / g = 0.665 (printed 0.67). The estimate: v about 30 m/s,
a about 900 / 150 = 6 m/s^2, mu about 0.6. From the printed speed: 31.29^2 / 150 = 6.527 m/s^2 and
6.527 / 9.81 = 0.6653. The fit of Chapter 3 (sec:acc-stopping), a = 6.52 m/s^2, gives 0.665 too (0.6646).
fig:frc-braking-fbd draws the friction 0.665 times the weight.
BRAKING (fig:frc-braking, the still of the moving figure frc-braking): a car at 70 mph, the thinking distance 21 m of
the Highway Code, and the braking distance v^2 / (2 mu g) with the coefficients of Table 6.1 of ling2016 (rubber on
concrete): dry, wheels rolling at the static limit, mu_s = 1.0: 49.9 m; dry, wheels locked, mu_k = 0.7: 71.3 m; wet,
rolling, mu_s = 0.6 (the middle of 0.5 to 0.7): 83.2 m; wet, locked, mu_k = 0.4 (the middle of 0.3 to 0.5): 124.8 m.
The stopping distances: 70.9, 92.3, 104.2 and 145.8 m; the Highway Code gives 96 m. The wet distances are 1.67 and 1.75
times the dry ones; with the low ends of the wet ranges (0.5 and 0.3) they are 2.0 and 2.33 times.

LAB (lab:frc-tilt-board, SIMULATED): a hardback book of 0.80 kg on a board of length L = 1.000 m. The board is tilted
slowly until the book slips; then h (the height of the raised end) and d (the base) are read with a ruler. Three
surfaces under the book: the bare wood of the board, a sheet of printer paper taped on it, and a cotton tea towel
taped on it, with the true mu_s 0.35, 0.45 and 0.60. Five slips on each surface, and five more on the wood with two
such books taped together (1.60 kg), with the same true mu_s. Each slip has its own mu_s, scattered about the true
value by a normal scatter of 0.015 (the book, the board and the speed of the tilt change a little from slip to slip).
Each reading of h and of d has a normal scatter of 2 mm and is rounded to 1 mm. numpy default_rng(1010). The result
on each surface is the mean of the five values of h / d with the uncertainty half the range, rounded to one
significant figure (sec:msr-how-sure).
The results: wood 0.35 +- 0.02 (h / d 0.326, 0.336, 0.361, 0.354, 0.349; mean 0.3452, half the range 0.0175), paper
0.45 +- 0.02, cloth 0.60 +- 0.02, wood with two books 0.35 +- 0.02. Each sqrt(h^2 + d^2) is within 3 mm of L.

HEAVY (mis:frc-heavy-slides, fig:frc-mis-heavy): the book of 0.80 kg and the two books of 1.60 kg on the bare wood
(mu_s = 0.35) at h = 0.300 m on the board of 1.000 m, so d = 0.954 m. The part along the slope F_par = m g h / L:
2.35 N and 4.71 N. The limit mu_s F_perp = mu_s m g d / L: 2.62 N and 5.24 N. Both double; the book stays.
"""

import math

import numpy as np

from _s14_03b import HC_BRAKE, HC_MPH, HC_THINK

from phb.figlib import style

G = 9.81                 # m/s^2, \const{g}
MPH = 0.44704            # m/s in one mile per hour (exact)

# ------------------------------------------------------------------------------------------------ section 4
V70 = 70 * MPH
S70 = float(HC_BRAKE[HC_MPH.index(70)])
T70 = float(HC_THINK[HC_MPH.index(70)])
A70 = V70 ** 2 / (2 * S70)
MU70 = A70 / G
MU_CH3 = 6.52 / G
assert (S70, T70) == (75.0, 21.0)
assert f"{V70:.2f} {A70:.3f} {MU70:.3f} {MU_CH3:.4f}" == "31.29 6.528 0.665 0.6646", (V70, A70, MU70, MU_CH3)
assert f"{31.29 ** 2 / 150:.3f} {6.527 / 9.81:.4f} {6.52 / 9.81:.3f}" == "6.527 0.6653 0.665"   # the printed values

# the four cases of fig:frc-braking: (words, mu)
CASES = [("dry, rolling", 1.0), ("dry, locked", 0.7), ("wet, rolling", 0.6), ("wet, locked", 0.4)]
BRAKE = [V70 ** 2 / (2 * mu * G) for _, mu in CASES]
STOP = [T70 + b for b in BRAKE]
assert [f"{b:.1f}" for b in BRAKE] == ["49.9", "71.3", "83.2", "124.8"], BRAKE
assert [f"{s:.1f}" for s in STOP] == ["70.9", "92.3", "104.2", "145.8"], STOP
assert f"{BRAKE[2] / BRAKE[0]:.2f} {BRAKE[3] / BRAKE[1]:.2f} {1.0 / 0.5:.2f} {0.7 / 0.3:.2f}" == "1.67 1.75 2.00 2.33"


def braking_distance(v, mu):
    """The braking distance (m) from v (m/s) on a level road with the coefficient mu."""
    return v ** 2 / (2 * mu * G)


# ------------------------------------------------------------------------------------------------ section 5 (SIMULATED)
LAB_SEED = 1010
LAB_L = 1.000            # m, the board
BOOK_M = 0.80            # kg
SURFACES = [("wood", 0.35), ("paper", 0.45), ("cloth", 0.60)]
SLIP_SD = 0.015          # the scatter of mu_s from slip to slip
READ_SD = 0.002          # m, the scatter of each reading of h and d
N_SLIP = 5


def _slips(rng, mu):
    """Five slips: the readings (h, d) in metres, rounded to 1 mm."""
    out = []
    for _ in range(N_SLIP):
        m = mu + rng.normal(0.0, SLIP_SD)
        d = LAB_L / math.sqrt(1 + m * m)
        h = m * d
        out.append((round(h + rng.normal(0.0, READ_SD), 3), round(d + rng.normal(0.0, READ_SD), 3)))
    return out


_rng = np.random.default_rng(LAB_SEED)
LAB = {name: _slips(_rng, mu) for name, mu in SURFACES}
LAB["wood, two books"] = _slips(_rng, SURFACES[0][1])
LAB_KEYS = ["wood", "paper", "cloth", "wood, two books"]


def ratios(key):
    """The five values h / d, rounded to 3 decimals as the table prints them."""
    return [round(h / d, 3) for h, d in LAB[key]]


def one_sf(x):
    """x rounded to one significant figure, and its number of decimals."""
    k = -int(math.floor(math.log10(abs(x))))
    return round(x, k), k


def result(key):
    """The mean of h / d, half the range, and both rounded (the uncertainty to 1 significant figure)."""
    r = ratios(key)
    mean = sum(r) / len(r)
    half = (max(r) - min(r)) / 2
    u, k = one_sf(half)
    return mean, half, round(mean, k), u, k


assert ratios("wood") == [0.326, 0.336, 0.361, 0.354, 0.349], ratios("wood")
assert ratios("wood, two books") == [0.363, 0.37, 0.346, 0.335, 0.337], ratios("wood, two books")
assert [f"{result(k)[2]:.2f} {result(k)[3]:.2f}" for k in LAB_KEYS] == ["0.35 0.02", "0.45 0.02", "0.60 0.02",
                                                                       "0.35 0.02"]
assert f"{sum(ratios('wood')):.3f} {result('wood')[0]:.4f} {result('wood')[1]:.4f}" == "1.726 0.3452 0.0175"
assert all(abs(math.hypot(h, d) - LAB_L) <= 0.0035 for k in LAB_KEYS for h, d in LAB[k])


# ------------------------------------------------------------------------------------------------ section 6
HV_H = 0.300
HV_D = math.sqrt(LAB_L ** 2 - HV_H ** 2)
HV_MU = SURFACES[0][1]
HV = [(m, m * G * HV_H / LAB_L, HV_MU * m * G * HV_D / LAB_L) for m in (BOOK_M, 2 * BOOK_M)]
assert f"{HV_D:.3f}" == "0.954"
assert [f"{p:.2f} {q:.2f}" for _, p, q in HV] == ["2.35 2.62", "4.71 5.24"], HV


# ------------------------------------------------------------------------------------------------ drawing helpers
def wheel(c, centre, r, fill="muted!30", spokes=5, turn=0.0):
    """A wheel at centre of radius r: a dark tyre, a light rim and a few spokes, turned by `turn` radians."""
    x, y = centre
    c.circle((x, y), r, color="ink", width=style.VECTOR, fill="ink!70")
    c.circle((x, y), 0.68 * r, color="ink", width=style.CTRL, fill=fill)
    for k in range(spokes):
        t = turn + 2 * math.pi * k / spokes
        c.path([(x + 0.12 * r * math.cos(t), y + 0.12 * r * math.sin(t)),
                (x + 0.68 * r * math.cos(t), y + 0.68 * r * math.sin(t))], color="ink", width=style.CTRL)
    c.circle((x, y), 0.12 * r, color="ink", width=style.CTRL, fill="white")


def wheel_plain(c, centre, r, fill="muted!30"):
    """A wheel with no spokes, so that arrows and labels can cross it: a dark tyre, a light disc and a hub."""
    c.circle(tuple(centre), r, color="ink", width=style.VECTOR, fill="ink!70")
    c.circle(tuple(centre), 0.8 * r, color="ink", width=style.CTRL, fill=fill)
    c.circle(tuple(centre), 0.1 * r, color="ink", width=style.CTRL, fill="white")


if __name__ == "__main__":
    print(f"70 mph: v {V70:.4f} m/s, s {S70} m, a {A70:.4f} m/s^2, mu {MU70:.4f}; ch3 6.52 -> {MU_CH3:.4f}; "
          f"printed: {31.29 ** 2 / 150:.4f} m/s^2, {6.527 / 9.81:.4f}")
    for (w, mu), b, s in zip(CASES, BRAKE, STOP):
        print(f"  {w:13s} mu {mu}: braking {b:.2f} m, stopping {s:.2f} m")
    for key in LAB_KEYS:
        mean, half, m, u, k = result(key)
        hs = " ".join(f"{h:.3f}/{d:.3f}" for h, d in LAB[key])
        hyp = " ".join(f"{math.hypot(h, d):.3f}" for h, d in LAB[key])
        print(f"{key:16s} {hs}\n   h/d {ratios(key)} mean {mean:.4f} half {half:.4f} -> {m:.{k}f} +- {u:.{k}f}"
              f"\n   sqrt(h^2+d^2) {hyp}")
    print(f"heavy: d {HV_D:.4f}; " + "; ".join(f"m {m}: F_par {p:.3f} N, limit {q:.3f} N" for m, p, q in HV))
