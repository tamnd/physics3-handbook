"""R1, Chapter 1: the numbers that several figures of the chapter share.

- The speed of light c (exact) and the astronomical unit (exact), the year as 3.156e7 s; the speed of the Earth in its
  orbit, 2 pi r / T = 29.8 km/s, and beta = v / c = 0.994e-4.
- The round trips of light over an arm of length L along and across an ether wind, eq:gal-t-parallel and
  eq:gal-t-perp: t_par = (2L/c) / (1 - beta^2), t_perp = (2L/c) / sqrt(1 - beta^2).
- Their difference in units of 2L/c, written so that it keeps its digits at small beta:
  1/(1 - b2) - 1/sqrt(1 - b2) = b2 / ((1 - b2)(1 + sqrt(1 - b2))).
- The two boats of fig:gal-river: a trip of d along a current w and back at the speed u in the water, and a trip of d
  across and back.
- The mean life of the muon at rest, 2.197 us (PDG), and the distance light covers in it, 659 m.
"""

import math

C = 299792458.0                   # m/s, exact
AU = 149597870700.0               # m, exact
YEAR = 3.156e7                    # s, the year of the text
TAU_MU = 2.197e-6                 # s, the mean life of the muon at rest

V_ORBIT = 2 * math.pi * AU / YEAR
assert round(V_ORBIT / 1e3, 1) == 29.8
assert round(29.8e3 / C * 1e4, 3) == 0.994          # the text divides the rounded 29.8 km/s
assert round(C * TAU_MU) == 659


def t_par(L: float, beta: float) -> float:
    """The round trip of light along the wind, in seconds, for an arm of L metres."""
    return 2 * L / C / (1 - beta ** 2)


def t_perp(L: float, beta: float) -> float:
    """The round trip of light across the wind, in seconds."""
    return 2 * L / C / math.sqrt(1 - beta ** 2)


def diff(beta: float) -> float:
    """t_par - t_perp in units of 2L/c, exact and without loss of digits at small beta."""
    b2 = beta ** 2
    return b2 / ((1 - b2) * (1 + math.sqrt(1 - b2)))


def boat_along(d: float, u: float, w: float) -> float:
    """A trip of d metres against a current w and back, at the speed u relative to the water."""
    return d / (u - w) + d / (u + w)


def boat_across(d: float, u: float, w: float) -> float:
    """A trip of d metres straight across a current w and back."""
    return 2 * d / math.sqrt(u ** 2 - w ** 2)


# the example ex:gal-ether-size: L = 11 m, beta = 1e-4, 550 nm
assert round(2 * 11 / C * 1e9, 1) == 73.4
assert round((t_par(11, 1e-4) - t_perp(11, 1e-4)) * 1e16, 2) == 3.67
assert round(550e-9 / C * 1e15, 2) == 1.83
assert round(diff(1e-4) * 2 * 11 / C / (550e-9 / C), 2) == 0.20
assert abs(diff(1e-4) / (1e-8 / 2) - 1) < 1e-7
assert abs(diff(0.3) - (1 / 0.91 - 1 / math.sqrt(0.91))) < 1e-12
# the boats: 133.3 s and 115.5 s, 100 s in still water
assert round(boat_along(100, 2, 1), 1) == 133.3 and round(boat_across(100, 2, 1), 1) == 115.5
assert boat_along(100, 2, 0) == 100.0
