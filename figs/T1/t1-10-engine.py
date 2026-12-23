"""T1, Chapter 10, fig:fre-engine. The limit of an engine and that of a hydrogen fuel cell, in a room at 298.15 K.

The engine: 1 - 298.15 K/Th, 0.64 at 820 K. The fuel cell: 237.1/285.8 = 0.83. They are equal at Th = 1750 K.
"""

from _t1_10_cell import HYDROGEN, gibbs

from phb.figlib import figure, style
from phb.figlib import physics as ph

SHARE = gibbs(*HYDROGEN) / HYDROGEN[0]
EQUAL = 298.15 / (1 - SHARE)


def carnot(t):
    return 1 - 298.15 / t


assert round(SHARE, 2) == 0.83 and round(EQUAL) == 1750 and round(carnot(820), 2) == 0.64

ALT = ("A graph of the largest share of work, from 0 to 1, against the temperature of the hot body, from 300 to 2000 "
       "kelvins. The curve of the engine starts at 0, rises fast to 0.64 at 820 kelvins and then ever more slowly to "
       "0.85 at 2000. A level line at 0.83 belongs to the fuel cell. The curve crosses it at 1750 kelvins.")


@figure("t1-10-engine", size=(4.5, 2.8), alt=ALT)
def engine(c):
    f = ph.Frame(c, (200, 2000), (0, 1), box=(0, 0, 3.7, 2.2))
    f.axes("T_\\mathrm{h}", "", "K", "", xticks=[500, 1000, 1500, 2000], yticks=[0, 0.2, 0.4, 0.6, 0.8, 1], grid=True,
           over=0.1)
    c.text(f(200, 1) + (0, 0.1), "share of work", pos="right", gap=4)
    f.curve(carnot, 298.15, 2000, color="accent", width=style.CURVE)
    c.path([f(200, SHARE), f(2000, SHARE)], color="ink", width=style.VECTOR)
    c.path([f(EQUAL, 0), f(EQUAL, SHARE)], color="muted", width=style.CTRL, dash="dashed")
    f.point(820, carnot(820), r=2.0, color="accent")
    f.point(EQUAL, SHARE, r=2.0, color="ink")
    c.text(f(250, SHARE), "fuel cell", pos="above right", gap=3)
    c.text(f(1100, carnot(1100)), "engine", pos="below right", gap=4)
    c.label(f(820, carnot(820)), "0.64", pos="below right", gap=3, size="footnotesize")
    c.label(f(EQUAL, 0.1), r"1750\,\mathrm{K}", pos="left", gap=3, size="footnotesize")
