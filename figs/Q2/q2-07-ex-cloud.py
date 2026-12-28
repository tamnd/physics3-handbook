"""Q2, Chapter 7, exr:agm-two-clouds. The parts of the CO molecules in the levels 0 to 6 for two clouds.
"""

import os
import sys

from phb.figlib import FULL, figure, style

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_07b import part  # noqa: E402

CLOUDS = {"A": 12, "B": 40}
DATA = {n: [f"{part(l, t):.3f}" for l in range(7)] for n, t in CLOUDS.items()}
assert DATA["A"] == ["0.213", "0.404", "0.268", "0.094", "0.019", "0.002", "0.000"]
assert DATA["B"] == ["0.068", "0.177", "0.223", "0.206", "0.153", "0.093", "0.048"]
ALT = ("Two bar charts of the parts in the levels 0 to 6. Cloud A: 0.213, 0.404, 0.268, 0.094, 0.019, 0.002 and 0.000. Cloud B: 0.068, 0.177, "
       "0.223, 0.206, 0.153, 0.093 and 0.048.")


@figure("q2-07-ex-cloud", size=(FULL, 2.3), panels=2, share=False, alt=ALT)
def cloud(*panels):
    for p, (name, data) in zip(panels, DATA.items()):
        p.view(-0.3, 5.5, -0.75, 3.7)
        k = 7.2
        p.arrow((0, 0), (5.3, 0), color="ink", width=style.AXIS)
        p.label((5.3, 0), "l", pos="above", size="footnotesize", gap=3)
        for l, s in enumerate(data):
            x, y = 0.45 + 0.7 * l, k * float(s)
            p.path([(x - 0.24, 0), (x + 0.24, 0), (x + 0.24, y), (x - 0.24, y)], color="accent", width=style.CTRL, closed=True, fill="accent!35", layer=1)
            p.label((x, y), s, pos="above", size="footnotesize", gap=2, tick=True)
            p.label((x, 0), str(l), pos="below", size="footnotesize", gap=3, tick=True)
        p.caption = f"cloud {name}"
