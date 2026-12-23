"""T1, Chapter 10: the numbers and the drawings that several figures of the chapter share.

The room is at T0 = 293.15 K (20 °C) for the three boxes and the water, and at 298.15 K for the gas; the air has
p0 = 100 kPa. R = 8.314 J/(mol K), water has c = 4186 J/(kg K). Asserted: the numbers printed in the text for a mole of
gas from 10 bar to 1 bar and for the available work of a kilogram of water.
"""

import math

from phb.figlib import style, tint

R, C_WATER, ZERO = 8.314, 4186.0, 273.15
T_ROOM, T_GAS, P0 = 293.15, 298.15, 100.0          # K, K, kPa
SOFT, PALE, GREY = tint("accent", 0.6), tint("accent", 0.85), tint("muted", 0.75)

RT = R * T_GAS                                     # J/mol
V_BAR = RT / P0                                    # L, one mole at 1 bar
W_GAS, W_PUSH = RT * math.log(10) / 1000, P0 * (V_BAR - V_BAR / 10) / 1000
assert round(RT) == 2479 and round(V_BAR, 1) == 24.8
assert round(W_GAS, 2) == 5.71 and round(W_PUSH, 2) == 2.23 and round(W_GAS - W_PUSH, 2) == 3.48


def available(t):
    """The available work (kJ) of a kilogram of water at t degrees Celsius, in a room at 20 °C."""
    T = t + ZERO
    return C_WATER * (T - T_ROOM - T_ROOM * math.log(T / T_ROOM)) / 1000


assert [round(available(t), 2) for t in (0, 20, 40)] == [2.99, 0.0, 2.73]
assert round(available(80), 1) == 22.7 and round(available(100), 1) == 38.8


def rect(c, x0, y0, x1, y1, fill=None, color="ink", width=style.CTRL):
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=fill, color=color, width=width)


def band(c, p, q, w, fill, head=0.12, color=None):
    """A flat arrow of width w from p to q, across or upright; its width is an amount of energy."""
    (x0, y0), (x1, y1) = p, q
    n = math.hypot(x1 - x0, y1 - y0)
    u, v = ((x1 - x0) / n, (y1 - y0) / n), (-(y1 - y0) / n, (x1 - x0) / n)

    def at(s, t):
        return (x0 + s * u[0] + t * v[0], y0 + s * u[1] + t * v[1])

    h, wide = w / 2, w / 2 + 0.05
    c.polygon([at(0, -h), at(n - head, -h), at(n - head, -wide), at(n, 0), at(n - head, wide), at(n - head, h),
               at(0, h)], fill=fill, color=color, width=style.CTRL)
