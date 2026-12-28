"""Q2, Chapter 9, fig:spn-opening. The neutron on two paths, not to scale, and the counts of 1975 from data/Q2/werner1975.
"""

import os
import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_09 import COUNTS  # noqa: E402

ONCE, TWICE = 3.49, 6.97  # mT in the gap, calculated in the paper from the wavelength and the field times the length
ALT = ("Picture a: a neutron meets three thin slabs of crystal, one after the other. At the first slab its path splits "
       "into an upper and a lower one. The second slab bends both back, and they meet at the third. A box marked magnet "
       "stands on the upper path. Behind the third slab two paths lead to detector 1 and detector 2. Picture b: thirty dots "
       "against the field from minus 1 to 17 millitesla. They rise from about 2400 at zero to about 3100 at 3, fall to about 2400 at "
       "6.5, rise to 3000 at 9, fall to 2600 at 11 and rise again to 2850 at 16. Dashed lines at 3.5 and 7.0 are "
       "marked 360 degrees and 720 degrees.")


@figure("q2-09-opening", size=(FULL, 2.5), panels=2, share=False, alt=ALT)
def opening(a, b):
    for x in (1.0, 3.0, 5.0):
        a.region([(x - 0.08, -1.45), (x + 0.08, -1.45), (x + 0.08, 1.45), (x - 0.08, 1.45)], color="muted", k=0.6, edge="ink")
    a.arrow((-0.35, -0.66), (0.92, -0.04), color="ink", width=style.VECTOR)
    for s in (1, -1):
        a.segment((1.08, 0.04 * s), (2.92, 0.96 * s), color="accent" if s > 0 else "ink", width=style.VECTOR)
        a.segment((3.08, 0.96 * s), (4.92, 0.04 * s), color="accent" if s > 0 else "ink", width=style.VECTOR)
        a.arrow((5.08, 0.04 * s), (6.2, 0.6 * s), color="ink", width=style.VECTOR)
        a.circle((6.45, 0.72 * s), 0.27, color="ink", width=style.AXIS)
        a.label((6.45, 0.72 * s), "1" if s > 0 else "2", pos="center", size="footnotesize")
    a.region([(1.65, 0.2), (2.35, 0.2), (2.35, 0.8), (1.65, 0.8)], color="ink", k=0.55, edge="ink")
    a.text((2.0, 1.45), "magnet", pos="above", size="footnotesize", gap=3)
    a.segment((2.0, 1.4), (2.0, 0.84), color="muted", width=style.AXIS)
    a.text((0.0, -0.8), "neutron", pos="below", size="footnotesize", gap=3)
    a.text((6.4, -1.05), "detectors", pos="below", size="footnotesize", gap=3)
    a.view(-0.8, 7.1, -1.8, 2.0)
    g = ph.Frame(b, (-1.2, 18), (2200, 3300), box=(0, 0, 4.4, 3.0))
    g.axes("B", "N_1 - N_2", "mT", "", xticks=[0, 5, 10, 15], yticks=[2200, 2400, 2600, 2800, 3000, 3200], over=(0.12, 0.1))
    for x, name in ((ONCE, r"360^\circ"), (TWICE, r"720^\circ")):
        b.segment(g(x, 2200), g(x, 3300), color="ink", width=style.CTRL, dash="dashed")
        b.label(g(x, 2270), name, pos="right", size="footnotesize", gap=2)
    b.path([g(x, y) for x, y in COUNTS], color="muted", width=style.AXIS)
    for x, y in COUNTS:
        g.point(x, y, color="accent")
    a.caption, b.caption = "two paths for each neutron", "measured counts"
