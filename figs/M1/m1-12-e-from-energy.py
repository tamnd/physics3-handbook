"""M1, Chapter 12, fig:e-from-energy. The eccentricity of the orbit against its energy, for one angular momentum.

e = sqrt(1 + E / |E_min|), where E_min = -G^2 M^2 m^3 / (2 L^2) is the energy of the circular orbit with the same L.
The marks: the circle at E = E_min (e = 0), the parabola at E = 0 (e = 1), and the hyperbolas above. The program
checks the formula against e^2 = 1 + 2 E L^2 / (G^2 M^2 m^3) in the units G M m = 1, L^2 / m = 1.
"""

import math

from phb.figlib import HALF, figure, style

for x in (-1.0, -0.5, 0.0, 0.7):
    E = x * 0.5                       # E_min = -1/2 in these units
    assert abs(math.sqrt(1 + x) - math.sqrt(1 + 2 * E)) < 1e-12

ALT = ("A graph of the eccentricity against the energy. It starts at zero at the least energy, rises to one at zero "
       "energy and goes on rising above one. Below one the orbits are ellipses, at one a parabola, above one "
       "hyperbolas.")


@figure("m1-12-e-from-energy", size=(HALF, 2.1), aspect="auto", alt=ALT)
def e_from_energy(c):
    c.view(-1.45, 1.35, -0.35, 1.75)
    c.axes(-1.2, 1.0, 0, 1.5, xlabel=r"E/\lvert E_\mathrm{min}\rvert", ylabel="e", xticks=(-1, 0, 1),
           yticks=(1,), origin=(-1.2, 0), over=0.12)
    c.segment((-1.2, 1), (1.0, 1), color="muted", width=style.CONSTR, dash="dashed")
    c.segment((0, 0), (0, 1.5), color="muted", width=style.CONSTR, dash="dashed")
    c.function(lambda x: math.sqrt(max(0.0, 1 + x)), -1.0, 1.0, color="accent", width=style.CURVE)
    c.point((-1, 0), r=1.8, color="accent")
    c.point((0, 1), r=1.8, color="accent")
    c.label((-0.92, 0.1), "circle", pos="right", size="scriptsize", math=False)
    c.label((-0.66, 0.36), "ellipses", pos="right", size="scriptsize", math=False)
    c.label((0.45, 1.0), "hyperbolas", pos="above right", size="scriptsize", math=False)
