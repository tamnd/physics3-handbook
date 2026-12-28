"""F4, Chapter 11, fig:grn-exr-free-end. The cord of exr:grn-free-end with a ring on a smooth pole at its end.

L = 1.20 m, FT = 6.0 N, a bag of 50 g at x' = 30 cm. G = x_</FT: the cord falls straight from the post to the bag,
24.5 mm down (asserted), and runs level from the bag to the ring. Drawn ten times deeper; the pole is upright at
x = L, the ring a small circle on it.
"""

from _f4_11 import BAG, FT, G0, L, bag, post

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

K, XP = 10, 0.30
D = BAG * G0 * XP / FT
assert round(1e3 * D, 1) == 24.5

ALT = ("A cord tied to a post on the left and, on the right, to a small ring that slides on an upright pole. A bag "
       "hangs a quarter of the way along. The cord runs straight down from the post to the bag, then level from the "
       "bag to the ring, which has slid down the pole to the height of the bag.")


@figure("f4-11-exr-free-end", size=(WIDE, 1.4), alt=ALT)
def free_end(c):
    f = ph.Frame(c, (0, L), (-0.5, 0.15), box=(0, 0, 3.6, 3.6 * 0.65 / L))
    c.path([f(0, 0), f(L, 0)], color="muted", width=style.CONSTR, dash="dashed")
    post(c, f(0, 0), "left")
    c.path([f(L + 0.012, -0.5), f(L + 0.012, 0.15)], color="ink", width=2.0)
    y = -K * D
    c.path([f(0, 0), f(XP, y), f(L, y)], color="accent", width=style.CURVE)
    c.circle(f(L + 0.012, y), 0.045, color="ink", width=style.VECTOR)
    bag(c, f(XP, y))
    c.label(f(XP, 0), "x'", pos="above", size="small", gap=3)
    c.text(f(L + 0.03, y), "ring", pos="right", size="small", gap=6)
    c.text(f(L + 0.03, 0.08), "smooth pole", pos="left", size="small", gap=6)
