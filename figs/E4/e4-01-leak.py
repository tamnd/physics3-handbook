"""E4, Chapter 1, fig:bnd-leak. How a field dies in a slot and in a pipe.

(a) Units with w = 1: a slot 0 < x < 1 between grounded walls, its mouth z = 0 at V0 = 1, depth z drawn downward.
The closed form of eq:bnd-slot, V = (2/pi) arctan(sin(pi x)/sinh(pi z)), equipotentials 0.1 to 0.9. Asserted
against the series (4/pi) sum over odd n of sin(n pi x) e^{-n pi z}/n at 20 points, to 1e-9.
(b) The decay of the field on the centre line, log10 against the depth z in mm: a slot of width 10 mm,
e^{-pi z/w} (dashed); a pipe of radius 5 mm, e^{-2.405 z/a} (ink) and the term m = 1, e^{-3.832 z/a} (thin).
Dots where each first reaches 1e-3: 22.0 mm and 14.36 mm (asserted).
"""

import math

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph


def slot(x, z):
    if z <= 0:
        return 1.0 if 0 < x < 1 else 0.0
    return 2 / math.pi * math.atan2(math.sin(math.pi * x), math.sinh(math.pi * z))


def series(x, z, nmax=401):
    return 4 / math.pi * sum(math.sin(n * math.pi * x) * math.exp(-n * math.pi * z) / n
                             for n in range(1, nmax + 1, 2))


for i in range(20):
    x, z = 0.05 + 0.045 * i, 0.1 + 0.05 * i
    assert abs(slot(x, z) - series(x, z)) < 1e-9

W, A = 10.0, 5.0
J01, J11 = 2.405, 3.832
RATES = (math.pi / W, J01 / A, J11 / A)
LN = math.log(1000)
Z_SLOT, Z_PIPE = LN / RATES[0], LN / RATES[1]
assert abs(Z_SLOT - 22.0) < 0.05 and abs(Z_PIPE - 14.36) < 0.005

ALT = ("(a) A slot drawn as two thick vertical walls with the mouth at the top, at V0, and the depth going down. "
       "Nine equipotentials from 0.9 near the mouth to 0.1 deeper down arch across the slot; they crowd near the "
       "top and are spaced out further down. (b) The logarithm of the field against the depth from 0 to 40 "
       "millimetres: three straight falling lines. The dashed line for the slot is the shallowest, the ink line "
       "for the pipe is steeper, and a thin line for the next pipe term is steepest. A horizontal line at minus "
       "three is met by the pipe at a dot near 14 millimetres and by the slot at a dot near 22.")


@figure("e4-01-leak", size=(FULL, 2.2), panels=2, ratios=(0.8, 1.2), share=False, alt=ALT)
def leak(a, b):
    a.view(-0.4, 1.4, -1.6, 0.25)
    for k in range(1, 10):
        for p in ph.contour(lambda x, y: slot(x, -y), (0.0, 1.0, -1.5, 0.0), k / 10, n=180):
            a.path(p, color="ink", width=style.VECTOR)
    for x in (0.0, 1.0):
        a.segment((x, 0.0), (x, -1.5), color="ink", width=style.CURVE * 2)
    a.segment((0.0, 0.0), (1.0, 0.0), color="accent", width=style.CURVE)
    a.label((0.5, 0.0), "V_0", pos="above", color="accent")
    a.arrow((1.2, -0.2), (1.2, -0.8), color="muted", label="z", pos="right")
    a.caption = "a slot"

    f = ph.Frame(b, (0.0, 40.0), (-5.0, 0.0), box=(0, 0, 3.2, 1.8))
    f.axes("z", "\\log_{10}(E/E_0)", "mm", "", xticks=[0, 10, 20, 30, 40], yticks=[-5, -4, -3, -2, -1, 0],
           grid=False)
    b.segment(f(0, -3), f(40, -3), color="light", width=style.GRID)
    f.curve(lambda z: -RATES[0] * z / math.log(10), 0.0, 5 * math.log(10) / RATES[0], color="ink", dash="dashed")
    f.curve(lambda z: -RATES[1] * z / math.log(10), 0.0, 5 * math.log(10) / RATES[1], color="ink")
    f.curve(lambda z: -RATES[2] * z / math.log(10), 0.0, 5 * math.log(10) / RATES[2], color="muted",
            width=style.VECTOR)
    f.point(Z_SLOT, -3, color="accent")
    f.point(Z_PIPE, -3, color="accent")
    b.caption = "slot and pipe"
