"""Q2, Chapter 8, fig:hyd-same-cloud. The ground states of four atoms as clouds of dots, each on its own scale.
"""

import os
import sys

from phb.figlib import FULL, figure

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_08b import dots  # noqa: E402

ALT = ("Four round clouds of dots side by side that look alike, dense in the middle and thin outside. The bars under them are nearly equally long, but they mean "
       "different lengths: 100 picometres for hydrogen, 50 for the helium ion, 200 for positronium and one half of a picometre for hydrogen with a muon.")
# the unit a in pm, the length of the bar in pm, the name of the bar, the name of the atom
ATOMS = [(52.947, 100, "100", "hydrogen"), (26.462, 50, "50", r"$\mathrm{He^+}$"), (105.84, 200, "200", "positronium"), (0.2847, 0.5, "0.5", "with a muon")]
CLOUDS = [dots(1, 0, 420, 31 + i, far=12.0) for i in range(4)]


@figure("q2-08-same-cloud", size=(FULL, 1.95), panels=4, share=False, alt=ALT)
def clouds(*panels):
    for p, pts, (a, length, name, atom) in zip(panels, CLOUDS, ATOMS):
        p.view(-3.6, 3.6, -5.1, 3.6)
        for x, y in pts:
            if abs(x) < 3.5 and abs(y) < 3.5:
                p.point((x, y), color="ink", r=0.5)
        half = length / a / 2
        p.segment((-half, -4.0), (half, -4.0), color="ink", width=1.4)
        p.label((0, -4.0), rf"{name}\,\mathrm{{pm}}", pos="below", size="footnotesize", gap=2)
        p.caption = atom
