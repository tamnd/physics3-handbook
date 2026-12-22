"""S14, Chapter 6, fig:inr-exr-tablecloth. The tablecloth trick of exr:inr-tablecloth, seen from the side (made up).
(a) Before the pull: a plate on a cloth that covers the table and hangs over its right edge; the distance of 30 cm from
the plate to the edge is marked; a hand pulls the hanging end of the cloth down (the arrow of the pull). (b) While the
cloth slides out: most of the cloth has gone over the edge, and its end is still under the plate; the plate has moved a little toward the edge (its first
place dashed); the open arrow is the velocity of the cloth. The shift of the plate is about 2 cm, at the scale of the
30 cm mark.
"""

from _s14_02a import open_arrow
from _s14_05b import table

from phb.figlib import figure, style
from phb.figlib import physics as ph

TOP = 0.75                 # the upper face of the table
LEFT, EDGE = -1.25, 0.75   # the ends of the table top
PX = -0.45                 # the middle of the plate in (a)
CT = 0.02                  # the thickness of the cloth

ALT = ("Two panels of a table seen from the side. (a) A plate stands on a cloth that covers the table and hangs "
       "down over the right edge. A mark shows the distance of 30 cm from the plate to the edge. An arrow pulls the "
       "hanging end of the cloth down. (b) Most of the cloth has slid over the edge, with an open arrow for its "
       "velocity, and its end is still under the plate. The plate has moved a little toward the edge, and a dashed outline shows where it was.")


def plate(c, x, y, dash="solid", color="ink"):
    """A plate seen from the side, its foot on the line y and its middle at x."""
    c.path([(x - 0.13, y), (x + 0.13, y), (x + 0.24, y + 0.06), (x - 0.24, y + 0.06)], color=color,
           width=style.CTRL, closed=True, fill=None if dash != "solid" else "white", dash=dash)


def cloth(c, x0, hang):
    """The cloth from x0 on the table top to the edge, and down over the edge by `hang`."""
    c.path([(x0, TOP), (EDGE, TOP), (EDGE + CT, TOP - 0.02), (EDGE + CT, TOP - hang)], color="accent",
           width=style.CURVE)


@figure("s14-06-exr-tablecloth", size=(4.6, 1.9), panels=2, share=True, alt=ALT)
def tablecloth(a, b):
    for c in (a, b):
        ph.ground(c, -1.45, 1.35, 0.0)
        table(c, EDGE, TOP, LEFT)
    cloth(a, LEFT, 0.35)
    plate(a, PX, TOP + CT)
    ph.dimension(a, (PX, TOP + 0.3), (EDGE, TOP + 0.3), label=r"30\,\mathrm{cm}")
    ph.force(a, (EDGE + CT, TOP - 0.35), (0.0, -0.3), color="ink")
    a.text((EDGE + CT, TOP - 0.5), "pull", pos="right", gap=4)
    a.text((LEFT + 0.25, TOP + CT), "cloth", pos="above", gap=3, color="accent")

    cloth(b, PX - 0.05, 0.6)
    plate(b, PX, TOP + CT, dash="dashed", color="muted")
    plate(b, PX + 0.08, TOP + CT)
    open_arrow(b, (EDGE + 0.15, TOP - 0.1), (EDGE + 0.15, TOP - 0.55), w=0.03, head=0.12)
