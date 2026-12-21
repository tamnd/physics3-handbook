"""F3, Chapter 3, fig:itg-strips. Left sums of strips under the force of a spring.

The spring of ex:itg-spring: F = k x with k = 200 N/m, from 0 to 0.10 m. The left sums with 4, 8 and 32 strips are
0.75, 0.875 and 0.96875 J, against the exact 1.00 J (asserted); the figure draws the strips and the line.
"""

import numpy as np
from _f3_03 import K, X1

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

NS = (4, 8, 32)


def left_sum(n: int) -> float:
    h = X1 / n
    return float(sum(K * (i * h) * h for i in range(n)))


assert np.allclose([left_sum(n) for n in NS], (0.75, 0.875, 0.96875))

ALT = ("Three graphs side by side, each of the force F in newtons, from 0 to 20, against the stretch x in metres, "
       "from 0 to 0.10. In each, a straight line rises from the origin to 20 newtons at 0.10 metres, and shaded "
       "rectangles of equal width stand under it, each as tall as the line at its left edge, so that they form a "
       "staircase below the line. (a) 4 rectangles, with large triangles of gap above them. (b) 8 rectangles. "
       "(c) 32 rectangles, which fill almost all of the triangle under the line.")


@figure("f3-03-strips", size=(FULL, 1.9), panels=3, share=False, alt=ALT)
def strips(*cs):
    for c, n in zip(cs, NS, strict=True):
        f = ph.Frame(c, (0, X1), (0, 20), box=(0, 0, 1.6, 1.4))
        f.axes("x", "F", "m", "N", xticks=[0, 0.05, 0.10], yticks=[0, 10, 20], grid=False)
        h = X1 / n
        for i in range(n):
            x0, y = i * h, K * i * h
            if y > 0:
                c.region([f(x0, 0), f(x0 + h, 0), f(x0 + h, y), f(x0, y)], edge="muted",
                         width=style.CONSTR if n < 32 else 0.2)
        f.curve(lambda x: K * x, 0, X1)
        c.caption = f"{n} strips"
