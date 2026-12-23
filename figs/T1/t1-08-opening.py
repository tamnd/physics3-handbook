"""T1, Chapter 8, fig:ent-opening. An ice cube in a glass of water: equal heats, unequal quotients of heat and temperature.

25 g of ice at 0 °C melts in 200 g of water at 20 °C with no heat lost. The end is at T_f with
m_i L + m_i c T_f = m_w c (20 - T_f), so T_f = 8.92 °C. The heat is 9.28 kJ on both sides. The ice gains
m_i L/273.15 + m_i c ln(T_f/273.15) = 33.9 J/K, and the water loses m_w c ln(293.15/T_f) = 32.3 J/K; the difference is
1.6 J/K. Asserted: all of these. The bars of a pair are drawn to one scale.
"""

import math

from _t1_08 import C_WATER, L_ICE, PALE, SOFT, ZERO, rect

from phb.figlib import FULL, figure, style, tint

MI, MW, T0 = 0.025, 0.200, 20.0
TF = (MW * C_WATER * T0 - MI * L_ICE) / ((MI + MW) * C_WATER)
Q = MW * C_WATER * (T0 - TF)
UP = MI * L_ICE / ZERO + MI * C_WATER * math.log((TF + ZERO) / ZERO)
DOWN = MW * C_WATER * math.log((T0 + ZERO) / (TF + ZERO))
assert round(TF, 1) == 8.9 and round(Q / 1000, 2) == 9.28 and round(MI * L_ICE + MI * C_WATER * TF, 1) == round(Q, 1)
assert round(UP, 1) == 33.9 and round(DOWN, 1) == 32.3 and round(UP - DOWN, 1) == 1.6

ALT = ("On the left two drawings of a glass. In the first a small ice cube at 0 degrees Celsius floats in water at 20 "
       "degrees. In the second the cube has gone and the water is at 8.9 degrees. On the right two pairs of bars. "
       "The first pair shows the heat: 9.28 kilojoules out of the water and 9.28 kilojoules into the ice, bars of "
       "the same length. The second pair shows the heat divided by the temperature: the water loses 32.3 joules per "
       "kelvin and the ice gains 33.9, a slightly longer bar. The excess of 1.6 is marked in a strong colour.")

LEN = 1.45


Y = 0.32                           # the height of the bottom of the glasses


def glass(c, x, ice):
    w, h = 0.36, Y + 0.95
    fill = tint("muted", 0.85)
    c.polygon([(x - w, Y), (x + w, Y), (x + w, Y + 0.74), (x - w, Y + 0.74)], fill=fill, color=None)
    c.path([(x - w, Y + 0.74), (x + w, Y + 0.74)], color="ink", width=style.CONSTR)
    if ice:
        rect(c, x - 0.15, Y + 0.51, x + 0.13, Y + 0.79, "white", width=style.CTRL)
    c.path([(x - w, h), (x - w, Y), (x + w, Y), (x + w, h)], color="ink", width=style.CURVE)


@figure("t1-08-opening", size=(FULL, 1.9), alt=ALT)
def opening(c):
    glass(c, 0.0, True)
    c.label((0.0, Y + 0.25), r"20\,^\circ\mathrm{C}", pos="center", size="footnotesize")
    c.label((0.0, Y + 0.8), r"0\,^\circ\mathrm{C}", pos="above", size="footnotesize", gap=2)
    c.arrow((0.47, Y + 0.45), (0.77, Y + 0.45), color="ink", width=style.VECTOR)
    glass(c, 1.24, False)
    c.label((1.24, Y + 0.35), r"8.9\,^\circ\mathrm{C}", pos="center", size="footnotesize")
    x = 2.75
    rows = [(1.32, "out of the water", 1.0, r"9.28\,\mathrm{kJ}", 0), (1.07, "into the ice", 1.0, r"9.28\,\mathrm{kJ}", 0),
            (0.35, "lost by the water", DOWN / UP, r"32.3\,\mathrm{J/K}", 0),
            (0.10, "gained by the ice", 1.0, r"33.9\,\mathrm{J/K}", 1)]
    for y, name, s, text, extra in rows:
        rect(c, x, y, x + LEN * s, y + 0.2, PALE if "water" in name else SOFT)
        if extra:
            rect(c, x + LEN * DOWN / UP, y, x + LEN, y + 0.2, "accent")
        c.text((x, y + 0.1), name, pos="left", gap=3, size="footnotesize")
        c.label((x + LEN * s, y + 0.1), text, pos="right", gap=3, size="footnotesize")
    c.text((x, 1.66), "heat", pos="right", gap=0)
    c.text((x, 0.69), "heat over temperature", pos="right", gap=0)
