"""F4, Chapter 8, fig:stl-gram (ex:stl-gram). Making x^2 orthogonal to 1 with two weights.

(a) The weight 1 on -1 <= x <= 1: x^2 - 1/3 (accent), with the regions between it and the axis tinted; the area
above the axis equals the area below (asserted: 0.2566 each, 4/(9 sqrt 3)). (b) The weight exp(-x^2) on the whole
line, drawn on -3 <= x <= 3 (dashed), and (x^2 - 1/2) exp(-x^2) (accent), with the regions tinted; the areas again
cancel (asserted on -6 <= x <= 6: 0.4289 each).
"""

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

XA = np.linspace(-1, 1, 801)
YA = XA ** 2 - 1 / 3
XB = np.linspace(-3, 3, 1201)
YB = (XB ** 2 - 0.5) * np.exp(-XB ** 2)
WB = np.exp(-XB ** 2)
XW = np.linspace(-6, 6, 4801)
for xs, ys, area in ((XA, YA, 0.2566), (XW, (XW ** 2 - 0.5) * np.exp(-XW ** 2), 0.4289)):
    up = float(np.trapezoid(np.clip(ys, 0, None), xs))
    down = float(np.trapezoid(np.clip(-ys, 0, None), xs))
    assert round(up, 4) == round(down, 4) == area

ALT = ("(a) On x from minus 1 to 1, a highlighted bowl, x squared minus one third, below the axis in the middle "
       "and above it near the two ends; the tinted part below the axis has the same area as the two tinted parts "
       "above it. (b) On x from minus 3 to 3, a dashed bell curve for the weight e to the minus x squared, and a "
       "highlighted curve that dips to minus one half at x = 0, rises above the axis beyond x = 0.71 and fades out "
       "past 2; again the tinted areas above and below the axis are equal.")


def tint_between(c, f, xs, ys):
    """Tint the regions between the curve and the axis, one region per sign."""
    sign = ys >= 0
    start = 0
    for i in range(1, len(xs) + 1):
        if i == len(xs) or sign[i] != sign[start]:
            seg = [f(xs[start], 0.0)] + [f(x, y) for x, y in zip(xs[start:i], ys[start:i])] + [f(xs[i - 1], 0.0)]
            c.region(seg, color="accent")
            start = i


@figure("f4-08-gram", size=(FULL, 1.9), panels=2, share=False, alt=ALT)
def gram(a, b):
    f = ph.Frame(a, (-1, 1), (-0.45, 0.75), box=(0, 0, 2.2, 1.4))
    f.axes("x", "", "", "", xticks=[-1, 0, 1], yticks=[-1 / 3, 0, 2 / 3], yticklabels=["-1/3", "0", "2/3"],
           grid=False, xat=0)
    tint_between(a, f, XA[::4], YA[::4])
    f.curve((XA, YA), color="accent", width=style.CURVE)
    a.label(f(0.9, 0.9 ** 2 - 1 / 3), "x^2 - 1/3", pos="left", size="small", gap=4)
    a.caption = "the weight $1$"

    g = ph.Frame(b, (-3, 3), (-0.6, 1.1), box=(0, 0, 2.2, 1.4))
    g.axes("x", "", "", "", xticks=[-3, 0, 3], yticks=[-0.5, 0, 1], grid=False, xat=0)
    g.curve((XB, WB), color="ink", width=style.VECTOR, dash="dashed")
    tint_between(b, g, XB[::6], YB[::6])
    g.curve((XB, YB), color="accent", width=style.CURVE)
    b.label(g(0.5, float(np.exp(-0.25))), "e^{-x^2}", pos="above right", size="small", gap=3)
    b.label(g(0.0, -0.5), "(x^2 - 1/2)\\,e^{-x^2}", pos="right", size="small", gap=6)
    b.caption = "the weight $e^{-x^2}$"
