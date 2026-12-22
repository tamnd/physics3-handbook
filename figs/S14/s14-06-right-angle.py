"""S14, Chapter 6, fig:inr-right-angle. The box of ex:inr-right-angle (RIGHT_E = 30 N to the east, RIGHT_N = 40 N to
the north, net 50 N at 53 degrees from east toward north). (a) Seen from above: the box, the two ropes, and the pull of
each rope from the point where it is tied. (b) The scale drawing on squared paper, one square (Q units) for 10 N:
3 squares east, then 4 squares north, and the net force in the accent from the tail of the first to the head of the
second, with the angle marked.
"""

from _s14_06a import RIGHT_ANGLE, RIGHT_E, RIGHT_N, RIGHT_NET

from phb.figlib import figure, style
from phb.figlib import physics as ph

Q = 0.32           # one square, for 10 N
K = Q / 10         # units for each newton
B = 0.5            # the box, seen from above

ALT = ("Two panels. (a) A box seen from above. One rope pulls it to the east with 30 N and another rope pulls it to "
       "the north with 40 N. (b) Squared paper. An arrow 3 squares long points east, and from its head an arrow 4 "
       "squares long points north. A coloured arrow, the net force of 50 N, goes from the tail of the first arrow to "
       "the head of the second, at 53 degrees from east toward north.")


@figure("s14-06-right-angle", size=(5.2, 2.4), panels=2, ratios=(1.0, 1.0), alt=ALT)
def right_angle(a, b):
    ph.block(a, (0.0, 0.0), B, B)
    pe, pn = (B / 2, 0.0), (0.0, B / 2)
    a.path([pe, (B / 2 + 1.55, 0.0)], color="muted", width=style.CTRL)
    a.path([pn, (0.0, B / 2 + 1.55)], color="muted", width=style.CTRL)
    a.arrow(pe, (B / 2 + K * RIGHT_E, 0.0), color="ink", width=ph.FORCE)
    a.label((B / 2 + K * RIGHT_E / 2, 0.0), r"30\,\mathrm{N}", pos="below", gap=3)
    a.arrow(pn, (0.0, B / 2 + K * RIGHT_N), color="ink", width=ph.FORCE)
    a.label((0.0, B / 2 + K * RIGHT_N / 2), r"40\,\mathrm{N}", pos="right", gap=3)
    # the directions
    o = (-1.0, -0.75)
    a.arrow(o, (o[0] + 0.4, o[1]), color="muted", width=style.CTRL)
    a.arrow(o, (o[0], o[1] + 0.4), color="muted", width=style.CTRL)
    a.text((o[0] + 0.4, o[1]), "east", pos="right", color="muted")
    a.text((o[0], o[1] + 0.4), "north", pos="above", color="muted")

    b.grid(-Q, 5 * Q, -Q, 5 * Q, step=Q)
    e, n = 3 * Q, 4 * Q
    b.arrow((0.0, 0.0), (e, 0.0), color="ink", width=style.VECTOR)
    b.label((e / 2, 0.0), r"30\,\mathrm{N}", pos="below", gap=3)
    b.arrow((e, 0.0), (e, n), color="ink", width=style.VECTOR)
    b.label((e, n / 2), r"40\,\mathrm{N}", pos="right", gap=3)
    ph.force(b, (0.0, 0.0), (e, n))
    b.label((e / 2, n / 2), rf"F_\text{{net}} = {RIGHT_NET:.0f}\,\mathrm{{N}}", pos="above left", color="accent",
            gap=3)
    b.angle((0.0, 0.0), (e, 0.0), (e, n), label=rf"{RIGHT_ANGLE:.0f}^\circ", r=16.0)
    b.right_angle((e, 0.0), (0.0, 0.0), (e, n))
