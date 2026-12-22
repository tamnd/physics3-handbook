"""T1, Chapter 3, fig:hwk-area. The work as an area on the p-V diagram.

(a) An expansion along p = 2/V (any units) from V1 = 0.8 to V2 = 2.8. The tinted area under the path is the work
that the gas does, -W. A thin strip of width dV and height p has the area p dV. (b) A closed cycle with the shape of
the cycle of exr:gas-cycle: left at a fixed pressure, up at a fixed volume, and back along p = 2/V. It runs
clockwise, and the tinted area inside is the net work that the gas does in one turn. Asserted: the corner of (b) at
the bottom right lies on the curve.
"""

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

K = 2.0
A, B = 0.8, 2.8
LOW = 0.8
assert abs(K / 2.5 - LOW) < 1e-12

ALT = ("Two graphs of pressure against volume. (a) A falling curve runs from V1 to V2, with an arrow to the right. "
       "The area under it, down to the volume axis, is tinted and marked minus W. A thin upright strip inside it is "
       "marked p for its height and d V for its width. (b) A closed path runs clockwise: left along a level line, "
       "up along an upright line, and back down along a falling curve. The area inside it is tinted and marked "
       "minus W.")


def frame(c, ticks, labels):
    f = ph.Frame(c, (0, 3.3), (0, 3.2), box=(0, 0, 2.2, 1.8))
    f.axes("V", "p", xticks=ticks, yticks=[], xticklabels=labels, grid=False, over=0.15)
    return f


@figure("t1-03-area", size=(FULL, 2.3), panels=2, alt=ALT)
def area(a, b):
    f = frame(a, [A, B], ["V_1", "V_2"])
    curve = f.fn(lambda v: K / v, A, B)
    a.region([f(A, 0), *curve, f(B, 0)], color="accent")
    s0, s1 = 1.6, 1.72
    a.region([f(s0, 0), f(s0, K / s0), f(s1, K / s1), f(s1, 0)], color="accent", k=style.REGION_STRONG)
    a.path(curve, color="accent", width=style.CURVE)
    a.arrow(f(2.3, K / 2.3), f(2.45, K / 2.45), color="accent", width=style.CURVE)
    a.label(f(s0, 0.55 * K / s0), "p", pos="left", gap=2)
    a.label(f((s0 + s1) / 2, 0), r"\mathrm{d}V", pos="above", gap=2)
    a.label(f(2.2, 0.45), "-W", pos="center")
    for v in (A, B):
        a.path([f(v, 0), f(v, K / v)], color="accent", width=style.CTRL)
    a.caption = "expansion"
    g = frame(b, [], None)
    top = g.fn(lambda v: K / v, A, 2.5)
    loop = [g(2.5, LOW), g(A, LOW), *top]
    b.region(loop, color="accent")
    b.path(loop, color="accent", width=style.CURVE, closed=True)
    b.arrow(g(1.75, LOW), g(1.55, LOW), color="accent", width=style.CURVE)
    b.arrow(g(A, 1.5), g(A, 1.75), color="accent", width=style.CURVE)
    b.arrow(g(1.6, K / 1.6), g(1.75, K / 1.75), color="accent", width=style.CURVE)
    b.label(g(1.2, 1.15), "-W", pos="center")
    b.caption = "cycle"
