"""Q2, Chapter 10, fig:idp-lab-gaps. The gap at the fourth p electron in four rows of the table.
"""

import os
import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_10 import ions, near  # noqa: E402

ROWS = {2: ("B", "Ne", 4.0), 3: ("Al", "Ar", 2.4), 4: ("Ga", "Kr", 1.9), 5: ("In", "Xe", 1.0)}
IONS = ions(54)
SYMBOL = [s for _, s, _ in IONS]
ALT = ("Four pictures with the same axes, one for each row from 2 to 5. The ionization energy climbs over the first three p electrons "
       "along a dashed line. The fourth point lies below the line, and a red line marks the gap: 4.0, 2.4, 1.9 and 1.0 "
       "electronvolts. From the fourth to the sixth electron it climbs again. In row 5 the fourth point is still higher "
       "than the third one.")


@figure("q2-10-lab-gaps", size=(FULL, 2.6), panels=4, share=True, alt=ALT)
def gaps(*panels):
    for c, (row, (first, last, gap)) in zip(panels, ROWS.items()):
        i = SYMBOL.index(first)
        e = [v for _, _, v in IONS[i:i + 6]]
        assert SYMBOL[i + 5] == last
        goal = e[2] + (e[2] - e[0]) / 2
        assert near(goal - e[3], gap, 0.05), (row, goal - e[3])
        g = ph.Frame(c, (0.5, 6.5), (4, 24), box=(0, 0, 2.3, 4.2))
        g.axes("", "E", "", "eV", xticks=range(1, 7), yticks=range(4, 25, 4), over=(0, 0.3),
               yticklabels=None if row == 2 else [""] * 6)
        c.segment(g(1, e[0]), g(4.3, e[0] + 3.3 * (e[2] - e[0]) / 2), color="muted", width=style.AXIS, dash="dashed")
        c.path([g(k, v) for k, v in enumerate(e, 1)], color="ink", width=style.CTRL)
        c.segment(g(4, e[3]), g(4, goal), color="accent", width=style.CURVE)
        for k, v in enumerate(e, 1):
            g.point(k, v, r=2.0)
        c.text(g(4, e[3]), f"{gap:.1f}", pos="below", color="accent", gap=5)
        c.caption = f"row {row}"
