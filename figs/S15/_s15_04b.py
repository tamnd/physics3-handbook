"""S15, Chapter 4 (Conservation of energy), part W2: the numbers of the sections sec:cen-friction to
sec:cen-misconceptions, and the drawing helpers of their figures s15-04-... The numbers need no phb and no numpy, so
`python3 _s15_04b.py` prints every number that the text gives; the helpers at the end draw with phb and take the bar
colours of the volume from _s15_03a.py. g is \\const{g}, 9.81 m/s^2. All bodies are made-up cases except Joule's
apparatus, and the lab readings are simulated.

BOX (sec:cen-friction, fig:cen-two-systems): the box of ex:wrk-slide, 5.0 kg, slides 2.4 m to rest on a level floor
with mu_k = 0.30. F_f,k = mu_k m g = 14.715 N, so friction does W_f = -35.316 J on the box, and the box had
K = 35.316 J at the start (v = 3.7585 m/s). With the floor in the system, Delta E_th = F_f,k d = 35.316 J.
SLEDGE (ex:cen-sledge, fig:cen-ex-sledge): the sledge and the child of ex:wrk-sledge, 25 kg, reach level snow at the
bottom of a hill at 6.0 m/s, with mu_k = 0.10. K = 450 J, F_N = m g = 245.25 N, F_f,k = 24.525 N, so the sledge slides
d = K / F_f,k = 18.349 m before it stops, the same as v^2 / (2 mu_k g); Delta E_th = 450 J. Halfway, after 9.17 m,
K = E_th = 225 J. Twice the speed gives four times the distance, 73.39 m.
CAR (ex:cen-car, fig:cen-ex-car): the car of ex:kpe-car, 1200 kg at 50 km/h = 13.889 m/s, K = 115 740.74 J. Braking to
rest on a level road with the drag of the air left out, all of K becomes thermal energy, 115.74 kJ. With locked wheels
on dry concrete, mu_k = 0.70 (ling2016, Table 6.1, as S14 sec:frc-roads): F_f,k = 8240.4 N and the skid is
d = K / F_f,k = 14.046 m.
JOULE (sec:cen-friction, fig:cen-joule): Joule's apparatus of 1850 (joule1850, as T1 sec:hwk-joule reads it): two lead
weights of about 13.2 kg each fall about 1.60 m, twenty times in one trial: m g h = 414.37 J for one fall, 8287.5 J
for twenty, about 8.3 kJ. The water, about 6.0 kg, warmed by about 0.31 K. His final value, 4157 J for each kilogram
of water and each kelvin, lies 0.7 % below the modern 4186 J.
BOUNCE (ex:cen-bounce, fig:cen-bounce, fig:cen-sankey, the still of the moving figure cen-sankey): a ball of 0.20 kg
dropped from rest 1.0 m above the floor (the level of zero) rebounds to 0.60 m, with the drag of the air left out.
U_g = 1.962 J at the start; K = 1.962 J just before it meets the floor (4.4294 m/s); it leaves at 3.4310 m/s with
K = 1.1772 J; at the top of the rebound U_g = 1.1772 J. The other 0.7848 J, 40 %, went to thermal energy and sound.
The next rebounds reach 0.36 m and 0.216 m.
SLIDE (ex:cen-two-ways, fig:cen-two-ways): a block of 2.0 kg slides from rest down a ramp of 30 degrees, 2.0 m long,
with mu_k = 0.20. By forces: F_par = m g sin 30 = 9.81 N, F_N = m g cos 30 = 16.9914 N, F_f,k = 3.3983 N,
F_net = 6.4117 N, a = 3.2059 m/s^2, v^2 = 2 a L gives v = 3.5810 m/s, and t = v / a = 1.1170 s. By energy: h = L sin 30
= 1.0 m, U_g = 19.62 J, Delta E_th = F_f,k L = 6.7966 J, K = 12.8234 J, v = 3.5810 m/s, the same. With no friction
v = sqrt(2 g h) = 4.4294 m/s, a = 4.905 m/s^2 and t = 0.9030 s.
HEIGHT (fig:cen-same-height): two smooth ramps of 30 and 60 degrees, each 1.0 m high: the same speed at the foot,
4.4294 m/s; lengths 2.0 m and 1.1547 m; times 2 L / v = 0.9030 s and 0.5214 s.
LAB (sec:cen-track-lab, lab:cen-track, fig:cen-lab-setup, fig:cen-lab-plot, fig:cen-lab-loss): simulated readings.
A pendulum of length L = 1.000 m (pivot to the centre of the bob) with a bob of 150 g, released from rest at 20.0
degrees. The model: the angle from the vertical is theta(t) = theta0 exp(-t / tau) cos(2 pi t / T), with
T = 2 pi sqrt(L / g) = 2.006 s and tau = 200 s, so the amplitude falls by about 1 % in each swing and the energy by
about 2 %. A phone films at 60 frames per second for 20.2 s. In each frame the bob is at x = L sin theta, y = -L cos
theta from the pivot, with a Gaussian scatter of 1.5 mm added to each coordinate (seed below), rounded to 1 mm.
The reader marks every sixth frame (0.1 s apart), takes theta from x and y, h = L (1 - cos theta) and the speed from
the two neighbouring marks, (distance between them) / 0.2 s. For the loss, the reader steps frame by frame near each
turning point on the side of the release (t near n T, n = 0 to 10) and reads theta there.
"""

import math
import random

try:
    import numpy as np

    from phb.figlib import physics as ph
    from phb.figlib import style
except ImportError:  # python3 _s15_04b.py prints the numbers with no phb and no numpy
    np = ph = style = None

from _s15_03a import BAR_COLORS, BAR_NAMES, CAR_K, CAR_M, CAR_V

G = 9.81  # \const{g}, m/s^2


def cosd(t):
    return math.cos(math.radians(t))


def sind(t):
    return math.sin(math.radians(t))


# ---- the box of ex:wrk-slide ----
BOX_M, BOX_D, BOX_MU = 5.0, 2.4, 0.30
BOX_F = BOX_MU * BOX_M * G
BOX_ETH = BOX_F * BOX_D
BOX_V = math.sqrt(2 * BOX_ETH / BOX_M)
assert f"{BOX_F:.3f}" == "14.715" and f"{BOX_ETH:.3f}" == "35.316" and f"{BOX_V:.4f}" == "3.7585"

# ---- ex:cen-sledge ----
SL_M, SL_V, SL_MU = 25.0, 6.0, 0.10
SL_K = 0.5 * SL_M * SL_V ** 2
SL_FN = SL_M * G
SL_F = SL_MU * SL_FN
SL_D = SL_K / SL_F
assert SL_K == 450.0 and f"{SL_FN:.2f}" == "245.25" and f"{SL_F:.3f}" == "24.525" and f"{SL_D:.3f}" == "18.349"
assert abs(SL_D - SL_V ** 2 / (2 * SL_MU * G)) < 1e-12
SL_EST = 450 / 25                                   # J / N, the estimate with F about 25 N
SL_D2 = (2 * SL_V) ** 2 / (2 * SL_MU * G)
assert SL_EST == 18.0 and f"{SL_D2:.2f}" == "73.39" and f"{SL_D / 2:.2f}" == "9.17"
SL_STAGES = ({"K": SL_K, "Eth": 0.0}, {"K": SL_K / 2, "Eth": SL_K / 2}, {"K": 0.0, "Eth": SL_K})

# ---- ex:cen-car ----
CAR_ETH = CAR_K
CAR_MU = 0.70
CAR_F = CAR_MU * CAR_M * G
CAR_D = CAR_K / CAR_F
assert f"{CAR_V:.3f}" == "13.889" and f"{CAR_ETH / 1000:.2f}" == "115.74"
assert f"{CAR_F:.1f}" == "8240.4" and f"{CAR_D:.3f}" == "14.046"
assert abs(CAR_D - CAR_V ** 2 / (2 * CAR_MU * G)) < 1e-9
CAR_EST_K = 0.5 * 1000 * 14 ** 2                    # J, with 1000 kg and 14 m/s
CAR_EST_D = 100e3 / 8e3                             # m, with 100 kJ and 8 kN
assert CAR_EST_K == 98000 and CAR_EST_D == 12.5

# ---- Joule's apparatus (joule1850; the numbers as in T1 sec:hwk-joule) ----
JO_M1, JO_H, JO_N = 13.2, 1.60, 20
JO_W1 = 2 * JO_M1 * G * JO_H
JO_W = JO_N * JO_W1
assert f"{JO_W1:.2f}" == "414.37" and f"{JO_W:.1f}" == "8287.5"
JO_FINAL, JO_MODERN = 4157.0, 4186.0
assert f"{100 * (JO_MODERN - JO_FINAL) / JO_MODERN:.1f}" == "0.7"

# ---- ex:cen-bounce ----
BO_M, BO_H1, BO_H2 = 0.20, 1.0, 0.60
BO_U1 = BO_M * G * BO_H1
BO_U2 = BO_M * G * BO_H2
BO_ETH = BO_U1 - BO_U2
BO_V1 = math.sqrt(2 * BO_U1 / BO_M)
BO_V2 = math.sqrt(2 * BO_U2 / BO_M)
assert f"{BO_U1:.3f}" == "1.962" and f"{BO_U2:.4f}" == "1.1772" and f"{BO_ETH:.4f}" == "0.7848"
assert f"{BO_V1:.4f}" == "4.4294" and f"{BO_V2:.4f}" == "3.4310"
assert abs(BO_U2 / BO_U1 - 0.6) < 1e-12 and abs(BO_ETH / BO_U1 - 0.4) < 1e-12
BO_NEXT = [BO_H1 * 0.6 ** n for n in range(1, 4)]
assert [f"{h:.3f}" for h in BO_NEXT] == ["0.600", "0.360", "0.216"]
# the four moments of fig:cen-bounce: let go, before the floor, after the floor, top of the rebound
BO_STAGES = ({"K": 0.0, "Ug": BO_U1, "Eth": 0.0}, {"K": BO_U1, "Ug": 0.0, "Eth": 0.0},
             {"K": BO_U2, "Ug": 0.0, "Eth": BO_ETH}, {"K": 0.0, "Ug": BO_U2, "Eth": BO_ETH})

# ---- ex:cen-two-ways ----
TW_M, TW_T, TW_L, TW_MU = 2.0, 30.0, 2.0, 0.20
TW_FPAR = TW_M * G * sind(TW_T)
TW_FN = TW_M * G * cosd(TW_T)
TW_F = TW_MU * TW_FN
TW_NET = TW_FPAR - TW_F
TW_A = TW_NET / TW_M
TW_V = math.sqrt(2 * TW_A * TW_L)
TW_TIME = TW_V / TW_A
assert f"{TW_FPAR:.2f}" == "9.81" and f"{TW_FN:.4f}" == "16.9914" and f"{TW_F:.4f}" == "3.3983"
assert f"{TW_NET:.4f}" == "6.4117" and f"{TW_A:.4f}" == "3.2059" and f"{TW_V:.4f}" == "3.5810"
assert f"{TW_TIME:.4f}" == "1.1170"
TW_H = TW_L * sind(TW_T)
TW_U = TW_M * G * TW_H
TW_ETH = TW_F * TW_L
TW_K = TW_U - TW_ETH
TW_VE = math.sqrt(2 * TW_K / TW_M)
assert abs(TW_H - 1.0) < 1e-12 and f"{TW_U:.2f}" == "19.62" and f"{TW_ETH:.4f}" == "6.7966"
assert f"{TW_K:.4f}" == "12.8234" and abs(TW_VE - TW_V) < 1e-12
TW_V0 = math.sqrt(2 * G * TW_H)
TW_A0 = G * sind(TW_T)
TW_T0 = TW_V0 / TW_A0
assert f"{TW_V0:.4f}" == "4.4294" and f"{TW_A0:.3f}" == "4.905" and f"{TW_T0:.4f}" == "0.9030"

# ---- fig:cen-same-height ----
SH_H = 1.0
SH_ANGLES = (30.0, 60.0)
SH_V = math.sqrt(2 * G * SH_H)
SH_L = tuple(SH_H / sind(t) for t in SH_ANGLES)
SH_TIME = tuple(2 * Lr / SH_V for Lr in SH_L)
assert [f"{Lr:.4f}" for Lr in SH_L] == ["2.0000", "1.1547"] and [f"{t:.4f}" for t in SH_TIME] == ["0.9030", "0.5214"]
assert all(abs(t - math.sqrt(2 * Lr / (G * sind(a)))) < 1e-12 for t, Lr, a in zip(SH_TIME, SH_L, SH_ANGLES))

# ---- lab:cen-track, simulated ----
LAB_SEED = 15
LAB_L, LAB_M, LAB_TH0, LAB_TAU = 1.000, 0.150, 20.0, 200.0
LAB_T = 2 * math.pi * math.sqrt(LAB_L / G)
LAB_FPS, LAB_STEP, LAB_SIG = 60, 6, 0.0015
LAB_DT = LAB_STEP / LAB_FPS
LAB_NF = round(20.2 * LAB_FPS) + 1
assert f"{LAB_T:.3f}" == "2.006" and abs(LAB_DT - 0.1) < 1e-12


def lab_theta(t):
    """The model angle from the vertical (degrees) at the time t (s)."""
    return LAB_TH0 * math.exp(-t / LAB_TAU) * math.cos(2 * math.pi * t / LAB_T)


_rng = random.Random(LAB_SEED)
LAB_X, LAB_Y = [], []                                # m, from the pivot, every frame
for _k in range(LAB_NF):
    _th = math.radians(lab_theta(_k / LAB_FPS))
    LAB_X.append(round(LAB_L * math.sin(_th) + _rng.gauss(0, LAB_SIG), 3))
    LAB_Y.append(round(-LAB_L * math.cos(_th) + _rng.gauss(0, LAB_SIG), 3))


def lab_angle(k):
    """The angle from the vertical (degrees) that the reader takes from the marks of frame k."""
    return math.degrees(math.atan2(LAB_X[k], -LAB_Y[k]))


def lab_h(theta):
    return LAB_L * (1 - cosd(theta))


# the marks every sixth frame, and K, U_g and E at each mark with a neighbour on both sides
LAB_MARKS = list(range(0, LAB_NF, LAB_STEP))
LAB_TM, LAB_KM, LAB_UM, LAB_EM, LAB_VM = [], [], [], [], []
for _i in range(1, len(LAB_MARKS) - 1):
    _a, _k, _b = LAB_MARKS[_i - 1], LAB_MARKS[_i], LAB_MARKS[_i + 1]
    _v = math.hypot(LAB_X[_b] - LAB_X[_a], LAB_Y[_b] - LAB_Y[_a]) / (2 * LAB_DT)
    _u = LAB_M * G * lab_h(lab_angle(_k))
    LAB_TM.append(_k / LAB_FPS)
    LAB_VM.append(_v)
    LAB_KM.append(0.5 * LAB_M * _v ** 2)
    LAB_UM.append(_u)
    LAB_EM.append(0.5 * LAB_M * _v ** 2 + _u)
LAB_E0 = LAB_M * G * lab_h(LAB_TH0)
assert f"{1000 * LAB_E0:.1f}" == "88.7"

# the turning points on the side of the release, frame by frame
LAB_TOPS = []                                        # (n, t, theta to 0.1 degree, h in mm, E in mJ)
for _n in range(11):
    _k = round(_n * LAB_T * LAB_FPS)
    _a = round(lab_angle(_k), 1)
    LAB_TOPS.append((_n, round(_k / LAB_FPS, 2), _a, round(1000 * lab_h(_a), 1),
                     round(1000 * LAB_M * G * lab_h(_a), 1)))
LAB_TOP_E = [r[4] for r in LAB_TOPS]
assert LAB_TOP_E[0] == 88.7 and LAB_TOP_E[-1] == 72.8
assert [r[2] for r in LAB_TOPS] == [20.0, 19.8, 19.5, 19.4, 19.3, 19.0, 18.9, 18.5, 18.5, 18.4, 18.1]
LAB_LOSS = (LAB_TOP_E[0] - LAB_TOP_E[-1]) / 10      # mJ in each swing
LAB_AMP = (LAB_TOPS[0][2] + LAB_TOPS[-1][2]) / 2    # degrees, the mean amplitude
LAB_PATH = 4 * LAB_AMP / 360 * 2 * math.pi * LAB_L  # m in one swing
LAB_FORCE = LAB_LOSS / 1000 / LAB_PATH              # N
LAB_WEIGHT = LAB_M * G
assert f"{LAB_LOSS:.2f}" == "1.59" and f"{LAB_AMP:.2f}" == "19.05" and f"{LAB_PATH:.3f}" == "1.330"
assert f"{1000 * LAB_FORCE:.2f}" == "1.20" and f"{LAB_WEIGHT:.4f}" == "1.4715"
# the least squares line of E against n, for fig:cen-lab-loss
_mn = sum(range(11)) / 11
_me = sum(LAB_TOP_E) / 11
LAB_SLOPE = sum((n - _mn) * (e - _me) for n, e in enumerate(LAB_TOP_E)) / sum((n - _mn) ** 2 for n in range(11))
LAB_ICPT = _me - LAB_SLOPE * _mn
# the speed error of two marks 0.2 s apart at the lowest point, from the model (the mean speed over the interval)
_w = 2 * math.pi * LAB_DT / LAB_T
LAB_VBIAS = math.sin(_w) / _w                        # ratio of the mean speed to the top speed
LAB_VMAX = math.sqrt(2 * G * lab_h(LAB_TH0))
LAB_MOVE60 = LAB_VMAX / LAB_FPS
assert f"{LAB_VBIAS:.4f}" == "0.9837" and f"{LAB_VMAX:.3f}" == "1.088" and f"{1000 * LAB_MOVE60:.0f}" == "18"
# the uncertainty: a mark is off by about 1.5 mm, so a speed from two marks by about sqrt(2) 1.5 mm / 0.2 s
LAB_DV = math.sqrt(2) * LAB_SIG / (2 * LAB_DT)
LAB_DK = LAB_M * LAB_VMAX * LAB_DV
LAB_DTH = math.degrees(LAB_SIG / LAB_L)
assert f"{LAB_DV:.4f}" == "0.0106" and f"{1000 * LAB_DK:.1f}" == "1.7" and f"{LAB_DTH:.2f}" == "0.09"
# the example row: the mark nearest the first lowest point, t = 0.50 s
LAB_EX = LAB_TM.index(0.5)
LAB_EX_MARKS = [LAB_MARKS[LAB_EX], LAB_MARKS[LAB_EX + 1], LAB_MARKS[LAB_EX + 2]]


# ---- the drawing helpers ----

def sankey(c, p, total, kept, scale, xs, xe, drop, colors=("Ug", "Ug", "Eth"), head=0.14):
    """A Sankey diagram of one step, flowing to the right: a band `scale` * total wide (upright) whose lower edge
    starts at p, which splits at x = xs into a straight band `scale` * kept wide that runs on to x = xe (the top
    part) and a band of the rest that bends down through a quarter turn and runs down to y = p[1] - drop. colors
    names the store (a key of BAR_COLORS) of the trunk, the straight band and the bent band. Each band ends in an
    arrow head `head` long. Gives back the middle of the end of the straight band and of the bent band."""
    x0, y0 = float(p[0]), float(p[1])
    W, wk = scale * total, scale * kept
    wr = W - wk
    r = 0.25 * W + 0.1
    col = [BAR_COLORS[k] for k in colors]
    c.path([(x0, y0), (xs, y0), (xs, y0 + W), (x0, y0 + W)], color=col[0], width=style.CTRL, closed=True,
           fill=f"{col[0]}!35")
    yk = y0 + wr
    pts = [(xs, yk), (xe, yk), (xe, yk - 0.06), (xe + head, yk + wk / 2), (xe, y0 + W + 0.06), (xe, y0 + W),
           (xs, y0 + W)]
    c.path(pts, color=col[1], width=style.CTRL, closed=True, fill=f"{col[1]}!35")
    cx, cy = xs, y0 - r
    inner = [(cx + r * math.sin(math.radians(a)), cy + r * math.cos(math.radians(a))) for a in range(0, 91, 5)]
    outer = [(cx + (r + wr) * math.sin(math.radians(a)), cy + (r + wr) * math.cos(math.radians(a)))
             for a in range(90, -1, -5)]
    yb = y0 - drop
    end = [(cx + r, yb), (cx + r - 0.06, yb), (cx + r + wr / 2, yb - head), (cx + r + wr + 0.06, yb),
           (cx + r + wr, yb)]
    c.path(inner + end + outer, color=col[2], width=style.CTRL, closed=True, fill=f"{col[2]}!35")
    return (xe + head, yk + wk / 2), (cx + r + wr / 2, yb - head)


def store_box(c, p, w, h, words, key=None):
    """A store of energy: a rounded box w by h centred at p, with its words inside (a string, or a tuple of lines
    set 0.17 apart); key (of BAR_COLORS) tints it in the colour of that store, None leaves it white."""
    x, y = float(p[0]), float(p[1])
    fill = f"{BAR_COLORS[key]}!25" if key else "white"
    edge = BAR_COLORS[key] if key else "ink"
    c.rounded_rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 0.06, color=edge, width=style.VECTOR, fill=fill)
    lines = (words,) if isinstance(words, str) else tuple(words)
    for i, ln in enumerate(lines):
        c.text((x, y + 0.085 * (len(lines) - 1) - 0.17 * i), ln)


def pendulum(c, pivot, length, theta, r=0.07, dashed=False):
    """A pendulum hung at pivot, its string `length` long at theta degrees from straight down (positive to the
    right), with a bob of radius r. dashed=True draws a grey dashed string and an outline bob (another moment).
    Gives back the centre of the bob."""
    px, py = float(pivot[0]), float(pivot[1])
    b = (px + length * sind(theta), py - length * cosd(theta))
    if dashed:
        c.path([(px, py), b], color="muted", width=style.CONSTR, dash="dashed")
        c.circle(b, r, color="muted", width=style.CTRL, dash="dashed")
    else:
        c.path([(px, py), b], color="ink", width=style.CTRL)
        ph.ball(c, b, r=r, fill="muted", k=0.6)
    return b


if __name__ == "__main__":
    print(f"box: F = {BOX_F:.4f} N, E_th = {BOX_ETH:.4f} J, v = {BOX_V:.5f} m/s")
    print(f"sledge: K = {SL_K} J, F_N = {SL_FN:.3f} N, F = {SL_F:.4f} N, d = {SL_D:.5f} m, halfway {SL_D / 2:.4f} m,"
          f" twice the speed {SL_D2:.4f} m")
    print(f"car: v = {CAR_V:.5f} m/s, E_th = {CAR_ETH:.3f} J, locked F = {CAR_F:.3f} N, d = {CAR_D:.5f} m,"
          f" estimates {CAR_EST_K} J and {CAR_EST_D} m")
    print(f"Joule: one fall {JO_W1:.3f} J, twenty {JO_W:.2f} J, final 0.7 % below:"
          f" {100 * (JO_MODERN - JO_FINAL) / JO_MODERN:.3f} %")
    print(f"bounce: U1 = {BO_U1:.4f} J, U2 = {BO_U2:.4f} J, E_th = {BO_ETH:.4f} J, v1 = {BO_V1:.5f} m/s,"
          f" v2 = {BO_V2:.5f} m/s, next {BO_NEXT}")
    print(f"two ways: F_par = {TW_FPAR:.4f} N, F_N = {TW_FN:.5f} N, F = {TW_F:.5f} N, F_net = {TW_NET:.5f} N,"
          f" a = {TW_A:.5f} m/s^2, v = {TW_V:.5f} m/s, t = {TW_TIME:.5f} s")
    print(f"  energy: U = {TW_U:.4f} J, E_th = {TW_ETH:.5f} J, K = {TW_K:.5f} J, v = {TW_VE:.5f} m/s;"
          f" smooth v = {TW_V0:.5f} m/s, a = {TW_A0:.4f}, t = {TW_T0:.5f} s")
    print(f"same height: v = {SH_V:.5f} m/s, L = {SH_L}, t = {SH_TIME}")
    print(f"lab: T = {LAB_T:.5f} s, E0 = {1000 * LAB_E0:.4f} mJ, v max {LAB_VMAX:.4f} m/s, move per frame"
          f" {1000 * LAB_MOVE60:.2f} mm, speed ratio {LAB_VBIAS:.5f} (K {LAB_VBIAS ** 2:.5f})")
    print(f"  dv = {LAB_DV:.5f} m/s, dK = {1000 * LAB_DK:.3f} mJ, dtheta = {LAB_DTH:.4f} deg,"
          f" dE at the top = {1000 * LAB_WEIGHT * LAB_L * sind(LAB_TH0) * math.radians(LAB_DTH):.3f} mJ")
    print("  tops n t theta h(mm) E(mJ):")
    for _r in LAB_TOPS:
        print("   ", _r)
    print(f"  loss per swing {LAB_LOSS:.3f} mJ, mean amplitude {LAB_AMP:.3f} deg, path {LAB_PATH:.5f} m,"
          f" force {1000 * LAB_FORCE:.4f} mN, weight {LAB_WEIGHT:.4f} N, ratio {LAB_FORCE / LAB_WEIGHT:.6f}")
    print(f"  fit E = {LAB_ICPT:.3f} + {LAB_SLOPE:.4f} n mJ; model loss in the first swing"
          f" {1000 * LAB_E0 * (1 - math.exp(-2 * LAB_T / LAB_TAU)):.3f} mJ")
    print("  marks t v K U E (mJ), first 4 s:")
    for _i, _t in enumerate(LAB_TM):
        if _t <= 4.01:
            print(f"    {_t:.1f} {LAB_VM[_i]:.3f} {1000 * LAB_KM[_i]:.1f} {1000 * LAB_UM[_i]:.1f}"
                  f" {1000 * LAB_EM[_i]:.1f}")
    print("  example marks", [(k / LAB_FPS, LAB_X[k], LAB_Y[k], round(lab_angle(k), 2)) for k in LAB_EX_MARKS])
    print(f"  mean E first 2 s {1000 * sum(LAB_EM[:20]) / 20:.2f}, last 2 s {1000 * sum(LAB_EM[-20:]) / 20:.2f} mJ")
