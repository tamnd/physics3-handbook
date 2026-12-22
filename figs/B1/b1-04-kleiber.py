"""B1, Chapter 4, fig:bdy-kleiber, Section 2 (metabolic rate). Basal metabolic rate against body mass on logarithmic
axes. Series 1: Kleiber's line P_B = 71.8 kcal/day x (m/kg)^(3/4) = 3.477 W x (m/kg)^(3/4) (eq:bdy-kleiber; 71.8 is
the mean of the 13 groups of animals of Table 1 of Kleiber 1932, from a ring dove of 0.150 kg to a steer of 679 kg;
this mass range is shaded). Series 2 and 3: the lines m^(2/3) and m^1, drawn through Kleiber's line at 64.1 kg, for
comparison; they are model lines. Dots: the man (64.1 kg, 1632 kcal/day = 79.0 W) and the woman (56.5 kg,
1349 kcal/day = 65.3 W) of Kleiber's Table 1."""

import math

from phb.figlib import figure
from phb.figlib import physics as ph

L = math.log10
C34 = 71.8 * 4184 / 86400           # W per kg^(3/4)
assert round(C34, 3) == 3.477
M0 = 64.1
LAWS = [(0.75, "series1", r"m^{3/4}", 4.0, "right"), (2 / 3, "series2", r"m^{2/3}", 3.0, "below right"),
        (1.0, "series3", r"m^{1}", 3.0, "above left")]
X0, X1 = -2, 4          # 0.01 kg to 10 000 kg
MAN, WOMAN = (64.1, 1632 * 4184 / 86400), (56.5, 1349 * 4184 / 86400)
assert (round(MAN[1], 1), round(WOMAN[1], 1)) == (79.0, 65.3)


def logp(x, k):
    return L(C34) + 0.75 * L(M0) + k * (x - L(M0))


ALT = ("A graph with logarithmic axes of the basal metabolic rate in watts, from 0.001 to 100 000, against the body "
       "mass in kilograms, from 0.01 to 10 000. A shaded band covers the masses from 0.15 to 679 kilograms. Three "
       "straight lines cross near 64 kilograms: the steepest is labelled m to the power 1, the middle one m to the "
       "power 3/4, and the least steep m to the power 2/3. Two dots on the middle line near 60 kilograms and 70 "
       "watts are labelled man and woman.")


@figure("b1-04-kleiber", size=(4.0, 2.9), aspect="auto", alt=ALT)
def kleiber(c):
    xt = [0.01, 1, 100, 10000]
    yt = [0.001, 0.1, 10, 1000, 100000]
    ph.plot_frame(c, X0, X1, -3, 5, x="m", xunit="kg", y=r"P_\mathrm{B}", yunit="W",
                  xticks=[L(v) for v in xt], xticklabels=["0.01", "1", "100", "10 000"],
                  yticks=[L(v) for v in yt], yticklabels=["0.001", "0.1", "10", "1000", "100 000"])
    c.region([(L(0.150), -3), (L(679), -3), (L(679), 5), (L(0.150), 5)], color="muted")
    for k, col, lab, xl, pos in LAWS:
        c.curve([(X0, logp(X0, k)), (X1, logp(X1, k))], color=col)
        c.label((xl, logp(xl, k)), lab, pos=pos, color=col)
    c.point((L(MAN[0]), L(MAN[1])), r"\text{man}", pos="above left", color="ink", r=2.0)
    c.point((L(WOMAN[0]), L(WOMAN[1])), r"\text{woman}", pos="below right", color="ink", r=2.0)
