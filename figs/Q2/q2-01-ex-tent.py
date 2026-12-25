"""Q2, Chapter 1, fig:wfn-ex-tent. The tent N(1 - |x|/b) with N = sqrt(3/(2b)) and its density. The shaded part,
|x| < b/2, holds 7/8 of the area, asserted by a sum.
"""

from phb.figlib import FULL, figure
from phb.figlib import physics as ph

M = 20000
SQ = [(1 - (k + 0.5) / M) ** 2 for k in range(M)]
assert abs(2 * 1.5 * sum(SQ) / M - 1) < 1e-6                  # N^2 = 3/2 for b = 1
assert abs(sum(SQ[:M // 2]) / sum(SQ) - 0.875) < 1e-6
ALT = ("Two panels over the same axis x. Panel a: a wave function in the shape of a tent, which rises in a straight "
       "line from zero at minus b to its top N at 0 and falls in a straight line to zero at b. Panel b: its "
       "probability density, a pointed peak with hollow sides. The part from minus b over 2 to b over 2 is shaded.")


@figure("q2-01-ex-tent", size=(FULL, 1.95), panels=2, share=True, alt=ALT)
def ex_tent(a, b):
    for c, p, y, top in ((a, 1, r"\Psi", "N"), (b, 2, r"|\Psi|^2", "N^2")):
        g = ph.Frame(c, (-1.5, 1.5), (0, 1.2), box=(0, 0, 5.4, 2.8))

        def f(x, p=p):
            return max(0.0, 1 - abs(x)) ** p
        if p == 2:
            top_line = [g(k / 50, f(k / 50)) for k in range(-25, 26)]
            c.region([g(-0.5, 0)] + top_line + [g(0.5, 0)], color="accent", k=0.75)
            c.label(g(-0.5, 0), "-b/2", pos="below", size="footnotesize")
            c.label(g(0.5, 0), "b/2", pos="below", size="footnotesize")
        g.axes("x", y, "", "", xticks=[], yticks=[])
        g.curve(f, n=301, color="accent")
        c.label(g(-1, 0), "-b", pos="below", size="footnotesize")
        c.label(g(1, 0), "b", pos="below", size="footnotesize")
        c.label(g(0, 1), top, pos="right", size="footnotesize", gap=5)
