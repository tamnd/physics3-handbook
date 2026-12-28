"""B2, Chapter 2, fig:ebl-ex-step, the exercises (exr:ebl-step-read). The warming of a model planet after its absorbed
sunlight rises by Delta F = 2.0 W/m^2 at t = 0, by eq:ebl-relax, with lambda_c = 1.6 W/(m^2 K) and a mixed layer of
70 m of water, c_a = 4.18e6 x 70 = 2.926e8 J/(m^2 K). The end is Delta F/lambda_c = 1.25 K and tau = c_a/lambda_c =
1.83e8 s = 5.8 yr. The figure gives neither number: the reader reads them from the curve on the fine grid."""

import math

from phb.figlib import figure  # noqa: E402
from phb.figlib import physics as ph  # noqa: E402

YEAR = 3.156e7
DF, LAM, CA = 2.0, 1.6, 4.18e6 * 70
END = DF / LAM
TAU = CA / LAM / YEAR
assert END == 1.25 and round(TAU, 1) == 5.8 and round(CA / 1e8, 2) == 2.93
assert round(LAM * TAU * YEAR / 1e8, 1) == 2.9 and round(2.9e8 / 4.18e6) == 69

ALT = ("A graph of the warming in kelvin, from 0 to 1.5, against the time in years from 0 to 35, on a fine grid "
       "of 1 year by 0.05 K. A curve rises from the origin, fast at first and then more slowly, and levels off "
       "near 1.25 K by the end.")


def warm(t: float) -> float:
    return END * (1 - math.exp(-t / TAU))


@figure("b2-02-ex-step", size=(4.6, 2.4), aspect="auto", alt=ALT)
def ex_step(c):
    for k in range(1, 36):
        c.segment((k, 0), (k, 1.5), color="light", width=0.3 if k % 5 else 0.5)
    for k in range(1, 31):
        c.segment((0, k * 0.05), (35, k * 0.05), color="light", width=0.3 if k % 5 else 0.5)
    ph.plot_frame(c, 0, 35, 0, 1.5, x="t", y="\\Delta T", xunit="yr", yunit="K", xticks=[0, 5, 10, 15, 20, 25, 30, 35],
                  yticks=[0, 0.25, 0.5, 0.75, 1.0, 1.25, 1.5],
                  yticklabels=["0", "0.25", "0.5", "0.75", "1.0", "1.25", "1.5"], grid=False)
    c.curve([(t / 10, warm(t / 10)) for t in range(0, 351)], color="series1", width=1.6)
