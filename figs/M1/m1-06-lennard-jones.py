"""M1, Chapter 6, fig:lennard-jones. (a) The Lennard-Jones potential U = 4 eps ((sigma/r)^12 - (sigma/r)^6) in units
of eps against r/sigma, with its minimum -eps at r0 = 2^(1/6) sigma and the parabola -eps + 1/2 U''(r0) (r - r0)^2,
U''(r0) = 72 eps / (2^(1/3) sigma^2) = 57.1 eps/sigma^2. (b) The force F_r = -dU/dr = 24 eps/sigma (2 (sigma/r)^13 -
(sigma/r)^7) in units of eps/sigma."""

from _m1_06 import Frame

from phb.figlib import FULL, figure, style


def U(r):
    return 4 * (r ** -12 - r ** -6)


def F(r):
    return 24 * (2 * r ** -13 - r ** -7)


R0 = 2 ** (1 / 6)
K = 72 / 2 ** (1 / 3)
assert abs(U(R0) + 1) < 1e-12 and abs(F(R0)) < 1e-12 and abs(K - 57.15) < 0.01
h = 1e-4
assert abs((U(R0 + h) - 2 * U(R0) + U(R0 - h)) / h ** 2 - K) < 1e-3

ALT = ("Two graphs side by side. (a) The potential energy of two argon atoms in units of epsilon against their "
       "distance in units of sigma, from 0.9 to 2.6. The curve falls steeply from high values near r = 1, has a "
       "minimum of -1 at r0 = 1.12, and rises slowly toward zero at large r. A dashed parabola fits the bottom of the "
       "well. (b) The force in units of epsilon over sigma: large and positive at small r, zero at r0, a negative "
       "dip of about -2.4 near r = 1.24, and then back toward zero.")


@figure("m1-06-lennard-jones", size=(FULL, 2.5), alt=ALT)
def lj(c):
    rs = [0.9 + 1.7 * i / 500 for i in range(501)]
    a = Frame(c, (0.8, 2.6), (-1.3, 1.6), (0, 0, 4.2, 3.6))
    a.axes(xlabel=r"r/\sigma", ylabel=r"U/\varepsilon", xticks=(1, 1.5, 2, 2.5), yticks=(-1, 1), xat=0.0, yat=0.8)
    c.curve([a(r, U(r)) for r in rs if U(r) <= 1.6], color="accent")
    c.curve([a(r, -1 + 0.5 * K * (r - R0) ** 2) for r in rs if -1 + 0.5 * K * (r - R0) ** 2 <= 1.0], color="muted",
            dash="dashed")
    c.helper(a(R0, -1), a(R0, 0))
    c.point(a(R0, -1), label="r_0", pos="below right")
    c.text((-1.0, 3.9), "(a)", pos="right")
    b = Frame(c, (0.8, 2.6), (-3.0, 6.0), (5.4, 0, 9.6, 3.6))
    b.axes(xlabel=r"r/\sigma", ylabel=r"F_r\,\sigma/\varepsilon", xticks=(1, 1.5, 2, 2.5), yticks=(-2, 2, 4),
           xat=0.0, yat=0.8)
    c.curve([b(r, F(r)) for r in rs if F(r) <= 6.0], color="accent")
    c.point(b(R0, 0), hollow=True)
    c.text((4.4, 3.9), "(b)", pos="right")
