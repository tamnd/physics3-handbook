"""Q2, Chapter 8, fig:hyd-cuts. Nine orbitals with m_l = 0, cut through the proton, in tones for the size and the sign of psi.
"""

import os
import sys

from phb.figlib import FULL, figure, style

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_08 import NAME  # noqa: E402
from _q2_08b import CUTS, Orbital, bar, cut  # noqa: E402

SHOW = [(1, 0), (2, 0), (3, 0), (2, 1), (3, 1), (4, 1), (3, 2), (4, 2), (5, 2)]
BAR = {1: 2, 2: 5, 3: 5, 4: 10, 5: 10}
ALT = ("Nine pictures in three rows of three. Top row: 1s is a red disc, stronger towards the middle. 2s is a red disc with a white ring and a grey ring around it. "
       "3s has a second white ring and one more red ring. Middle row: 2p is a red spot above the middle and a grey one below. In 3p and 4p more "
       "spots follow outside, each of the other colour, first one pair, then two. Bottom row: 3d has two red lobes up and down and two grey "
       "ones left and right. In 4d and 5d the same pattern comes back outside with exchanged colours, first once, then twice.")


@figure("q2-08-cuts", size=(FULL, 4.7), panels=9, share=False, cols=3, alt=ALT)
def cuts(*panels):
    for p, (n, l) in zip(panels, SHOW):
        p.view(-1.5, 1.5, -1.08, 1.08)
        k = 1 / Orbital(n, l).reach(CUTS[0])
        cut(p, n, l, (0, 0), k)
        p.point((0, 0), color="ink", r=0.7)
        bar(p, 1.48, -1.0, k, BAR[n])
        if p is panels[0]:
            p.arrow((-1.36, 0.55), (-1.36, 1.02), color="ink", width=style.AXIS)
            p.label((-1.36, 1.0), "z", pos="right", size="footnotesize", gap=3)
        name = NAME[n, l]
        p.caption = rf"${name[0]}\mathrm{{{name[1]}}}$"
