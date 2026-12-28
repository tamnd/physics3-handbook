"""Q2, Chapter 6, fig:cmt-line. The decay for two lifetimes and the lines that belong to them.
"""

import math

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

TAU = [1.6, 0.8]                     # ns
WIDTH = [1000 / (2 * math.pi * t) for t in TAU]          # MHz
assert [f"{v:.0f}" for v in WIDTH] == ["99", "199"]
ALT = ("Panel a: two curves against the time from 0 to 5 nanoseconds. Both start at 1 and die away, the dashed one twice as "
       "fast. Panel b: two peaks against the frequency from minus 400 to 400 megahertz, with long sides. The solid one is 99 "
       "megahertz wide at half its height, the dashed one 199 megahertz.")


@figure("q2-06-line", size=(FULL, 2.5), panels=2, share=False, alt=ALT)
def line(a, b):
    g = ph.Frame(a, (0, 5), (0, 1.1), box=(0, 0, 4.4, 3.6))
    g.axes("t", "", "ns", "", xticks=[0, 1, 2, 3, 4, 5], yticks=[0, 0.5, 1], over=(0.12, 0.1))
    h = ph.Frame(b, (-400, 400), (0, 1.1), box=(0, 0, 4.4, 3.6))
    h.axes("f - f_0", "", "MHz", "", xticks=[-400, -200, 0, 200, 400], yticks=[0, 0.5, 1], over=(0.12, 0.1))
    for t, w, dash in zip(TAU, WIDTH, (None, "dashed")):
        kw = {"dash": dash} if dash else {}
        g.curve(lambda x, t=t: math.exp(-x / t), n=120, color="accent", **kw)
        h.curve(lambda f, w=w: 1 / (1 + (2 * f / w) ** 2), n=300, color="accent", **kw)
    a.label(g(1.75, 0.42), r"\tau = 1.6\ \mathrm{ns}", pos="right", size="footnotesize")
    a.label(g(0.5, 0.14), r"0.8\ \mathrm{ns}", pos="center", size="footnotesize")
    a.caption, b.caption = "still excited", "the lines"
