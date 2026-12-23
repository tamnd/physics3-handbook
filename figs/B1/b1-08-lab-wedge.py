"""B1, Chapter 8, fig:srf-lab-wedge, Section 6 (lab: water between glass plates). The height h of the water line
between two plates that touch along one edge, against the distance x from that edge, both in cm. The dots are the
seven simulated readings of the lab (not measured): 5.5 cm at 1.5 cm, 4.2 at 2, 2.9 at 3, 2.3 at 4, 1.8 at 5, 1.4
at 6 and 1.1 at 8. The solid curve is the hyperbola h = k/x fitted to them through zero in h against 1/x, with
k = 8.45 cm^2; the dashed curve is the model for clean glass, k = 2 gamma x0/(rho g d0) = 9.90 cm^2 (eq:srf-wedge,
coin d0 = 1.5 mm at x0 = 10 cm)."""

from phb.figlib import figure
from phb.figlib import physics as ph

from _b1_08 import LC2

ALT = ("A graph of the height of the water line, from 0 to 7 cm, against the distance from the touching edge, from "
       "0 to 9 cm. Seven dots fall from 5.5 cm at 1.5 cm to 1.1 cm at 8 cm. A solid curve labelled k = 8.45 cm² "
       "runs through the dots. A dashed curve labelled k = 9.90 cm² runs above it, and every dot lies below the "
       "dashed curve.")

X = [1.5, 2.0, 3.0, 4.0, 5.0, 6.0, 8.0]
H = [5.5, 4.2, 2.9, 2.3, 1.8, 1.4, 1.1]
# the slope of the best line through zero of h against u = 1/x
K_FIT = sum(h / x for x, h in zip(X, H)) / sum(1 / x ** 2 for x in X)
assert round(K_FIT, 2) == 8.45
K_MODEL = LC2 * 1e4 * 10.0 / 0.15
assert round(K_MODEL, 2) == 9.90


@figure("b1-08-lab-wedge", size=(4.4, 2.6), aspect="auto", alt=ALT)
def lab_wedge(c):
    ph.plot_frame(c, 0, 9, 0, 7, x="x", y="h", xunit="cm", yunit="cm", xticks=range(0, 10),
                  yticks=range(0, 8), grid=True)
    fit = [(x, K_FIT / x) for x in [1.25 + k * (9 - 1.25) / 120 for k in range(121)]]
    model = [(x, K_MODEL / x) for x in [1.45 + k * (9 - 1.45) / 120 for k in range(121)]]
    c.curve(fit, color="accent", width=1.3)
    c.curve(model, color="ink", width=1.0, dash="dashed")
    for x, h in zip(X, H):
        c.point((x, h), color="ink", r=2.0)
    c.label((6.6, K_MODEL / 6.6), r"k = 9.90\,\mathrm{cm^2}", pos="above right", halo=True)
    c.label((3.4, K_FIT / 3.4), r"k = 8.45\,\mathrm{cm^2}", pos="below left", color="accent", halo=True)
