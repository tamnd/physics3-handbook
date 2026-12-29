"""F6, Chapter 7, fig:hyp-p-cdf. How often a p-value falls below alpha when the background only is true.

The fraction of 200 000 toys whose p-value is at most alpha, from sims/F6/higgs4l/out/p-cdf.csv: for a Gaussian
measurement (seed 9) the fraction is alpha; for a count on 4.2 (seed 8, as TestUniform) it climbs in steps and stays
at or below alpha. (a) alpha from 0 to 1. (b) alpha from 0 to 0.06: the exact steps of the count, with the toys as
dots, and the size 0.0279 of the test at 0.05.
"""
from _f6_07 import B, critical, tail, table

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

T = table("p-cdf.csv")
A, FC, FG = list(T["alpha"]), list(T["count"]), list(T["gauss"])
assert len(A) == 201 and all(fc <= a + 0.002 for a, fc in zip(A, FC)) and max(abs(g - a) for a, g in zip(A, FG)) < 0.004
assert FC[10] == 0.02745 and round(tail(9, B), 4) == 0.0279


def exact(a):
    """The probability that the p-value of a count on B is at most a."""
    return tail(critical(B, a), B) if a > 0 else 0.0


STEPS = sorted({tail(k, B) for k in range(1, 30)})
assert round(exact(0.05), 4) == 0.0279 and round(exact(0.028), 4) == 0.0279 and round(exact(0.0279), 4) == 0.0111

ALT = ("Two graphs of the fraction of toys with a p-value at most alpha, against alpha. (a) From 0 to 1: the "
       "points of the Gaussian lie on the diagonal; the points of the count climb a staircase under the diagonal, "
       "touching it at each step. (b) From 0 to 0.06: the exact staircase of the count, with steps at 0.0041, "
       "0.0111 and 0.0279, and a dashed line along the diagonal. Dots of the toys sit on the steps. A mark at "
       "0.05 shows the fraction 0.028.")


def stairs(f, a1):
    """The exact staircase of the count from 0 to a1, as a path in the frame f."""
    pts, prev = [f(0, 0)], 0.0
    for s in STEPS:
        if s > a1:
            break
        pts += [f(s, prev), f(s, s)]
        prev = s
    pts.append(f(a1, prev))
    return pts


@figure("f6-07-p-cdf", size=(FULL, 2.2), panels=2, share=False, alt=ALT)
def p_cdf(a, b):
    f = ph.Frame(a, (0, 1), (0, 1), box=(0, 0, 1.8, 1.8))
    f.axes("\\alpha", "P(p \\le \\alpha)", "", "", xticks=[0, 0.5, 1], yticks=[0, 0.5, 1], grid=False, over=0.1)
    a.path(stairs(f, 1), color="accent", width=style.VECTOR)
    f.curve(lambda x: x, 0, 1, color="ink", width=style.CTRL, dash="dashed")
    for i in range(0, 201, 10):
        f.point(A[i], FG[i], r=1.0, color="ink")
    a.caption = "Gaussian (dots) and count"
    g = ph.Frame(b, (0, 0.06), (0, 0.06), box=(0, 0, 1.8, 1.8))
    g.axes("\\alpha", "P(p \\le \\alpha)", "", "", xticks=[0, 0.02, 0.04, 0.06], yticks=[0, 0.02, 0.04, 0.06],
           grid=False, over=0.1)
    b.path(stairs(g, 0.06), color="accent", width=style.VECTOR)
    g.curve(lambda x: x, 0, 0.06, color="ink", width=style.CTRL, dash="dashed")
    for x, y in zip(A, FC):
        if 0 < x <= 0.06:
            g.point(x, y, r=1.0, color="accent")
    b.segment(g(0.05, 0), g(0.05, exact(0.05)), color="muted", width=style.CTRL, dash="dashed")
    b.label(g(0.05, exact(0.05)), "0.028", pos="above", size="footnotesize")
    b.caption = "the count on 4.2, near 0"
