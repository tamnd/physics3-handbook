"""E1, Chapter 4, fig:pot-uniform-field. Two plates 1.0 cm apart on a 9.0 V battery (ex:pot-uniform).

(a) The plates, the equipotentials at steps of 1.5 V (x = d/6, 2d/6, ..., 5d/6) and the arrows of the uniform field.
(b) V(x) = 9.0 V (1 - x/d), a straight line. (c) E_x = -dV/dx = 9.0 V / 0.010 m = 900 V/m, constant between the
plates and zero outside (for plates large next to d).
"""

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

DV, D_CM = 9.0, 1.0
E = DV / (D_CM / 100)
assert abs(E - 900) < 1e-9
STEPS = [DV * k / 6 for k in range(7)]           # 0, 1.5, ..., 9.0 V
assert abs(STEPS[1] - 1.5) < 1e-12
W = 2.0                                          # the gap in the drawing of panel (a)

ALT = ("Three panels. The first shows two vertical plates, the left one positive at 9.0 volts and the right one "
       "negative at 0, joined below by a battery. Five dashed vertical lines between them are equipotentials at steps "
       "of 1.5 volts, and arrows of the field point from the left plate to the right plate. The second panel is a "
       "graph of the potential against x: a straight line falling from 9 volts to 0 across the 1 cm gap. The third is "
       "a graph of the field: a flat line at 900 volts per metre across the gap.")


@figure("e1-04-uniform-field", size=(FULL, 2.3), panels=3, share=False, ratios=(1.05, 1, 1), alt=ALT)
def uniform(a, b, c):
    for k in range(1, 6):
        x = W * k / 6
        a.path([(x, -1.0), (x, 1.0)], color="muted", width=style.CTRL, dash="dashed")
    a.label((W * 3 / 6, 1.0), r"4.5\ \mathrm{V}", pos="above", size="footnotesize", color="mutedtext", tick=True)
    for y in (-0.6, 0.0, 0.6):
        a.arrow((0.25, y), (0.75, y), color="accent", width=style.VECTOR)
        a.arrow((1.25, y), (1.75, y), color="accent", width=style.VECTOR)
    a.label((0.5, 0.6), r"\mathbf{E}", pos="above", gap=3, color="accent")
    a.path([(0, -1.1), (0, 1.1)], color="accent", width=2.4)
    a.path([(W, -1.1), (W, 1.1)], color="ink", width=2.4)
    a.label((0, 1.1), r"9.0\ \mathrm{V}", pos="above", color="accent")
    a.label((W, 1.1), "0", pos="above", tick=True)
    ph.wire(a, [(0, -1.1), (0, -1.6), (0.7, -1.6)])
    ph.battery(a, (1.3, -1.6), (0.7, -1.6), r"9.0\ \mathrm{V}", size=0.12, plate=0.2, side=-1)
    ph.wire(a, [(1.3, -1.6), (W, -1.6), (W, -1.1)])
    a.caption = "plates and battery"

    f = ph.Frame(b, (0, 1.0), (0, 10), box=(0, 0, 2.0, 2.4))
    f.axes("x", "V", "cm", "V", xticks=[0, 0.5, 1.0], yticks=[0, 3, 6, 9])
    f.curve(lambda x: DV * (1 - x / D_CM), color="accent")
    b.caption = "the potential"

    g = ph.Frame(c, (0, 1.0), (0, 1200), box=(0, 0, 2.0, 2.4))
    g.axes("x", "E_x", "cm", "V/m", xticks=[0, 0.5, 1.0], yticks=[0, 300, 600, 900, 1200])
    g.curve(lambda x: E, color="accent")
    c.caption = "the field"
