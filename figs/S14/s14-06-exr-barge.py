"""S14, Chapter 6, fig:inr-exr-barge. The barge of exr:inr-barge seen from above (BARGE_* of _s14_06c, made up). A
straight canal runs east between two banks; a tug ahead tows the barge on a rope. Two forces on the barge, to one
scale (one unit of the drawing for 1200 N): the pull of the tow rope, 1200 N to the east, from the bow; the push of
the wind, 500 N to the north, from the middle of its north side. A north arrow. The push of the water is not drawn: the problem asks
for it.
"""

from _s14_05a import north
from _s14_06c import BARGE_E, BARGE_N

from phb.figlib import figure, style
from phb.figlib import physics as ph

K = 1.0 / BARGE_E          # units of the drawing for each newton
BANK = 0.72                # the banks of the canal, north and south of its middle line
L, W = 1.3, 0.42           # the barge

ALT = ("A canal seen from above, running from left to right between two banks. A long barge lies in the canal, and "
       "a small tug ahead of it pulls it with a rope. An arrow from the front of the barge points east along the "
       "rope, marked tow rope, 1200 N. A shorter arrow from the north side of the barge points north, across the canal, "
       "marked wind, 500 N. A north arrow stands on the left.")


@figure("s14-06-exr-barge", size=(4.6, 1.9), alt=ALT)
def barge(c):
    ph.ground(c, -1.7, 3.1, -BANK)
    ph.ceiling(c, -1.7, 3.1, BANK + 0.25)
    c.rounded_rect(-L / 2, -W / 2, L / 2, W / 2, 0.12, color="ink", width=style.VECTOR, fill="muted!30")
    c.rounded_rect(2.35, -0.14, 2.85, 0.14, 0.07, color="ink", width=style.VECTOR, fill="muted!30")
    c.text((2.6, 0.14), "tug", pos="above", gap=3)
    ph.rope(c, [(L / 2, 0.0), (2.35, 0.0)], color="muted")
    t = ph.force(c, (L / 2, 0.0), (K * BARGE_E, 0.0), kind="tension")
    w = ph.force(c, (0.0, W / 2), (0.0, K * BARGE_N), kind="push")
    c.text(((L / 2 + t[0]) / 2, 0.0), "tow rope", pos="above", gap=4, color="series4")
    c.label(((L / 2 + t[0]) / 2, 0.0), r"1200\,\mathrm{N}", pos="below", gap=4, color="series4")
    c.text(w, "wind", pos="right", gap=4)
    c.label((0.0, W / 2 + K * BARGE_N / 2), r"500\,\mathrm{N}", pos="left", gap=4)
    north(c, (-1.35, -0.3), length=0.4)
