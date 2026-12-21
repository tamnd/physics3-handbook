"""F3, Chapter 3, fig:itg-signed-area. The area with a sign: the force F = -k x of a spring on a block.

k = 200 N/m, the block moves from x = -0.05 m to x = 0.10 m. The area left of the natural length is
+k (0.05)^2/2 = +0.25 J and the area right of it -k (0.10)^2/2 = -1.00 J, the numbers of the text (asserted).
"""

from _f3_03 import K

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

A, B = -0.05, 0.10
POS, NEG = K * A * A / 2, -K * B * B / 2
assert abs(POS - 0.25) < 1e-12 and abs(NEG + 1.00) < 1e-12

ALT = ("A graph of the force F in newtons, from -20 to 10, against the position x in metres, from -0.05 to 0.10. A "
       "straight line falls from 10 newtons at -0.05 metres, through zero at the origin, to -20 newtons at 0.10 "
       "metres. The small triangle left of the origin lies above the axis, is shaded dark and is labelled plus 0.25 J. "
       "The large triangle right of the origin lies below the axis, is shaded light and is labelled minus 1.00 J.")


@figure("f3-03-signed-area", size=(WIDE, 2.4), alt=ALT)
def signed(c):
    f = ph.Frame(c, (A, B), (-20, 10), box=(0, 0, 3.0, 2.0))
    f.axes("x", "F", "m", "N", xticks=[-0.05, 0, 0.05, 0.10], yticks=[-20, -10, 0, 10], xat=0, yat=0,
           xticklabels=["-0.05", "", "0.05", "0.10"], grid=False)
    c.region([f(A, 0), f(0, 0), f(A, -K * A)], k=style.REGION_STRONG)
    c.region([f(0, 0), f(B, 0), f(B, -K * B)], color="ink", k=0.88)
    f.curve(lambda x: -K * x, A, B)
    c.label(f(-0.032, 2.6), "+0.25\\ \\mathrm{J}", pos="above left")
    c.label(f(0.068, -6.0), "-1.00\\ \\mathrm{J}", pos="center")
