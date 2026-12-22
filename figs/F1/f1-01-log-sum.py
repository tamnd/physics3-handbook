"""F1, Chapter 1, fig:fer-log-sum. The four guesses of the tuners as bars on the log scale, and the two ranges of the
answer: the worst case and the root of the sum of the squares of the spreads.

Each bar runs from ln a to ln b, with a dot at the geometric mean. The answer is ln N = ln P + ln h + ln q + ln t - ln k;
its half-widths are the sum of the spreads (worst case, factor 6.0) and their root sum of squares (factor 2.64).
"""

import math

from phb.figlib import FULL, figure, style, tint

from _f1_01 import N_TUNERS, S_N, S_TUNERS, TUNER_FACTORS

X0, KX, ROW = 1.75, 0.31, 0.3          # the place of ln = 0, inches per unit of ln, the step between the rows
LO, HI = -4, 8
WORST = sum(S_TUNERS)
assert abs(math.exp(WORST) - 6.0) < 0.05 and abs(math.exp(S_N) - 2.64) < 0.005

ALT = ("A horizontal axis of the natural logarithm from -4 to 8, with five rows of bars above it. The first four rows "
       "are the guesses h, homes per person; q, pianos per home; t, tunings of a piano; and k, tunings of a "
       "tuner. Each bar runs from the logarithm of the lower bound to that of the upper bound with a dot at "
       "the geometric mean: h near -0.9, q near -2.9, t near -0.7 and k near 6.6. The bottom row is the answer N, "
       "with a dot at the logarithm of 157, 5.06. Around it a light bar marks the worst case, factor 6.0, and a "
       "darker, shorter bar marks the root of the sum of the squares; the labels read worst case 6.0 and f_N = 2.64.")


def x(v):
    return X0 + KX * v


@figure("f1-01-log-sum", size=(FULL, 2.3), alt=ALT)
def log_sum(c):
    names = ["$h$, homes per person", "$q$, pianos per home", "$t$, tunings of a piano", "$k$, tunings of a tuner"]
    n = len(names)
    for i, ((_, _, a, b), name) in enumerate(zip(TUNER_FACTORS, names)):
        y = (n - i) * ROW + 0.25
        c.text((x(LO) - 0.1, y), name, pos="left")
        c.path([(x(math.log(a)), y), (x(math.log(b)), y)], color="accent", width=4.5)
        c.point((x(0.5 * math.log(a * b)), y), color="ink", r=1.8)
    y = 0.25
    m = math.log(N_TUNERS)
    c.text((x(LO) - 0.1, y), "$N$, the answer", pos="left")
    c.path([(x(m - WORST), y), (x(m + WORST), y)], color=tint("accent", 0.7), width=6)
    c.path([(x(m - S_N), y), (x(m + S_N), y)], color="accent", width=6)
    c.point((x(m), y), color="ink", r=1.8)
    c.text((x(m - WORST) - 0.06, y), "worst case 6.0", pos="left")
    c.label((x(m + S_N), y + 0.04), "f_N = 2.64", pos="above", gap=3)
    # the axis
    c.path([(x(LO), 0), (x(HI) + 0.15, 0)], color="ink", width=style.AXIS, arrow="->")
    for v in range(LO, HI + 1, 2):
        c.tick((x(v), 0), (0, 1), length=4)
        c.label((x(v), 0), str(v), pos="below", gap=3)
        c.path([(x(v), 0.08), (x(v), (n + 0.5) * ROW + 0.25)], color="light", width=style.GRID, layer=0)
    c.text(((x(LO) + x(HI)) / 2, -0.33), "natural logarithm of the value", pos="center")
