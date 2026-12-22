"""F3, Chapter 8, fig:ith-exr-slab. The field of a wide charged layer in a thundercloud (exr:ith-cloud-layer).

A wide slab of thickness 2d, d = 500 m, with the uniform charge density rho_q = 1.0 nC/m^3. By Gauss's law on a box
that crosses the layer, E_z = rho_q z/epsilon_0 inside (|z| <= d), a straight line through the origin (accent), and
E_z = +-rho_q d/epsilon_0 outside, constant (ink), with epsilon_0 = 8.8541878188e-12 F/m. The graph shows E_z in units
of 1e4 V/m against z from -1500 m to 1500 m; the layer is shaded grey. A dot marks E_z = 2.82e4 V/m at z = 250 m.
Asserted: rho_q d/epsilon_0 = 5.647e4 V/m (to 0.1 %), printed as 5.65e4; E_z(250 m) = 2.824e4 V/m, half of it; the two
formulas meet at z = +-d. Checked for part (d) of the solution: the charge per area 2 rho_q d = 1.0e-6 C/m^2, a disc of
radius 2.5 km holds 19.6 C, which gives 441 V/m at 20 km, more than a hundred times less than 5.65e4 V/m.
"""

import math

from phb.figlib import figure, style
from phb.figlib import physics as ph

EPS0, RHO, D = 8.8541878188e-12, 1.0e-9, 500.0
E_EDGE = RHO * D / EPS0


def ez(z):
    """E_z in V/m at the height z (m) from the middle of the layer."""
    return RHO * z / EPS0 if abs(z) <= D else (E_EDGE if z > 0 else -E_EDGE)


assert abs(E_EDGE / 5.647e4 - 1) < 1e-3 and round(E_EDGE, -2) == 5.65e4
assert round(ez(250.0), -1) == 2.824e4 and abs(ez(250.0) - E_EDGE / 2) < 1e-9
for _s in (1, -1):
    assert abs(RHO * _s * D / EPS0 - ez(_s * (D + 1e-9))) < 1e-6
_q = 2 * RHO * D * math.pi * 2500.0 ** 2
assert abs(2 * RHO * D - 1.0e-6) < 1e-15 and round(_q, 1) == 19.6
assert round(_q / (4 * math.pi * EPS0 * 20e3 ** 2)) == 441 and E_EDGE / (_q / (4 * math.pi * EPS0 * 20e3 ** 2)) > 100

ALT = ("A graph of the vertical field E_z, in units of 10 to the 4 volts per metre, against the height z from the "
       "middle of a charged layer, from minus 1500 to 1500 metres. The layer, from minus 500 to 500 metres, is "
       "shaded grey. Inside it the field is a straight accent line through the origin, from minus 5.65 times 10 to "
       "the 4 volts per metre at the bottom of the layer to 5.65 times 10 to the 4 at its top. Outside the field is "
       "constant: 5.65 times 10 to the 4 above the layer and minus 5.65 times 10 to the 4 below it. A dot marks 2.82 "
       "times 10 to the 4 volts per metre at z = 250 metres.")


@figure("f3-08-exr-slab", size=(3.7, 2.4), alt=ALT)
def exr_slab(c):
    f = ph.Frame(c, (-1500, 1500), (-7, 7), box=(0, 0, 5.6, 3.4))
    f.axes("z", "E_z", "m", "10^4\\,V/m", xticks=[-1500, -1000, -500, 0, 500, 1000, 1500],
           yticks=[-6, -4, -2, 0, 2, 4, 6], over=0.3)
    c.region([f(-D, -7), f(D, -7), f(D, 7), f(-D, 7)], color="ink", k=0.88)
    c.path([f(-1500, 0), f(1500, 0)], color="muted", width=style.CONSTR)
    f.curve(lambda z: ez(z) / 1e4, -1500, -D, n=2, color="ink", width=style.CURVE)
    f.curve(lambda z: ez(z) / 1e4, D, 1500, n=2, color="ink", width=style.CURVE)
    f.curve(lambda z: ez(z) / 1e4, -D, D, n=2, color="accent", width=style.CURVE)
    c.text(f(0, 6.3), "layer", pos="center", size="footnotesize")
    f.point(250, ez(250) / 1e4, color="accent", r=2.2)
    c.label(f(250, ez(250) / 1e4), f"{ez(250) / 1e4:.2f}\\times 10^4\\ \\mathrm{{V/m}}", pos="below right", gap=3)
    c.label(f(1000, E_EDGE / 1e4), f"{E_EDGE / 1e4:.2f}\\times 10^4", pos="above", gap=3)
    c.label(f(-1000, -E_EDGE / 1e4), f"-{E_EDGE / 1e4:.2f}\\times 10^4", pos="below", gap=3)
