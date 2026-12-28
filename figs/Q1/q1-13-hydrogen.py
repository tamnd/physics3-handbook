"""Q1, Chapter 13, fig:sch-hydrogen. (a) The probability per unit distance of the lowest state of hydrogen,
eq:sch-h-radial, P(r) a0 = 4 u^2 exp(-2u) with u = r/a0; it peaks at u = 1, the Bohr radius (dashed), and the shaded
area from 0 to 1 is 1 - 5 exp(-2) = 0.323. (b) The levels -13.606 eV/n^2 for n = 1 to 5 with the number n^2 of
states that share each level when the spin is left out. The program checks the peak, the area and the levels.
"""

import math

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("Two graphs. Graph a: the probability per unit distance against r in units of a0, from 0 to 6. A solid curve "
       "starts at zero, rises to a peak at r equal to 1 and falls slowly towards zero. A dashed vertical line at 1 is "
       "labelled Bohr orbit, and the area under the curve from 0 to 1 is shaded. Graph b: horizontal lines at minus "
       "13.6, minus 3.4, minus 1.5, minus 0.85 and minus 0.54 electronvolts, labelled n equals 1 to 5, on an energy "
       "axis from minus 14 to 0. Beside each line is the number of states, 1, 4, 9, 16 and 25.")

RY = 13.606


def P(u):
    return 4 * u * u * math.exp(-2 * u)


US = [i / 1000 for i in range(6001)]
assert max(US, key=P) == 1.0
AREA = sum((P(a) + P(b)) / 2 * (b - a) for a, b in zip(US[:1001], US[1:1001]))
assert abs(AREA - (1 - 5 * math.exp(-2))) < 1e-6 and round(100 * AREA) == 32
LEV = [-RY / n ** 2 for n in range(1, 6)]
assert [f"{e:.2f}" for e in LEV] == ["-13.61", "-3.40", "-1.51", "-0.85", "-0.54"]


@figure("q1-13-hydrogen", size=(FULL, 2.3), panels=2, share=False, alt=ALT)
def hydrogen(a, b):
    g = ph.Frame(a, (0, 6), (0, 0.62), box=(0, 0, 2.2, 1.7))
    a.path([g(u, P(u)) for u in US[:1001:10]] + [g(1, 0), g(0, 0)], color=None, closed=True, fill="light")
    g.axes("r/a_0", r"P\,a_0", "", "", xticks=(0, 1, 2, 3, 4, 5, 6), yticks=(0, 0.2, 0.4, 0.6), grid=False)
    a.path([g(1, 0), g(1, 0.6)], color="ink", width=style.VECTOR, dash="dashed")
    g.curve(P, 0, 6, color="accent", width=style.CURVE, n=300)
    a.text(g(1, 0.6), "Bohr orbit", pos="right", size="footnotesize")
    a.caption = "the lowest state"
    h = ph.Frame(b, (0, 1), (-14, 0), box=(0, 0, 2.2, 1.7))
    b.arrow(h(0, -14.4), h(0, 0) + (0, 0.25), color="ink", width=style.AXIS)
    b.label(h(0, 0) + (0, 0.25), r"E\;(\mathrm{eV})", pos="right", gap=4)
    for t in (-14, -12, -10, -8, -6, -4, -2, 0):
        b.tick(h(0, t), (1, 0))
        b.label(h(0, t), str(t), pos="left", size="footnotesize", gap=2.6, tick=True)
    ylab = (-13.6, -3.7, -2.4, -1.1, 0.2)                     # the labels, spread so that they do not touch
    for n, e, y in zip(range(1, 6), LEV, ylab):
        b.path([h(0.08, e), h(0.62, e)], color="accent", width=style.CURVE)
        b.path([h(0.62, e), h(0.72, y)], color="muted", width=style.CONSTR)
        b.label(h(0.72, y), rf"n = {n}", pos="right", size="footnotesize", gap=2)
        b.label(h(1.25, y), rf"{n * n}", pos="right", size="footnotesize", gap=2)
    b.text(h(1.25, 1.6), "states", pos="right", size="footnotesize")
    b.caption = "the levels"
