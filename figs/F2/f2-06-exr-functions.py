"""F2, Chapter 6, fig:prp-exr-functions (exr:prp-functions). Four functions, one to a panel captioned with the
function, each with a dot on the curve at the estimate of its input and a dashed line from the dot down to the
horizontal axis: (a) y = ln x from 0.5 to 4, dot at x = 2; (b) y = e^x from 0 to 2.5, dot at x = 1.5; (c) y = x^3
from 0 to 3, dot at x = 2; (d) y = cos theta from 0 to 90 degrees, dot at 60 degrees. The figure gives only the
inputs: no output values or uncertainties are printed. The asserts keep each dot inside its range and each curve
inside its frame.
"""

import math

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

PANELS = (
    # function, x range, dot, y range, x ticks, y ticks, x name, x tick labels, caption
    (math.log, (0.5, 4.0), 2.0, (-1.0, 1.6), (1, 2, 3, 4), (-1, 0, 1), "x", None, r"y = \ln x"),
    (math.exp, (0.0, 2.5), 1.5, (0.0, 13.0), (0, 1, 2), (0, 5, 10), "x", None, r"y = e^x"),
    (lambda x: x ** 3, (0.0, 3.0), 2.0, (0.0, 28.0), (0, 1, 2, 3), (0, 10, 20), "x", None, r"y = x^3"),
    (lambda t: math.cos(math.radians(t)), (0.0, 90.0), 60.0, (0.0, 1.1), (0, 30, 60, 90), (0, 0.5, 1), r"\theta",
     (r"0^\circ", r"30^\circ", r"60^\circ", r"90^\circ"), r"y = \cos\theta"),
)

for fn, (x0, x1), xd, (y0, y1), *_ in PANELS:
    assert x0 < xd < x1
    assert all(y0 <= fn(x0 + (x1 - x0) * k / 100) <= y1 for k in range(101))

ALT = ("Four small plots side by side, each captioned with its function and showing the curve with one dot on it "
       "and a dashed line from the dot down to the horizontal axis. (a) y = ln x from x = 0.5 to 4, rising and bending over, with the dot at x = 2. (b) y = e to "
       "the x from 0 to 2.5, rising ever faster, with the dot at x = 1.5. (c) y = x cubed from 0 to 3, with the dot at "
       "x = 2. (d) y = cos theta from 0 to 90 degrees, falling from 1 to 0, with the dot at 60 degrees.")


@figure("f2-06-exr-functions", size=(FULL, 1.7), panels=4, share=False, alt=ALT)
def exr_functions(*cs):
    for c, (fn, (x0, x1), xd, (y0, y1), xt, yt, xn, xtl, lab) in zip(cs, PANELS):
        f = ph.Frame(c, (x0, x1), (y0, y1), box=(0, 0, 1.3, 1.3))
        f.axes(xn, "y", "", "", xticks=xt, yticks=yt, xticklabels=xtl, grid=False, over=0.08)
        f.curve(fn, x0, x1, color="ink", width=style.CURVE)
        c.segment(f(xd, y0), f(xd, fn(xd)), color="muted", width=style.CTRL, dash="dashed")
        c.point(f(xd, fn(xd)), color="accent", r=2.2)
        c.caption = f"${lab}$"
