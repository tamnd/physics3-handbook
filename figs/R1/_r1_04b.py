"""R1, Chapter 4: the numbers of the figures on velocities, rapidity and Fizeau's water.

- Velocity addition (eq:lrt-add): 0.6c on 0.6c makes 0.882c (ex:lrt-probe). A probe sent at 0.6c at a right angle
  from a rocket at 0.6c has u_x = 0.6c and u_y = 0.6c/1.25 = 0.48c, so 0.768c at 38.7 degrees (ex:lrt-sideways-probe);
  the Galilean rule gives 0.849c at 45 degrees.
- Rapidity (eq:lrt-rapidity): 0.549 at 0.5c, 1.472 at 0.9c, 2.647 at 0.99c. Three boosts of 0.5c make
  tanh(1.648) = 26/28 = 0.9286 (ex:lrt-three-boosts).
- The rocket (eq:lrt-rocket, ex:lrt-rocket-year): g = 9.81 m/s^2, c/g = 0.9684 year, so g tau/c = 1.0326 per year of
  the crew. After one year beta = 0.775, t = 1.187 years and x = 0.564 light year; after two years t = 3.76 years and
  x = 2.91 light years. The asymptote is the ray of light ct = x + 0.968 light year.
- Fizeau's water (eq:lrt-drag, eq:lrt-fizeau-shift; the numbers of data/R1/fizeau-1851): tubes of 1.487 m, water at
  7.059 m/s, the double shift 0.46 fringe observed against 0, 0.40 and 0.92 predicted; the bar of the last printed
  digit runs from 0.45 to 0.47.
"""

import math

from _r1_02 import C

YEAR = 3.1558e7                   # s, the year of the crew (ex:lrt-rocket-year)
G_ROCKET = 9.81                   # m/s^2


def add(u: float, v: float) -> float:
    """The sum of two speeds along one line, in units of c (eq:lrt-add)."""
    return (u + v) / (1 + u * v)


def rapidity(beta: float) -> float:
    """The rapidity of a boost at beta c (eq:lrt-rapidity)."""
    return 0.5 * math.log((1 + beta) / (1 - beta))


# velocity addition
assert round(add(0.6, 0.6), 3) == 0.882
UX, UY = 0.6, 0.6 / 1.25          # the sideways probe for the Earth, in units of c
SPEED = math.hypot(UX, UY)
ANGLE = math.degrees(math.atan2(UY, UX))
assert round(UY, 2) == 0.48 and round(SPEED, 3) == 0.768 and round(ANGLE, 1) == 38.7
assert round(math.hypot(0.6, 0.6), 3) == 0.849

# rapidity
assert [round(rapidity(b), 3) for b in (0.5, 0.9, 0.99, 0.999)] == [0.549, 1.472, 2.647, 3.8]
PHI_HALF = rapidity(0.5)
assert round(math.tanh(3 * PHI_HALF), 4) == round(26 / 28, 4) == 0.9286

# the rocket, in years and light years, with c = 2.998e8 m/s as in ex:lrt-rocket-year
C_TEXT = 2.998e8
CG = C_TEXT / G_ROCKET / YEAR     # c/g in years, and c^2/g in light years
K_ROCKET = 1 / CG                 # g tau / c for one year of the crew


def rocket_t(tau: float) -> float:
    """The time on the Earth, in years, after tau years of the crew (eq:lrt-rocket)."""
    return CG * math.sinh(K_ROCKET * tau)


def rocket_x(tau: float) -> float:
    """The distance from the Earth, in light years, after tau years of the crew (eq:lrt-rocket)."""
    return CG * (math.cosh(K_ROCKET * tau) - 1)


assert abs(C_TEXT - C) < 2e5 and round(CG, 4) == 0.9684 and round(K_ROCKET, 4) == 1.0326
assert round(math.tanh(K_ROCKET), 3) == 0.775 and round(rocket_t(1), 3) == 1.187 and round(rocket_x(1), 3) == 0.564
assert round(rocket_t(2), 2) == 3.76 and round(rocket_x(2), 2) == 2.91

# Fizeau
L_TUBE = 1.487                    # m
W_FIZEAU = 7.059                  # m/s
SHIFTS = {"rest": 0.0, "fresnel": 0.40, "observed": 0.46, "full": 0.92}
BAR = (2 * 0.225, 2 * 0.235)
assert round(2 * 0.23, 2) == SHIFTS["observed"] and [round(b, 2) for b in BAR] == [0.45, 0.47]
assert round(SHIFTS["observed"] / SHIFTS["full"], 2) == 0.50 and round(0.40 / 0.92, 3) == 0.435
