"""T1, Chapter 8, fig:ent-film. Four frames of the glass of fig:ent-opening, stirred all the time.

25 g of ice in 200 g of water at 20 °C. When the share x of the ice has melted, all the water is at T with
0.200 c (20 - T) = x 0.025 (L + c T). The entropy gained so far is the melting x 0.025 L/273.15, plus the warming of the
new water, minus the loss of the first water. Asserted: 20.0, 16.0, 12.3 and 8.9 °C, and 0, 0.70, 1.24 and 1.65 J/K.
"""

import math

from _t1_08 import C_WATER, L_ICE, ZERO, rect

from phb.figlib import FULL, figure, style, tint

ALT = ("Four frames of a film, side by side, each with a glass of water. In the first a whole ice cube floats in water at "
       "20.0 degrees Celsius. In the second the cube is smaller and the water is at 16.0 degrees, in the third smaller "
       "still at 12.3 degrees, and in the last it has gone and the water is at 8.9 degrees. Under the frames stands "
       "the entropy gained: 0, 0.70, 1.24 and 1.65 joules per kelvin. An arrow below runs from left to right.")

MI, MW = 0.025, 0.200


def state(x):
    m = x * MI
    t = (MW * C_WATER * 20 - m * L_ICE) / (C_WATER * (MW + m))
    k = t + ZERO
    return t, m * L_ICE / ZERO + m * C_WATER * math.log(k / ZERO) + MW * C_WATER * math.log(k / (20 + ZERO))


FRAMES = [state(x) for x in (0, 1 / 3, 2 / 3, 1)]
assert [round(t, 1) for t, _ in FRAMES] == [20.0, 16.0, 12.3, 8.9]
assert [round(s, 2) for _, s in FRAMES] == [0, 0.70, 1.24, 1.65]
TEMPS = ("20.0", "16.0", "12.3", "8.9")
GAINS = ("0", "+0.70", "+1.24", "+1.65")


@figure("t1-08-film", size=(FULL, 1.95), alt=ALT)
def film(c):
    for i, (temp, gain) in enumerate(zip(TEMPS, GAINS)):
        x = 1.27 * i
        rect(c, x - 0.56, 0.0, x + 0.56, 1.2, "white", width=style.CTRL)
        w = 0.33
        c.polygon([(x - w, 0.12), (x + w, 0.12), (x + w, 0.82), (x - w, 0.82)], fill=tint("muted", 0.85), color=None)
        c.path([(x - w, 0.82), (x + w, 0.82)], color="ink", width=style.CONSTR)
        if i < 3:
            s = 0.29 * (1 - i / 3) ** (1 / 3)
            rect(c, x - s / 2, 0.86 - s, x + s / 2, 0.86, "white", width=style.CTRL)
        c.path([(x - w, 1.05), (x - w, 0.12), (x + w, 0.12), (x + w, 1.05)], color="ink", width=style.CURVE)
        c.label((x, 0.3), rf"{temp}\,^\circ\mathrm{{C}}", pos="center", size="footnotesize")
        c.label((x, -0.03), rf"{gain}\,\mathrm{{J/K}}", pos="below", size="small", gap=2, color="accent")
    c.arrow((-0.56, -0.36), (1.27 * 3 + 0.56, -0.36), color="ink", width=style.VECTOR)
    c.text((1.27 * 1.5, -0.36), "time", pos="below", gap=3, size="small")
