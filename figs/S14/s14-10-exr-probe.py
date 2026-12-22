"""S14, Chapter 10, fig:frc-exr-probe (exr:frc-probe, made up). A wooden block on a level table, pushed from the left by
a force probe with a flat end, drawn in an oblique view so that the face on the table shows. Hidden edges of the
bottom face are dashed: they show the area of contact. (a) The block on its large face (0.9 long, 0.45 deep, 0.3
high in the units of the drawing), with a load on top. (b) The same block on its narrow side (0.9 long, 0.3 deep,
0.45 high), with no load. No numbers: the readings are in the table of the problem (PR_* of _s14_10c).
"""

from _s14_10c import PR_M

from phb.figlib import figure, style
from phb.figlib import physics as ph

assert PR_M == (0.50, 1.00, 1.50, 2.00)

OX, OY = 0.55, 0.35            # the oblique view: a depth of 1 moves a point by (OX, OY)
W = 0.9                        # the length of the block along the push

ALT = ("Two panels, each a wooden block on a level table, seen from the front and a little above. A force probe with "
       "a handle and a rod with a flat end comes from the left and presses on the left face of the block, marked "
       "block. Dashed lines show the hidden edges of the face that rests on the table. (a) The block lies on its "
       "large face, so it is low and deep, and a smaller box marked load stands on top of it. (b) The same block "
       "stands on its narrow side, so it is higher and less deep, with no load. The face on the table is smaller in "
       "(b) than in (a).")


def P(x, y, z=0.0):
    """The point x along the table, y up and z deep into the page."""
    return (x + OX * z, y + OY * z)


def box(c, x0, y0, z0, w, h, d, fill="muted!25", hidden=False):
    """A box with its front lower left corner at (x0, y0, z0): the front, the top and the right face. hidden=True
    also draws the two hidden edges of its bottom face, dashed."""
    f = [P(x0, y0, z0), P(x0 + w, y0, z0), P(x0 + w, y0 + h, z0), P(x0, y0 + h, z0)]
    t = [P(x0, y0 + h, z0), P(x0 + w, y0 + h, z0), P(x0 + w, y0 + h, z0 + d), P(x0, y0 + h, z0 + d)]
    r = [P(x0 + w, y0, z0), P(x0 + w, y0, z0 + d), P(x0 + w, y0 + h, z0 + d), P(x0 + w, y0 + h, z0)]
    for pts, fl in ((f, fill), (t, "muted!12"), (r, "muted!40")):
        c.path(pts, color="ink", width=style.CTRL, closed=True, fill=fl)
    if hidden:
        c.path([P(x0, y0, z0), P(x0, y0, z0 + d), P(x0 + w, y0, z0 + d)], color="ink", width=style.CTRL,
               dash="dashed")


def scene(c, h, d, load):
    ph.ground(c, -0.85, 1.6, 0.0)
    box(c, 0.0, 0.0, 0.0, W, h, d, hidden=True)
    c.text(P(W, h / 2, d), "block", pos="right", gap=4)
    if load:
        box(c, 0.32, h, 0.1, 0.3, 0.2, 0.25, fill="muted!50")
        c.text(P(0.47, h + 0.2, 0.35), "load", pos="above", gap=3)
    # the force probe: a rod at the height of the middle of the left face, with its flat end on the left edge of
    # the block (the rest of the left face is hidden), and a handle
    x, y = 0.0, P(0.0, h / 2, d / 2)[1]
    c.path([(x - 0.37, y), (x - 0.02, y)], color="ink", width=style.VECTOR)
    c.path([(x - 0.02, y - 0.06), (x - 0.02, y + 0.06)], color="ink", width=style.VECTOR)
    c.rounded_rect(x - 0.8, y - 0.075, x - 0.37, y + 0.075, 0.04, color="ink", width=style.CTRL, fill="muted!45")
    c.text((x - 0.585, y + 0.075), "force probe", pos="above", gap=4)


@figure("s14-10-exr-probe", size=(4.7, 1.45), panels=2, share=True, alt=ALT)
def probe(a, b):
    scene(a, 0.3, 0.45, True)
    a.caption = "on its large face, with a load"
    scene(b, 0.45, 0.3, False)
    b.caption = "on its narrow side"
