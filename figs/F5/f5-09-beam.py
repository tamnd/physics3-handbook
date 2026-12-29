"""F5, Chapter 9, fig:bvp-beam. The beam clamped at x = 0 and free at x = 1.

(a) As Example_beam of beam_test.go (beam_end and levels of _f5_09): the determinant of the two shots over cosh b,
in 200 RK4 steps, against b from 0 to 12 in steps of 0.05, which is (sech b + cos b)/2, and its zeros 1.8751,
4.6941, 7.8548 and 10.9955 (dots). (b) The shapes of the first three modes from the two shots in closed form,
y = q2 u - p2 v with u = (cosh bx - cos bx)/2b^2 and v = (sinh bx - sin bx)/2b^3, scaled to 1 at the free end.
"""

import math

from _f5_09 import beam_end, levels

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

BS = [0.05 * i for i in range(241)]
DS = [beam_end(b, 200) for b in BS]
assert all(abs(d - (1 / math.cosh(b) + math.cos(b)) / 2) < 1e-6 for b, d in zip(BS, DS, strict=True))
ROOTS = levels(lambda b: beam_end(b, 200), 0.5, 12, 0.1, 1e-12)
assert [f"{r:.10f}" for r in ROOTS] == ["1.8751040688", "4.6940911448", "7.8547575939", "10.9955415711"]
assert f"{(ROOTS[1] / ROOTS[0]) ** 2:.3f}" == "6.267"


def shape(b):
    p2 = (math.cosh(b) + math.cos(b)) / 2
    q2 = (math.sinh(b) + math.sin(b)) / (2 * b)

    def y(x):
        u = (math.cosh(b * x) - math.cos(b * x)) / (2 * b * b)
        v = (math.sinh(b * x) - math.sin(b * x)) / (2 * b ** 3)
        return q2 * u - p2 * v

    xs = [i / 100 for i in range(101)]
    top = y(1)
    return xs, [y(x) / top for x in xs]


SHAPES = [shape(b) for b in ROOTS[:3]]
for k, (xs, ys) in enumerate(SHAPES):
    assert sum(1 for i in range(2, 101) if ys[i - 1] * ys[i] < 0) == k
    assert max(abs(v) for v in ys) <= 1 + 1e-9

ALT = ("Two plots side by side. Left, D over cosh b, from -0.6 to 1, against b from 0 to 12. The curve starts at 1, "
       "falls through zero near b = 1.9, and then swings like a cosine of amplitude one half about zero, crossing "
       "near 4.7, 7.9 and 11.0. Four dots mark the crossings. Right, the deflection y from -1 to 1 against x from 0 "
       "to 1. Three curves start flat at the clamp at x = 0 and end at 1 at the free end. The first rises smoothly. "
       "The second dips below zero near the middle and crosses once. The third crosses twice.")


@figure("f5-09-beam", size=(FULL, 2.4), panels=2, share=False, alt=ALT)
def beam_fig(a, b):
    g = ph.Frame(a, (0, 12.4), (-0.65, 1.1), box=(0, 0, 2.3, 1.8))
    g.axes("b", "D/\\cosh b", "", "", xticks=[0, 2, 4, 6, 8, 10, 12], yticks=[-0.5, 0, 0.5, 1], grid=False)
    g.curve(([0, 12.4], [0, 0]), color="grey", width=style.CONSTR)
    g.curve((BS, DS), color="accent", width=style.CURVE)
    for r in ROOTS:
        g.point(r, 0, r=2.0)
    a.caption = "the determinant of the two shots"
    h = ph.Frame(b, (0, 1.1), (-1.15, 1.15), box=(0, 0, 2.3, 1.8))
    h.axes("x", "y", "", "", xticks=[0, 0.5, 1], yticks=[-1, 0, 1], grid=False)
    h.curve(([0, 1.1], [0, 0]), color="grey", width=style.CONSTR)
    for (xs, ys), color, dash in zip(SHAPES, ("accent", "ink", "ink"), ("solid", "solid", "dashed"), strict=True):
        h.curve((xs, ys), color=color, width=style.CURVE, dash=dash)
    b.text(h(0.93, 0.98), "mode 1", pos="above left", color="accent")
    b.text(h(0.5, -0.75), "mode 2", pos="below")
    b.text(h(0.3, 0.76), "mode 3", pos="above")
    b.caption = "the first three modes"
