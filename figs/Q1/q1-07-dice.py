"""Q1, Chapter 7, fig:dcy-dice. SIMULATED: one game with 1000 dice from a random generator with a fixed seed, not a
real throw. After each throw every die that shows a six is taken away. The curve is the expected number left,
1000 (5/6)^n, which halves every ln 2 / ln(6/5) = 3.80 throws; dotted lines mark 500, 250 and 125 on it."""

import math
import random

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("A plot of the number of dice left, from 0 to 1000, against the number of throws, from 0 to 30. Dots, labelled "
       "simulated game, start at 1000 and fall, at first steeply and then more slowly, to a few dice at 30 throws. A "
       "smooth curve labelled 1000 times five sixths to the power n passes through the dots. Dotted lines mark 500 "
       "left near 3.8 throws, 250 near 7.6 throws and 125 near 11.4 throws.")

N0, THROWS = 1000, 30
RNG = random.Random(1)
LEFT = [N0]
for _ in range(THROWS):
    LEFT.append(sum(1 for _ in range(LEFT[-1]) if RNG.randint(1, 6) != 6))
HALF = math.log(2) / math.log(6 / 5)
assert f"{HALF:.2f}" == "3.80" and 1 <= LEFT[-1] <= 12
assert all(abs(n - N0 * (5 / 6) ** k) < 4 * math.sqrt(N0 * (5 / 6) ** k) + 2 for k, n in enumerate(LEFT))


@figure("q1-07-dice", size=(FULL, 2.4), alt=ALT)
def dice(c):
    g = ph.Frame(c, (0, 30), (0, 1000), box=(0, 0, 7.0, 3.0))
    g.axes("n", r"\mathrm{dice\ left}", xticks=range(0, 31, 5), yticks=range(0, 1001, 250))
    g.curve(lambda n: N0 * (5 / 6) ** n, 0, 30, color="series2", label=r"1000\,(5/6)^n", at=0.3,
            pos="above right")
    for m in (1, 2, 3):
        x, y = m * HALF, N0 / 2 ** m
        c.segment(g(x, 0), g(x, y), color="muted", width=style.CTRL, dash="dotted")
        c.segment(g(0, y), g(x, y), color="muted", width=style.CTRL, dash="dotted")
    for n, k in enumerate(LEFT):
        g.point(n, k, color="series1", r=1.8)
    c.text(g(13, LEFT[13]) + (0.1, 0.15), "simulated game", pos="above right", color="series1")
