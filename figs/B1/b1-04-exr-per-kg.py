"""B1, Chapter 4, fig:bdy-exr-per-kg, exr:bdy-mouse-food. The basal power per kilogram by the rule of Kleiber (1932),
P_B/m = 71.8 kcal/d x (m/kg)^(-1/4) per kg, on logarithmic axes, with the range of masses of his data (0.150 kg to
679 kg) shaded, and dots for a mouse of 25 g and a person of 70 kg."""

import math

from phb.figlib import figure
from phb.figlib import physics as ph

L = math.log10
C34 = 71.8 * 4184 / 86400           # W per kg^(3/4)
MOUSE, PERSON = 0.025, 70.0
assert round(C34 * MOUSE ** -0.25, 2) == 8.74 and round(C34 * PERSON ** -0.25, 2) == 1.20


def logq(x):
    return L(C34) - 0.25 * x


ALT = ("A graph with logarithmic axes of the basal power per kilogram, in watts per kilogram, from 0.1 to 100, "
       "against the body mass in kilograms, from 0.01 to 10 000. A shaded band covers the masses from 0.15 to 679 "
       "kilograms. A straight line falls from about 11 at 0.01 kilograms to about 0.35 at 10 000 kilograms. A dot "
       "on the line at 0.025 kilograms is labelled mouse, and a dot at 70 kilograms is labelled person.")


@figure("b1-04-exr-per-kg", size=(4.0, 2.6), aspect="auto", alt=ALT)
def per_kg(c):
    xt = [0.01, 1, 100, 10000]
    yt = [0.1, 1, 10, 100]
    ph.plot_frame(c, -2, 4, -1, 2, x="m", xunit="kg", y=r"P_\mathrm{B}/m", yunit="W/kg",
                  xticks=[L(v) for v in xt], xticklabels=["0.01", "1", "100", "10 000"],
                  yticks=[L(v) for v in yt], yticklabels=["0.1", "1", "10", "100"])
    c.region([(L(0.150), -1), (L(679), -1), (L(679), 2), (L(0.150), 2)], color="muted")
    c.curve([(-2, logq(-2)), (4, logq(4))], color="accent")
    c.point((L(MOUSE), logq(L(MOUSE))), r"\text{mouse}", pos="above right", color="ink", r=2.0)
    c.point((L(PERSON), logq(L(PERSON))), r"\text{person}", pos="above right", color="ink", r=2.0)
