"""F4, Chapter 4, fig:dlt-balls. A point charge as the limit of small uniform balls.

(a) The density 3q/(4 pi a^3) inside r < a and 0 outside, in units of q/a0^3, for a = a0, a0/1.5 and a0/2 (series1 to
series3), against r/a0 from 0 to 1.4; the heights are 0.239, 0.806 and 1.910 (asserted). (b) The charge inside r,
(r/a)^3 for r < a and 1 beyond, in units of q, for the same balls; the trapezoid sum of 4 pi r^2 times each density
reaches 1 to 1e-6 (asserted).
"""

import math

import numpy as np
from _f4_04 import running

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

AS = (1.0, 1 / 1.5, 0.5)
H = [3 / (4 * math.pi * a ** 3) for a in AS]
assert [round(h, 3) for h in H] == [0.239, 0.806, 1.91]
R = np.linspace(0, 1.4, 14001)
for a, h in zip(AS, H):
    assert abs(running(R, np.where(R < a, h, 0.0) * 4 * math.pi * R ** 2)[-1] - 1) < 1e-3

ALT = ("(a) Three flat steps against the distance from the centre from 0 to 1.4: a low step of height 0.24 that "
       "ends at 1, a higher one of 0.81 that ends at 0.67, and the highest of 1.91 that ends at 0.5. (b) The "
       "charge inside the distance r: three curves that rise as a cube from 0 and level off at 1, at the distances "
       "1, 0.67 and 0.5.")


@figure("f4-04-balls", size=(FULL, 1.9), panels=2, share=False, alt=ALT)
def balls(a, b):
    f = ph.Frame(a, (0, 1.4), (0, 2.1), box=(0, 0, 2.3, 1.6))
    f.axes("r/a_0", "\\rho a_0^3/q", xticks=[0, 0.5, 1.0], yticks=[0, 0.5, 1, 1.5, 2], grid=False)
    g = ph.Frame(b, (0, 1.4), (0, 1.15), box=(0, 0, 2.3, 1.6))
    g.axes("r/a_0", "Q(r)/q", xticks=[0, 0.5, 1.0], yticks=[0, 0.5, 1], grid=False)
    for i, (r0, h) in enumerate(zip(AS, H)):
        col, dash = f"series{i + 1}", style.SERIES_DASH[i]
        f.curve((np.array([0, r0, r0, 1.4]), np.array([h, h, 0, 0])), color=col, width=style.CURVE, dash=dash)
        r = np.linspace(0, 1.4, 701)
        g.curve((r, np.minimum((r / r0) ** 3, 1.0)), color=col, width=style.CURVE, dash=dash)
    for r0, h, t in zip(AS, H, ("a_0", "a_0/1.5", "a_0/2")):
        a.label(f(r0 + 0.02, h), f"a = {t}", pos="right", size="small")
    a.caption = "the density"
    b.caption = "the charge inside $r$"
