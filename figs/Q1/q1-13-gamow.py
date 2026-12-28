"""Q1, Chapter 13, fig:sch-gamow. Gamow's picture of the alpha decay of polonium. Inside R = 1.2 fm (204^(1/3) +
4^(1/3)) = 9.0 fm the alpha particle sits in a flat well (its depth, -8 MeV, is only drawn, not used); outside, the
Coulomb energy U = 2 Z_d e^2/(4 pi eps0 r) with Z_d = 82 and e^2/(4 pi eps0) = 1.440 MeV fm. The energies of the
alpha particles are the Q values from the mass excesses of AME2020 (keV), 8.954 MeV for 212Po and 5.216 MeV for
208Po; each line runs from R to b = 2 Z_d e^2/(4 pi eps0 E). The program checks R = 9.0 fm, the top of the wall
near 26 MeV, and b = 26.4 fm and 45.3 fm.
"""

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

ALT = ("A graph of the potential energy in megaelectronvolts, from minus 10 to 30, against the distance r in "
       "femtometres, from 0 to 50. Inside 9 femtometres the energy is a flat well below zero. At 9 femtometres it "
       "jumps up to 26 and then falls as a curve towards zero. Two horizontal lines mark the energies 8.95 and 5.22 "
       "megaelectronvolts. Each runs from the inner edge of the curve, at 9 femtometres, to the point where it meets "
       "the curve again, at 26 and at 45 femtometres, and these stretches are drawn thick.")

E2 = 1.43996448                                    # e^2/(4 pi eps0) in MeV fm
ZD = 82
DM = {(2, 4): 2424.91587, (82, 204): -25109.815, (82, 208): -21748.519, (84, 208): -17469.207,
      (84, 212): -10369.408}                       # mass excesses in keV
Q212 = (DM[(84, 212)] - DM[(82, 208)] - DM[(2, 4)]) / 1000
Q208 = (DM[(84, 208)] - DM[(82, 204)] - DM[(2, 4)]) / 1000
R = 1.2 * (204 ** (1 / 3) + 4 ** (1 / 3))
TOP = 2 * ZD * E2 / R
B212, B208 = 2 * ZD * E2 / Q212, 2 * ZD * E2 / Q208
assert f"{R:.1f}" == "9.0" and round(TOP) == 26 and f"{Q212:.2f}" == "8.95" and f"{Q208:.2f}" == "5.22"
assert f"{B212:.1f}" == "26.4" and f"{B208:.1f}" == "45.3"


def coul(r):
    return 2 * ZD * E2 / r


@figure("q1-13-gamow", size=(WIDE, 2.8), alt=ALT)
def gamow(c):
    g = ph.Frame(c, (0, 50), (-10, 30), box=(0, 0, 3.0, 2.3))
    g.axes("r", "U", "fm", "MeV", xticks=(10, 20, 30, 40, 50), yticks=(-10, 0, 10, 20, 30), grid=False, xat=-10)
    c.path([g(0, 0), g(50, 0)], color="muted", width=style.CTRL)
    c.path([g(0, -8), g(R, -8), g(R, TOP)], color="ink", width=style.VECTOR)
    g.curve(coul, R, 50, color="ink", width=style.VECTOR, n=300)
    for q, b, lab in ((Q212, B212, r"^{212}\mathrm{Po}"), (Q208, B208, r"^{208}\mathrm{Po}")):
        c.path([g(R, q), g(b, q)], color="accent", width=2.4)
        c.label(g((R + b) / 2, q), lab, pos="below", size="footnotesize", gap=3)
    c.label(g(R, -4), "R", pos="right", size="footnotesize", gap=2)
