"""F4, Chapter 11, fig:grn-wire. The heated copper wire of ex:grn-wire.

From _f4_11: 30 cm between the blocks, Q = 0.20 W, m = 14.1 per m, kA = 3.14e-4 W m/K. (a) The heater at 15 cm: the
rise Q G(x, 0.15), 21.9 K under it (asserted), accent; with no air the tent Q x_<(L - x_>)/(kA L), 47.7 K under it
(asserted), dashed. (b) The heater at 5 cm (accent), 17.0 K under it (asserted), and at 15 cm (dashed). The first
raises the point at 15 cm by 4.08 K, the second the point at 5 cm by the same 4.08 K (asserted), both as dots.
"""

import numpy as np

from _f4_11 import KA, WL, WQ, wire_g

from phb.figlib import FULL, figure
from phb.figlib import physics as ph

XS = np.linspace(0, WL, 301)
rise = lambda x, xp: WQ * wire_g(x, xp)
TENT = WQ * np.minimum(XS, 0.15) * (WL - np.maximum(XS, 0.15)) / (KA * WL)
R5 = float(rise(0.15, 0.05))
assert round(float(rise(0.15, 0.15)), 1) == 21.9 and round(float(TENT.max()), 1) == 47.7
assert round(float(rise(0.05, 0.05)), 1) == 17.0 and round(R5, 2) == 4.08
assert abs(float(rise(0.05, 0.15)) - R5) < 1e-12

ALT = ("(a) The rise of temperature along the wire, from zero at the block on the left to zero at the block on the "
       "right, with the heater at the middle: a highlighted peak of 21.9 kelvin with curved sides, under a dashed "
       "tent of two straight lines that peaks at 47.7 kelvin, the wire with no air. (b) The heater at 5 centimetres, "
       "highlighted, peaking at 17 kelvin, and at 15 centimetres, dashed. A dot on each curve marks 4.08 kelvin: the "
       "first at 15 centimetres, the second at 5 centimetres.")


@figure("f4-11-wire", size=(FULL, 1.9), panels=2, share=False, alt=ALT)
def wire(a, b):
    f = ph.Frame(a, (0, 30), (0, 52), box=(0, 0, 2.4, 1.6))
    f.axes("x", "\\theta", "cm", "K", xticks=[0, 15, 30], yticks=[0, 20, 40], grid=False)
    f.curve((100 * XS, TENT), color="ink", width=0.8, dash="dashed")
    f.curve((100 * XS, rise(XS, 0.15)), color="accent")
    a.label(f(15, 21.9), "21.9\\,\\mathrm{K}", pos="left", size="small", gap=4)
    a.label(f(15, 47.7), "47.7\\,\\mathrm{K}", pos="right", size="small", gap=4)
    a.caption = "the heater at the middle"

    g = ph.Frame(b, (0, 30), (0, 24), box=(0, 0, 2.4, 1.6))
    g.axes("x", "\\theta", "cm", "K", xticks=[0, 5, 15, 30], yticks=[0, 10, 20], grid=False)
    g.curve((100 * XS, rise(XS, 0.15)), color="ink", width=0.8, dash="dashed")
    g.curve((100 * XS, rise(XS, 0.05)), color="accent")
    g.point(15, R5, color="accent", r=2.0)
    g.point(5, R5, color="ink", r=2.0)
    b.label(g(15, R5), "4.08\\,\\mathrm{K}", pos="above right", size="small", gap=4)
    b.label(g(5, R5), "4.08\\,\\mathrm{K}", pos="below right", size="small", gap=4)
    b.caption = "the heater at 5 cm and at 15 cm"
