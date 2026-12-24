"""A1, Chapter 12, fig:bbg-helium-count. Counting the helium: 16 nucleons with n/p = 1/7, as when deuterium forms
(fig:bbg-np-ratio), are 2 neutrons and 14 protons. Each helium-4 nucleus holds 2 neutrons and 2 protons, so the
2 neutrons make one helium-4 and leave 12 free protons. The mass fraction of helium is then Y = 4/16 = 0.25, the
same as Y = 2 (n/p) / (1 + n/p) with n/p = 1/7. The program
checks the count.
"""

from fractions import Fraction

from phb.figlib import HALF, figure, style

N_N, N_P = 2, 14
RATIO = Fraction(N_N, N_P)
Y = Fraction(4 * (N_N // 2), N_N + N_P)
assert RATIO == Fraction(1, 7) and Y == Fraction(1, 4) and Y == 2 * RATIO / (1 + RATIO) and N_P - N_N == 12

S = 0.2
BEFORE = [(x * S - 1.5 * S, 1.5 * S - y * S) for y in range(4) for x in range(4)]
IS_N = [i in (5, 14) for i in range(16)]
HE = (1.3, 0.0)
CLUSTER = [(HE[0] + dx, HE[1] + dy) for dx in (-0.075, 0.075) for dy in (0.075, -0.075)]
FREE = [(1.7 + x * S, 1.5 * S - y * S) for y in range(4) for x in range(3)]
assert sum(IS_N) == N_N and len(BEFORE) == N_N + N_P and len(FREE) == N_P - N_N

ALT = ("Counting nucleons. Left: 16 dots in a square, 2 filled dots for neutrons and 14 open dots for protons, "
       "marked 2 n + 14 p. An arrow points right. Right: the 2 neutrons and 2 of the protons are drawn together "
       "inside a circle as one helium-4 nucleus, beside 12 open dots for the free protons, marked helium-4 + 12 p. "
       "Below: Y = 4/16 = 0.25.")

R = 3.0


def nucleon(c, p, neutron: bool):
    if neutron:
        c.point(p, color="accent", r=R)
    else:
        c.point(p, color="ink", r=R, hollow=True)


@figure("a1-12-helium-count", size=(HALF, 1.6), alt=ALT)
def helium_count(c):
    c.point((-0.4, 0.62), color="accent", r=R)
    c.text((-0.4, 0.62), "neutron", pos="right", gap=5)
    c.point((0.75, 0.62), color="ink", r=R, hollow=True)
    c.text((0.75, 0.62), "proton", pos="right", gap=5)
    for p, isn in zip(BEFORE, IS_N):
        nucleon(c, p, isn)
    c.arrow((0.5, 0), (0.95, 0), color="ink", width=style.VECTOR)
    c.circle(HE, 0.19, color="accent", width=style.CTRL)
    for i, p in enumerate(CLUSTER):
        nucleon(c, p, i in (0, 3))
    for p in FREE:
        nucleon(c, p, False)
    c.label((0, -0.42), r"2\,\mathrm{n} + 14\,\mathrm{p}", pos="below", gap=2)
    c.label((HE[0], -0.42), r"{}^{4}\mathrm{He}", pos="below", gap=2, color="accent")
    c.label((1.9, -0.42), r"+\,12\,\mathrm{p}", pos="below", gap=2)
    c.label((0.9, -0.74), r"Y = \tfrac{4}{16} = 0.25", pos="below", gap=2)
