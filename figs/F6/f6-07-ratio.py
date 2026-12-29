"""F6, Chapter 7, fig:hyp-ratio. The log of the likelihood ratio against the count.

ln lambda(n) = n ln(1 + s/b) - s for the background b = 4.2 and three signals, s = 2, 8 and 20, for n from 0 to
25. Each line rises with n, so each orders the counts in the same way as n itself. The dots are the integer
counts for s = 8; the line crosses zero between 7 and 8, and at n = 12 it is 4.80.
"""
import math

from _f6_07 import B, N, S

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph


def lr(n, s):
    """ln of the likelihood ratio of n counts for the signal s on the background B."""
    return n * math.log1p(s / B) - s


assert round(lr(7, S), 4) == -0.5355 and round(lr(8, S), 4) == 0.5308 and round(lr(N, S), 4) == 4.7962
assert round(math.log1p(S / B), 4) == 1.0664

ALT = ("Three straight rising lines of the log of the likelihood ratio against the count from 0 to 25, for "
       "signals of 2, 8 and 20 on the background 4.2. They start at minus 2, minus 8 and minus 20 at zero counts "
       "and climb with slopes of about 0.4, 1.1 and 1.7. Dots mark the whole counts on the line of the signal 8, "
       "which crosses zero between 7 and 8 and reaches 4.8 at 12.")


@figure("f6-07-ratio", size=(FULL, 2.1), aspect="auto", alt=ALT)
def ratio(c):
    f = ph.Frame(c, (0, 25), (-20, 25), box=(0, 0, 4.3, 1.7))
    f.axes("n", "\\ln\\lambda", "", "", xticks=[0, 5, 10, 15, 20, 25], yticks=[-20, -10, 0, 10, 20], grid=False,
           over=0.1)
    c.segment(f(0, 0), f(25, 0), color="light", width=style.GRID)
    for s, color, at in ((2, "muted", 25), (8, "accent", 25), (20, "ink", 25)):
        f.curve(lambda n, s=s: lr(n, s), 0, 25, color=color, width=style.VECTOR)
        c.label(f(at, lr(at, s)), "s = %d" % s, pos="right", size="footnotesize", color=color)
    for n in range(26):
        f.point(n, lr(n, S), r=1.1, color="accent")
