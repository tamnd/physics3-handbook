"""E1, Chapter 4, fig:pot-breakdown-radius. The largest potential of a round conductor in air, V_max = E_b R.

On log-log axes the line V = E_b R, with E_b = 3e6 V/m, has the slope 1. The points are the examples of the chapter,
each treated as a lone sphere: the tip of a needle of radius 0.1 mm (300 V), a knuckle of 1 cm (30 kV), the dome of
a school generator of 15 cm (450 kV) and a sphere of Van de Graaff's machine of 1933, 2.29 m (6.9 MV). The axes are
drawn in log10 of the radius in metres and of the potential in volts.
"""

import math

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

EB = 3e6
POINTS = [(1e-4, "needle tip", "right"), (1e-2, "knuckle", "below right"),
          (0.15, "school dome", "below right"), (2.29, "sphere of 1933", "above left")]
assert round(EB * 1e-4) == 300 and round(EB * 0.15) == 450000 and round(EB * 2.29 / 1e5) == 69

ALT = ("A log-log graph of the largest potential that a round conductor can hold in air against its radius, from "
       "0.1 millimetre to 10 metres. It is a straight line of slope one: ten times the radius gives ten times the "
       "voltage. Points on the line mark the tip of a needle at 300 volts, a knuckle at 30 kilovolts, the dome of a "
       "school generator at 450 kilovolts and a sphere of a large machine of 1933 at 6.9 megavolts.")


def p10(k):
    return f"10^{{{k}}}"


@figure("e1-04-breakdown-radius", size=(FULL, 2.4), alt=ALT)
def breakdown_radius(c):
    f = ph.Frame(c, (-4.5, 1.5), (2, 8), box=(0, 0, 5.0, 2.6))
    f.axes("R", "V_\\mathrm{max}", "m", "V", xticks=list(range(-4, 2)), yticks=list(range(2, 9)),
           xticklabels=[p10(k) for k in range(-4, 2)], yticklabels=[p10(k) for k in range(2, 9)])
    lg = math.log10(EB)
    f.curve(lambda x: lg + x, 2 - lg, 1.5, color="accent", n=2)
    for r, name, pos in POINTS:
        x = math.log10(r)
        f.point(x, lg + x, color="accent")
        c.label(f(x, lg + x), name, pos=pos, math=False, size="footnotesize")
    c.label(f(-2.6, lg - 1.4), r"V_\mathrm{max} = E_\mathrm{b}R", pos="above left", color="accent")
