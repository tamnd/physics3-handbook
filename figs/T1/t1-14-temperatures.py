"""T1, Chapter 14, fig:stt-temperatures. The distribution of the speeds of nitrogen at 100, 300 and 1000 K.

eq:stt-maxwell-boltzmann with M = 28.0134 g/mol. The peaks at 244, 422 and 770 m/s are asserted in _t1_14, and the areas
up to 3000 m/s here.
"""

from _t1_14 import mb, vp

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

M = 28.0134


def f(v, t):
    return 1000 * mb(v / vp(t, M)) / vp(t, M)      # in 0.001 s/m


for T in (100, 300, 1000):
    assert abs(sum(f(5 * k, T) * 5 for k in range(600)) / 1000 - 1) < 1e-3

ALT = ("Three hills against the speed from 0 to 2000 metres per second, for nitrogen. At 100 kelvins the hill is "
       "narrow and 3.4 high with its top at 244. At 300 kelvins it is 2.0 high with its top at 422. At 1000 kelvins"
       " it is wide and 1.1 high with its top at 770. A dot marks each top.")


@figure("t1-14-temperatures", size=(WIDE, 2.7), alt=ALT)
def temperatures(c):
    g = ph.Frame(c, (0, 2000), (0, 3.6), box=(0, 0, 3.6, 2.1))
    g.axes("v", "f", "m/s", r"10^{-3}\,\mathrm{s/m}", xticks=[0, 500, 1000, 1500, 2000], yticks=[0, 1, 2, 3], over=0.13)
    for t, col, dash in ((100, "series1", "solid"), (300, "series4", "dash dot"), (1000, "series2", "solid")):
        g.curve(lambda v, t=t: f(v, t), 0, 2000, color=col, dash=dash)
        p = vp(t, M)
        c.path([g(p, 0), g(p, f(p, t))], color=col, width=style.CONSTR, dash="dotted")
        c.point(g(p, f(p, t)), color=col, r=2)
        q = {100: 330, 300: 560, 1000: 1080}[t]
        c.label(g(q, f(q, t)), r"%d\ \mathrm{K}" % t, pos="above right", gap=2, color=col)
