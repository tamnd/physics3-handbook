"""S15, Chapter 7, fig:mom-k-lost (sec:mom-sticky). The fraction of the kinetic energy that a sticky collision keeps
when cart 2 is at rest before the hit, K'/K = m_1 / (m_1 + m_2), against the ratio of the masses m_2 / m_1 from 0
to 3. Two points: the carts of ex:mom-sticky (m_2 / m_1 = 0.5, two thirds kept) and two equal masses (half kept).
"""

from _s15_07a import S_K, S_KP, S_M1, S_M2, kept

from phb.figlib import figure
from phb.figlib import physics as ph

R_EX = S_M2 / S_M1
assert R_EX == 0.5 and abs(kept(R_EX) - S_KP / S_K) < 1e-12 and kept(1.0) == 0.5

ALT = ("A graph of K prime over K, from 0 to 1, against m 2 over m 1, from 0 to 3. A curve starts at 1 on the "
       "left and falls more and more slowly, to 0.25 at the right end. A dot on the curve at m 2 over m 1 = 0.5 is "
       "marked the carts, and a dot at 1 is marked equal masses.")


@figure("s15-07-k-lost", size=(2.9, 1.7), alt=ALT)
def k_lost(c):
    f = ph.Frame(c, (0, 3.0), (0, 1.0), box=(0.0, 0.0, 2.0, 1.2))
    f.axes("m_2/m_1", "K'/K", xticks=[0, 1, 2, 3], yticks=[0, 0.5, 1], grid=False, over=(0.15, 0.12))
    f.curve(kept, 0.0, 3.0)
    for r, words, pos in ((R_EX, "the carts", "above right"), (1.0, "equal masses", "above right")):
        p = f(r, kept(r))
        c.point(tuple(p), color="accent")
        c.text(tuple(p), words, pos=pos, gap=3)
