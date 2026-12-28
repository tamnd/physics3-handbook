"""E2, Chapter 1, fig:ckt-power. The power that the box gives to a load, against the load.

The box is V_Th = 6.0 V in series with R_Th = 0.50 kohm. A load R_L takes P = V_Th^2 R_L/(R_Th + R_L)^2 (solid, left
scale, mW for V in volts and R in kohm), largest for R_L = R_Th: P_max = 6.0^2/(4 x 0.50) = 18 mW. The fraction of
the power of the equivalent that reaches the load is R_L/(R_Th + R_L) (dashed, right scale): one half at the peak, and
near 1 for a large load, which then takes little power. R_L runs from 10 ohm to 100 kohm on a log scale.
"""

import math

from _e2_01 import BOX_R, BOX_V, log_axis

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph


def power(lg: float) -> float:
    """The power (mW) in the load 10^lg kohm."""
    r = 10.0 ** lg
    return BOX_V ** 2 * r / (BOX_R + r) ** 2


def share(lg: float) -> float:
    r = 10.0 ** lg
    return r / (BOX_R + r)


LG_PEAK = math.log10(BOX_R)
assert abs(power(LG_PEAK) - 18.0) < 1e-12 and abs(share(LG_PEAK) - 0.5) < 1e-12
assert max(power(-2 + k / 1000) for k in range(4001)) <= 18.0 + 1e-12

ALT = ("A graph against the load resistance on a logarithmic scale, from 10 ohms to 100 kilohms. The solid curve, "
       "the power in the load on the left scale in milliwatts, rises from near zero, peaks at 18 milliwatts at "
       "0.5 kilohms, which is R Th, and falls again. The dashed curve, on the right scale from 0 to 1, is the "
       "fraction of the power that reaches the load: it rises from near 0 through one half at the peak towards 1.")


@figure("e2-01-power", size=(WIDE, 2.4), alt=ALT)
def power_curve(c):
    f = ph.Frame(c, (-2, 2), (0, 20), box=(0, 0, 3.2, 2.0))
    f.axes("", "P", "", "mW", xticks=[], yticks=[0, 5, 10, 15, 20])
    log_axis(c, f, -2, 2, 0, names={-2: r"10\ \Omega", -1: r"100\ \Omega", 0: r"1\ \mathrm{k}\Omega",
                                     1: r"10\ \mathrm{k}\Omega", 2: r"100\ \mathrm{k}\Omega"})
    c.label(f(2, 0) + (0.3, 0), r"R_\mathrm{L}", pos="right", gap=3)
    # the right scale: the fraction 0..1 drawn as 0..20
    c.path([f(2, 0), f(2, 20)], color="ink", width=style.AXIS)
    for s in (0, 0.5, 1.0):
        c.tick(f(2, 20 * s), (1, 0))
        # the arrow of the R_L axis runs on past the right scale, so its 0 sits above that arrow
        c.label(f(2, 20 * s), f"{s:g}", pos="above right" if s == 0 else "right", size="footnotesize", gap=2.6,
                tick=True)
    f.curve(lambda lg: 20 * share(lg), -2, 2, color="ink", width=style.CTRL, dash="dashed")
    f.curve(power, -2, 2)
    c.path([f(LG_PEAK, 0), f(LG_PEAK, 18)], color="muted", width=style.CONSTR, dash="dotted")
    f.point(LG_PEAK, 18)
    c.label(f(LG_PEAK, 18), r"18\ \mathrm{mW}", pos="above left", size="footnotesize")
    c.label(f(LG_PEAK, 0), r"R_\mathrm{Th}", pos="above right", size="footnotesize")
    # the name of the dashed curve, in the empty space below its flat part (the curve is above 18.7 there)
    c.label(f(1.35, 16.5), r"R_\mathrm{L}/(R_\mathrm{Th} + R_\mathrm{L})", pos="below", size="footnotesize")
