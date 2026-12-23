"""T1, Chapter 8: the simulated run of lab:ent-ice-fusion, for its figures.

A flask of 30 J/K holds 0.300 kg of water. Ice of the nominal mass m goes in, of which 1.5 % is a film of water. The ice
melts at the rate 0.0006 m0^(1/3) M^(2/3) T kg/s (M the ice that is left, T in °C), and 0.1 W/K leaks in from a room at
22 °C. The table ROWS holds the readings (g, °C, °C), rounded to the steps of the scale and of the probe.
"""

import math

from _t1_08 import C_WATER, ZERO

C_FL, MW, L_TRUE, LEAK, ROOM, FILM = 30.0, 0.300, 333.4e3, 0.1, 22.0, 0.015
ROWS = [(41, 29.6875, 17.0625), (60, 32.25, 14.3125), (81, 34.75, 11.375), (99, 36.75, 8.8125), (121, 39.1875, 6.3125)]
BODY = MW * C_WATER + C_FL


def q_melt(g, t1, tf):
    """The heat in kJ that melted g grams of ice."""
    return (BODY * (t1 - tf) - g / 1000 * C_WATER * tf) / 1000


QS = [q_melt(*r) for r in ROWS]
_mx, _my = sum(r[0] for r in ROWS) / 5, sum(QS) / 5
SLOPE = sum((r[0] - _mx) * (q - _my) for r, q in zip(ROWS, QS)) / sum((r[0] - _mx) ** 2 for r in ROWS)   # kJ/g
CUT = _my - SLOPE * _mx
assert [round(q, 2) for q in QS] == [13.30, 19.47, 26.20, 32.27, 39.07]
assert round(1000 * SLOPE) == 323 and round(CUT, 1) == 0.1


def run(mi=0.099, t1=36.75, tend=420):
    """The temperature in the flask, second by second, for the run with 99 g."""
    m0 = m = mi * (1 - FILM)
    film = mi * FILM
    temp = BODY * t1 / (BODY + film * C_WATER)
    out = [(0, t1)]
    for t in range(1, tend + 1):
        dm = min(m, 0.0006 * m0 ** (1 / 3) * m ** (2 / 3) * temp)
        cw = BODY + (film + m0 - m) * C_WATER
        temp = (cw * temp - dm * L_TRUE + LEAK * (ROOM - temp)) / (cw + dm * C_WATER)
        m -= dm
        out.append((t, temp))
    return out


CURVE = run()
assert abs(min(v for _, v in CURVE) - 8.8125) < 0.08


def count(temp, t1=36.75, lat=1000 * q_melt(*ROWS[3]) / 0.099):
    """The entropies (ice and its water, warm water and flask) in J/K when the flask reads temp, by the heat balance."""
    m = BODY * (t1 - temp) / (lat + C_WATER * temp)
    k = temp + ZERO
    return m * lat / ZERO + m * C_WATER * math.log(k / ZERO), BODY * math.log(k / (t1 + ZERO))


UP, DOWN = count(8.8125)
assert round(UP, 1) == 131.3 and round(DOWN, 1) == -121.5 and round(UP + DOWN, 1) == 9.8
