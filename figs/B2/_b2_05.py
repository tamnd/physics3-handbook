"""B2, Chapter 5: the data and the models that the figures of the chapter share.

The machine: the Daikin FTKF12A with RKF12A, a split air conditioner of 3.52 kW (data/B2/ac-labels/extract, from
refs/daikin2024, p. 19), for a room at 27 °C dry bulb and 19 °C wet bulb: outdoor temperature in °C, total capacity,
sensible capacity and electrical power in kW. The season: the bins of ISO 16358-1, Table 3 (data/B2/ac-labels), and
the hours of 2024 at Noi Bai, Hanoi (data/B1/hanoi-weather/extract/noibai-2024.csv), the first report of each hour
UTC with a temperature, rounded to the nearest degree. The labels: TCVN 7830:2021, Table 1, and Regulation (EU) No
626/2011, Annex II (data/B2/ac-labels). The walls: the conductivities of QCVN 09:2017 (refs/bxd2017) and the surface
resistances of ISO 6946 (refs/iso1996). The asserts check the numbers of Sections 1 to 3."""

import csv
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..", "..", "data")
AC = os.path.join(ROOT, "B2", "ac-labels", "extract")
K0 = 273.15


def _rows(path):
    with open(path, newline="", encoding="utf-8") as fh:
        return list(csv.DictReader(line for line in fh if not line.startswith("#")))


COOL = [(float(r["outdoor_C"]), float(r["total_kW"]), float(r["sensible_kW"]), float(r["power_kW"]))
        for r in _rows(os.path.join(AC, "daikin-ftkf12a-cooling.csv"))]
T = [r[0] for r in COOL]
TC = [r[1] for r in COOL]
PI = [r[3] for r in COOL]
TABLE = [r for r in COOL if 20 <= r[0] <= 46]          # the rows of tbl:bld-daikin
ISO = {int(r["outdoor_C"]): int(r["hours"]) for r in _rows(os.path.join(AC, "iso16358-bins.csv"))}
TCVN = {(r["type"], int(r["capacity_max_W"])): [float(r[f"level_{k}"]) for k in range(1, 6)]
        for r in _rows(os.path.join(AC, "tcvn7830-2021-levels.csv"))}
SPLIT = TCVN[("split", 4500)]
EU = [(r["class"], float(r["seer_min"]) if r["seer_min"] else None)
      for r in _rows(os.path.join(AC, "eu626-classes.csv"))]


def _hanoi():
    first = {}
    for r in _rows(os.path.join(ROOT, "B1", "hanoi-weather", "extract", "noibai-2024.csv")):
        if r["T_C"]:
            first.setdefault(r["time_utc"][:13], float(r["T_C"]))
    bins = {}
    for t in first.values():
        bins[round(t)] = bins.get(round(t), 0) + 1
    return bins


HANOI = _hanoi()
PHI35 = 3.52
CD = 0.25


def interp(x, xs, ys):
    """The table joined by straight lines."""
    for i in range(len(xs) - 1):
        if xs[i] <= x <= xs[i + 1]:
            return ys[i] + (ys[i + 1] - ys[i]) * (x - xs[i]) / (xs[i + 1] - xs[i])
    raise ValueError(x)


def load(t):
    """The load of the standard season, eq:bld-load, in kW."""
    return PHI35 * (t - 20) / 15


def cspf(bins, cd=CD):
    """Heat, electrical energy and CSPF of the machine run at one speed, eq:bld-cspf with eq:bld-plf."""
    heat = elec = 0.0
    for t, n in bins.items():
        phi, p, lc = interp(t, T, TC), interp(t, T, PI), load(t)
        if lc >= phi:
            q, e = phi, p
        else:
            x = lc / phi
            q, e = lc, x * p / (1 - cd * (1 - x))
        heat += n * q
        elec += n * e
    return heat, elec, heat / elec


def coil_limit(t, gap_in=17.0, gap_out=10.0, room=27.0):
    """The Carnot limit between the two coils: the coil indoors gap_in below the room, the coil outdoors gap_out
    above the street at t."""
    tc = room - gap_in + K0
    return tc / (t + gap_out + K0 - tc)


def carnot(t, room=27.0):
    return (room + K0) / (t - room)


# Section 1
assert round(PHI35 / interp(35, T, PI), 2) == 3.67 and round(carnot(35), 1) == 37.5
assert round(coil_limit(35), 2) == 8.09 and round(3.67 / coil_limit(35), 2) == 0.45
assert round(coil_limit(20), 1) == 14.2 and round(coil_limit(40), 1) == 7.1
assert [round(r[1] / r[3], 2) for r in TABLE] == [5.42, 4.70, 4.13, 3.97, 3.67, 3.23, 2.92]
assert round(TC[T.index(20)] / PI[T.index(20)] / coil_limit(20), 2) == 0.38
assert round(TC[T.index(40)] / PI[T.index(40)] / coil_limit(40), 2) == 0.46
# Section 2
assert sum(ISO.values()) == 1817 and sum(HANOI[t] for t in range(21, 36)) == 6494
assert sum(n for t, n in HANOI.items() if t > 35) == 103
assert round(load(25), 2) == 1.17 and round(load(25) / interp(25, T, TC), 2) == 0.30
assert round(sum(t * n for t, n in ISO.items()) / 1817, 1) == 26.1
assert round(sum(t * HANOI[t] for t in range(21, 36)) / 6494, 1) == 27.3
_h, _e, _c = cspf(ISO)
assert (round(_h), round(_e), round(_c, 2)) == (2581, 675, 3.82)
assert round(cspf(ISO, cd=0)[2], 2) == 4.40 and round(cspf({t: HANOI[t] for t in range(21, 36)})[2], 2) == 3.79
assert SPLIT == [3.10, 3.40, 3.60, 4.80, 5.20] and EU[0] == ("A+++", 8.50)


# Section 3: walls, roofs and the sun.
RSI, RSI_DOWN, RSE = 0.13, 0.17, 0.04
K_BRICK, K_HOLLOW, K_AAC, K_PLASTER, K_FOAM, K_GLASS, K_CONCRETE = 0.81, 0.52, 0.153, 0.93, 0.04, 0.78, 1.55
PLASTER = (0.015, K_PLASTER)


def resistance(layers, rsi=RSI, rse=RSE, gap=0.0):
    """The total resistance of a wall, eq:bld-u: the faces, the layers (thickness in m, conductivity) and any air
    gap, in m^2 K/W."""
    return rsi + rse + gap + sum(d / k for d, k in layers)


def wall(brick=0.22, foam=0.0):
    """The layers of the wall of ex:bld-brick-wall from the street to the room."""
    layers = [(foam, K_FOAM)] if foam > 0 else []
    return layers + [PLASTER, (brick, K_BRICK), PLASTER]


def profile(layers, t_out=35.0, t_in=27.0, rsi=RSI, rse=RSE):
    """The flux and the temperatures at the outer face, at each joint and at the inner face."""
    q = (t_out - t_in) / resistance(layers, rsi, rse)
    temps = [t_out - q * rse]
    for d, k in layers:
        temps.append(temps[-1] - q * d / k)
    return q, temps


ELEMENTS = [  # name, kind, R
    ("solid brick 105", "wall", resistance([PLASTER, (0.105, K_BRICK), PLASTER])),
    ("solid brick 220", "wall", resistance(wall())),
    ("hollow brick 220", "wall", resistance([PLASTER, (0.22, K_HOLLOW), PLASTER])),
    ("aerated concrete 200", "wall", resistance([PLASTER, (0.20, K_AAC), PLASTER])),
    ("brick 220 + foam 50", "wall", resistance(wall(foam=0.05))),
    ("one pane, 6", "window", resistance([(0.006, K_GLASS)])),
    ("two panes, 4 + 15 + 4", "window", resistance([(0.004, K_GLASS), (0.004, K_GLASS)], gap=0.17)),
    ("concrete roof 100", "roof", resistance([(0.10, K_CONCRETE), PLASTER], rsi=RSI_DOWN)),
    ("roof 100 + foam 50", "roof", resistance([(0.10, K_CONCRETE), PLASTER, (0.05, K_FOAM)], rsi=RSI_DOWN)),
]
U_WALL, U_ROOF = 1 / 0.56, 1.00          # QCVN 09:2017, 2.1.2: R of at least 0.56 and 1.00 m^2 K/W
I_SUN, EPS_DR, H_O, T_AIR = 900.0, 60.0, 25.0, 35.0


def sol_air(a, i=I_SUN, t_air=T_AIR):
    """eq:bld-sol-air with the round values of fig:bld-sol-air."""
    return t_air + (a * i - EPS_DR) / H_O


assert [round(r, 2) for _, _, r in ELEMENTS] == [0.33, 0.47, 0.63, 1.51, 1.72, 0.18, 0.35, 0.29, 1.54]
assert [round(1 / r, 2) for _, _, r in ELEMENTS] == [3.01, 2.11, 1.60, 0.66, 0.58, 5.63, 2.86, 3.44, 0.65]
_q0, _t0 = profile(wall())
_q1, _t1 = profile(wall(foam=0.05))
assert (round(_q0, 1), round(_t0[-1], 1), round(_q1, 1), round(_t1[-1], 1)) == (16.9, 29.2, 4.6, 27.6)
assert round(resistance(wall()), 3) == 0.474 and round(resistance(wall(foam=0.05)), 3) == 1.724
assert round(sol_air(0.65), 1) == 56.0 and round(sol_air(0.26), 1) == 42.0 and round(U_WALL, 2) == 1.79
