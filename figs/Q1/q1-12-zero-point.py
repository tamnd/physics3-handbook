"""Q1, Chapter 12, fig:wpk-zero-point. The zero-point energy of a spring, in units of hbar omega, with
x0 = sqrt(hbar/(2 m omega)), eq:wpk-zero-point. (a) For a state of width s = Delta x/x0 the kinetic part is
1/(4 s^2) (dashed), the potential part s^2/4 (dotted) and their sum (solid) is least, 1/2, at s = 1 (dot).
(b) The potential energy u^2/4 against u = x/x0, the level 1/2 and the density of the Gaussian ground state,
exp(-u^2/2), drawn on the level with a height of 0.8 of its own. The program checks the minimum and the crossings
of the level at u = +-sqrt(2).
"""

import math

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("Two graphs. Graph a: energy in units of hbar omega, from 0 to 2, against the width delta x in units of x0, "
       "from 0 to 3. A dashed curve labelled kinetic falls from the top; a dotted curve labelled potential rises as a "
       "parabola; their sum, a solid curve, has a minimum of one half at delta x equal to x0, marked with a dot. "
       "Graph b: the energy in units of hbar omega, from 0 to 2, against the position in units of x0, from minus 3 "
       "to 3. A parabola is the potential energy of the spring. A horizontal line at one half crosses it at minus and "
       "plus 1.41, and a bell-shaped curve sits on that line, centred at 0.")


def kin(s):
    return 1 / (4 * s * s)


def pot(s):
    return s * s / 4


def tot(s):
    return kin(s) + pot(s)


SS = [0.2 + i * 2.8 / 28000 for i in range(28001)]
SMIN = min(SS, key=tot)
assert abs(SMIN - 1) < 1e-3 and abs(tot(SMIN) - 0.5) < 1e-6
assert abs(pot(math.sqrt(2)) - 0.5) < 1e-12 and round(math.sqrt(2), 2) == 1.41

BOX = (0, 0, 2.2, 1.9)


@figure("q1-12-zero-point", size=(FULL, 2.6), panels=2, share=False, alt=ALT)
def zero_point(a, b):
    g = ph.Frame(a, (0, 3), (0, 2), box=BOX)
    g.axes(r"\Delta x/x_0", r"E/\hbar\omega", xticks=(0, 1, 2, 3), yticks=(0, 0.5, 1, 1.5, 2), grid=False)
    g.curve(kin, 1 / math.sqrt(8), 3, color="ink", width=style.VECTOR, dash="dashed", n=300)
    g.curve(pot, 0, math.sqrt(8), color="ink", width=style.VECTOR, dash="dotted", n=300)
    lo = math.sqrt(4 - math.sqrt(15))
    hi = math.sqrt(4 + math.sqrt(15))
    g.curve(tot, lo, hi, color="accent", width=style.CURVE, n=400)
    a.point(g(1, 0.5), color="accent", r=2.0)
    a.text(g(2.45, kin(2.45)), "kinetic", pos="above", size="footnotesize", gap=3)
    a.text(g(2.2, pot(2.2)), "potential", pos="below right", size="footnotesize", gap=3)
    a.caption = "the energy against the width"
    h = ph.Frame(b, (-3, 3), (0, 2), box=BOX)
    h.axes(r"x/x_0", r"E/\hbar\omega", xticks=(-3, -2, -1, 0, 1, 2, 3), yticks=(0, 0.5, 1, 1.5, 2), grid=False,
           yat=-3)
    h.curve(lambda u: u * u / 4, -math.sqrt(8), math.sqrt(8), color="ink", width=style.VECTOR, n=300)
    h.curve(lambda u: 0.5, -3, 3, color="muted", width=style.VECTOR, n=2)
    h.curve(lambda u: 0.5 + 0.8 * math.exp(-u * u / 2), -3, 3, color="accent", width=style.CURVE, n=300)
    b.label(h(0.75, 0.5 + 0.8 * math.exp(-0.75 ** 2 / 2)), r"|\psi|^2", pos="above right", size="footnotesize",
            gap=2)
    b.caption = "the ground state"
