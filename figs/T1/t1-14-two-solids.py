"""T1, Chapter 14, fig:stt-two-solids. The chance of each split of the quanta between two Einstein solids in contact.

(a) Three oscillators in each and 6 quanta. (b) 60 and 40 oscillators and 100 quanta. Asserted: the even split of (a)
has 100 of 462 ways, the peak of (b) is at 60, and the chance of nothing in A is 1.1e-24 there.
"""

from _t1_14 import bars, solid

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph


def split(na, nb, q):
    w = [solid(na, k) * solid(nb, q - k) for k in range(q + 1)]
    assert sum(w) == solid(na + nb, q)
    return [x / sum(w) for x in w]


SMALL, LARGE = split(3, 3, 6), split(60, 40, 100)
assert round(SMALL[3] * 462) == 100 and round(SMALL[0], 2) == 0.06
assert max(range(101), key=LARGE.__getitem__) == 60 and 1.0e-24 < LARGE[0] < 1.2e-24

ALT = ("Two bar charts of the chance against the number of quanta in solid A. (a) Three oscillators in each solid "
       "and 6 quanta: seven bars from 0.06 at 0 quanta over 0.22 at 3 quanta to 0.06 at 6 quanta. (b) 60 "
       "oscillators in A, 40 in B and 100 quanta: a narrow hill between 40 and 80 quanta with its top of 0.057 at "
       "60.")


@figure("t1-14-two-solids", size=(FULL, 2.5), panels=2, share=False, alt=ALT)
def two_solids(a, b):
    f = ph.Frame(a, (-0.6, 6.6), (0, 0.25), box=(0, 0, 2.1, 1.75))
    f.axes(r"q_\mathrm{A}", "P", "", "", xticks=[0, 1, 2, 3, 4, 5, 6], yticks=[0, 0.05, 0.10, 0.15, 0.20, 0.25],
           over=(0.05, 0.12))
    bars(a, f, range(7), SMALL, 0.76)
    a.caption = "3 and 3 oscillators"
    g = ph.Frame(b, (-1, 101), (0, 0.07), box=(0, 0, 2.1, 1.75))
    g.axes(r"q_\mathrm{A}", "P", "", "", xticks=[0, 20, 40, 60, 80, 100], yticks=[0, 0.02, 0.04, 0.06],
           over=(0.05, 0.12))
    bars(b, g, range(101), [p if p > 1e-5 else 0 for p in LARGE], 0.86)
    b.path([g(0, 0.012), g(0, 0.0012)], color="ink", width=style.CTRL, arrow="->")
    b.label(g(1, 0.012), r"P = 10^{-24}", pos="above right", gap=2, size="footnotesize")
    b.caption = "60 and 40 oscillators"
