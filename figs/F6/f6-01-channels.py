"""F6, Chapter 1, fig:prb-channels. The events of the window 121 to 130 GeV by final state and year.

Counted in data/F6/cms-higgs4l: four muons 0 and 3, four electrons 1 and 2, two electrons and two muons 0 and 6, for
2011 and 2012; 12 in all.
"""

from _f6_01 import WIN, count, hbar

from phb.figlib import FULL, figure
from phb.figlib import physics as ph

CH = (("4mu", "4\\mu"), ("4e", "4e"), ("2e2mu", "2e2\\mu"))
N = {(ch, yr): count(*WIN, lambda c, y, ch=ch, yr=yr: c == ch and y == yr) for ch, _ in CH for yr in (2011, 2012)}
assert [N[(ch, yr)] for ch, _ in CH for yr in (2011, 2012)] == [0, 3, 1, 2, 0, 6] and sum(N.values()) == 12

ALT = ("A bar chart of the number of events in the window from 121 to 130 GeV, from 0 to 7, for three final states, "
       "each with a bar for 2011 and a bar for 2012. Four muons: 0 and 3. Four electrons: 1 and 2. Two electrons "
       "and two muons: 0 and 6. A legend names the two years by their colours.")


@figure("f6-01-channels", size=(FULL, 2.2), aspect="auto", alt=ALT)
def channels(c):
    f = ph.Frame(c, (0, 3.6), (0, 7), box=(0, 0, 3.6, 1.7))
    f.axes("", "\\text{events}", "", "", xticks=[0.5, 1.7, 2.9], xticklabels=[m for _, m in CH],
           yticks=[0, 2, 4, 6], grid=False, over=0.1)
    for i, (ch, _) in enumerate(CH):
        x = 0.5 + 1.2 * i
        hbar(c, f, x - 0.4, x, N[(ch, 2011)], color="series1", k=0.6)
        hbar(c, f, x, x + 0.4, N[(ch, 2012)], color="series2", k=0.6)
        for x0, yr in ((x - 0.2, 2011), (x + 0.2, 2012)):
            c.label(f(x0, N[(ch, yr)]), f"{N[(ch, yr)]}", pos="above", size="footnotesize")
    for j, (yr, col) in enumerate(((2011, "series1"), (2012, "series2"))):
        y = 6.2 - 1.0 * j
        hbar(c, ph.Frame(c, (0, 1), (0, 1), box=(3.75, f(0, y)[1] - 0.06, 3.9, f(0, y)[1] + 0.06)), 0, 1, 1,
             color=col, k=0.6)
        c.text((3.95, f(0, y)[1]), f"{yr}", pos="right")
