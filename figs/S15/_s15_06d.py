"""S15, Chapter 6 (Impulse), part W2b: the numbers of the sections sec:imp-sport, sec:imp-drop-lab and
sec:imp-misconceptions and their problems, and the drawing helpers of their figures. The numbers need no phb and no
numpy, so `python3 _s15_06d.py` prints every number that the text gives. g is \\const{g}, 9.81 m/s^2.

CATCH (ex:imp-egg, fig:imp-catch): an egg of 0.060 kg moves level at 5.0 m/s into a hand, which moves back a
distance d while the egg slows steadily to rest. The positive direction is the direction of the egg. The time of
the stop is Delta t = 2 d / v (the area of the speed-time triangle, sec:acc-area), and the mean force of the hand
on the egg is F_avg = Delta p / Delta t, negative. d = 0.02 m gives 0.0080 s and -37.5 N; d = 0.20 m gives
0.080 s and -3.75 N. The weight of the egg, 0.5886 N, acts at right angles to the line and is left out.
LANDING (ex:imp-landing, fig:imp-landing): a person of 60 kg jumps down from 1.0 m, so v = sqrt(2 g h) = 4.43 m/s
down (eq:cen-conservation). Up is positive. Straight legs stop the body in about 0.01 m, bent knees in about
0.30 m (typical values). Net force = m v / Delta t; the push of the ground = net force + weight (588.6 N).
HIT (sec:imp-sport): in the test of cross1998 the ball stayed on the bat for about 1.5 ms, and the pulse reached
the hands in about 1 ms. A bat at a typical 30 m/s moves 4.5 cm in 1.5 ms.
DROP LAB (lab:imp-drop, fig:imp-drop-plot, tbl:imp-drop): SIMULATED readings of phyphox "Acceleration with g", z
axis up (out of the screen of a phone that lies flat, screen up). The reading r is the push of the supports on the
phone per kilogram: g at rest, 0 in free fall, g + a during the stop. The box is let go at about t = 0.1 s from a
height near 0.50 m, falls for sqrt(2h/g) = 0.319 s and hits the cushion at sqrt(2gh) = 3.13 m/s. The stop takes
T = 0.050 s with the phone taped to the floor of the box (no padding) and T = 0.100 s with the phone in foam
(padding). The shape of r in the stop: (A + g) sin(pi s) for s = (t - t0)/T up to 1/2, then g + A sin(pi s), and g
after; A is chosen so that the area of (r - g) over the stop is the impact speed (no rebound). Sampling 200 Hz,
noise of typical size 0.15 m/s^2, readings rounded to 0.01 m/s^2. Each drop has its own height (typical scatter
0.01 m), its own T (typical scatter 5 %) and its own place on the sampling grid. Delta v of each drop is the sum
of the strips (r - g) x 0.005 s over the samples of the stop.
EXERCISES: exr:imp-water-balloon, exr:imp-jump, exr:imp-bat, exr:imp-lab-strips, exr:imp-two-cars and the check
blocks chk:imp-sport and chk:imp-drop-lab (numbers printed below).
"""

import math
import random

try:
    import numpy as np

    from phb.figlib import style
except ImportError:  # python3 _s15_06d.py prints the numbers with no phb and no numpy
    np = style = None

G = 9.81  # \const{g}, m/s^2

# ---- catching an egg ----
EGG_M = 0.060
EGG_V = 5.0
EGG_D = (0.02, 0.20)
EGG_P = EGG_M * EGG_V
EGG_DT = tuple(2 * d / EGG_V for d in EGG_D)
EGG_F = tuple(-EGG_P / dt for dt in EGG_DT)          # the mean force of the hand on the egg, negative
EGG_W = EGG_M * G
EGG_RATIO = tuple(abs(f) / EGG_W for f in EGG_F)
assert abs(EGG_P - 0.30) < 1e-12 and abs(EGG_DT[0] - 0.008) < 1e-12 and abs(EGG_DT[1] - 0.080) < 1e-12
assert abs(EGG_F[0] + 37.5) < 1e-9 and abs(EGG_F[1] + 3.75) < 1e-9
assert round(EGG_W, 4) == 0.5886 and round(EGG_RATIO[0]) == 64 and round(EGG_RATIO[1], 1) == 6.4

# ---- landing from a jump ----
LAND_M = 60.0
LAND_H = 1.0
LAND_V = math.sqrt(2 * G * LAND_H)                     # speed at the ground, down
LAND_D = (0.01, 0.30)
LAND_P = -LAND_M * LAND_V                              # up positive: the momentum before the stop
LAND_DT = tuple(2 * d / LAND_V for d in LAND_D)
LAND_NET = tuple(-LAND_P / dt for dt in LAND_DT)       # mean net force, up
LAND_W = LAND_M * G
LAND_GROUND = tuple(f + LAND_W for f in LAND_NET)      # the push of the ground: net force plus the weight
LAND_RATIO = tuple(f / LAND_W for f in LAND_GROUND)
assert round(LAND_V, 2) == 4.43 and round(LAND_P, 1) == -265.8
assert round(LAND_DT[0] * 1000, 2) == 4.52 and round(LAND_DT[1], 3) == 0.135
assert round(LAND_NET[0]) == 58860 and round(LAND_NET[1]) == 1962
assert round(LAND_GROUND[0]) == 59449 and round(LAND_GROUND[1], 1) == 2550.6
assert round(LAND_RATIO[0]) == 101 and round(LAND_RATIO[1], 1) == 4.3

# ---- the hit ----
HIT_T = 1.5e-3          # cross1998, contact of the ball on the bat
HIT_HANDS = 1.0e-3      # cross1998, the time for the pulse to reach the hands
BAT_V = 30.0            # a typical speed of the barrel of a bat
BAT_X = BAT_V * HIT_T
assert abs(BAT_X - 0.045) < 1e-12

# ---- the drop lab (simulated readings) ----
LAB_H = 0.50
LAB_V = math.sqrt(2 * G * LAB_H)
LAB_TFALL = math.sqrt(2 * LAB_H / G)
FS = 200.0
DTS = 1 / FS
T_BARE, T_PAD = 0.050, 0.100
G8, G16 = 8 * G, 16 * G
NOISE = 0.15
T_END = 0.600
assert round(LAB_V, 2) == 3.13 and round(LAB_TFALL, 3) == 0.319
assert round(T_BARE / DTS) == 10 and round(T_PAD / DTS) == 20


def amp(dv, T):
    """A of the stop shape, so that the area of (r - g) over the stop is dv."""
    return (math.pi * (dv + G * T / 2) / T - G) / 2


def reading(t, t_rel, t0, T, dv):
    """The true reading (no noise) of "Acceleration with g", z up, at the time t."""
    if t < t_rel:
        return G
    if t < t0:
        return 0.0
    s = (t - t0) / T
    a = amp(dv, T)
    if s <= 0.5:
        return (a + G) * math.sin(math.pi * s)
    if s <= 1.0:
        return G + a * math.sin(math.pi * s)
    return G


def drop(rng, T0):
    """One simulated drop: the times, the readings and the facts of the drop."""
    h = LAB_H + rng.gauss(0, 0.01)
    T = T0 * (1 + rng.gauss(0, 0.05))
    t_rel = 0.1 + rng.random() * DTS
    t0 = t_rel + math.sqrt(2 * h / G)
    dv = math.sqrt(2 * G * h)
    ts = [k * DTS for k in range(int(round(T_END / DTS)) + 1)]
    rs = [round(reading(t, t_rel, t0, T, dv) + rng.gauss(0, NOISE), 2) for t in ts]
    ks = [k for k, t in enumerate(ts) if t0 <= t < t0 + T]
    strips = sum((rs[k] - G) * DTS for k in ks)
    return dict(h=h, T=T, t0=t0, dv=dv, ts=ts, rs=rs, ks=ks, dv_strips=strips, peak=max(rs))


_rng = random.Random(2026_06_04)
BARE = [drop(_rng, T_BARE) for _ in range(5)]
PAD = [drop(_rng, T_PAD) for _ in range(5)]


def table_values(drops):
    dvs = [round(d["dv_strips"], 2) for d in drops]
    peaks = [round(d["peak"]) for d in drops]
    return dvs, peaks


DV_BARE, PK_BARE = table_values(BARE)
DV_PAD, PK_PAD = table_values(PAD)


def mean_range(xs):
    m = sum(xs) / len(xs)
    return m, (max(xs) - min(xs)) / 2


MB, HB = mean_range(DV_BARE)
MP, HP = mean_range(DV_PAD)
PKB, _ = mean_range(PK_BARE)
PKP, _ = mean_range(PK_PAD)
# the plotted traces are drop 1 of each kind
TR_BARE, TR_PAD = BARE[0], PAD[0]
# a phone that reads only up to 8g cuts the peak of the bare trace flat
CUT = sum((min(TR_BARE["rs"][k], G8) - G) * DTS for k in TR_BARE["ks"])
CUT_LOSS = TR_BARE["dv_strips"] - CUT
# forgetting to take away g: the area of the reading itself over the stop
RAW_BARE = sum(TR_BARE["rs"][k] * DTS for k in TR_BARE["ks"])
assert all(len(d["ks"]) in (9, 10, 11) for d in BARE) and all(len(d["ks"]) in (18, 19, 20, 21, 22) for d in PAD)
assert all(d["peak"] < G16 for d in BARE) and all(d["peak"] < G8 for d in PAD)
assert max(PK_BARE) > G8   # an 8g phone would cut every bare peak
assert all(abs(d["dv_strips"] - d["dv"]) < 0.08 for d in BARE + PAD)

# ---- problems ----
# exr:imp-water-balloon
WB_M, WB_V, WB_D = 0.50, 6.0, (0.30, 0.05)
WB_P = WB_M * WB_V
WB_DT = tuple(2 * d / WB_V for d in WB_D)
WB_F = tuple(WB_P / dt for dt in WB_DT)
WB_W = WB_M * G
assert abs(WB_DT[0] - 0.10) < 1e-12 and abs(WB_F[0] - 30.0) < 1e-9 and abs(WB_F[1] - 180.0) < 1e-9
# exr:imp-jump
JP_M, JP_H, JP_D = 70.0, 0.80, (0.02, 0.40)
JP_V = math.sqrt(2 * G * JP_H)
JP_DT = tuple(2 * d / JP_V for d in JP_D)
JP_NET = tuple(JP_M * JP_V / dt for dt in JP_DT)
JP_W = JP_M * G
JP_GROUND = tuple(f + JP_W for f in JP_NET)
JP_RATIO = tuple(f / JP_W for f in JP_GROUND)
# exr:imp-bat: a baseball of 0.145 kg at 35 m/s toward the bat leaves at 45 m/s the other way after 1.5 ms
BB_M, BB_V1, BB_V2 = 0.145, -35.0, 45.0
BB_DP = BB_M * (BB_V2 - BB_V1)
BB_F = BB_DP / HIT_T
BB_W = BB_M * G
assert abs(BB_DP - 11.6) < 1e-9 and round(BB_F) == 7733
# exr:imp-lab-strips: readings of a phone dropped 0.30 m onto a pillow, every 5 ms (simulated)
LS_H = 0.30
LS_R = [12, 40, 75, 100, 110, 100, 75, 50, 35, 20]
LS_V = math.sqrt(2 * G * LS_H)
LS_DV = sum((r - G) * DTS for r in LS_R)
LS_REB = LS_DV - LS_V
LS_CUT = sum((min(r, G8) - G) * DTS for r in LS_R)
LS_PEAK_G = max(LS_R) / G
assert round(LS_DV, 2) == 2.59 and round(LS_V, 2) == 2.43 and round(LS_CUT, 2) == 2.22
# exr:imp-two-cars: a car of 1000 kg and a van of 2500 kg; the car changes its velocity by 12 m/s
TC_M1, TC_M2, TC_DV1 = 1000.0, 2500.0, 12.0
TC_J = TC_M1 * TC_DV1
TC_DV2 = TC_J / TC_M2
assert abs(TC_DV2 - 4.8) < 1e-12
TC_T = 0.10                                       # the time of the crash in exr:imp-two-cars
TC_F = TC_J / TC_T
TC_A = (TC_DV1 / TC_T, TC_DV2 / TC_T)
assert abs(TC_F - 120000.0) < 1e-6 and abs(TC_A[0] - 120.0) < 1e-9 and abs(TC_A[1] - 48.0) < 1e-9
assert round(TC_A[0] / G, 1) == 12.2 and round(TC_A[1] / G, 1) == 4.9
# chk:imp-sport
CK_M, CK_V, CK_D = 0.40, 10.0, 0.25
CK_DT = 2 * CK_D / CK_V
CK_F = CK_M * CK_V / CK_DT
CL_M, CL_V, CL_DT = 50.0, 4.0, 0.20
CL_NET = CL_M * CL_V / CL_DT
CL_GROUND = CL_NET + CL_M * G
assert abs(CK_DT - 0.05) < 1e-12 and abs(CK_F - 80) < 1e-9 and abs(CL_NET - 1000) < 1e-9
# chk:imp-drop-lab
CD_V = math.sqrt(2 * G * 0.80)
CD_N = 400 * 0.030
assert round(CD_V, 2) == 3.96 and round(CD_N) == 12


# ---- drawing helpers (need numpy and phb) ----
def positive_up(c, p, length=0.5, words="positive"):
    """The positive direction up: a thin arrow up from p, with the word to its right."""
    c.path([p, (p[0], p[1] + length)], color="ink", width=style.AXIS, arrow="->")
    c.text((p[0], p[1] + length / 2), words, pos="right", gap=3)


def positive(c, p, length=0.5, words="positive"):
    """The positive direction to the right: a thin arrow from p, with the word above it."""
    c.path([p, (p[0] + length, p[1])], color="ink", width=style.AXIS, arrow="->")
    c.text((p[0] + length / 2, p[1]), words, pos="above", gap=3)


def egg(c, centre, rx=0.13, ry=0.095, color="ink", dash=None):
    """An egg seen from the side, its long axis level."""
    ts = np.linspace(0, 2 * math.pi, 73)
    pts = [(centre[0] + rx * math.cos(t) * (1 + 0.12 * math.cos(t)) - 0.12 * rx * 0.5,
            centre[1] + ry * math.sin(t)) for t in ts]
    kw = dict(color=color, width=style.CTRL, closed=True, fill="white")
    if dash:
        kw["dash"] = dash
    c.path(pts, **kw)


def hand(c, x, y, r=0.16, color="ink", dash=None):
    """A cupped hand, open to the left, its palm at x + r, with the forearm going right and down."""
    ts = np.radians(np.linspace(-75, 75, 31))
    cup = [(x + r * math.cos(t), y + r * math.sin(t)) for t in ts]
    kw = dict(color=color, width=1.4)
    if dash:
        kw["dash"] = dash
    c.path(cup, **kw)
    c.path([(x + r, y), (x + r + 0.3, y - 0.35)], **kw)


def legs(hip, foot, thigh=0.45, shin=0.45, forward=1):
    """The knee of a leg from the hip to the foot, bent forward (to +x) when the leg is shorter than the two
    parts."""
    hip, foot = np.asarray(hip, float), np.asarray(foot, float)
    d = hip - foot
    L = float(np.hypot(*d))
    if L >= thigh + shin - 1e-9:
        return tuple(foot + d * shin / L)
    a = (shin ** 2 - thigh ** 2 + L ** 2) / (2 * L)
    h = math.sqrt(shin ** 2 - a ** 2)
    u = d / L
    n = np.array([u[1], -u[0]]) * forward      # to the right of the line foot -> hip
    k = foot + a * u + h * n
    return tuple(k)


def standing(c, foot, hip, tilt=0.0, r=0.085):
    """A stick person facing right, the foot at `foot` and the hip at `hip`, the torso 0.55 long and tilted
    `tilt` degrees forward. Gives back the knee and the shoulder."""
    foot, hip = np.asarray(foot, float), np.asarray(hip, float)
    knee = np.asarray(legs(hip, foot), float)
    up = np.array([math.sin(math.radians(tilt)), math.cos(math.radians(tilt))])
    sh = hip + 0.55 * up
    head = sh + (r + 0.06) * up
    elbow = sh + (0.16, -0.2)
    parts = [(foot + (-0.15, 0.0), foot + (0.12, 0.0)), (foot, knee), (knee, hip), (hip, sh), (sh, head - r * up),
             (sh, elbow), (elbow, elbow + (0.2, 0.05))]
    for a, b in parts:
        c.path([tuple(a), tuple(b)], color="ink", width=1.4)
    c.circle(tuple(head), r, color="ink", width=1.2, fill="white")
    return tuple(knee), tuple(sh)


if __name__ == "__main__":
    print(f"egg: p = {EGG_P:.2f} kg m/s; d = {EGG_D}: dt = {EGG_DT[0]:.4f}, {EGG_DT[1]:.4f} s; "
          f"F = {EGG_F[0]:.2f}, {EGG_F[1]:.3f} N; weight {EGG_W:.4f} N; ratios {EGG_RATIO[0]:.2f}, {EGG_RATIO[1]:.3f}")
    print(f"landing: v = {LAND_V:.4f} m/s, p = {LAND_P:.2f} kg m/s; dt = {LAND_DT[0]*1000:.3f} ms, {LAND_DT[1]:.4f} s; "
          f"net = {LAND_NET[0]:.1f}, {LAND_NET[1]:.1f} N; weight {LAND_W:.1f} N; ground = {LAND_GROUND[0]:.1f}, "
          f"{LAND_GROUND[1]:.1f} N; ratios {LAND_RATIO[0]:.2f}, {LAND_RATIO[1]:.3f}")
    print(f"hit: bat moves {BAT_X*100:.1f} cm in {HIT_T*1000} ms")
    print(f"lab: v = {LAB_V:.4f} m/s, fall {LAB_TFALL:.4f} s, 8g = {G8:.2f}, 16g = {G16:.2f} m/s^2, "
          f"A bare {amp(LAB_V, T_BARE):.2f}, A pad {amp(LAB_V, T_PAD):.2f}, peaks {amp(LAB_V, T_BARE)+G:.2f} "
          f"({(amp(LAB_V, T_BARE)+G)/G:.2f} g), {amp(LAB_V, T_PAD)+G:.2f} ({(amp(LAB_V, T_PAD)+G)/G:.2f} g)")
    for name, ds in (("bare", BARE), ("pad", PAD)):
        for i, d in enumerate(ds):
            print(f"  {name} {i+1}: h {d['h']:.4f} T {d['T']*1000:.1f} ms dv {d['dv']:.4f} strips "
                  f"{d['dv_strips']:.4f} n {len(d['ks'])} peak {d['peak']:.2f} ({d['peak']/G:.2f} g) t0 {d['t0']:.4f}")
    print(f"table bare dv {DV_BARE} peaks {PK_BARE}; pad dv {DV_PAD} peaks {PK_PAD}")
    print(f"bare: mean {MB:.4f} half range {HB:.4f}; pad: mean {MP:.4f} half range {HP:.4f}; "
          f"mean peaks {PKB:.2f} ({PKB/G:.2f} g), {PKP:.2f} ({PKP/G:.2f} g), ratio {PKB/PKP:.3f}")
    print(f"drop 1 bare: strips {TR_BARE['dv_strips']:.4f}, cut at 8g {CUT:.4f}, loss {CUT_LOSS:.4f}; raw area "
          f"{RAW_BARE:.4f} (g T = {G*TR_BARE['T']:.4f})")
    print(f"water balloon: p {WB_P}, dt {WB_DT[0]:.4f}, {WB_DT[1]:.5f} s, F {WB_F[0]:.2f}, {WB_F[1]:.2f} N, "
          f"weight {WB_W:.3f} N, ratios {WB_F[0]/WB_W:.2f}, {WB_F[1]/WB_W:.2f}")
    print(f"jump: v {JP_V:.4f}, p {JP_M*JP_V:.2f}, dt {JP_DT[0]*1000:.3f} ms, {JP_DT[1]:.4f} s, net {JP_NET[0]:.1f}, "
          f"{JP_NET[1]:.1f} N, weight {JP_W:.1f}, ground {JP_GROUND[0]:.1f}, {JP_GROUND[1]:.1f} N, ratios "
          f"{JP_RATIO[0]:.2f}, {JP_RATIO[1]:.3f}")
    print(f"bat: dp {BB_DP:.3f} N s, F {BB_F:.1f} N, weight {BB_W:.4f} N, ratio {BB_F/BB_W:.1f}")
    print(f"lab strips: sum r {sum(LS_R)}, dv {LS_DV:.4f}, v {LS_V:.4f}, rebound {LS_REB:.4f}, cut {LS_CUT:.4f}, "
          f"peak {LS_PEAK_G:.3f} g, rebound height {LS_REB**2/(2*G)*1000:.2f} mm")
    print(f"two cars: J {TC_J:.0f} N s, dv2 {TC_DV2:.2f} m/s, F {TC_F:.0f} N, a {TC_A[0]:.1f} ({TC_A[0]/G:.2f} g), "
          f"{TC_A[1]:.1f} ({TC_A[1]/G:.2f} g) m/s^2")
    print(f"chk sport: dt {CK_DT:.3f} s, F {CK_F:.1f} N; landing net {CL_NET:.1f} N, ground {CL_GROUND:.1f} N")
    print(f"chk lab: v {CD_V:.4f} m/s, samples {CD_N:.1f}")
