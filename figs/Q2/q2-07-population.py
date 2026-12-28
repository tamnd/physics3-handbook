"""Q2, Chapter 7, fig:agm-population. The parts of the CO molecules in each level at 10, 30 and 100 K.
"""

import os
import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_07b import part  # noqa: E402

TEMPS = (10, 30, 100)
assert [f"{100 * part(l, 30):.1f}" for l in range(4)] == ["8.9", "22.3", "25.7", "20.7"]
assert [f"{100 * part(l, 100):.1f}" for l in range(5)] == ["2.7", "7.8", "11.6", "13.8", "14.2"]
ALT = ("Three bar charts against l from 0 to 9, with the part of the molecules from 0 to 50 percent. At 10 kelvin: 25, 44, 24, 6 and 1 "
       "percent. At 30 kelvin the highest bar is at 2 with 26 percent, and the bars reach to 7. At 100 kelvin there is a broad "
       "hill with its top of 14 percent at 4, and at 9 there are still 4 percent.")


@figure("q2-07-population", size=(FULL, 2.1), panels=3, share=False, alt=ALT)
def population(*panels):
    for p, temp in zip(panels, TEMPS):
        p.view(-0.85, 4.45, -0.7, 4.1)
        g = ph.Frame(p, (-0.6, 9.6), (0, 0.5), box=(0, 0, 3.8, 3.2))
        g.axes("", "", "", "", xticks=[0, 3, 6, 9], yticks=[0, 0.25, 0.5], yticklabels=["0", "25", "50"], over=(0.3, 0.3), grid=False)
        p.label((4.1, 0), "l", pos="above", size="footnotesize", gap=3)
        p.text((0, 3.5), r"part (\%)", pos="right", size="footnotesize", gap=4)
        for l in range(10):
            y = part(l, temp)
            p.path([g(l - 0.36, 0), g(l + 0.36, 0), g(l + 0.36, y), g(l - 0.36, y)], color="accent", width=style.CTRL, closed=True, fill="accent!35", layer=1)
        p.caption = rf"${temp}\,\mathrm{{K}}$"
