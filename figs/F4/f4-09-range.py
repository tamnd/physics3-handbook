"""F4, Chapter 9, fig:lgd-range. The series of ex:lgd-three-charges on the axis, against r/d.

In units of 2 k q/d the term l is (d/r)^(l + 1), and the exact potential on the axis, the sum of the even terms from
l = 2, is (d/r)^3/(1 - (d/r)^2). (a) On log scales, the terms l = 2 (accent), 4 and 6 from r/d = 0.7 to 10,
straight lines of the slopes -3, -5 and -7; all three are 1 at r = d (dashed). The y range runs down to 10^-8.5 so
that the label l = 6 clears the axis. (b) On linear scales, the sums to l = 2, 4 and 10 over the exact value,
1 - (d/r)^l (asserted against the sums of the terms), from r = d (dashed) to 4 d; at r = 2 d they are 0.75, 0.9375
and 0.999 (asserted). The gaps between the curves are narrower than a label, so the three labels stand to the right
of r = 4 d at the heights 1.08, 0.94 and 0.80, each with a thin leader from the end of its curve; the x range runs on
to 5 to make room.
"""

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

RA = np.logspace(np.log10(0.7), 1, 301)
RB = np.linspace(1, 4, 601)
AT = {10: 1.08, 4: 0.94, 2: 0.80}


def exact(r):
    return r ** -3 / (1 - r ** -2)


def partial(r, n):
    return sum(r ** -(l + 1) for l in range(2, n + 1, 2))


for n in (2, 4, 10):
    assert np.max(np.abs(partial(RB[1:], n) / exact(RB[1:]) - (1 - RB[1:] ** -n))) < 1e-9
assert [round(float(partial(2.0, n) / exact(2.0)), 4) for n in (2, 4, 10)] == [0.75, 0.9375, 0.999]

ALT = ("(a) The terms l = 2, 4 and 6 of the series on the axis against r over d from 0.7 to 10, both scales "
       "logarithmic: three straight lines of slopes -3, -5 and -7 that cross at r = d, where each equals 1; beyond "
       "it the higher terms are smaller, inside it they are larger. (b) The sums up to l = 2, 4 and 10 divided by "
       "the exact potential, against r over d from 1 to 4 on a linear scale: each starts at 0 at r = d, marked by a "
       "dashed line, and rises toward 1, the sum up to 10 fastest.")


@figure("f4-09-range", size=(FULL, 2.0), panels=2, share=False, alt=ALT)
def rng(a, b):
    f = ph.Frame(a, (np.log10(0.7), 1), (-8.5, 1.5), box=(0, 0, 2.0, 1.6))
    f.axes("r/d", "", xticks=[0, 1], yticks=[-6, -4, -2, 0], xticklabels=["1", "10"],
           yticklabels=["10^{-6}", "10^{-4}", "10^{-2}", "1"], grid=False)
    a.path([f(0, -8.5), f(0, 1.5)], color="ink", width=style.CTRL, dash="dashed")
    for l in (2, 4, 6):
        acc = l == 2
        y = np.log10(RA ** -(l + 1.0))
        keep = y <= 1.5
        f.curve((np.log10(RA[keep]), y[keep]), color="accent" if acc else "ink",
                width=style.CURVE if acc else style.VECTOR)
        a.label(f(1.0, -(l + 1.0)), f"\\ell = {l}", pos="right", size="small", gap=3)
    a.caption = "the terms"

    g = ph.Frame(b, (0.85, 5), (0, 1.15), box=(0, 0, 2.0, 1.6))
    g.axes("r/d", "", xticks=[1, 2, 3, 4], yticks=[0, 0.5, 1], grid=False, yat=0.85)
    b.path([g(1, 0), g(1, 1.15)], color="ink", width=style.CTRL, dash="dashed")
    for n, w in ((2, style.CURVE), (4, style.VECTOR), (10, style.CONSTR)):
        g.curve((RB, 1 - RB ** -float(n)), color="accent" if n == 2 else "ink", width=w)
    for n, at in AT.items():
        b.path([g(4.03, 1 - 4.0 ** -n), g(4.15, at)], color="muted", width=style.CONSTR)
        b.label(g(4.15, at), f"\\ell \\le {n}", pos="right", size="small", gap=1.5)
    b.caption = "the sums over the exact value"
