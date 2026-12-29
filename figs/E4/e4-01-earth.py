"""E4, Chapter 1, fig:bnd-earth. The air between the ground and the conducting upper air in fair weather.

ex:bnd-earth: E0 = 130 V/m at the ground, the upper air at 250 kV, so a field E0 e^{-z/H} with H = 250 kV/E0 =
1.92 km (sec:bnd-spheres). (a) The height z from 0 to 10 km up, the field along the bottom scale (ink), and the
charge density rho = eps0 E0/H e^{-z/H} (eq:bnd-air-charge) on the top scale (accent), in 1e-13 C/m^3; it has the
shape of the field, so one curve serves both scales. (b) The potential V = E0 H (1 - e^{-z/H}) in kV (ink) and the
uniform field E0 z (dashed), which passes 250 kV at 1.92 km and leaves the plot. Asserted: H = 1.92 km, rho at the
ground 6.0e-13 C/m^3, 99.5 % of 250 kV within 10 km, 7.8 MV for the uniform field at 60 km.
"""

import math

from _e4_01 import EPS0
from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

E0, VTOP = 130.0, 250e3
H = VTOP / E0 / 1e3  # km
RHO0 = EPS0 * E0 / (H * 1e3)
assert abs(H - 1.92) < 0.005 and abs(RHO0 - 6.0e-13) < 0.05e-13
assert 1 - math.exp(-10 / H) > 0.994
assert abs(E0 * 60e3 - 7.8e6) < 1e3

ALT = ("(a) Height from 0 to 10 kilometres up the side, against the field along the bottom from 0 to 140 volts "
       "per metre. The curve starts at 130 at the ground and falls fast, to a few volts per metre by 6 kilometres. "
       "A second scale along the top, in the accent colour, reads the same curve as the charge density of the "
       "air, 6 at the ground in units of 10 to the minus 13 coulombs per cubic metre. (b) Height against the "
       "potential from 0 to 300 kilovolts. The ink curve rises from 0 and bends over to 250 kilovolts within a few "
       "kilometres. A dashed straight line for a uniform field reaches 250 at about 2 kilometres and leaves the "
       "plot at 300.")


@figure("e4-01-earth", size=(FULL, 2.3), panels=2, share=False, alt=ALT)
def earth(a, b):
    f = ph.Frame(a, (0.0, 140.0), (0.0, 10.0), box=(0, 0, 2.6, 2.0))
    f.axes("E", "z", "V/m", "km", xticks=[0, 40, 80, 120], yticks=[0, 2, 4, 6, 8, 10], grid=False)
    zs = [10 * i / 300 for i in range(301)]
    f.curve(([E0 * math.exp(-z / H) for z in zs], zs), color="ink")
    a.segment(f(0, 10), f(140, 10), color="accent", width=style.AXIS)
    for r in (2, 4, 6):
        x = r * 1e-13 / RHO0 * E0
        a.tick(f(x, 10), (0, -1), color="accent")
        a.label(f(x, 10), str(r), pos="above", size="footnotesize", color="accent")
    a.label(f(140, 10), "\\rho\\ (10^{-13}\\,\\mathrm{C/m^3})", pos="above left", size="footnotesize",
            color="accent", gap=19)
    a.caption = "field and charge"

    g = ph.Frame(b, (0.0, 300.0), (0.0, 10.0), box=(0, 0, 2.6, 2.0))
    g.axes("V", "z", "kV", "km", xticks=[0, 100, 200, 300], yticks=[0, 2, 4, 6, 8, 10], grid=False)
    g.curve(([E0 * H * (1 - math.exp(-z / H)) for z in zs], zs), color="ink")
    g.curve(([E0 * z for z in zs if E0 * z <= 300], [z for z in zs if E0 * z <= 300]), color="ink", dash="dashed")
    b.segment(g(250, 0), g(250, 10), color="light", width=style.GRID)
    b.label(g(250, 10), "250", pos="above", size="footnotesize")
    b.caption = "potential"
