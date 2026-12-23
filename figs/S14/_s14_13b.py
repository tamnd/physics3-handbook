"""S14, Chapter 13, sections 04 to 06 (part W2): the numbers of 04-nla-table-pulley, 05-nla-slope-pulley and
06-nla-milestone, and the drawing helpers of their figures s14-13-*. Run this file to print every number that the
text gives. g is \\const{g}, 9.81 m/s^2. The masses and coefficients are made up but close to real ones. In all
problems the string is light, does not stretch and stays tight, the pulley is light and smooth, and the air drag is
too small to count.

TABLE (04, ex:nla-table, fig:nla-table-pulley, the still of the moving figure nla-table-pulley): a block of m1 = 2.0
kg on a level table, mu_k = 0.20, pulled by a hanging mass of m2 = 1.0 kg. F_N = 19.62 N, friction 3.924 N, the
weight of the hanging mass 9.81 N. a = (m2 - mu_k m1) g / (m1 + m2) = 1.962 m/s^2, F_T = m2 (g - a) = 7.848 N. Check:
F_T - F_f = 3.924 N = m1 a. Without friction a = m2 g / (m1 + m2) = 3.27 m/s^2. From rest the mass falls 0.50 m in
0.714 s.

START (04, fig:nla-table-start): the same block with mu_s = 0.30. It starts when m2 > mu_s m1 = 0.60 kg; once it
moves it keeps moving for m2 > mu_k m1 = 0.40 kg. Just past the start, a = 0.7546 m/s^2 and F_T = 5.433 N, while the
weight of the hanging mass is 5.886 N. The graph runs to m2 = 1.5 kg.

SLOPE (05, ex:nla-slope, fig:nla-slope-pulley, fig:nla-slope-example, the still of the moving figure
nla-slope-pulley): a ramp of rise h = 0.30 m, base d = 0.40 m and length L = 0.50 m (3, 4, 5), a pulley at its top.
The same block, m1 = 2.0 kg, on the slope; a hanging mass m2 = 1.8 kg. F_g1 = 19.62 N, F_par = F_g1 h/L = 11.772 N,
F_perp = F_g1 d/L = 15.696 N, m2 g = 17.658 N. Without friction: a = (m2 - m1 h/L) g / (m1 + m2) = 1.549 m/s^2, F_T =
14.870 N. With mu_k = 0.20: friction 3.139 N down the slope, a = (m2 - m1 (h + mu_k d)/L) g / (m1 + m2) = 0.7228
m/s^2, F_T = 16.357 N. With mu_s = 0.30 the block stays at rest for 0.72 kg <= m2 <= 1.68 kg; below 0.72 kg it slides
down, above 1.68 kg it is pulled up (fig:nla-slope-band). At m2 = 0, a = -4.316 m/s^2 (the block slides down by
itself). The three cases of fig:nla-slope-pulley use m2 = 1.8 kg (pulled up), 0.4 kg (slides down, a = -1.962 m/s^2)
and 1.0 kg (at rest; static friction F_par - m2 g = 1.962 N up the slope).

MILESTONE (06). Problem 1 (ex:nla-ms-slope, fig:nla-ms-slope): two books of 1.0 kg each on the wooden board of the
tilt lab (lab:frc-tilt-board), L = 1.000 m. One book gave the mean 0.345 and mu_s = 0.35 +- 0.02; so the pair is
predicted to slip at h/d = 0.35 +- 0.02, at h = 0.330 m (d = 0.944 m), between 0.313 m and 0.347 m. At the slip F_par
= 6.481 N, F_perp = 18.519 N and the static friction is 6.481 N up the slope. The two books gave the mean 0.350 and
0.35 +- 0.02 (simulated): the means differ by 0.005, less than 0.04, and the prediction passes.

Problem 2 (ex:nla-ms-atwood, fig:nla-ms-atwood): the heaviest pair of lab:nla-atwood-bottles, m1 = 0.750 kg and m2 =
1.250 kg, with the friction F_f = 0.196 N +- 0.049 N (20 g +- 5 g) of the friction run. Without friction a0 = 2.4525
m/s^2 +- 0.0098 m/s^2. With friction a = ((m2 - m1) g - F_f) / (m1 + m2) = 2.3544 m/s^2 +- 0.0343 m/s^2, F_T2 = m2 (g
- a) = 9.320 N, F_T1 = m1 (g + a) = 9.123 N, and the fall of 0.75 m takes 0.798 s. The lab measured 2.360 m/s^2 +-
0.020 m/s^2 (simulated): with friction the gap is 0.0056, less than 0.054 (passes); without friction it is 0.0925,
more than 0.030 (fails). The bottles start only if (m2 - m1) g > F_f, more than 20 g.

Problem 3 (fig:nla-ms-lift): a person of 60 kg in a lift that speeds up from rest to 3.0 m/s in 2.0 s: a = 1.5 m/s^2,
F_N = m (g + a) = 678.6 N, a scale in kilograms 69.17 kg. Check against lab:wgt-phone-lift (simulated): the speed
from the pressure, (13.3 m - 3.7 m) / 6.0 s = 1.6 m/s, and the width of the hump, 1.8 s, give a = 0.889 m/s^2 and F_N
= 641.9 N. The heights are sure to about 0.1 m and the width to about 0.1 s (taken), so F_N lies between 638.1 N (9.4
m in 6.0 s, 1.9 s) and 646.2 N (9.8 m, 1.7 s), about 4 N each way. The phone gave a = 0.91 m/s^2 and F_N = 643.2 N,
with the offset known to about 0.01 m/s^2 (0.6 N): the prediction passes.
"""

import math

import numpy as np

from phb.figlib import style
from phb.figlib import physics as ph

G = 9.81                 # m/s^2, \const{g}

# ------------------------------------------------------------------------------------------------ 04: the table
TP_M1 = 2.0              # kg, the block
TP_M2 = 1.0              # kg, the hanging mass
TP_MUK = 0.20
TP_MUS = 0.30
TP_FN = TP_M1 * G
TP_FK = TP_MUK * TP_FN
TP_W2 = TP_M2 * G


def table_a(m1, m2, muk, g=G):
    """The acceleration of a block m1 on a level table pulled by a hanging mass m2, while the block slides."""
    return (m2 - muk * m1) * g / (m1 + m2)


TP_A = table_a(TP_M1, TP_M2, TP_MUK)
TP_T = TP_M2 * (G - TP_A)
TP_A0 = table_a(TP_M1, TP_M2, 0.0)
TP_FALL = 0.50           # m
TP_TFALL = math.sqrt(2 * TP_FALL / TP_A)
assert abs(TP_A - 1.962) < 1e-12 and abs(TP_T - 7.848) < 1e-12 and abs(TP_FK - 3.924) < 1e-12
assert abs((TP_T - TP_FK) - TP_M1 * TP_A) < 1e-12
assert round(TP_A0, 2) == 3.27 and round(TP_TFALL, 3) == 0.714

TP_START = TP_MUS * TP_M1            # kg, the hanging mass that starts the block
TP_KEEP = TP_MUK * TP_M1             # kg, the least hanging mass that keeps it moving
TP_A_START = table_a(TP_M1, TP_START, TP_MUK)
TP_T_START = TP_START * (G - TP_A_START)
TP_W_START = TP_START * G
assert abs(TP_START - 0.60) < 1e-12 and abs(TP_KEEP - 0.40) < 1e-12
assert round(TP_A_START, 4) == 0.7546 and round(TP_T_START, 3) == 5.433 and round(TP_W_START, 3) == 5.886

# ------------------------------------------------------------------------------------------------ 05: the slope
SP_H, SP_D, SP_L = 0.30, 0.40, 0.50          # m
assert abs(SP_L ** 2 - SP_H ** 2 - SP_D ** 2) < 1e-12
SP_M1 = 2.0              # kg
SP_M2 = 1.8              # kg
SP_MUK = 0.20
SP_MUS = 0.30
SP_FG = SP_M1 * G
SP_PAR = SP_FG * SP_H / SP_L
SP_PERP = SP_FG * SP_D / SP_L
SP_W2 = SP_M2 * G
SP_FK = SP_MUK * SP_PERP


def slope_a(m1, m2, mus, muk, h=SP_H, d=SP_D, L=SP_L, g=G):
    """The acceleration up the slope of a block m1 on a slope (h, d, L) pulled up by a hanging mass m2 over a pulley
    at the top: zero while static friction (mu_s) can hold it, with kinetic friction (mu_k) while it slides."""
    if m2 * L > m1 * (h + mus * d):
        return (m2 - m1 * (h + muk * d) / L) * g / (m1 + m2)
    if m2 * L < m1 * (h - mus * d):
        return (m2 - m1 * (h - muk * d) / L) * g / (m1 + m2)
    return 0.0


SP_A0 = slope_a(SP_M1, SP_M2, 0.0, 0.0)
SP_T0 = SP_M2 * (G - SP_A0)
SP_A = slope_a(SP_M1, SP_M2, SP_MUS, SP_MUK)
SP_T = SP_M2 * (G - SP_A)
SP_LOW = SP_M1 * (SP_H - SP_MUS * SP_D) / SP_L     # kg: below this the block slides down
SP_HIGH = SP_M1 * (SP_H + SP_MUS * SP_D) / SP_L    # kg: above this it is pulled up
SP_A_ALONE = slope_a(SP_M1, 0.0, SP_MUS, SP_MUK)
assert abs(SP_PAR - 11.772) < 1e-12 and abs(SP_PERP - 15.696) < 1e-12 and abs(SP_FK - 3.1392) < 1e-12
assert round(SP_A0, 3) == 1.549 and round(SP_T0, 2) == 14.87
assert round(SP_A, 4) == 0.7228 and round(SP_T, 3) == 16.357
assert abs((SP_T - SP_PAR - SP_FK) - SP_M1 * SP_A) < 1e-12
assert abs(SP_LOW - 0.72) < 1e-12 and abs(SP_HIGH - 1.68) < 1e-12 and round(SP_A_ALONE, 3) == -4.316
assert abs(SP_A_ALONE + G * (SP_H - SP_MUK * SP_D) / SP_L) < 1e-12

# The three cases of fig:nla-slope-pulley (the same block and slope, mu_s = 0.30, mu_k = 0.20)
SP_CASES = (1.8, 0.4, 1.0)           # kg: pulled up, slides down, stays at rest
assert slope_a(SP_M1, 1.8, SP_MUS, SP_MUK) > 0 > slope_a(SP_M1, 0.4, SP_MUS, SP_MUK)
assert slope_a(SP_M1, 1.0, SP_MUS, SP_MUK) == 0.0 and 1.0 * G < SP_PAR     # at rest, static friction up the slope
SP_STATIC = SP_PAR - 1.0 * G         # N, the static friction of case (c), up the slope

# ------------------------------------------------------------------------------------------------ 06: problem 1
MS_BOOK = 1.0            # kg, each book
MS_M = 2 * MS_BOOK
MS_BOARD = 1.000         # m
MS_MUS = 0.35            # one book on wood, lab:frc-tilt-board
MS_DMU = 0.02
MS_ONE = 0.3452          # the mean of one book on wood, lab:frc-tilt-board (simulated)
MS_PAIR = 0.350          # the mean of the two books, lab:frc-tilt-board (simulated)


def slip_hd(ratio, L=MS_BOARD):
    """The rise h and base d of a board of length L at the tilt h/d = ratio."""
    d = L / math.sqrt(1 + ratio * ratio)
    return ratio * d, d


MS_H, MS_D = slip_hd(MS_MUS)
MS_H_LO, _ = slip_hd(MS_MUS - MS_DMU)
MS_H_HI, _ = slip_hd(MS_MUS + MS_DMU)
MS_FG = MS_M * G
MS_PAR = MS_FG * MS_H / MS_BOARD
MS_PERP = MS_FG * MS_D / MS_BOARD
assert round(MS_H, 3) == 0.330 and round(MS_D, 3) == 0.944
assert round(MS_H_LO, 3) == 0.313 and round(MS_H_HI, 3) == 0.347
assert abs(MS_PAR - MS_MUS * MS_PERP) < 1e-12
assert round(MS_PAR, 3) == 6.481 and round(MS_PERP, 3) == 18.519
assert abs(MS_PAIR - MS_ONE) < 2 * MS_DMU

# ------------------------------------------------------------------------------------------------ 06: problem 2
AT_M1, AT_M2 = 0.750, 1.250          # kg, the heaviest pair of lab:nla-atwood-bottles
AT_M = AT_M1 + AT_M2
AT_DM0, AT_DDM = 0.020, 0.005        # kg, the extra water of the friction run, and its step
AT_FF = AT_DM0 * G                   # N, the friction at the pulleys
AT_DFF = AT_DDM * G
AT_A0 = (AT_M2 - AT_M1) * G / AT_M
AT_DA0 = 0.002 * G / AT_M            # the difference of the masses is sure to 2 g
AT_A = ((AT_M2 - AT_M1) * G - AT_FF) / AT_M
AT_DA = AT_DA0 + AT_DFF / AT_M
AT_T2 = AT_M2 * (G - AT_A)
AT_T1 = AT_M1 * (G + AT_A)
AT_FALL = math.sqrt(2 * 0.75 / AT_A)
AT_MEAS, AT_DMEAS = 2.360, 0.020     # m/s^2, the mean of the three runs and the uncertainty of every mean (simulated)
assert round(AT_A0, 4) == 2.4525 and round(AT_A, 4) == 2.3544 and round(AT_DA, 4) == 0.0343
assert abs(AT_T2 - AT_T1 - AT_FF) < 1e-12 and round(AT_T2, 3) == 9.320 and round(AT_T1, 3) == 9.123
assert abs(AT_MEAS - AT_A) < AT_DA + AT_DMEAS and abs(AT_MEAS - AT_A0) > AT_DA0 + AT_DMEAS

# ------------------------------------------------------------------------------------------------ 06: problem 3
LF_M = 60.0              # kg
LF_V = 3.0               # m/s
LF_T = 2.0               # s
LF_A = LF_V / LF_T
LF_FN = LF_M * (G + LF_A)
LF_KG = LF_FN / G
assert LF_A == 1.5 and abs(LF_FN - 678.6) < 1e-9 and round(LF_KG, 2) == 69.17

# lab:wgt-phone-lift, simulated: the speed from the pressure, the width of the hump, and the phone
LAB_V = (13.3 - 3.7) / 6.0           # m/s
LAB_DH = 0.1                         # m, each height
LAB_W = 1.8                          # s, the width of the hump at half its height
LAB_DW = 0.1                         # s, read from the graph
LAB_APRED = LAB_V / LAB_W
LAB_FPRED = LF_M * (G + LAB_APRED)
LAB_REL = 2 * LAB_DH / (13.3 - 3.7) + LAB_DW / LAB_W
LAB_DA = LAB_REL * LAB_APRED
LAB_DF = LF_M * LAB_DA
LAB_AMEAS = 0.91                     # m/s^2, the phone
LAB_DAMEAS = 0.01                    # m/s^2, the offset
LAB_FMEAS = LF_M * (G + LAB_AMEAS)
LAB_ALO = (13.3 - 3.7 - 2 * LAB_DH) / 6.0 / (LAB_W + LAB_DW)     # the smallest speed and the longest time
LAB_AHI = (13.3 - 3.7 + 2 * LAB_DH) / 6.0 / (LAB_W - LAB_DW)     # the largest speed and the shortest time
LAB_FLO, LAB_FHI = LF_M * (G + LAB_ALO), LF_M * (G + LAB_AHI)
assert round(LAB_FLO, 1) == 638.1 and round(LAB_FHI, 1) == 646.2 and LAB_FLO < LAB_FMEAS < LAB_FHI
assert abs(LAB_V - 1.6) < 1e-12 and round(LAB_APRED, 3) == 0.889 and round(LAB_FPRED, 1) == 641.9
assert round(LAB_DF) == 4 and abs(LAB_FMEAS - 643.2) < 1e-9
assert abs(LAB_FMEAS - LAB_FPRED) < LAB_DF + LF_M * LAB_DAMEAS


# ------------------------------------------------------------------------------------------------ drawing helpers
def table(c, x0, x1, top, slab=0.05, legs=True, inset=0.12):
    """A table: a top from x0 to x1 at the height `top`, `slab` thick, with two legs to the floor at y = 0 and the
    floor under them (legs=True)."""
    c.path([(x0, top), (x1, top), (x1, top - slab), (x0, top - slab)], color="ink", width=style.VECTOR, closed=True,
           fill="muted!25")
    if legs:
        for x in (x0 + inset, x1 - inset):
            c.path([(x - 0.025, top - slab), (x + 0.025, top - slab), (x + 0.025, 0.0), (x - 0.025, 0.0)],
                   color="ink", width=style.CTRL, closed=True, fill="muted!15")
        ph.ground(c, x0 - 0.1, x1 + 0.5, 0.0)


def edge_pulley(c, x1, top, y_rope, r=0.07, dx=0.11, slab=0.05):
    """A pulley clamped to the edge x1 of a table top at `top`, so that a level rope at the height y_rope runs over
    its top. Gives back the Pulley."""
    o = np.array([x1 + dx, y_rope - r])
    c.path([(x1, top - slab / 2), tuple(o)], color="ink", width=ph.PART)
    return ph.pulley(c, tuple(o), r=r)


def weight_block(c, top_mid, w=0.2, h=0.2):
    """A hanging mass: a darker block w wide and h high whose top face has its middle at top_mid. Gives back its
    Body."""
    x, y = top_mid
    return ph.block(c, (x, y - h / 2), w, h, k=0.6)


def slope_pulley(c, s, y_rope, r=0.07, over=0.06):
    """A pulley at the top of the slope s, held by a short bar from the top corner, placed so that a rope at the
    height y_rope above the slope, parallel to it, runs onto the top of the wheel. Gives back the Pulley."""
    top = s.at(s.length, 0.0)
    o = s.at(s.length + over, y_rope - r)
    c.path([tuple(top), tuple(o)], color="ink", width=ph.PART)
    return ph.pulley(c, tuple(o), r=r)


def check_rows(c, f, rows, gap=4):
    """The check of a milestone problem in the Frame f: one row for each (y, value, (low, high), text, measured,
    side), a point with a level bar from low to high, hollow for a prediction and filled for a measurement, with
    its text at the end of the bar on the side "right" or "left"."""
    for y, v, (lo, hi), text, measured, side in rows:
        color = "ink" if measured else "muted"
        a, b = f(lo, y), f(hi, y)
        c.path([a, b], color=color, width=style.CTRL)
        for t in (a, b):
            c.tick(t, (0, 1), length=3.0, color=color, width=style.CTRL)
        c.point(f(v, y), color=color, r=1.8, hollow=not measured)
        c.text(b if side == "right" else a, text, pos=side, gap=gap)


if __name__ == "__main__":
    print(f"04 table: F_N {TP_FN:.4f} N, F_f {TP_FK:.4f} N, m2 g {TP_W2:.4f} N, a {TP_A:.4f} m/s^2, "
          f"F_T {TP_T:.4f} N, no friction a {TP_A0:.4f} m/s^2, fall 0.50 m in {TP_TFALL:.4f} s")
    print(f"04 start: m2 > {TP_START:.2f} kg, keeps moving above {TP_KEEP:.2f} kg; at the start a {TP_A_START:.4f}"
          f" m/s^2, F_T {TP_T_START:.4f} N, m2 g {TP_W_START:.4f} N")
    print(f"05 slope: F_g {SP_FG:.4f} N, F_par {SP_PAR:.4f} N, F_perp {SP_PERP:.4f} N, m2 g {SP_W2:.4f} N, "
          f"friction {SP_FK:.4f} N")
    print(f"05 no friction: a {SP_A0:.4f} m/s^2, F_T {SP_T0:.4f} N; mu_k 0.20: a {SP_A:.4f} m/s^2, F_T {SP_T:.4f} N")
    print(f"05 rest for {SP_LOW:.2f} kg to {SP_HIGH:.2f} kg; by itself a {SP_A_ALONE:.4f} m/s^2; cases "
          + ", ".join(f"{m} kg: {slope_a(SP_M1, m, SP_MUS, SP_MUK):.4f}" for m in SP_CASES)
          + f"; static friction in (c) {SP_STATIC:.4f} N")
    print(f"06 p1: h {MS_H:.4f} m, d {MS_D:.4f} m, h from {MS_H_LO:.4f} to {MS_H_HI:.4f} m, F_par {MS_PAR:.4f} N, "
          f"F_perp {MS_PERP:.4f} N, means differ by {MS_PAIR - MS_ONE:.4f}")
    print(f"06 p2: a0 {AT_A0:.4f} +- {AT_DA0:.4f}, a {AT_A:.4f} +- {AT_DA:.4f} m/s^2, F_f {AT_FF:.4f} N, "
          f"F_T2 {AT_T2:.4f} N, F_T1 {AT_T1:.4f} N, fall 0.75 m in {AT_FALL:.4f} s; gaps {AT_MEAS - AT_A:.4f}, "
          f"{AT_A0 - AT_MEAS:.4f}")
    print(f"06 p3: a {LF_A} m/s^2, F_N {LF_FN:.2f} N, scale {LF_KG:.3f} kg; lab: v {LAB_V:.3f} m/s, a {LAB_APRED:.4f}"
          f" m/s^2, F_N {LAB_FPRED:.2f} +- {LAB_DF:.2f} N ({LAB_REL:.4f}), phone {LAB_FMEAS:.2f} N"
          f"; range a {LAB_ALO:.4f} to {LAB_AHI:.4f}, F_N {LAB_FLO:.2f} to {LAB_FHI:.2f} N")
