"""T1, Chapter 5: the simulated readings of lab:htr-cup-cooling, one a minute for 90 minutes.

Two glass mugs, C = 0.25 kg x 4186 J/(kg K) + 0.30 kg x 750 J/(kg K) = 1271.5 J/K, in a room at 21.0 degrees C with half
of the vapour that the air can hold. Both lose h A (T - T_a) with h A = 0.28 W/K. The open one also loses by evaporation
from the 45 cm^2 of its water: h_c (e_s(T) - e_a)/(66 Pa/K) per square metre, with h_c = 5 W/(m^2 K), e_s the vapour
pressure of the Magnus formula and 2.36 MJ for each kilogram. Noise of 0.04 K from a fixed seed, then the step of the
probe, 0.0625 K. LID and OPEN are the readings, RATES the slopes over ten minutes of the open mug.
"""

import math
import random

C, HA, TA, HC, AREA, LV = 1271.5, 0.28, 21.0, 5.0, math.pi * 0.038 ** 2, 2.36e6


def vapour(t: float) -> float:
    return 610.94 * math.exp(17.625 * t / (t + 243.04))


def evaporation(t: float) -> float:
    """The heat flow rate in W that the vapour takes from the open mug at t degrees C."""
    return HC * AREA * (vapour(t) - 0.5 * vapour(TA)) / 66.0


def cool(t0: float, minutes: int, is_open: bool, ha: float = HA) -> tuple[list[float], float]:
    """The temperature at each minute, and the mass that evaporates (kg), in steps of 1 s."""
    t, out, mass = t0, [t0], 0.0
    for i in range(minutes * 60):
        p = evaporation(t) if is_open else 0.0
        t -= (ha * (t - TA) + p) / C
        mass += p / LV
        if (i + 1) % 60 == 0:
            out.append(t)
    return out, mass


def line(xs, ys) -> tuple[float, float]:
    """The intercept and the slope of the least-squares line."""
    mx, my = sum(xs) / len(xs), sum(ys) / len(ys)
    s = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sum((x - mx) ** 2 for x in xs)
    return my - s * mx, s


_rng = random.Random(20)
_lid, _ = cool(74.0, 90, False)
_open, MASS = cool(73.0, 90, True)
LID = [round((t + _rng.gauss(0, 0.04)) / 0.0625) * 0.0625 for t in _lid]
OPEN = [round((t + _rng.gauss(0, 0.04)) / 0.0625) * 0.0625 for t in _open]
_a, _s = line(range(91), [math.log(t - TA) for t in LID])
TAU, T0 = -1 / _s, TA + math.exp(_a)
RATES = []
for _m in range(5, 86, 10):
    _i, _k = line(range(_m - 5, _m + 6), OPEN[_m - 5:_m + 6])
    RATES.append((_i + _k * _m, -_k))

assert [LID[i] for i in range(0, 91, 10)] == [74.0625, 67.3125, 61.625, 56.625, 52.25, 48.4375, 44.875, 41.9375,
                                              39.4375, 37.125]
assert [OPEN[i] for i in range(0, 91, 10)] == [72.9375, 62.5, 54.6875, 48.75, 43.875, 40.0, 36.8125, 34.1875, 32.0,
                                               30.125]
assert round(TAU, 1) == 75.7 and round(1000 * MASS) == 8
_share = [1 - (t - TA) / TAU / r for t, r in RATES]
assert [round(100 * s) for s in (_share[0], _share[2], _share[6])] == [41, 32, 28]
