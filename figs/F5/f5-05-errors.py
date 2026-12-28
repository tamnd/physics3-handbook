"""F5, Chapter 5, fig:qdr-errors. The error of four rules for the integral of sin over [0, pi] against the values used.

From _f5_05, which repeats examples/F5/quad: trapezoid with n = 2, 4, ..., 256 panels (n + 1 values, hollow ink
dots), simpson with the same panels (ink dots), the diagonal T[i][i] of romberg for i = 0, ..., 6 (2^i + 1 values,
accent dots joined by a line) and gauss with n = 2, ..., 12 points (n values, hollow accent dots). Both axes are
base-10 logarithms. Errors below 1e-16 are left out.
"""

import math

from _f5_05 import gauss, romberg, simpson, trapezoid

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

PANELS = [2 ** k for k in range(1, 9)]
TRAP = [(n + 1, abs(trapezoid(math.sin, 0, math.pi, n) - 2)) for n in PANELS]
SIMP = [(n + 1, abs(simpson(math.sin, 0, math.pi, n) - 2)) for n in PANELS]
_R = romberg(math.sin, 0, math.pi, 7)
ROMB = [(2 ** i + 1, abs(_R[i][i] - 2)) for i in range(7)]
GAUSS = [(n, abs(gauss(math.sin, 0, math.pi, n) - 2)) for n in range(2, 13)]
assert f"{ROMB[3][1]:.2e}" == "5.55e-06" and f"{GAUSS[4][1]:.3e}" == "5.227e-10"


def lg(x):
    return math.log10(x)


def shown(pts):
    return [(lg(n), lg(e)) for n, e in pts if e >= 1e-16]


ALT = ("A graph of the size of the error, on a logarithmic scale from 10 to the -16 to 1, against the number of "
       "values, on a logarithmic scale from 1 to about 300. Hollow black dots, labelled trapezoid, fall along a "
       "straight line from about 0.4 at 3 values to about 3 times 10 to the -5 at 257. Black dots, labelled Simpson, "
       "fall along a steeper line from about 0.1 to about 3 times 10 to the -10. Accent dots joined by a line, "
       "labelled Romberg, bend down ever faster, from 2 at 2 values to about 10 to the -12 at 33 values and about 10 "
       "to the -15 at 65. Hollow accent dots, labelled Gauss, fall faster still, from about 0.06 at 2 values to about "
       "10 to the -15 at 8 values, and then lie near or below 10 to the -15.")


@figure("f5-05-errors", size=(WIDE, 2.6), aspect="auto", alt=ALT)
def errors(c):
    g = ph.Frame(c, (0, 2.6), (-16.5, 0.6), box=(0, 0, 3.0, 2.0))
    g.axes("N", "|\\text{error}|", "", "", xticks=[0, 1, 2], xticklabels=["1", "10", "10^{2}"],
           yticks=[-15, -10, -5, 0], yticklabels=["10^{-15}", "10^{-10}", "10^{-5}", "1"], grid=False, xat=-16.5)
    for x, y in shown(TRAP):
        g.point(x, y, r=1.8, hollow=True)
    for x, y in shown(SIMP):
        g.point(x, y, r=1.8)
    rom = shown(ROMB)
    g.curve(([p[0] for p in rom], [p[1] for p in rom]), color="accent", width=style.CTRL)
    for x, y in rom:
        g.point(x, y, r=1.8, color="accent")
    for x, y in shown(GAUSS):
        g.point(x, y, r=1.8, color="accent", hollow=True)
    c.text(g(*shown(TRAP)[-1]), "trapezoid", pos="above")
    c.text(g(*shown(SIMP)[-1]), "Simpson", pos="below")
    c.text(g(*rom[4]), "Romberg", pos="right", color="accent")
    c.text(g(*shown(GAUSS)[3]), "Gauss", pos="left", color="accent")
