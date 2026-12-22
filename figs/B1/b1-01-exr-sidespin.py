"""B1, Chapter 1, fig:kck-exr-sidespin, for exr:kck-lab-sidespin. The ball of the lab, thrown level with sidespin
about a vertical axis, seen from above, with gravity and the change of speed left out. The lift coefficient is the
mean C_L = 0.252 of the sample record of the lab (simulated readings), so the path is a circle of radius
R = 2m/(rho C_L A) for m = 10 g, d = 70 mm and rho = 1.2 kg/m^3. The dashed line is the line of the throw, and the
arrow marks the sideways shift y after 3 m. The asserts check R and the shift on the circle."""

import math

from phb.figlib import figure
from phb.figlib import physics as ph

M, D, RHO, CL, L = 0.010, 0.070, 1.2, 0.252, 3.0
A = math.pi * D * D / 4
R = 2 * M / (RHO * CL * A)
assert abs(R - 17.19) < 5e-3


def y(x):
    return R - math.sqrt(R * R - x * x)


assert abs(y(L) - 0.264) < 1e-3 and abs(L * L / (2 * R) - 0.262) < 1e-3

ALT = ("A view from above, with the distance x along the throw in metres from 0 to 3.3 and the sideways distance y "
       "in metres from 0 to 0.35. A dashed straight line runs along y equal to 0. A solid curve starts at the "
       "origin along the dashed line and bends away from it, more and more, to about 0.26 metres at 3 metres. A "
       "double arrow at 3 metres between the line and the curve is marked y.")


@figure("b1-01-exr-sidespin", size=(4.4, 1.9), aspect="auto", alt=ALT)
def sidespin(c):
    ph.plot_frame(c, 0, 3.3, 0, 0.35, x="x", xunit="m", y="y", yunit="m", xticks=[0, 1, 2, 3],
                  yticks=[0, 0.1, 0.2, 0.3])
    c.curve([(0, 0), (3.3, 0)], color="muted", dash="dashed")
    c.curve([(x, y(x)) for x in [L * k / 100 for k in range(101)]], color="accent")
    c.arrow((L + 0.08, 0), (L + 0.08, y(L)), color="ink", both=True, label="y", pos="right")
