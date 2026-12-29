"""E4, Chapter 2, fig:mpl-hydrogen. The two lowest states of hydrogen, with the contact term of a loop and of charges.

The gap of eq:mpl-hyperfine, Delta E = 8 mu0 mu_e mu_p / (3 pi a0^3), with mu_e = 9.2848e-24 J/T,
mu_p = 1.4106e-26 J/T and a0 of CODATA 2022, is 9.43e-25 J = 5.88 ueV, h x 1422.8 MHz, and 1420.5 MHz with the
cloud shrunk by the reduced mass (lambda = 21.1 cm); the measured line is 1420.405751766 MHz.
(a) The measured case. Two spins of one half with the energy A s_e . s_p have the state with the spins the same way
(F = 1) at +A/4 and the state with them opposite (F = 0) at -3A/4, with A = h x 1420.4 MHz.
(b) A proton of magnetic charges: the contact term -1/3 in place of 2/3 turns A into -A/2, so the state with the
spins opposite is at +3A/8 and the one with them the same way at -A/8: the order turns round and the gap is half,
h x 711 MHz (half of the computed 1422.8 MHz, as in ex:mpl-hydrogen).
Both panels share one energy scale, 1 unit = h x 700 MHz. Each state carries its two spins (e, p) as arrows.
Asserted: 5.88 ueV, 1422.8 MHz, 1420.5 MHz with the reduced mass, 21.1 cm, and the half gap 711 MHz.
"""

import math

from phb.figlib import figure, style

MU0, H, C, EV = 1.25663706127e-6, 6.62607015e-34, 299792458.0, 1.602176634e-19
MU_E, MU_P, A0, MP_ME = 9.2848e-24, 1.4106e-26, 5.29177210544e-11, 1836.15267343
DE = 8 * MU0 * MU_E * MU_P / (3 * math.pi * A0 ** 3)
assert abs(DE / EV * 1e6 - 5.88) < 0.005
assert abs(DE / H / 1e6 - 1422.8) < 0.05
NU = DE / H / (1 + 1 / MP_ME) ** 3
assert abs(NU / 1e6 - 1420.5) < 0.05 and abs(C / NU - 0.211) < 0.0005
assert round(DE / H / 2e6) == 711
A = 1420.405751766
UNIT = 700.0
LEVELS = {"a": {"same": A / 4, "opp": -3 * A / 4}, "b": {"same": -A / 8, "opp": 3 * A / 8}}
assert LEVELS["a"]["same"] > LEVELS["a"]["opp"] and LEVELS["b"]["same"] < LEVELS["b"]["opp"]
assert abs((LEVELS["b"]["opp"] - LEVELS["b"]["same"]) * 2 - (LEVELS["a"]["same"] - LEVELS["a"]["opp"])) < 1e-9

ALT = ("Two energy diagrams side by side on one scale, each with two horizontal levels. Next to each level stand two "
       "small arrows, the spins of the electron and the proton: both up, or one up and one down. (a) The level "
       "with the spins the same way lies above the level with them opposite; an accent double arrow between them "
       "is marked h times 1420 MHz. (b) The order is turned round: the level with the spins opposite lies above, "
       "and the gap, marked h times 711 MHz, is half as large.")


def spins(c, y, same, labels=False):
    for x, up in ((1.75, True), (2.05, same)):
        y0, y1 = (y + 0.07, y + 0.4) if up else (y + 0.4, y + 0.07)
        c.arrow((x, y0), (x, y1), color="ink", width=style.CURVE)
    if labels:
        c.label((1.75, y + 0.4), "\\mathrm{e}", pos="above", size="footnotesize")
        c.label((2.05, y + 0.4), "\\mathrm{p}", pos="above", size="footnotesize")


def panel(c, lv, color, text):
    hi, lo = max(lv.values()) / UNIT, min(lv.values()) / UNIT
    for key, e in lv.items():
        y = e / UNIT
        c.segment((0.0, y), (1.5, y), color="ink", width=style.CURVE)
        spins(c, y, key == "same", labels=(y == hi))
    c.segment((0.75, lo + 0.03), (0.75, hi - 0.03), color=color, width=style.VECTOR, arrow="<->")
    c.label((0.75, (hi + lo) / 2), text, pos="left", color=color, size="footnotesize", halo=True)


@figure("e4-02-hydrogen", size=(4.2, 2.0), panels=2, alt=ALT)
def hydrogen(a, b):
    for c in (a, b):
        c.view(-1.1, 2.3, -1.65, 1.3)
    panel(a, LEVELS["a"], "accent", "h \\times 1420\\ \\mathrm{MHz}")
    a.caption = "current loop"
    panel(b, LEVELS["b"], "ink", "h \\times 711\\ \\mathrm{MHz}")
    b.caption = "magnetic charges"
