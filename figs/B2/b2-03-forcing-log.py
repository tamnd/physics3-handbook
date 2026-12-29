"""B2, Chapter 3, fig:ghg-forcing-log, Section 4 (why a logarithm). The forcing of carbon dioxide against its amount
C from 180 to 1120 umol/mol, by the formula of the report of 2001, dF = 5.35 W/m^2 ln(C/C_0) with C_0 = 278 umol/mol
(eq:ghg-forcing-log, refs/ramaswamy2001 Table 6.2). The dashed line is the straight line through zero at C_0 and
through the same 3.71 W/m^2 at one doubling, 556 umol/mol. The dots: 1750 (C_0), the yearly means at Mauna Loa of 1959
(315.98) and 2024 (424.61) (data/B2/keeling-curve), and one and two doublings. The moving figure
interactive/ghg-forcing adds a slider for the amount and one for the climate feedback parameter."""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _b2_03 import ANNUAL  # noqa: E402

from phb.figlib import figure  # noqa: E402
from phb.figlib import physics as ph  # noqa: E402

C0, K = 278.0, 5.35


def force(c: float) -> float:
    return K * math.log(c / C0)


def line(c: float) -> float:
    return force(2 * C0) * (c - C0) / C0


assert round(force(556), 2) == 3.71 and round(force(1112), 2) == 7.42 and round(force(ANNUAL[2024]), 2) == 2.27
assert round(force(ANNUAL[1959]), 2) == 0.69 and round(line(1112), 2) == 11.13 and round(force(180), 2) == -2.33

ALT = ("A graph of the forcing in watts per square metre, from -3 to 12, against the amount of carbon dioxide in "
       "micromoles per mole, from 200 to 1100. A solid curve rises from about -2.3 at 180, steeply at first and then "
       "more slowly, to about 7.5 at 1120. A dashed straight line crosses the curve at 278 and 556 and rises to about "
       "11 at the right. Dots on the curve are labelled 1750 at 278 and 0, 1959 near 316, 2024 near 425, 2 C 0 at "
       "556 and 3.7, and 4 C 0 at 1112 and 7.4.")


@figure("b2-03-forcing-log", size=(4.5, 3.0), aspect="auto", alt=ALT)
def forcing_log(c):
    ph.plot_frame(c, 180, 1120, -3, 12, x=r"C\;(\mu\mathrm{mol/mol})", y=r"\Delta F", yunit="W/m^2",
                  xticks=[200, 400, 600, 800, 1000], yticks=[-3, 0, 3, 6, 9, 12], grid=False)
    c.segment((180, 0), (1120, 0), color="muted", width=0.4)
    c.curve([(x, line(x)) for x in (180, 1120)], color="muted", width=1.0, dash="dashed")
    c.curve([(x, force(x)) for x in range(180, 1121, 4)], color="series1", width=1.5)
    for x, lab, pos in ((C0, "1750", "below right"), (ANNUAL[1959], "1959", "above left"),
                        (ANNUAL[2024], "2024", "above left"), (2 * C0, r"2C_0", "below right"),
                        (4 * C0, r"4C_0", "below")):
        c.point((x, force(x)), color="series1")
        c.label((x, force(x)), lab, pos=pos)
    c.label((1000, line(1000)), r"\text{straight line}", pos="above left", color="muted")
