"""S14, Chapter 12, fig:spr-tug (03-spr-tension). A tug of war at rest: two people pull on a light rope, each with
200 N (TUG_F of _s14_12a.py). Three forcemeters in the rope, near the left end, in the middle and near the right end,
each read 200 N. On each hand, an arrow shows the pull of the rope, 200 N, toward the middle.
"""

import numpy as np

from _s14_12a import TUG_F, inline_meter, kid

from phb.figlib import figure
from phb.figlib import physics as ph

assert TUG_F == 200.0

ALT = ("Two stick people stand on the ground at the two ends of a level rope and lean back as they pull. Three small "
       "forcemeters sit in the rope: near the left end, in the middle and near the right end. Above each forcemeter "
       "stands the reading 200 N. From each hand, an arrow points along the rope toward the middle, marked pull of "
       "the rope, 200 N.")

H = 1.25                 # the height of a person
F = 0.5                  # the length of the arrows on the hands


@figure("s14-12-tug", size=(5.25, 1.75), alt=ALT)
def tug(c):
    ph.ground(c, -0.2, 5.4, 0.0)
    hl = kid(c, (0.3, 0.0), h=H, facing=1, lean=0.12)
    hr = kid(c, (4.9, 0.0), h=H, facing=-1, lean=0.12)
    y = hl[1]
    assert abs(hr[1] - y) < 1e-9
    xs = [hl[0], 1.35, 1.65, 2.45, 2.75, 3.55, 3.85, hr[0]]
    ph.rope(c, [(xs[0], y), (xs[1], y)])
    for k, (p, q) in enumerate(((xs[1], xs[2]), (xs[3], xs[4]), (xs[5], xs[6]))):
        m = inline_meter(c, (p, y), (q, y), case=q - p)
        c.label(tuple(m + (0, 0.05)), r"200\,\mathrm{N}", pos="above", gap=3)
        if k < 2:
            ph.rope(c, [(q, y), (xs[2 * k + 3], y)])
    ph.rope(c, [(xs[6], y), (xs[7], y)])
    ph.force(c, hl, (F, 0.0), kind="tension")
    ph.force(c, hr, (-F, 0.0), kind="tension")
    c.text(tuple(np.array(hl) + (0.05, -0.05)), "pull of the rope, 200 N", pos="below right", gap=3, color="series4")
    c.text(tuple(np.array(hr) + (-0.05, -0.05)), "pull of the rope, 200 N", pos="below left", gap=3, color="series4")
    c.view(-0.2, 5.4, -0.05, 1.45)
