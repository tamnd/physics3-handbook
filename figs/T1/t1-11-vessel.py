"""T1, Chapter 11, fig:mxr-vessel. Water warmed in a sealed steel bottle, and the two steps that give its pressure.

(a) A drawing of a sealed steel bottle filled with water. (b) A sketch of the pressure against the volume, not to
scale: from the state 1 the water warms by 1 K at a fixed pressure and grows by V alpha_V dT to the state 2; then
at a fixed temperature a rise of the pressure of alpha_V dT/kappa_T squeezes it back to its first volume, at 3,
straight above 1. With alpha_V and kappa_T of water at 298.15 K from _t1_11.water() the rise is 5.69 bar. Asserted.
"""

from _t1_11 import METAL, WATER, at, water

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

R0 = at(water(), 298.15)
DP = R0["alpha"] / R0["kappa"]
assert round(DP / 1e5, 2) == 5.69

ALT = ("Two panels. (a) A drawing of a steel bottle with thick walls and a screwed cap, filled to the top with "
       "water. (b) A sketch of the pressure against the volume, with no scale. From the point 1 a horizontal "
       "arrow at a fixed pressure goes right to the point 2, marked with the growth of the volume, V alpha d T. "
       "From 2 a curved arrow at a fixed temperature goes up and to the left to the point 3, straight above 1, "
       "marked with the rise of the pressure, alpha d T over kappa. A dashed vertical line joins 1 and 3, the "
       "warming at a fixed volume.")


@figure("t1-11-vessel", size=(FULL, 2.2), panels=2, ratios=(1, 2.2), share=False, alt=ALT)
def vessel(a, b):
    a.rounded_rect(0.0, 0.0, 1.0, 1.8, 0.15, fill=METAL, color="ink", width=style.VECTOR)
    a.rounded_rect(0.1, 0.1, 0.9, 1.7, 0.08, fill=WATER, color="ink", width=style.CTRL)
    a.rounded_rect(0.3, 1.8, 0.7, 2.05, 0.03, fill=METAL, color="ink", width=style.VECTOR)
    a.text((0.5, 0.85), "water", pos="center")
    a.text((1.0, 1.4), "steel", pos="right", gap=3)
    a.caption = "sealed bottle"
    f = ph.Frame(b, (0, 10), (0, 6), box=(0, 0, 3.2, 1.9))
    f.axes("V", "p", "", "", xticks=[], yticks=[], grid=False, over=0.12)
    p1, p2, p3 = (4.3, 1.5), (7.6, 1.5), (4.3, 4.8)
    b.path([f(*p1), f(*p3)], color="muted", width=style.CONSTR, dash="dashed")
    b.path([f(*p1), f(*p2)], color="series5", width=style.CURVE, arrow="->")
    b.path(f.fn(lambda v: 1.5 + 3.3 * (7.6 - v) ** 1.6 / 3.3 ** 1.6, 4.3, 7.6)[::-1], color="series1",
           width=style.CURVE, arrow="->")
    for p, n, pos in ((p1, "1", "below left"), (p2, "2", "below right"), (p3, "3", "above left")):
        f.point(*p, n, pos=pos, r=1.9)
    b.label(f(5.95, 1.5), r"V\alpha_V\,\mathrm{d}T", pos="below", gap=3)
    b.label(f(6.4, 3.0), r"\alpha_V\,\mathrm{d}T/\kappa_T", pos="above right", gap=3)
    b.text(f(4.3, 3.2), "fixed volume", pos="left", gap=3)
    b.caption = "two steps"
