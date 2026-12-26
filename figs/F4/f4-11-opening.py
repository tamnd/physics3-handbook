"""F4, Chapter 11, fig:grn-opening. An elastic cord under one bag and under two.

The cord of _f4_11: L = 1.20 m, FT = 6.0 N, bags of 50 g (F = 0.4905 N). The dip is drawn ten times deeper than
it is, on the same scale across and down. (a) One bag at 30 cm: two straight pieces that meet under the bag,
18.4 mm down (asserted). (b) Bags at 30 cm and 80 cm: 26.6 mm and 30.0 mm down (asserted), in the accent, and the
tent of each bag by itself dashed, 18.4 mm under the first and 21.8 mm under the second (asserted).
"""

from _f4_11 import BAG, L, bag, cord_dip, post

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

K = 10
ONE = [(0.30, BAG)]
TWO = [(0.30, BAG), (0.80, BAG)]
mm = lambda x, bags: 1e3 * float(cord_dip(x, bags))
assert round(mm(0.30, ONE), 1) == 18.4
assert [round(mm(0.30, TWO), 1), round(mm(0.80, TWO), 1)] == [26.6, 30.0]
assert [round(mm(0.30, TWO[:1]), 1), round(mm(0.80, TWO[1:]), 1)] == [18.4, 21.8]

ALT = ("(a) A cord stretched level between two posts, 1.2 metres apart, pulled down by one bag a quarter of the way "
       "along: it is two straight pieces that meet at the bag, 18.4 millimetres below the level line. (b) The same "
       "cord with a second bag at 80 centimetres: three straight pieces, 26.6 and 30.0 millimetres down under the "
       "bags, and two dashed tents, one for each bag by itself, that add up to the cord.")


def frame(c):
    f = ph.Frame(c, (0, L), (-0.36, 0.04), box=(0, 0, 2.4, 0.8))
    c.path([f(0, 0), f(L, 0)], color="muted", width=style.CONSTR, dash="dashed")
    post(c, f(0, 0), "left")
    post(c, f(L, 0), "right")
    return f


def cord(c, f, bags, color="accent", dash="solid", width=style.CURVE):
    xs = [0.0] + sorted(x for x, _ in bags) + [L]
    c.path([f(x, -K * float(cord_dip(x, bags))) for x in xs], color=color, width=width, dash=dash)


@figure("f4-11-opening", size=(FULL, 1.5), panels=2, share=True, alt=ALT)
def opening(a, b):
    f = frame(a)
    cord(a, f, ONE)
    bag(a, f(0.30, -K * float(cord_dip(0.30, ONE))))
    a.label(f(0.30, -K * float(cord_dip(0.30, ONE))), f"{mm(0.30, ONE):.1f}\\,\\mathrm{{mm}}", pos="below left",
            size="small", gap=6)
    a.caption = "one bag"

    g = frame(b)
    for one in TWO:
        cord(b, g, [one], color="ink", dash="dashed", width=style.CTRL)
    cord(b, g, TWO)
    for x, pos in ((0.30, "below left"), (0.80, "below right")):
        d = float(cord_dip(x, TWO))
        bag(b, g(x, -K * d))
        b.label(g(x, -K * d), f"{1e3 * d:.1f}\\,\\mathrm{{mm}}", pos=pos, size="small", gap=6)
    b.caption = "two bags"
