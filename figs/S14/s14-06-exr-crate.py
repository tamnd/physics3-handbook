"""S14, Chapter 6, fig:inr-exr-crate. The crate of exr:inr-crate seen from above (CRATE_* of _s14_06c, made up). Two
ropes, one to the east and one to the north, with the pull of each on the crate from the point where it is tied, to
one scale (one unit of the drawing for 150 N). A north arrow. The friction of the floor is not drawn: the problem asks
for it.
"""

from _s14_05a import north
from _s14_06c import CRATE_E, CRATE_N

from phb.figlib import figure
from phb.figlib import physics as ph

K = 1.0 / CRATE_E      # units of the drawing for each newton
B = 0.6                # the crate, seen from above

ALT = ("A square crate seen from above. A rope tied to its right side runs to the east, and a rope tied to its top "
       "side runs to the north. An arrow along the east rope is marked rope, 150 N. A shorter arrow along the north "
       "rope is marked rope, 80 N. A north arrow stands at the lower left.")


@figure("s14-06-exr-crate", size=(4.6, 1.9), alt=ALT)
def crate(c):
    ph.block(c, (0.0, 0.0), B, B, fill="muted")
    pe, pn = (B / 2, 0.0), (0.0, B / 2)
    ph.rope(c, [pe, (B / 2 + 1.5, 0.0)], color="muted")
    ph.rope(c, [pn, (0.0, B / 2 + 0.85)], color="muted")
    e = ph.force(c, pe, (K * CRATE_E, 0.0), kind="tension")
    n = ph.force(c, pn, (0.0, K * CRATE_N), kind="tension")
    c.text(e, "rope", pos="above", gap=4, color="series4")
    c.label(((B / 2 + e[0]) / 2, 0.0), r"150\,\mathrm{N}", pos="below", gap=4, color="series4")
    c.text(n, "rope", pos="right", gap=4, color="series4")
    c.label((0.0, (B / 2 + n[1]) / 2), r"80\,\mathrm{N}", pos="left", gap=4, color="series4")
    north(c, (-1.3, -0.35), length=0.4)
