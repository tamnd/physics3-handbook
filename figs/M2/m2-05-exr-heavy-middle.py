"""M2, Chapter 5, fig:chn-exr-heavy-middle (exr:chn-heavy-middle). Three beads on a straight cord with the tension F_T
between two posts, a apart and a from the posts. The outer beads have the mass m, the middle bead 2m, drawn larger."""

from _m2_05 import post
from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("A straight cord between two posts, with three beads on it. The four gaps, post to bead, bead to bead and bead "
       "to post, are each marked a. The outer beads are marked m, and the middle bead, drawn larger, is marked 2 m. "
       "The cord is marked F T.")

S = 2.0


@figure("m2-05-exr-heavy-middle", size=(FULL * 0.75, 1.3), alt=ALT)
def exr_heavy_middle(c):
    c.view(-0.6, 4 * S + 0.6, -0.85, 1.35)
    c.path([(0, 0), (4 * S, 0)], color="ink", width=0.7)
    post(c, 0, -0.7, 0.9, w=0.25)
    post(c, 4 * S, -0.7, 0.9, w=0.25)
    for j, (r, name) in enumerate(((0.16, "m"), (0.21, "2m"), (0.16, "m")), start=1):
        ph.ball(c, (j * S, 0), r)
        c.label((j * S, -r), name, pos="below", gap=3)
    for j in range(4):
        ph.dimension(c, (j * S, 0.75), ((j + 1) * S, 0.75), "a")
    for x in range(5):
        c.path([(x * S, 0.25 if 0 < x < 4 else 0.95), (x * S, 0.85)], color="muted", width=style.CONSTR)
    c.label((0.5 * S, 0), r"F_\mathrm{T}", pos="above", gap=3)
