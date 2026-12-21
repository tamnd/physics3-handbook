"""E1, Chapter 4, fig:pot-fission. The electric energy of a uranium nucleus and of its two halves (est:pot-fission).

A nucleus of uranium 236 (Z = 92, A = 236, the uranium 235 that has taken a neutron) as a uniform ball of charge with
the radius R = r0 A^(1/3), r0 = 1.2 fm: R = 7.42 fm, and the electric energy 3k(Ze)^2/(5R) = 986 MeV, with
ke^2 = 1.440 MeV fm. Each half (Z = 46, A = 118) has R = 5.886 fm and 310.6 MeV. Two halves at the distance d between
their centres have 2 x 310.6 MeV + k(46e)^2/d: 880 MeV when they touch (d = 2R = 11.77 fm), 259 MeV above the
621 MeV that they have far apart. The drop from 986 MeV to 621 MeV is 365 MeV.
"""

from _e1_04 import E_CHARGE, K

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

KE2 = K * E_CHARGE**2 / E_CHARGE / 1e6 * 1e15      # ke^2 in MeV fm, 1.440
R0 = 1.2


def ball(z, a):
    r = R0 * a ** (1 / 3)
    return 0.6 * KE2 * z * z / r, r


U0, R_U = ball(92, 236)
U1, R_H = ball(46, 118)
D0 = 2 * R_H


def pair(d):
    return 2 * U1 + KE2 * 46 * 46 / d


assert round(KE2, 3) == 1.440 and round(R_U, 2) == 7.42 and round(R_H, 2) == 5.89
assert round(U0) == 986 and round(U1) == 311 and round(pair(D0)) == 880 and round(2 * U1) == 621
assert round(U0 - 2 * U1) == 365 and round(pair(D0) - 2 * U1) == 259
assert round(R_H, 3) == 5.886 and round(U1, 1) == 310.6 and round(D0, 2) == 11.77      # as printed in the text

ALT = ("A graph of electric energy in MeV against the distance d between the centres of the two halves of a split "
       "uranium nucleus, from 0 to 60 femtometres. A short level line at 986 MeV at the left is the whole nucleus. "
       "The curve of the two halves starts at 880 MeV where they touch, at 11.77 femtometres, and falls toward a "
       "dashed level at 621 MeV, their energy far apart. An arrow marks the 259 MeV that the repulsion gives to the "
       "two halves as they fly apart.")


@figure("e1-04-fission", size=(WIDE, 2.6), alt=ALT)
def fission(c):
    f = ph.Frame(c, (0, 60), (0, 1100), box=(0, 0, 4.4, 3.0))
    f.axes("d", "U", "fm", "MeV", xticks=[0, 10, 20, 30, 40, 50, 60], yticks=[0, 200, 400, 600, 800, 1000])
    c.path([f(0, U0), f(D0 - 2, U0)], color="ink", width=style.CURVE)
    c.label(f(0, U0), r"986\ \mathrm{MeV}", pos="above right", size="footnotesize")
    c.path([f(0, 2 * U1), f(60, 2 * U1)], color="muted", width=style.CTRL, dash="dashed")
    c.label(f(60, 2 * U1), r"621\ \mathrm{MeV}", pos="below left", size="footnotesize", color="mutedtext")
    f.curve(pair, D0, 60, color="accent")
    f.point(D0, pair(D0), color="accent")
    c.label(f(D0, pair(D0)), r"880\ \mathrm{MeV}", pos="above right", color="accent", size="footnotesize")
    c.path([f(D0, pair(D0)), f(D0, 2 * U1)], color="ink", width=style.VECTOR, arrow="<->")
    c.label(f(D0, (pair(D0) + 2 * U1) / 2), r"259\ \mathrm{MeV}", pos="left", size="footnotesize", halo=True)
