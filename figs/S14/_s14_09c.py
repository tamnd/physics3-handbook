"""S14, Chapter 9, the problems and the solutions (part W3): the numbers of exercises.md and solutions.md, shared by
the figures s14-09-exr-... Every value is made up for the problems, except g on the Moon (1.62 m/s^2, williams2024),
on Mars and at the cloud tops of Jupiter (3.7 and 23.1 m/s^2, the NASA planetary fact sheet, williams2026), the normal
gravity of WGS 84 (data/S14/normal-gravity, nima2000) and the readings of exr:wgt-lab-down, which are SIMULATED. Run
this file to print every number that the problems and the solutions give; each assert holds the printed digits.

CAN (exr:wgt-other-worlds): a can of food reads 19.6 N on a spring scale on the Earth and 3.24 N on another world.
LAT (exr:wgt-latitude): a shop scale divides the push on its pan by 9.81 N/kg; a box of fish of 10.000 kg in Singapore
and in Oslo; the latitude where it shows the true mass, from the rows 45 and 50 degrees of the data; a hill of 300 m.
STACK (exr:wgt-book-stack, fig:wgt-exr-book-stack): books A 1.2 kg (bottom), B 0.80 kg, C 0.50 kg (top) on a table;
then a hand presses down on C with 4.0 N.
WALL (exr:wgt-wall, fig:wgt-exr-wall): a book of 0.60 kg pressed flat on a wall by a level push of 15 N, then 25 N.
TWO (exr:wgt-two-scales, fig:wgt-exr-two-scales): one foot on each of two bathroom scales, 34.2 kg and 29.8 kg; she
leans and the left scale shows 40.1 kg.
SHELF (exr:wgt-shelf, fig:wgt-exr-shelf): a girl of 48.0 kg on a bathroom scale pushes up on a shelf with 90 N, then
pulls down on a bar with 120 N.
KNEE (exr:wgt-knee-bend, an estimate): 60 kg; the middle of the body moves 0.30 m down in 0.50 s, half speeding up and
half slowing at one steady rate.
GRAPH (exr:wgt-lift-graph, fig:wgt-exr-lift-graph): the reading of a scale under a passenger of 65.0 kg in a lift that
starts from rest and goes DOWN: 1.8 s at 1.00 m/s^2 down, 7.9 s steady, 2.4 s at 0.75 m/s^2 up; 18.0 m in all.
TOWER (exr:wgt-drop-tower, fig:wgt-exr-drop-tower): free fall from rest for 2.5 s, then a steady braking to rest in
1.5 s; a rider of 50 kg.
ZEROG (exr:wgt-zero-g, fig:wgt-exr-zero-g): a plane in free fall for about 22 s; before and after, an acceleration of
8.0 m/s^2 up; a passenger of 70 kg; g at the space station 8.63 m/s^2 (ex:wgt-iss).
MOONLIFT (exr:wgt-moon-lift): a scale in kilograms shows m (1 + a/g); 10 % more; a lift on the Moon.
DOWN (exr:wgt-lab-down, fig:wgt-exr-lab-down, SIMULATED): a phone on the floor of a lift that rides DOWN six floors of
3.0 m (18.0 m). The true ride: at rest 3.0 s; a raised-cosine ramp of 0.6 s to 0.82 m/s^2 downward, held, and a ramp
back, to the steady speed 1.80 m/s; steady; the mirror image to stop; the record ends at 20 s. The sensor adds an offset
of -0.02 m/s^2 and a normal scatter of 0.05 m/s^2 to each of 25 readings each second (rounded to 0.01 m/s^2). The air:
100 905 Pa at the start, rho g = 1.20 x 9.81 = 11.77 Pa/m, a scatter of 1.0 Pa on each 1 s mean (rounded to 1 Pa).
numpy default_rng(919). A student of 52 kg.
"""

import csv
import math
import os

import numpy as np

from phb.figlib import style

G = 9.81                 # m/s^2, \const{g}
G_MOON, G_MARS, G_JUP = 1.62, 3.7, 23.1


def f(x, d):
    return f"{x:.{d}f}"


# ------------------------------------------------------------------------------------------------ weight
CAN_E, CAN_X = 19.6, 3.24
CAN_M = CAN_E / G
CAN_G = CAN_X / CAN_M
assert (f(CAN_M, 3), f(CAN_M, 2), f(CAN_G, 2), f(CAN_X / 2.00, 2)) == ("1.998", "2.00", "1.62", "1.62")
CAN_MARS, CAN_JUP = 2.00 * G_MARS, 2.00 * G_JUP
assert (f(CAN_MARS, 1), f(CAN_JUP, 1), f(CAN_M * G_JUP, 1), f(CAN_M * G_MARS, 1)) == ("7.4", "46.2", "46.2", "7.4")

HERE = os.path.dirname(os.path.abspath(__file__))
GAMMA_CSV = os.path.join(HERE, "..", "..", "data", "S14", "normal-gravity", "extract", "normal-gravity.csv")
with open(GAMMA_CSV, newline="") as _fh:
    _rows = list(csv.DictReader(_fh))
GAMMA = {(r["place"] or r["latitude_deg"]): float(r["normal_gravity_m_s2"]) for r in _rows}
LAT_ROWS = [("0.00", "equator"), ("Singapore", None), ("45.00", None), ("50.00", None), ("Oslo", None),
            ("90.00", "North Pole")]
assert (GAMMA["0.00"], GAMMA["Singapore"], GAMMA["45.00"], GAMMA["50.00"], GAMMA["Oslo"], GAMMA["90.00"]) == \
    (9.780325, 9.780354, 9.806198, 9.810702, 9.819106, 9.832185)
LAT_M = 10.000
LAT_SG = LAT_M * GAMMA["Singapore"] / G
LAT_OS = LAT_M * GAMMA["Oslo"] / G
LAT_DIFF = LAT_OS - LAT_SG
assert (f(LAT_SG, 4), f(LAT_OS, 4), f(LAT_DIFF * 1000, 1)) == ("9.9698", "10.0093", "39.5")
assert f(10.0093 - 9.9698, 4) == "0.0395"
LAT_X = 45 + 5 * (G - GAMMA["45.00"]) / (GAMMA["50.00"] - GAMMA["45.00"])
assert f(LAT_X, 1) == "49.2" and f(G - GAMMA["45.00"], 6) == "0.003802" and \
    f(GAMMA["50.00"] - GAMMA["45.00"], 6) == "0.004504"


def somigliana(lat):
    """The normal gravity of WGS 84 (NIMA TR8350.2, equation 4-1) at the latitude lat (degrees)."""
    ge, k, e2 = 9.7803253359, 0.00193185265241, 0.00669437999013
    s2 = math.sin(math.radians(lat)) ** 2
    return ge * (1 + k * s2) / math.sqrt(1 - e2 * s2)


_lo, _hi = 45.0, 50.0
for _ in range(60):
    _mid = (_lo + _hi) / 2
    _lo, _hi = (_mid, _hi) if somigliana(_mid) < G else (_lo, _mid)
LAT_TRUE = _lo
assert f(LAT_TRUE, 1) == "49.2"
LAT_HILL = 300 * 3e-6
LAT_HILL_G = LAT_M * LAT_HILL / G * 1000
assert (f(LAT_HILL, 4), f(LAT_HILL_G, 1)) == ("0.0009", "0.9")
LAT_STEP_EQ = GAMMA["5.00"] - GAMMA["0.00"]
LAT_STEP_45 = GAMMA["50.00"] - GAMMA["45.00"]

# ------------------------------------------------------------------------------------------------ the normal force
STACK_M = (1.2, 0.80, 0.50)            # A (bottom), B, C (top), kg
STACK_PUSH = 4.0
STACK_FN = [G * sum(STACK_M[i:]) for i in (2, 1, 0)]          # on C from B, on B from A, on A from the table
STACK_FN2 = [x + STACK_PUSH for x in STACK_FN]
assert [f(x, 3) for x in STACK_FN] == ["4.905", "12.753", "24.525"]
assert [f(x, 1) for x in STACK_FN] == ["4.9", "12.8", "24.5"] and [f(x, 2) for x in STACK_FN[:1]] == ["4.91"]
assert [f(x, 1) for x in STACK_FN2] == ["8.9", "16.8", "28.5"]

WALL_M, WALL_P1, WALL_P2 = 0.60, 15.0, 25.0
WALL_W = WALL_M * G
assert (f(WALL_W, 3), f(WALL_W, 1)) == ("5.886", "5.9")

# ------------------------------------------------------------------------------------------------ scales
TWO_KG = (34.2, 29.8)
TWO_FN = [k * G for k in TWO_KG]
TWO_M = sum(TWO_KG)
TWO_W = TWO_M * G
TWO_LEAN = 40.1
assert [f(x, 1) for x in TWO_FN] == ["335.5", "292.3"] and (f(TWO_M, 1), f(TWO_W, 1)) == ("64.0", "627.8")
assert f(TWO_M - TWO_LEAN, 1) == "23.9" and f(335.5 + 292.3, 1) == "627.8"

SHELF_M, SHELF_PUSH, SHELF_PULL = 48.0, 90.0, 120.0
SHELF_W = SHELF_M * G
SHELF_FN1 = SHELF_W + SHELF_PUSH
SHELF_FN2 = SHELF_W - SHELF_PULL
assert (f(SHELF_W, 2), f(SHELF_FN1, 1), f(SHELF_FN1 / G, 1), f(SHELF_FN2, 1), f(SHELF_FN2 / G, 1)) == \
    ("470.88", "560.9", "57.2", "350.9", "35.8")
assert (f(SHELF_W, 1), f(SHELF_W, 0), f(SHELF_FN1, 0), f(SHELF_FN2, 0)) == ("470.9", "471", "561", "351")

KNEE_M, KNEE_D, KNEE_T = 60.0, 0.30, 0.50
KNEE_A = 2 * (KNEE_D / 2) / (KNEE_T / 2) ** 2
KNEE_V = KNEE_A * KNEE_T / 2
KNEE_LO, KNEE_HI = KNEE_M * (G - KNEE_A), KNEE_M * (G + KNEE_A)
assert (f(KNEE_A, 1), f(KNEE_V, 1), f(KNEE_LO, 1), f(KNEE_HI, 1), f(KNEE_LO / G, 1), f(KNEE_HI / G, 1)) == \
    ("4.8", "1.2", "300.6", "876.6", "30.6", "89.4")

# ------------------------------------------------------------------------------------------------ lifts
GRAPH_REST, GRAPH_1, GRAPH_3 = 637.7, 572.7, 686.4         # N, the steps of the graph
GRAPH_T = (2.0, 3.8, 11.7, 14.1, 16.0)                      # s, the ends of the stages
GRAPH_M = GRAPH_REST / G
GRAPH_A1 = GRAPH_1 / GRAPH_M - G
GRAPH_A3 = GRAPH_3 / GRAPH_M - G
assert (f(GRAPH_M, 3), f(GRAPH_M, 1), f(GRAPH_A1, 2), f(GRAPH_A3, 2)) == ("65.005", "65.0", "-1.00", "0.75")
assert (f(65.0 * (G - 1.00), 2), f(65.0 * (G + 0.75), 1)) == ("572.65", "686.4")
assert (f(572.7 / 65.0 - G, 3), f(686.4 / 65.0 - G, 3)) == ("-0.999", "0.750")
GRAPH_D1, GRAPH_D2, GRAPH_D3 = (GRAPH_T[1] - GRAPH_T[0]), (GRAPH_T[2] - GRAPH_T[1]), (GRAPH_T[3] - GRAPH_T[2])
GRAPH_V = 1.00 * GRAPH_D1
assert (f(GRAPH_D1, 1), f(GRAPH_D2, 1), f(GRAPH_D3, 1), f(GRAPH_V, 2), f(0.75 * GRAPH_D3, 2)) == \
    ("1.8", "7.9", "2.4", "1.80", "1.80")
GRAPH_S = [0.5 * GRAPH_V * GRAPH_D1, GRAPH_V * GRAPH_D2, 0.5 * GRAPH_V * GRAPH_D3]
assert [f(x, 2) for x in GRAPH_S] == ["1.62", "14.22", "2.16"] and f(sum(GRAPH_S), 2) == "18.00"
GRAPH_KG = [x / G for x in (GRAPH_REST, GRAPH_1, GRAPH_3)]


def graph_reading(t):
    """The reading (N) of the scale of exr:wgt-lift-graph at the time t (s)."""
    if GRAPH_T[0] <= t < GRAPH_T[1]:
        return GRAPH_1
    if GRAPH_T[2] <= t < GRAPH_T[3]:
        return GRAPH_3
    return GRAPH_REST


TOWER_TF, TOWER_TB, TOWER_M = 2.5, 1.5, 50.0
TOWER_V = G * TOWER_TF
TOWER_DF = 0.5 * G * TOWER_TF ** 2
TOWER_A = TOWER_V / TOWER_TB
TOWER_FN = TOWER_M * (G + TOWER_A)
TOWER_DB = TOWER_V / 2 * TOWER_TB
TOWER_W = TOWER_M * G
assert (f(TOWER_V, 3), f(TOWER_V, 1), f(TOWER_DF, 1), f(TOWER_A, 2), f(TOWER_FN, 0), f(TOWER_FN / TOWER_W, 2),
        f(TOWER_DB, 1), f(TOWER_W, 1)) == ("24.525", "24.5", "30.7", "16.35", "1308", "2.67", "18.4", "490.5")
assert f"{TOWER_FN:.3g}" == "1.31e+03" and f"{70.0 * (G + 8.0):.3g}" == "1.25e+03"
assert f(TOWER_V * TOWER_TF / 2, 1) == "30.7"           # the area under the graph of v, the same distance

ZG_T, ZG_A, ZG_M, ZG_ISS = 22.0, 8.0, 70.0, 8.63
ZG_FN = ZG_M * (G + ZG_A)
ZG_V = G * ZG_T / 2                                      # the plane goes up for half the time, from the top it falls
assert (f(ZG_FN, 1), f(ZG_FN / G, 0), f(ZG_FN / (ZG_M * G), 2), f(ZG_M * G, 1), f(ZG_V, 1)) == \
    ("1246.7", "127", "1.82", "686.7", "107.9")

MOONLIFT_A10 = 0.10 * G
MOONLIFT_A = G - G_MOON
MOONLIFT_V10 = MOONLIFT_A * 10
assert (f(MOONLIFT_A10, 3), f(MOONLIFT_A, 2), f(MOONLIFT_V10, 0)) == ("0.981", "8.19", "82")

# ------------------------------------------------------------------------------------------------ the lab (SIMULATED)
DOWN_SEED, DOWN_M = 919, 52.0
DOWN_FLOOR, DOWN_FLOORS = 3.0, 6
DOWN_H = DOWN_FLOOR * DOWN_FLOORS
DOWN_AMAX, DOWN_V, DOWN_RAMP = 0.82, 1.80, 0.6
DOWN_HOLD = DOWN_V / DOWN_AMAX - DOWN_RAMP
DOWN_D = DOWN_HOLD + 2 * DOWN_RAMP
DOWN_CRUISE = DOWN_H / DOWN_V - DOWN_D
DOWN_T0 = 3.0
DOWN_T1 = DOWN_T0 + DOWN_D + DOWN_CRUISE
DOWN_STOP = DOWN_T1 + DOWN_D
DOWN_END, DOWN_RATE = 20.0, 25
DOWN_P0, DOWN_RHO = 100905.0, 1.20
DOWN_DPDH = DOWN_RHO * G
DOWN_OFFSET, DOWN_SA, DOWN_SP = -0.02, 0.05, 1.0
assert f(DOWN_DPDH, 2) == "11.77" and DOWN_STOP < DOWN_END - 3


def _ramp(s):
    return 0.5 - 0.5 * math.cos(math.pi * min(max(s, 0.0), 1.0))


def _pulse(t):
    if t <= 0 or t >= DOWN_D:
        return 0.0
    if t < DOWN_RAMP:
        return _ramp(t / DOWN_RAMP)
    if t < DOWN_RAMP + DOWN_HOLD:
        return 1.0
    return 1.0 - _ramp((t - DOWN_RAMP - DOWN_HOLD) / DOWN_RAMP)


def down_a(t):
    """The true acceleration of the lift (m/s^2, positive up) at the time t (s): down first, up at the end."""
    return DOWN_AMAX * (-_pulse(t - DOWN_T0) + _pulse(t - DOWN_T1))


_FT = np.linspace(0.0, DOWN_END, 200001)
_FA = np.array([down_a(t) for t in _FT])
_FV = np.concatenate([[0.0], np.cumsum((_FA[1:] + _FA[:-1]) / 2 * np.diff(_FT))])
_FH = np.concatenate([[0.0], np.cumsum((_FV[1:] + _FV[:-1]) / 2 * np.diff(_FT))])
assert abs(_FV[-1]) < 1e-6 and abs(_FH[-1] + DOWN_H) < 1e-4 and abs(_FV.min() + DOWN_V) < 1e-6


def _simulate():
    rng = np.random.default_rng(DOWN_SEED)
    ta = np.arange(0, int(DOWN_END * DOWN_RATE)) / DOWN_RATE
    a = np.array([round(down_a(t) + DOWN_OFFSET + rng.normal(0.0, DOWN_SA), 2) + 0.0 for t in ta])
    p = []
    for k in range(int(DOWN_END)):
        s = (_FT >= k) & (_FT <= k + 1)
        p.append(round(DOWN_P0 - DOWN_DPDH * float(np.mean(_FH[s])) + rng.normal(0.0, DOWN_SP)))
    return ta, a, np.array(p, dtype=float)


DOWN_TA, DOWN_A, DOWN_P = _simulate()
DOWN_WIN = {"rest": (0.0, 2.8), "first": (DOWN_T0 + DOWN_RAMP, DOWN_T0 + DOWN_RAMP + DOWN_HOLD),
            "steady": (DOWN_T0 + DOWN_D + 0.5, DOWN_T1 - 0.5),
            "last": (DOWN_T1 + DOWN_RAMP, DOWN_T1 + DOWN_RAMP + DOWN_HOLD), "after": (DOWN_STOP + 0.5, DOWN_END)}


def _mean(name):
    t0, t1 = DOWN_WIN[name]
    s = (DOWN_TA >= t0) & (DOWN_TA <= t1)
    return float(np.mean(DOWN_A[s])), int(np.sum(s))


DOWN_MEANS = {k: _mean(k) for k in DOWN_WIN}
DOWN_PRINT = {k: round(v[0], 2) for k, v in DOWN_MEANS.items()}      # the means that the problem prints
DOWN_OFF = DOWN_PRINT["rest"]
DOWN_ACC = {k: DOWN_PRINT[k] - DOWN_OFF for k in ("first", "steady", "last")}
DOWN_FN = {k: DOWN_M * (G + a) for k, a in DOWN_ACC.items()}
DOWN_PS, DOWN_PE = float(np.mean(DOWN_P[:3])), float(np.mean(DOWN_P[-3:]))
DOWN_DP = DOWN_PE - DOWN_PS
DOWN_DH = DOWN_DP / DOWN_DPDH
DOWN_HALF = DOWN_HOLD + DOWN_RAMP                    # the width of the pulse at half its height
DOWN_VAREA = abs(DOWN_ACC["first"]) * round(DOWN_HALF, 1)
assert [f(DOWN_FN[k], 0) for k in ("first", "steady", "last")] == ["467", "510", "553"]
assert DOWN_PRINT == {"rest": -0.02, "first": -0.85, "steady": -0.02, "last": 0.80, "after": -0.02}
assert [f(DOWN_ACC[k], 2) for k in ("first", "steady", "last")] == ["-0.83", "0.00", "0.82"]
assert [f(DOWN_FN[k], 1) for k in ("first", "steady", "last")] == ["467.0", "510.1", "552.8"]
assert [f(DOWN_FN[k] / G, 1) for k in ("first", "steady", "last")] == ["47.6", "52.0", "56.3"]
assert list(DOWN_P[:3]) == [100905.0] * 3 and list(DOWN_P[-3:]) == [101117.0, 101116.0, 101117.0]
assert (f(DOWN_PE, 0), f(DOWN_DP, 0), f(DOWN_DH, 0), f(DOWN_DP / DOWN_DPDH / DOWN_FLOOR, 1)) == \
    ("101117", "212", "18", "6.0")
assert (f(DOWN_HALF, 1), f(DOWN_VAREA, 1), f(0.83 * 2.2, 2)) == ("2.2", "1.8", "1.83")


# ------------------------------------------------------------------------------------------------ drawing helpers
def book(c, x0, y0, w, h, fill="muted!25", name=None):
    """A closed book lying flat with its lower left corner at (x0, y0), with a darker spine at its left end and its
    name (a letter) in the middle. Gives back the middle of its top."""
    c.rounded_rect(x0, y0, x0 + w, y0 + h, 0.012, color="ink", width=style.CTRL, fill=fill)
    c.rounded_rect(x0, y0, x0 + 0.05, y0 + h, 0.012, color="ink", width=style.CTRL, fill="muted!55")
    if name:
        c.text((x0 + w / 2 + 0.025, y0 + h / 2), name, pos="center")
    return np.array([x0 + w / 2, y0 + h])


def table(c, x0, x1, y, legs=0.55, thick=0.05, fill="muted!35"):
    """A table seen from the side: a top from x0 to x1 with its upper face at y, and two legs down to y - legs."""
    c.path([(x0, y), (x1, y), (x1, y - thick), (x0, y - thick)], color="ink", width=style.CTRL, closed=True, fill=fill)
    for xe in (x0 + 0.06, x1 - 0.12):
        c.path([(xe, y - thick), (xe + 0.06, y - thick), (xe + 0.06, y - legs), (xe, y - legs)], color="ink",
               width=style.CTRL, closed=True, fill="muted!20")


def bath_scale(c, p, w=0.4, h=0.07, fill="muted!35"):
    """A bathroom scale seen from the side, standing with the middle of its base at p, with a small window on its
    front. Gives back the middle of its top."""
    x, y = p
    c.rounded_rect(x - w / 2, y, x + w / 2, y + h, 0.015, color="ink", width=style.CTRL, fill=fill)
    c.rounded_rect(x - 0.15 * w, y + 0.25 * h, x + 0.15 * w, y + 0.75 * h, 0.006, color="ink", width=style.AXIS,
                   fill="white")
    return np.array([x, y + h])


def display(c, p, text, w=0.62, h=0.2):
    """The display of a scale drawn large, centred on p, with the reading `text`."""
    x, y = p
    c.rounded_rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 0.03, color="ink", width=style.CTRL, fill="white")
    c.text((x, y), text, pos="center")


def leader(c, p, q):
    """A thin grey line from a display to the scale that it belongs to."""
    c.path([tuple(p), tuple(q)], color="muted", width=style.CONSTR)


if __name__ == "__main__":
    print(f"can: m {CAN_M:.4f} kg, g {CAN_G:.4f}; Mars {CAN_MARS:.2f} N, Jupiter {CAN_JUP:.2f} N")
    print(f"lat: Singapore {LAT_SG:.5f} kg, Oslo {LAT_OS:.5f} kg, diff {1000 * LAT_DIFF:.2f} g; g = 9.81 at "
          f"{LAT_X:.3f} deg (linear), {LAT_TRUE:.3f} deg (Somigliana); hill {LAT_HILL:.5f} m/s^2 = {LAT_HILL_G:.2f} g;"
          f" steps 0-5 {LAT_STEP_EQ:.6f}, 45-50 {LAT_STEP_45:.6f}")
    print(f"stack: {[round(x, 3) for x in STACK_FN]} N; with the hand {[round(x, 3) for x in STACK_FN2]} N")
    print(f"wall: weight {WALL_W:.3f} N")
    print(f"two scales: {[round(x, 3) for x in TWO_FN]} N, m {TWO_M:.1f} kg, W {TWO_W:.3f} N, other {TWO_M - TWO_LEAN:.1f}")
    print(f"shelf: W {SHELF_W:.2f}, push {SHELF_FN1:.2f} N = {SHELF_FN1 / G:.3f} kg, pull {SHELF_FN2:.2f} N = "
          f"{SHELF_FN2 / G:.3f} kg")
    print(f"knee: a {KNEE_A:.3f}, v {KNEE_V:.3f}, low {KNEE_LO:.2f} N = {KNEE_LO / G:.2f} kg, high {KNEE_HI:.2f} N = "
          f"{KNEE_HI / G:.2f} kg")
    print(f"graph: m {GRAPH_M:.4f}, a1 {GRAPH_A1:.4f}, a3 {GRAPH_A3:.4f}, v {GRAPH_V}, s {GRAPH_S} = {sum(GRAPH_S):.3f};"
          f" kg {[round(x, 2) for x in GRAPH_KG]}")
    print(f"tower: v {TOWER_V:.3f}, fall {TOWER_DF:.3f} m, a {TOWER_A:.3f}, seat {TOWER_FN:.1f} N = "
          f"{TOWER_FN / TOWER_W:.3f} W, brake {TOWER_DB:.3f} m")
    print(f"zero-g: push {ZG_FN:.2f} N = {ZG_FN / G:.2f} kg = {ZG_FN / (ZG_M * G):.3f} W; v at the start {ZG_V:.2f}")
    print(f"moon lift: 10 % {MOONLIFT_A10:.4f}, a {MOONLIFT_A:.3f}, v after 10 s {MOONLIFT_V10:.1f}")
    print(f"down (simulated): hold {DOWN_HOLD:.4f} D {DOWN_D:.4f} cruise {DOWN_CRUISE:.4f} stop {DOWN_STOP:.3f}; "
          f"half width {DOWN_HALF:.3f}")
    print("  means", {k: (round(v[0], 4), v[1]) for k, v in DOWN_MEANS.items()})
    print("  printed", DOWN_PRINT, "acc", {k: round(v, 2) for k, v in DOWN_ACC.items()})
    print("  FN", {k: round(v, 2) for k, v in DOWN_FN.items()}, "kg", {k: round(v / G, 2) for k, v in DOWN_FN.items()})
    print("  p:", " ".join(f"{x:.0f}" for x in DOWN_P))
    print(f"  p start {DOWN_PS:.2f}, end {DOWN_PE:.2f}, dp {DOWN_DP:.2f}, dh {DOWN_DH:.3f} m (true {DOWN_H}); "
          f"v from the area {DOWN_VAREA:.3f}; amin {DOWN_A.min()} amax {DOWN_A.max()}")
