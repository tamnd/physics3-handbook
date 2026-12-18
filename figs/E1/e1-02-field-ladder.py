"""E1, Chapter 2, fig:efl-field-ladder. A ladder of field strengths on a log scale, from 1 to 10^22 N/C. Computed:
1 nC at 1 m (k x 1e-9 = 9.0 N/C), a proton at the Bohr radius (5.1e11 N/C), the surface of a uranium nucleus
(Z = 92, R = 1.2 A^(1/3) fm with A = 238, so R = 7.4 fm and E = 2.4e21 N/C). Measured: fair weather near the ground,
about 100 N/C [@feynman1964, Chapter 9], and the breakdown of dry air, about 3e6 N/C [@purcell2013]."""

import math

from _e1_02 import A0, E_CHARGE, K, Frame, pow10

from phb.figlib import FULL, figure

E_NC = K * 1e-9
E_H = K * E_CHARGE / A0**2
R_U = 1.2e-15 * 238 ** (1 / 3)
E_U = K * 92 * E_CHARGE / R_U**2
assert round(E_NC, 1) == 9.0 and abs(E_H - 5.14e11) < 0.01e11 and abs(E_U - 2.4e21) < 0.05e21

ITEMS = [(E_NC, "1 nC at 1 m", "above"), (100.0, "fair weather", "below"),
         (3e6, "air breaks down", "above"), (E_H, "hydrogen atom", "below"),
         (E_U, "uranium nucleus", "above")]

ALT = ("A horizontal scale of field strength in newtons per coulomb, from 1 to 10 to the 22nd, with each step a "
       "factor of 100. Marked on it from left to right: the field 1 m from a charge of 1 nC, about 9; the fair "
       "weather field near the ground, about 100; the field at which air breaks down, about 3 million; the field of "
       "the proton at the electron in a hydrogen atom, about 5 times 10 to the 11th; and the field at the surface of "
       "a uranium nucleus, about 2 times 10 to the 21st.")


@figure("e1-02-field-ladder", size=(FULL, 1.3), alt=ALT)
def ladder(c):
    c.view(-0.6, 12.2, -1.6, 1.3)
    f = Frame(c, (1, 1e22), (0, 1), (0, 0, 11.4, 1), logx=True)
    c.path([f(1, 0), (11.75, 0)], color="ink", width=0.5, arrow="->")
    c.label((11.75, 0), r"E\ (\mathrm{N/C})", pos="right", gap=2)
    for e, words, pos in ITEMS:
        p = f(e, 0)
        c.point(p, color="accent", r=2.2)
        y = 0.41 if pos == "above" else -0.88
        c.segment(p, (p[0], y), color="muted", width=0.4)
        c.text((p[0], y + (0.04 if pos == "above" else -0.04)), words, pos=pos, gap=1)
    # the tick labels come last, with a halo, so that a line to a label below the axis passes behind them
    for k in range(0, 23, 2):
        p = f(10.0**k, 0)
        c.tick(p, (0, 1))
        c.label(p, pow10(k), pos="below", gap=2.6, tick=True, halo=True)
    assert math.log10(E_U) < 22
