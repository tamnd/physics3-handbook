"""F3, Chapter 2, fig:ser-binomial. The binomial rule (1 + x)^n = 1 + nx for n = 1/2, -1 and -2.

One panel for each n, x from -0.5 to 0.5: the exact (1 + x)^n solid, the line 1 + nx dashed, both through the dot
(0, 1), where the line has the slope n of the curve (asserted by a central difference). The gap at x = 0.5 is drawn
in the accent: 1.2247 against 1.25, 0.6667 against 0.5, and 0.4444 against 0 (asserted). The gap grows as x^2: it is
close to n(n - 1) x^2/2 for small x (asserted at x = 0.01 to 3 percent). The curve for n = -2 is cut at y = 2.5.
"""

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

YH = 2.5
CASES = ((0.5, "\\tfrac{1}{2}", "\\sqrt{1 + x}", "1 + x/2", (-0.3, "below right"), (0.3, "above left"),
          (1.2247, 1.25)),
         (-1.0, "-1", "1/(1 + x)", "1 - x", (-0.25, "above right"), (0.25, "below left"), (0.6667, 0.5)),
         (-2.0, "-2", "1/(1 + x)^2", "1 - 2x", (-0.15, "above right"), (0.1, "below left"), (0.4444, 0.0)))

for n, *_, (ex, ln) in CASES:
    assert round(1.5 ** n, 4) == ex and abs(1 + n * 0.5 - ln) < 1e-12
    d = 1e-6
    assert abs(((1 + d) ** n - (1 - d) ** n) / (2 * d) - n) < 1e-8
    x = 0.01
    assert abs(((1 + x) ** n - 1 - n * x) / (n * (n - 1) * x ** 2 / 2) - 1) < 0.03

ALT = ("Three graphs side by side, each for x from minus 0.5 to 0.5, with a solid curve, a dashed straight line and a "
       "dot at x = 0, y = 1, where the two touch. For n = one half the curve is the square root of 1 plus x, and the "
       "line 1 plus x over 2 stays just above it; at x = 0.5 they are 1.2247 and 1.25. For n = minus 1 the curve is "
       "1 over 1 plus x, and the line 1 minus x lies below it on both sides; at x = 0.5 they are 0.6667 and 0.5. For "
       "n = minus 2 the curve is 1 over (1 plus x) squared, which climbs steeply at the left, and the line 1 minus 2 x "
       "lies below it; at x = 0.5 they are 0.4444 and 0. A short bar at x = 0.5 marks the gap in each graph.")


@figure("f3-02-binomial", size=(FULL, 2.3), panels=3, share=True, alt=ALT)
def binomial(*cs):
    xs = np.linspace(-0.5, 0.5, 201)
    for c, (n, name, cl, ll, (xc, pc), (xl, pl), (ex, ln)) in zip(cs, CASES, strict=True):
        f = ph.Frame(c, (-0.5, 0.5), (0, YH), box=(0, 0, 3.0, 3.6))
        f.axes("x", "", xticks=[-0.5, 0, 0.5], yticks=[0, 1, 2])
        ys = (1 + xs) ** n
        keep = ys <= YH
        if not keep.all():                  # cut the curve where it crosses YH
            k = int(np.argmax(keep))
            x0 = (YH ** (1 / n)) - 1
            xk, yk = np.concatenate(([x0], xs[k:])), np.concatenate(([YH], ys[k:]))
        else:
            xk, yk = xs, ys
        f.curve((xk, yk), color="ink")
        f.curve((xs, 1 + n * xs), color="ink", width=style.VECTOR, dash="dashed")
        c.segment(f(0.5, ln), f(0.5, ex), color="accent", width=2.0)
        f.point(0, 1, r=2.0)
        c.label(f(xc, (1 + xc) ** n), cl, pos=pc, gap=3)
        c.label(f(xl, 1 + n * xl), ll, pos=pl, gap=3)
        c.caption = f"$n = {name}$"
