"""E2, Chapter 8, fig:dig-bistable. (a) Two inverters in a ring. (b) The transfer curve of the model inverter of
_e2_08.inverter, v_2 = F(v_1), and the curve of the second inverter, v_1 = F(v_2), drawn on the same axes: they
cross at (5, 0), (0, 5) and (2.5, 2.5). The ring is stable where the loop gain F'(v_1) F'(v_2) is below 1 and
unstable where it is above 1, checked here.
"""

from _e2_08 import V_CC, gate, inverter

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

VS = [k * V_CC / 400 for k in range(401)]
OUT = [inverter(v) for v in VS]


def slope(v, d=1e-4):
    return (inverter(v + d) - inverter(v - d)) / (2 * d)


assert abs(inverter(V_CC)) < 1e-3 and abs(inverter(0.0) - V_CC) < 1e-3
assert slope(2.5) ** 2 > 100 and slope(0.05) ** 2 < 1e-2

ALT = ("Two drawings. The first is a ring of two inverters: the upper one points right and its output, v 2, goes "
       "down and into the lower one, which points left; the output of the lower one, v 1, goes up and back into the "
       "upper one. The second is a graph with v 1 across and v 2 up, each from 0 to 5 volts. One curve, the first "
       "inverter, starts high on the left and falls steeply at 2.5 volts. The other, the second inverter, starts at "
       "the right on the bottom axis and rises steeply up the middle to the top left. They cross at three points: "
       "two filled dots marked stable at the top left and the bottom right, and an open dot marked unstable in the "
       "middle.")


@figure("e2-08-bistable", size=(FULL, 2.1), panels=2, ratios=(1.0, 1.0), share=False, alt=ALT)
def bistable(a, b):
    g1 = gate(a, "NOT", (0.6, 1.2), s=0.5)
    g2 = gate(a, "NOT", (1.0, 0.45), s=0.5, rot=180)
    xr, xl = 1.45, 0.15
    ph.wire(a, [g1["Y"], (xr, 1.2), (xr, 0.45), g2["A"]])
    ph.wire(a, [g2["Y"], (xl, 0.45), (xl, 1.2), g1["A"]])
    a.label((xr, 0.82), r"v_2", pos="right", size="footnotesize", color="accent")
    a.label((xl, 0.82), r"v_1", pos="left", size="footnotesize", color="accent")
    a.text((0.8, 1.45), "first", pos="above", size="footnotesize", color="muted")
    a.text((0.8, 0.2), "second", pos="below", size="footnotesize", color="muted")
    a.caption = "a ring"
    f = ph.Frame(b, (0, 5), (0, 5), box=(0, 0, 1.75, 1.75))
    f.axes(r"v_1", r"v_2", "V", "V", xticks=[0, 2.5, 5], yticks=[0, 2.5, 5], grid=False)
    f.curve((VS, OUT), color="accent", width=style.CURVE)
    f.curve((OUT, VS), color="ink", width=style.VECTOR)
    b.point(f(5, 0), color="accent", r=2.4)
    b.point(f(0, 5), color="accent", r=2.4)
    b.point(f(2.5, 2.5), color="accent", hollow=True, r=2.4)
    b.text(f(0.25, 4.7), "stable", pos="right", size="footnotesize")
    b.text(f(4.1, 0.1), "stable", pos="above", size="footnotesize")
    b.text(f(2.8, 2.8), "unstable", pos="right", size="footnotesize")
    b.label(f(2.75, 4.3), r"v_2 = F(v_1)", pos="right", size="footnotesize", color="accent")
    b.label(f(0.15, 1.3), r"v_1 = F(v_2)", pos="right", size="footnotesize")
    b.caption = "two curves"
