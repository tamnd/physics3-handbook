"""S14, Chapter 13, fig:nla-exr-mistake (exr:nla-mistake). A child pulls a sledge of 12 kg along level snow with a
level rope (MK_* of _s14_13c.py, made up). (a) The scene, with an open arrow for the velocity of the sledge. (b) The
free-body diagram that the student drew: the weight down, the normal force up, the pull F of the rope forward, and the
friction drawn forward too, which is the mistake. A sketch, not to scale.
"""

from _s14_02a import open_arrow
from _s14_13c import MK_F, MK_M

from phb.figlib import figure, style
from phb.figlib import physics as ph

assert (MK_M, MK_F) == (12.0, 30.0)

ALT = ("Two panels. (a) A child walks to the right on level snow and holds a rope behind her. The rope runs level back "
       "to the top of a short post at the front of a low sledge, marked 12 kg. An open arrow above the sledge points "
       "right, marked v. (b) The diagram of the student: a box with four arrows. A long arrow from its middle points "
       "down, F g, and an arrow of the same length from its bottom face points up, F N. An arrow from its right side "
       "points right, F. A shorter arrow along its bottom face also points right, F f.")


def sledge(c, x0, x1, top, y_rope):
    """A sledge from x0 to x1: a low box on a runner that curls up at the front, and a short post at the front up to
    the height y_rope of the rope. Gives back the top of the post."""
    c.path([(x0, 0.03), (x1, 0.03), (x1 + 0.06, 0.07), (x1 + 0.08, 0.13)], color="ink", width=style.VECTOR)
    for x in (x0 + 0.12, x1 - 0.12):
        c.path([(x, 0.03), (x, 0.08)], color="ink", width=style.CTRL)
    ph.block(c, ((x0 + x1) / 2, (0.08 + top) / 2), x1 - x0, top - 0.08, label=r"12\,\mathrm{kg}")
    post = (x1 - 0.05, y_rope)
    c.path([(x1 - 0.05, top), post], color="ink", width=ph.PART)
    return post


@figure("s14-13-exr-mistake", size=(5.2, 1.8), panels=2, ratios=(1.7, 1.0), alt=ALT)
def mistake(a, b):
    a.caption = "the scene"
    ph.ground(a, -0.1, 2.35, 0.0)
    hand = ph.person(a, (2.0, 0.0), h=0.8, arm=-150.0, lean=0.03)
    post = sledge(a, 0.05, 0.95, 0.3, hand[1])
    a.path([post, tuple(hand)], color="ink", width=ph.PART)
    open_arrow(a, (0.3, 0.68), (0.75, 0.68), color="ink", w=0.025, head=0.09)
    a.label((0.75, 0.68), "v", pos="right", gap=3)
    a.view(-0.15, 2.4, -0.15, 1.05)

    b.caption = "the student's diagram"
    bw, bh = 0.5, 0.26
    bx = ph.block(b, (0.0, 0.5), bw, bh)
    mid = bx.center
    tip = ph.force(b, mid, (0.0, -0.42), kind="weight")
    b.point(tuple(mid), r=1.6)
    b.label(tuple(tip), "F_g", pos="right", gap=3, color="series1")
    tip = ph.force(b, bx.side("bottom") + (-0.1, 0.0), (0.0, 0.42), kind="normal")
    b.label(tuple(tip), "F_N", pos="left", gap=3, color="series3")
    tip = ph.force(b, bx.side("right"), (0.4, 0.0), kind="tension")
    b.label(tuple(tip), "F", pos="right", gap=3, color="series4")
    fb = bx.corner("bottom right") + (0.0, -0.03)
    tip = ph.force(b, fb, (0.22, 0.0), kind="friction")
    b.label(tuple(tip), "F_f", pos="right", gap=3, color="series2")
    b.view(-0.55, 0.95, -0.15, 1.05)
