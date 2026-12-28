"""B2, Chapter 2, fig:ebl-step, Section 5 (imbalance). The warming of a model planet after its absorbed sunlight rises
by a step of Delta F = 1 W/m^2 at t = 0, Delta T = (Delta F/lambda_c)(1 - exp(-t/tau)) (eq:ebl-relax), with the
printed values of the text: c_a = 2.93e8 J/(m^2 K) for a mixed layer of 70 m and lambda_c = 3.78 W/(m^2 K), so
tau = 7.75e7 s = 2.46 yr and the end is 0.265 K (dashed). The dotted lines mark 63 percent of the way at t = tau;
the thin line from the origin has the first slope Delta F/c_a = 0.108 K/yr and meets the end at t = tau. This is the
start state of the moving figure interactive/ebl-relax."""

import math

from phb.figlib import figure  # noqa: E402
from phb.figlib import physics as ph  # noqa: E402

YEAR = 3.156e7
DF, CA, LAM = 1.0, 2.93e8, 3.78
TAU = CA / LAM / YEAR
END = DF / LAM
RATE = DF / CA * YEAR
assert round(CA / LAM / 1e7, 3) == 7.751 and round(TAU, 2) == 2.46 and round(END, 3) == 0.265
assert round(RATE, 3) == 0.108 and abs(RATE * TAU - END) < 1e-12
# the worked example, from the printed values 0.265 K and 2.46 yr
assert round(1 - math.exp(-1 / 2.46), 3) == 0.334 and round(1 - math.exp(-5 / 2.46), 3) == 0.869
assert round(0.265 * 0.334, 4) == 0.0885 and round(0.265 * 0.869, 3) == 0.230

ALT = ("A graph of the warming in kelvin, from 0 to 0.3, against the time in years from 0 to 12. A curve rises "
       "from the origin, fast at first and then more slowly, towards a dashed level line at 0.265 K. Dotted lines "
       "from 2.46 years on the time axis and from 0.167 K on the warming axis meet on the curve. A thin straight "
       "line from the origin reaches the dashed line at 2.46 years.")


def warm(t: float) -> float:
    return END * (1 - math.exp(-t / TAU))


@figure("b2-02-step", size=(4.4, 2.4), aspect="auto", alt=ALT)
def step(c):
    ph.plot_frame(c, 0, 12, 0, 0.32, x="t", y="\\Delta T", xunit="yr", yunit="K", xticks=[0, 2, 4, 6, 8, 10, 12],
                  yticks=[0, 0.1, 0.2, 0.3], yticklabels=["0", "0.1", "0.2", "0.3"], grid=False)
    c.curve([(t / 20, warm(t / 20)) for t in range(0, 241)], color="series1", width=1.6)
    c.segment((0, END), (12, END), color="ink", dash="dashed", width=0.6)
    c.segment((0, 0), (TAU, END), color="ink", width=0.5)
    y63 = warm(TAU)
    c.segment((TAU, 0), (TAU, y63), color="ink", dash="dotted", width=0.6)
    c.segment((0, y63), (TAU, y63), color="ink", dash="dotted", width=0.6)
    c.label((12, END), "\\Delta T_\\infty = 0.265\\ \\mathrm{K}", pos="above left")
    c.label((TAU + 0.15, 0.02), "\\tau = 2.46\\ \\mathrm{yr}", pos="right")
    c.text((0.15, y63), "63 \\%", pos="above right")
