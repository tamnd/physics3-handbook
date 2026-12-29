"""B2, Chapter 5, fig:bld-sol-air, Section 3. The sol-air temperature of a flat roof against its absorptance,
eq:bld-sol-air, for air at 35 °C, sunlight of 900 W/m^2, eps dR = 60 W/m^2 and h_o = 25 W/(m^2 K), round model
values (sol_air() of _b2_05.py). The dots are surfaces from QCVN 09:2017, Appendix 5 (refs/bxd2017, pp. 24-25):
light metal sheet and white glazed tile 0.26, white paint 0.40, smooth concrete up to 0.65, dark paint 0.73 and
black metal sheet 0.86. At 0.65 the sol-air temperature is 56.0 °C, at 0.26 it is 42.0 °C."""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _b2_05 import T_AIR, sol_air  # noqa: E402

from phb.figlib import figure, style  # noqa: E402
from phb.figlib import physics as ph  # noqa: E402

SURFACES = [(0.26, "white tile, light sheet", "below right"), (0.40, "white paint", "below right"),
            (0.65, "concrete", "above left"), (0.73, "dark paint", "below right"),
            (0.86, "black sheet", "above left")]
assert round(sol_air(0.65), 1) == 56.0 and round(sol_air(0.26), 1) == 42.0 and round(sol_air(0.86), 1) == 63.6
assert round(sol_air(1) - sol_air(0), 1) == 36.0

ALT = ("A graph of the sol-air temperature, from 30 to 70 °C, against the absorptance of the roof, from 0 to 1. A "
       "straight line rises from about 33 °C at 0 to about 69 °C at 1, above a dashed level line for the air at "
       "35 °C. Dots on the line mark white tile and light sheet at 0.26, 42 °C; white paint at 0.40; concrete at "
       "0.65, 56 °C; dark paint at 0.73; and black sheet at 0.86, 64 °C.")


@figure("b2-05-sol-air", size=(4.55, 3.0), aspect="auto", alt=ALT)
def sol_air_fig(c):
    ph.plot_frame(c, 0, 1, 30, 70, x="a", y=r"T_\mathrm{sa}", yunit="°C", xticks=[0, 0.2, 0.4, 0.6, 0.8, 1.0],
                  yticks=[30, 40, 50, 60, 70], grid=False)
    c.segment((0, T_AIR), (1, T_AIR), color="muted", width=style.CTRL, dash="dashed")
    c.text((0.98, T_AIR), r"air, 35\,°C", pos="below left")
    c.curve([(0, sol_air(0)), (1, sol_air(1))], color="accent", width=style.CURVE)
    for a, name, pos in SURFACES:
        c.point((a, sol_air(a)), color="ink", r=2.0)
        c.text((a, sol_air(a)), name, pos=pos, gap=4)
