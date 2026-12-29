"""F5, Chapter 9, fig:bvp-lab. The tones of a ruler on a table edge.

(a) A sketch: the table (tinted, edge at x = 0), the ruler lying on it with the free length L over the edge, pressed
down by a book near the edge, its bent shape (dashed), and the offset delta inside the clamp, exaggerated. (b) As
Example_rulerLab of lab_test.go (ruler_fit of _f5_09): 1/sqrt(f) against L for the simulated readings (dots), the
fitted line (L + delta)/sqrt(K) with K = 7820 Hz cm^2 and delta = 0.44 cm (accent), which crosses the axis at
L = -delta, and the fit through the origin, K = 7113 Hz cm^2 (dashed).
"""

import math

from _f5_09 import ruler_fit

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

L = [5, 6, 7, 8, 9, 10, 11, 12]
F = [265.9, 189.1, 139.6, 108.1, 89.2, 72.2, 59.2, 50.6]
K, DELTA, DK, DD = ruler_fit(L, F)
assert (f"{K:.0f}", f"{DK:.0f}", f"{DELTA:.2f}", f"{DD:.2f}") == ("7820", "126", "0.44", "0.07")
Y = [1 / math.sqrt(f) for f in F]
S0 = sum(x * y for x, y in zip(L, Y, strict=True)) / sum(x * x for x in L)
assert f"{1 / S0 ** 2:.0f}" == "7113"

ALT = ("Two panels side by side. Left, a sketch: a tinted table whose top ends at an edge, a thin ruler lying on it "
       "and sticking out to the right, a block labelled book pressing it down just left of the edge, a dashed copy "
       "of the free part bent downward, a dimension arrow L from the edge to the free end, and a short mark delta "
       "just inside the edge. Right, 1 over the square root of f, from 0 to 0.15, against L from -1 to 13 cm. "
       "Eight dots rise from about 0.061 at L = 5 to about 0.141 at L = 12. A solid accent line through them crosses "
       "the L axis just left of zero, at -0.44. A dashed line from the origin runs slightly steeper and misses the "
       "dots at the short lengths.")


@figure("f5-09-lab", size=(FULL, 2.4), panels=2, share=False, alt=ALT)
def lab_fig(a, b):
    a.region([(-2.0, -0.9), (0, -0.9), (0, 0), (-2.0, 0)], color="muted")
    a.segment((-2.0, 0), (0, 0), color="ink", width=style.VECTOR)
    a.segment((0, 0), (0, -0.9), color="ink", width=style.VECTOR)
    a.polygon([(-1.6, 0), (2.2, 0), (2.2, 0.06), (-1.6, 0.06)], color="ink", width=style.VECTOR)
    a.polygon([(-1.1, 0.06), (-0.15, 0.06), (-0.15, 0.5), (-1.1, 0.5)], color="ink", width=style.VECTOR)
    a.text((-0.62, 0.28), "book")
    xs = [i / 20 for i in range(45)]
    a.curve([(x, 0.03 - 0.5 * (x / 2.2) ** 2 * (3 - x / 2.2) / 2) for x in xs], color="ink", width=style.CTRL,
            dash="dashed")
    ph.dimension(a, (0, 0.06), (2.2, 0.06), "L", offset=0.35)
    a.segment((-0.3, -0.12), (0, -0.12), color="accent", width=style.CTRL)
    a.label((-0.15, -0.12), "\\delta", pos="below", color="accent")
    a.text((-1.0, -0.6), "table", color="mutedtext")
    a.caption = "the ruler on the table"
    g = ph.Frame(b, (-1.2, 13.2), (0, 0.16), box=(0, 0, 2.3, 1.8))
    g.axes("L", "1/\\sqrt{f}", "cm", "Hz^{-1/2}", xticks=[0, 4, 8, 12], yticks=[0, 0.05, 0.1, 0.15],
           grid=False, yat=-1.2)
    s = 1 / math.sqrt(K)
    g.curve(([-DELTA, 13], [0, s * (13 + DELTA)]), color="accent", width=style.CURVE)
    g.curve(([0, 13], [0, S0 * 13]), color="ink", width=style.CTRL, dash="dashed")
    for x, y in zip(L, Y, strict=True):
        g.point(x, y, r=1.9)
    g.point(-DELTA, 0, r=1.9, hollow=True, color="accent")
    b.label(g(-DELTA, 0), "-\\delta", pos="above", color="accent")
    b.text(g(6.5, 0.12), "fit with \u03b4", pos="above left", color="accent")
    b.text(g(3.0, 0.026), "\u03b4 = 0", pos="below right")
    b.caption = "the fit"
