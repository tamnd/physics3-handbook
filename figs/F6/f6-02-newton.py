"""F6, Chapter 2, fig:lik-newton. Newton's method on the score of the Z peak, from a good start and from a bad one.

The score S(M) = dlnL/dM of the 47 events from 80 to 100 GeV under a Breit-Wigner line of full width 2.4955 GeV.
(a) From 96 GeV the tangent leads to 92.96, then to 85.27, where the score is almost flat, and the next step leaves
the plot. (b) From the median, 90.68 GeV, the steps go to 90.463 and 90.478, the zero of the score.
"""
from _f6_02 import ZEV, dscore, median, newton, score

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

GOOD = newton(median(ZEV), 3)
BAD = newton(96.0, 3)
assert [round(x, 3) for x in GOOD] == [90.679, 90.463, 90.478, 90.478]
assert [round(x, 2) for x in BAD[:3]] == [96.0, 92.96, 85.27] and abs(BAD[3]) > 1000
assert abs(score(GOOD[3])) < 1e-4 and dscore(GOOD[3]) < 0

ALT = ("Two graphs of the score against the peak position M. (a) From 84 to 98 GeV the score wiggles: positive and "
       "high on the left, crossing zero near 90.5 GeV, and negative on the right. Two straight tangent lines "
       "start on the curve at 96 GeV and at 92.96 GeV and run down to zero at 92.96 and at 85.27 GeV, where the "
       "curve is almost flat. (b) A close view from 90.3 to 90.8 GeV: the curve is almost straight, and a tangent "
       "from 90.68 GeV meets zero at 90.46 GeV, beside the crossing at 90.48 GeV.")


def steps(c, f, path):
    for x0, x1 in zip(path, path[1:]):
        c.segment(f(x0, 0), f(x0, score(x0)), color="ink", width=style.CTRL, dash="dotted")
        c.segment(f(x0, score(x0)), f(x1, 0), color="accent", width=style.CTRL)
        f.point(x0, score(x0), r=1.7, color="accent")


@figure("f6-02-newton", size=(FULL, 2.1), panels=2, share=False, alt=ALT)
def newt(a, b):
    f = ph.Frame(a, (84, 98), (-18, 18), box=(0, 0, 2.3, 1.7))
    f.axes("M", "S", "GeV", "\\text{GeV}^{-1}", xticks=[84, 88, 92, 96], yticks=[-15, 0, 15], grid=False, over=0.1)
    a.segment(f(84, 0), f(98, 0), color="light", width=style.GRID)
    f.curve(score, 84, 98, color="ink", n=400)
    steps(a, f, BAD[:3])
    a.caption = "start at 96 GeV"
    g = ph.Frame(b, (90.3, 90.8), (-2.5, 2.0), box=(0, 0, 2.3, 1.7))
    g.axes("M", "S", "GeV", "\\text{GeV}^{-1}", xticks=[90.3, 90.5, 90.7], yticks=[-2, 0, 2], grid=False,
           over=0.1)
    b.segment(g(90.3, 0), g(90.8, 0), color="light", width=style.GRID)
    g.curve(score, 90.3, 90.8, color="ink")
    steps(b, g, GOOD[:3])
    b.caption = "start at the median"
