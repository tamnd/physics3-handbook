"""Q2, Chapter 8, fig:hyd-ex-cuts. Cuts through the orbitals 4f, 3p, 2s and 4d with m_l = 0, without names.
"""

import os
import sys

from phb.figlib import FULL, figure

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_08b import CUTS, Orbital, cut  # noqa: E402

ALT = ("Four pictures in red and grey. a: a red lobe at the top and a grey one at the bottom, and between them two smaller lobes on each side, so that the colours change "
       "at three straight lines. b: above the middle a small red spot and a large grey one outside it, below the middle the same with exchanged colours. "
       "c: a red disc with a white ring and a grey ring around it. d: a small pattern of four lobes in the middle, red up and down and grey at the "
       "sides, and around it four larger lobes with exchanged colours.")


@figure("q2-08-ex-cuts", size=(FULL, 1.65), panels=4, share=False, alt=ALT)
def cuts(*panels):
    for p, (n, l) in zip(panels, [(4, 3), (3, 1), (2, 0), (4, 2)]):
        p.view(-1.05, 1.05, -1.05, 1.05)
        cut(p, n, l, (0, 0), 1 / Orbital(n, l).reach(CUTS[0]))
        p.point((0, 0), color="ink", r=0.7)
        p.caption = ""
