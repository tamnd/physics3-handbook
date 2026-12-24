"""S15, Chapter 3 (Kinetic and potential energy), part 2: the numbers of the sections sec:kpe-springs to
sec:kpe-misconceptions, and the drawing helpers of their figures s15-03-... The numbers need no phb and no numpy, so
`python3 _s15_03b.py` prints every number that the text gives; the helpers at the end draw with phb and take the bar
colours of the chapter from _s15_03a.py. g is \\const{g}, 9.81 m/s^2. All bodies and springs are made-up cases, and the
lab readings are simulated.

LAUNCHER (ex:kpe-launcher, fig:kpe-launcher, fig:kpe-ex-launcher, the still of the moving figure kpe-spring): a ball of
50 g on a level spring launcher of k = 400 N/m, compressed by 5.0 cm. U_s = k x^2 / 2 = 0.50 J, and with the spring's
own mass, friction and the change of height left out, all of it becomes K: v = sqrt(2 U_s / m) = 4.472 m/s. The
spring pushes with k x = 20 N at the start. Twice the compression gives four times U_s and twice v.
DROP (ex:kpe-drop, fig:kpe-drop-bars, fig:kpe-ex-drop, the still of the moving figure kpe-bars): a ball of 0.50 kg
falls from rest through 2.0 m, with the level of zero at the floor and no drag. U_g = m g h = 9.81 J at the top;
after 1.0 m of fall it is 4.905 J with K = 4.905 J; at the floor K = 9.81 J and v = sqrt(2 g h) = 6.264 m/s. Four times
the height gives twice the speed; twice the height gives sqrt(2) times the speed, 8.859 m/s for 4.0 m.
THROW (fig:kpe-throw-bars): the ball of 0.50 kg thrown straight up at 8.0 m/s, level of zero at the hand, no drag.
K = 16 J at the hand; at the top U_g = 16 J and h = v0^2 / (2 g) = 3.262 m; halfway up in height, at 1.631 m,
K = U_g = 8.0 J and v = 5.657 m/s; back at the hand K = 16 J again.
SPRINGBALL (fig:kpe-spring-bars): the ball of 50 g pressed down 5.0 cm onto the spring of 400 N/m standing upright,
then released. Level of zero at the lowest point. Pressed: U_s = 0.50 J. As it leaves the spring at its natural length,
5.0 cm higher: U_g = 0.024525 J and K = 0.475475 J, so v = 4.361 m/s (the level launcher of LAUNCHER gives 4.472 m/s).
At the top: U_g = 0.50 J at h = 1.019 m above the lowest point.
LAB (sec:kpe-fall-lab, lab:kpe-fall, fig:kpe-lab-setup, fig:kpe-lab-plot): simulated readings. A tennis ball of
57.6 g (kitchen scale), radius 3.35 cm, released from rest with its centre 2.000 m above the floor (the level of
zero), filmed at 60 frames per second and marked in every third frame, so dt = 0.050 s. The computer took the fall
with quadratic drag F_D = b v^2, b = 0.30 kg/m^3 x pi r^2 (from S14 sec:drg-raindrops), so the terminal speed is
sqrt(m g / b) = 23.1 m/s, added a Gaussian scatter of 3 mm to each height with the seed below, and rounded each height
to 1 mm. The ball meets the cushion (top 0.150 m above the floor) at t = 0.611 s, so the 13 marks from t = 0 to
0.60 s are all in the air. The speed at mark i is (y[i+1] - y[i-1]) / (2 dt), the mean velocity over the two
intervals, which is the velocity at the middle time t[i] for a steady acceleration (eq:acc-x-mean).
"""

import math
import random

try:
    import numpy as np

    from phb.figlib import physics as ph
    from phb.figlib import style
except ImportError:  # python3 _s15_03b.py prints the numbers with no phb and no numpy
    np = ph = style = None

from _s15_03a import BAR_COLORS, BAR_NAMES

G = 9.81

# ------------------------------------------------------------------------------------------------- launcher
LA_M, LA_K, LA_X = 0.050, 400.0, 0.050
LA_US = LA_K * LA_X**2 / 2
LA_V = math.sqrt(2 * LA_US / LA_M)
LA_F = LA_K * LA_X
LA_US2 = LA_K * (2 * LA_X) ** 2 / 2
LA_V2 = math.sqrt(2 * LA_US2 / LA_M)
assert abs(LA_US - 0.50) < 1e-12 and abs(LA_V - 4.472) < 5e-4 and abs(LA_F - 20) < 1e-12
assert abs(LA_US2 / LA_US - 4) < 1e-12 and abs(LA_V2 / LA_V - 2) < 1e-12

# ----------------------------------------------------------------------------------------------------- drop
DR_M, DR_H = 0.50, 2.0
DR_STEPS = (0.0, 1.0, 2.0)  # distance fallen
DR_UG = tuple(DR_M * G * (DR_H - s) for s in DR_STEPS)
DR_K = tuple(DR_M * G * s for s in DR_STEPS)
DR_V = math.sqrt(2 * G * DR_H)
DR_V4 = math.sqrt(2 * G * 2 * DR_H)
assert abs(DR_UG[0] - 9.81) < 1e-9 and abs(DR_K[1] - 4.905) < 1e-9 and abs(DR_V - 6.264) < 5e-4
assert abs(0.5 * DR_M * DR_V**2 - DR_K[2]) < 1e-9 and abs(DR_V4 / DR_V - math.sqrt(2)) < 1e-12

# ---------------------------------------------------------------------------------------------------- throw
TH_M, TH_V0 = 0.50, 8.0
TH_K0 = TH_M * TH_V0**2 / 2
TH_H = TH_V0**2 / (2 * G)
TH_VHALF = math.sqrt(TH_V0**2 - 2 * G * TH_H / 2)
TH_STAGES = ((TH_K0, 0.0), (TH_K0 / 2, TH_K0 / 2), (0.0, TH_K0), (TH_K0, 0.0))  # (K, U_g)
assert abs(TH_K0 - 16) < 1e-12 and abs(TH_H - 3.262) < 5e-4 and abs(TH_VHALF - 5.657) < 5e-4
assert abs(TH_M * G * TH_H - TH_K0) < 1e-9

# ----------------------------------------------------------------------------------------------- springball
SB_M, SB_K, SB_X = LA_M, LA_K, LA_X
SB_US = SB_K * SB_X**2 / 2
SB_UG1 = SB_M * G * SB_X
SB_K1 = SB_US - SB_UG1
SB_V1 = math.sqrt(2 * SB_K1 / SB_M)
SB_H = SB_US / (SB_M * G)
SB_STAGES = ((0.0, 0.0, SB_US), (SB_K1, SB_UG1, 0.0), (0.0, SB_US, 0.0))  # (K, U_g, U_s)
assert abs(SB_UG1 - 0.024525) < 1e-12 and abs(SB_V1 - 4.361) < 5e-4 and abs(SB_H - 1.019) < 5e-4
for _s in SB_STAGES:
    assert abs(sum(_s) - SB_US) < 1e-12

# ------------------------------------------------------------------------------------------------------ lab
LAB_M, LAB_R, LAB_Y0 = 0.0576, 0.0335, 2.000
LAB_CUSHION = 0.150
LAB_FPS, LAB_EVERY = 60, 3
LAB_DT = LAB_EVERY / LAB_FPS
LAB_B = 0.30 * math.pi * LAB_R**2
LAB_VT = math.sqrt(LAB_M * G / LAB_B)
LAB_SIGMA = 0.003
LAB_SEED = 315
LAB_N = 13


def lab_fallen(t):
    """Distance fallen from rest in time t with drag b v^2 (exact)."""
    return LAB_VT**2 / G * math.log(math.cosh(G * t / LAB_VT))


def lab_speed(t):
    return LAB_VT * math.tanh(G * t / LAB_VT)


LAB_T = tuple(round(i * LAB_DT, 10) for i in range(LAB_N))
LAB_YTRUE = tuple(LAB_Y0 - lab_fallen(t) for t in LAB_T)
_rng = random.Random(LAB_SEED)
LAB_Y = tuple(round(y + _rng.gauss(0.0, LAB_SIGMA), 3) for y in LAB_YTRUE)
# the moment the ball meets the cushion, by bisection
_lo, _hi = 0.5, 0.7
for _ in range(60):
    _mid = (_lo + _hi) / 2
    if LAB_Y0 - lab_fallen(_mid) > LAB_CUSHION + LAB_R:
        _lo = _mid
    else:
        _hi = _mid
LAB_THIT = _lo
assert LAB_T[-1] < LAB_THIT
# the spreadsheet: rows 1 .. N-2 have a speed
LAB_TV = LAB_T[1:-1]
LAB_V = tuple((LAB_Y[i + 1] - LAB_Y[i - 1]) / (2 * LAB_DT) for i in range(1, LAB_N - 1))
LAB_YV = LAB_Y[1:-1]
LAB_K = tuple(LAB_M * v * v / 2 for v in LAB_V)
LAB_UG = tuple(LAB_M * G * y for y in LAB_YV)
LAB_SUM = tuple(k + u for k, u in zip(LAB_K, LAB_UG, strict=True))
LAB_U0 = LAB_M * G * LAB_Y[0]
# the uncertainty stated in the text: +-5 mm for each mark
LAB_DY = 0.005
LAB_DV = math.sqrt(2) * LAB_DY / (2 * LAB_DT)
LAB_DSUM = tuple(LAB_M * abs(v) * LAB_DV + LAB_M * G * LAB_DY for v in LAB_V)  # the two parts added, as the text does
# the energy that drag takes up to time t: m g (fall) - m v^2 / 2
LAB_LOSS = tuple(LAB_M * G * lab_fallen(t) - LAB_M * lab_speed(t) ** 2 / 2 for t in LAB_TV)
LAB_FD_END = LAB_B * lab_speed(LAB_THIT) ** 2
LAB_LOSS_HIT = LAB_M * G * lab_fallen(LAB_THIT) - LAB_M * lab_speed(LAB_THIT) ** 2 / 2
# rough estimate of the text: b g d^2 with d the drop to the cushion
LAB_D = LAB_Y0 - LAB_CUSHION - LAB_R
LAB_LOSS_EST = LAB_B * G * LAB_D**2
# the distance the ball moves in one frame near the bottom
LAB_BLUR60 = lab_speed(LAB_THIT) / 60
LAB_BLUR240 = lab_speed(LAB_THIT) / 240
# the table of the text: the speed (positive), K and U_g each rounded to 1 mJ, and their sum from the rounded values
LAB_TAB = []
for _i in range(len(LAB_V)):
    _k, _u = round(LAB_K[_i], 3), round(LAB_UG[_i], 3)
    LAB_TAB.append((LAB_TV[_i], LAB_YV[_i], -LAB_V[_i], _k, _u, round(_k + _u, 3)))
LAB_U0R = round(LAB_U0, 3)
for _row, _d in zip(LAB_TAB, LAB_DSUM, strict=True):
    assert abs(_row[5] - LAB_U0R) < _d          # every sum lies within its uncertainty of U_g at release
    assert abs(_row[5] - (_row[3] + _row[4])) < 1e-9
# the row of ex:kpe-lab, t = 0.40 s
LAB_EX = 7
assert abs(LAB_TV[LAB_EX] - 0.40) < 1e-9
LAB_EX_DK = LAB_M * abs(LAB_V[LAB_EX]) * LAB_DV
LAB_EX_DU = LAB_M * G * LAB_DY
assert abs(LAB_YV[0] - LAB_Y0) < 0.03 and 0.2 < LAB_Y[-1] < 0.26


# ---- the drawing helpers ----

def stage_bars(c, xs, y0, stages, keys=("K", "Ug", "Us"), scale=1.0, w=0.32, gap=0.12, values=None, heads=None,
               head_y=None, line=(None, None)):
    """Energy bars at several stages of one motion, in the style of bar_chart of _s15_03a.py: for stage i a group of
    one bar for each store of `keys`, centred at xs[i], from the base line y0 (the zero of every bar). stages[i] maps
    a key of BAR_COLORS to its value (a missing key is 0); a value of 0 draws no bar but keeps its name, set below
    the base line in the colour of the bar. values[i] maps a key to a label set above its bar. heads[i] is the word
    under group i, at the height head_y. The base line runs from line[0] to line[1] (default the outer bars), with a
    thin dashed grey line between the groups. Gives back the top centre of each bar as {(i, key): (x, y)}."""
    n = len(keys)
    width = n * w + (n - 1) * gap
    tops = {}
    for i, (xc, st) in enumerate(zip(xs, stages, strict=True)):
        x = xc - width / 2
        for k in keys:
            v = st.get(k, 0.0)
            col = BAR_COLORS[k]
            if abs(v) > 1e-12:
                c.path([(x, y0), (x + w, y0), (x + w, y0 + scale * v), (x, y0 + scale * v)], color=col,
                       width=style.CTRL, closed=True, fill=f"{col}!35")
            c.label((x + w / 2, y0), BAR_NAMES[k], pos="below", gap=2, color=col)
            tops[(i, k)] = (x + w / 2, y0 + scale * v)
            if values and values[i] and k in values[i]:
                c.label((x + w / 2, y0 + scale * v), values[i][k], pos="above", gap=2)
            x += w + gap
        if heads:
            c.text((xc, y0 - 0.5 if head_y is None else head_y), heads[i], pos="below")
    for a, b in zip(xs, xs[1:]):
        xm = (a + b) / 2
        c.path([(xm, y0 + 0.2), (xm, y0 - 0.45)], color="muted", width=style.CONSTR, dash="dashed")
    x0 = xs[0] - width / 2 - gap if line[0] is None else line[0]
    x1 = xs[-1] + width / 2 + gap if line[1] is None else line[1]
    c.path([(x0, y0), (x1, y0)], color="ink", width=style.AXIS)
    return tops


def tube_launcher(c, x0, y0, length, x_end, r, coils=7, ball=True, catch=False):
    """A level spring launcher on the table top y = y0: a back plate at x0, a tube of inner radius r up to
    x0 + length (open on the right), a spring along its axis from the plate to x_end, and the ball of radius r
    against the end of the spring if `ball`; catch=True draws a small catch in front of the ball. Gives back the
    centre of the ball."""
    ya = y0 + r + 0.06
    ph.wall(c, x0, y0 + 0.02, ya + r + 0.12, side="left")
    for yy in (ya - r - 0.03, ya + r + 0.03):
        c.path([(x0, yy), (x0 + length, yy)], color="ink", width=style.VECTOR)
    ph.spring(c, (x0, ya), (x_end, ya), coils=coils, width=1.3 * r, lead=0.08)
    cen = (x_end + r, ya)
    if ball:
        ph.ball(c, cen, r=r, fill="muted", k=0.7)
    if catch:
        xc = x_end + 2 * r + 0.03
        c.path([(xc, ya + r + 0.03), (xc + 0.07, ya + r + 0.03), (xc + 0.07, ya + 0.1 * r), (xc, ya + 0.1 * r)],
               color="ink", width=style.CTRL, closed=True, fill="muted!50")
    return cen


def drop_chart(c, numbers=False):
    """The fall of DROP_* (fig:kpe-drop-bars, fig:kpe-ex-drop): on the left the ball at the top, halfway and at the
    floor (the level of zero, y = 0), 1 unit of the drawing for each metre, beside a dashed path and the drop of
    2.0 m; on the right the bars of K and U_g at the three moments on the base line y = 0, scaled so that the bar of
    U_g stands as high as the ball, and a dashed grey line at the total K + U_g. numbers=True adds the values."""
    r = 0.13
    ph.ground(c, -0.55, 1.05, 0.0)
    c.path([(0.0, DR_H), (0.0, r)], color="muted", width=style.CONSTR, dash="dashed")
    for s in DR_STEPS:
        y = max(DR_H - s, r)
        ph.ball(c, (0.0, y), r=r, fill="muted", k=0.7 if s == 0 else 0.85)
    ph.dimension(c, (0.45, DR_H), (0.45, 0.0), r"2.0\,\mathrm{m}", offset=0.0)
    c.text((-0.55, -0.32), "level of zero", pos="right")
    s = 1.0 / (DR_M * G)
    xs = [2.35, 3.95, 5.55]
    st = [{"K": k, "Ug": u} for k, u in zip(DR_K, DR_UG, strict=True)]
    vals = None
    if numbers:
        vals = [{k: rf"{v:g}\,\mathrm{{J}}" for k, v in d.items() if v > 0} for d in st]
    stage_bars(c, xs, 0.0, st, keys=("K", "Ug"), scale=s, w=0.4, gap=0.3, values=vals,
               heads=("top", "halfway", "at the floor"), head_y=-0.42)
    tot = s * DR_M * G * DR_H
    c.path([(xs[0] - 0.7, tot), (xs[-1] + 0.7, tot)], color="muted", width=style.CONSTR, dash="dashed")
    c.label((xs[-1] + 0.7, tot), "K + U_g", pos="right", color="muted")


if __name__ == "__main__":
    print("launcher Us", LA_US, "v", LA_V, "F", LA_F, "Us(2x)", LA_US2, "v(2x)", LA_V2)
    print("drop Ug", DR_UG, "K", DR_K, "v", DR_V, "v(4 m)", DR_V4, "ratio", DR_V4 / DR_V)
    print("throw K0", TH_K0, "h", TH_H, "v half", TH_VHALF, "stages", TH_STAGES)
    print("springball Us", SB_US, "Ug1", SB_UG1, "K1", SB_K1, "v1", SB_V1, "h", SB_H)
    print("lab b", LAB_B, "vt", LAB_VT, "dt", LAB_DT, "t hit", LAB_THIT, "U0", LAB_U0)
    print("lab drag at hit", LAB_FD_END, "weight", LAB_M * G, "ratio", LAB_FD_END / (LAB_M * G))
    print("lab loss at hit", LAB_LOSS_HIT, "est b g d^2", LAB_LOSS_EST, "d", LAB_D, "mgd", LAB_M * G * LAB_D,
          "fraction", LAB_LOSS_HIT / (LAB_M * G * LAB_D))
    print("lab blur 60", LAB_BLUR60, "240", LAB_BLUR240, "dv", LAB_DV)
    print("t  ytrue  y")
    for _t, _yt, _y in zip(LAB_T, LAB_YTRUE, LAB_Y, strict=True):
        print(f"{_t:.2f} {_yt:.4f} {_y:.3f}")
    print("t  y  v  K  Ug  sum  dsum  loss  vtrue")
    for i in range(len(LAB_V)):
        print(f"{LAB_TV[i]:.2f} {LAB_YV[i]:.3f} {LAB_V[i]:.3f} {LAB_K[i]:.4f} {LAB_UG[i]:.4f} {LAB_SUM[i]:.4f} "
              f"{LAB_DSUM[i]:.4f} {LAB_LOSS[i]:.4f} {lab_speed(LAB_TV[i]):.3f}")
    print("mean sum", sum(LAB_SUM) / len(LAB_SUM), "min", min(LAB_SUM), "max", max(LAB_SUM))
    print("table t h v K Ug sum (U0 =", LAB_U0R, ")")
    for _row in LAB_TAB:
        print("  %.2f %.3f %.2f %.3f %.3f %.3f" % _row)
    print("example row", LAB_TAB[LAB_EX], "dK", LAB_EX_DK, "dU", LAB_EX_DU, "dsum", LAB_DSUM[LAB_EX])
