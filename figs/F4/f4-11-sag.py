"""F4, Chapter 11, fig:grn-sag. The power line of ex:grn-power-line, to scale and with the height drawn larger.

Span 300 m, w = 1.628 x 9.81 = 15.97 N/m, FT = 28 kN. Parabola sag wL^2/(8 FT) = 6.42 m; catenary
(FT/w)(cosh(wL/2FT) - 1) = 6.421 m, 4 mm deeper (asserted). (a) To scale: two towers 40 m high, the line from their
tops, 6.42 m down at the middle. (b) The height twenty times larger: the parabola (accent) and the catenary (dashed),
with the sag marked.
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

SPAN, W, T, TOWER = 300.0, 1.628 * 9.81, 28000.0, 40.0
XS = np.linspace(0, SPAN, 301)
PAR = W * XS * (SPAN - XS) / (2 * T)
CAT = (T / W) * (np.cosh(W * SPAN / (2 * T)) - np.cosh(W * (XS - SPAN / 2) / T))
SAG = W * SPAN ** 2 / (8 * T)
assert round(SAG, 2) == 6.42 and round(1000 * (float(CAT.max()) - SAG)) == 4

ALT = ("(a) Two towers 300 metres apart with a power line between their tops, drawn to scale: the line sags 6.42 "
       "metres at the middle and looks almost straight. (b) The same line with its height drawn twenty times "
       "larger: a highlighted parabola and a dashed catenary lie on top of each other, 6.42 metres deep at the "
       "middle.")


@figure("f4-11-sag", size=(FULL, 1.6), panels=2, share=False, alt=ALT)
def sag(a, b):
    f = ph.Frame(a, (0, SPAN), (0, TOWER), box=(0, 0, 2.6, 2.6 * TOWER / SPAN))
    a.path([f(-15, 0), f(SPAN + 15, 0)], color="ink", width=style.VECTOR)
    for x in (0, SPAN):
        a.path([f(x, 0), f(x, TOWER)], color="ink", width=style.CURVE)
    f.curve((XS, TOWER - PAR), color="accent")
    a.label(f(SPAN / 2, TOWER - SAG), "6.42\\,\\mathrm{m}", pos="above", size="small", gap=3)
    ph.dimension(a, f(0, -20), f(SPAN, -20))
    a.label(f(SPAN / 2, -20), "300\\,\\mathrm{m}", pos="below", color="ink")
    a.caption = "to scale"

    g = ph.Frame(b, (0, SPAN), (-7.5, 0.6), box=(0, 0, 2.6, 2.6 * 20 * 8.1 / SPAN))
    b.path([g(0, 0), g(SPAN, 0)], color="muted", width=style.CONSTR, dash="dashed")
    for x in (0, SPAN):
        b.path([g(x, -1.2), g(x, 0.6)], color="ink", width=style.CURVE)
    g.curve((XS, -PAR), color="accent")
    g.curve((XS, -CAT), color="ink", width=style.CTRL, dash="dashed")
    b.path([g(SPAN / 2, 0), g(SPAN / 2, -SAG)], color="muted", width=style.CONSTR, arrow="<->")
    b.label(g(SPAN / 2, -SAG / 2), "6.42\\,\\mathrm{m}", pos="right", size="small", gap=3)
    b.caption = "height drawn twenty times larger"
