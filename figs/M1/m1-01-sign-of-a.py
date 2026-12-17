"""M1, Chapter 1, fig:sign-of-a. The four cases of the signs of v and a, as v-t graphs.

The same four motions as fig:motion-maps: the velocity is v0 + a t for 0 <= t <= 4. The speed |v| grows when v and a
have the same sign and falls when they have opposite signs.
"""

from _m1_01 import Frame

from phb.figlib import FULL, figure, style

CASES = [(1.0, 0.5), (3.0, -0.5), (-1.0, -0.5), (-3.0, 0.5)]
for v0, a in CASES:
    assert (abs(v0 + 4 * a) > abs(v0)) == (v0 * a > 0)

ALT = ("Four small graphs of velocity against time, each a straight line. First: positive and rising. Second: "
       "positive and falling toward zero. Third: negative and falling further below zero. Fourth: negative and "
       "rising toward zero.")


@figure("m1-01-sign-of-a", size=(FULL, 1.3), alt=ALT)
def signs(c):
    for k, ((v0, a), cap) in enumerate(zip(CASES, ("v>0,\\ a>0", "v>0,\\ a<0", "v<0,\\ a<0", "v<0,\\ a>0"))):
        f = Frame(c, (0, 4.2), (-3.4, 3.4), (3.6 * k, 0, 3.6 * k + 2.6, 2.4))
        f.axes(xlabel="t", ylabel="v", grid=False)
        c.curve([f(0, v0), f(4, v0 + 4 * a)], color="accent")
        c.label(f(2.1, -3.4), cap, pos="below", size="footnotesize", gap=6)
