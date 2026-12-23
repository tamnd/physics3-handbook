"""T1, Chapter 4, fig:cal-opening. A frozen lake on a still winter night, and the temperature against the depth.

(a) A cross-section, not to scale: air at -15 °C, a layer of ice 10 cm thick, liquid water below it at 0 °C just under
the ice and near 4 °C at the bottom, and heat going up through the ice. (b) The temperature against the depth from
0 to 2 m: in the ice it rises from -15 °C at the top to 0 °C at its bottom, in a straight line; in the water it rises
from 0 °C to near 4 °C, T = 4 (1 - exp(-(d - 0.1)/0.3)) °C, a sketch of a typical winter profile. Asserted: the
energy that one centimetre of new ice over a square metre gives up, 917 kg/m^3 x 0.01 m^3 x 334 kJ/kg = 3.06 MJ.
"""

import math

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

RHO, LF = 917.0, 334e3
assert round(RHO * 0.01 * LF / 1e6, 2) == 3.06

ICE = 0.10
WATER = lambda d: 4.0 * (1.0 - math.exp(-(d - ICE) / 0.3))

ALT = ("Two panels. (a) A cross-section of a frozen lake. Above is air at minus 15 degrees Celsius. A layer of ice 10 "
       "centimetres thick lies on the water, and wavy arrows of heat go up through it. The water under the ice is at "
       "0 degrees Celsius, and near the bottom it is at 4 degrees. (b) A graph of the temperature, from minus 15 to 5 "
       "degrees Celsius, against the depth from 0 to 2 metres, with the depth growing downward. In the ice the "
       "temperature climbs steeply from minus 15 to 0 degrees. In the water it rises slowly to 4 degrees.")


@figure("t1-04-opening", size=(FULL, 2.6), panels=2, alt=ALT)
def opening(a, b):
    # (a) the cross-section: x from 0 to 2.4, the top of the ice at y = 2.0
    a.polygon([(0, 0.0), (2.4, 0.0), (2.4, 1.85), (0, 1.85)], fill=tint("accent", 0.85), color=None)
    a.polygon([(0, 1.85), (2.4, 1.85), (2.4, 2.05), (0, 2.05)], fill="white", color="ink", width=style.VECTOR)
    a.path([(0, 0.0), (2.4, 0.0)], color="ink", width=style.CURVE)
    for x in (0.5, 1.2, 1.9):
        a.path([(x, 1.88), (x + 0.05, 2.0), (x - 0.05, 2.12), (x, 2.24), (x + 0.05, 2.36)], color="ink",
               width=style.VECTOR, smooth=True, arrow="->")
    a.text((1.15, 2.6), "air", pos="left")
    a.label((1.25, 2.6), r"-15\,^\circ\mathrm{C}", pos="right")
    a.text((2.45, 1.95), "ice", pos="right")
    a.text((1.15, 1.55), "water", pos="left")
    a.label((1.25, 1.55), r"0\,^\circ\mathrm{C}", pos="right")
    a.label((1.2, 0.3), r"4\,^\circ\mathrm{C}", pos="center")
    a.text((2.45, 2.36), "heat", pos="right")
    a.caption = "the lake"
    # (b) the temperature against the depth, the depth drawn downward
    f = ph.Frame(b, (-15, 5), (0, 2), box=(0, 2.4, 2.6, 0.4))
    for t in (-15, -10, -5, 0, 5):
        b.path([f(t, 0), f(t, 2)], color="light", width=style.GRID)
        b.tick(f(t, 0), (0, 1))
        b.label(f(t, 0), f"{t}", pos="above", size="footnotesize", gap=2.6)
    for d in (0, 0.5, 1.0, 1.5, 2.0):
        b.path([f(-15, d), f(5, d)], color="light", width=style.GRID)
        b.tick(f(-15, d), (1, 0))
        b.label(f(-15, d), f"{d:g}", pos="left", size="footnotesize", gap=2.6)
    b.path([f(-15, 0), f(5, 0) + (0.15, 0)], color="ink", width=style.AXIS, arrow="->")
    b.path([f(-15, 0), f(-15, 2) + (0, -0.15)], color="ink", width=style.AXIS, arrow="->")
    b.label(f(5, 0) + (0.15, 0), r"T\ (^\circ\mathrm{C})", pos="right", gap=3)
    b.label(f(-15, 2) + (0, -0.15), r"\text{depth}\ (\mathrm{m})", pos="right", gap=4)
    b.polygon([f(-15, 0), f(5, 0), f(5, ICE), f(-15, ICE)], fill=tint("muted", 0.75), color=None)
    b.path([f(-15, 0), f(0, ICE)], color="accent", width=style.CURVE)
    ds = [ICE + i * (2.0 - ICE) / 120 for i in range(121)]
    b.path([f(WATER(d), d) for d in ds], color="accent", width=style.CURVE)
    b.text(f(-13, 0.3), "ice", pos="right")
    b.caption = "temperature"
