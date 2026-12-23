"""S14, Chapter 11, fig:drg-exr-cargo (exr:drg-cargo). A crate of supplies of 150 kg (CG_M of _s14_11c.py) falls at its
terminal speed. (a) Before the canopy opens: the canopy is a small packed bundle on top of the crate, and the velocity
is a long open arrow down beside it (49.5 m/s, not printed). (b) Under the open canopy (canopy of
_s14_11a.py), with lines to the top corners of the crate, and a short open arrow down (6.07 m/s, not printed). The two
arrows have the lengths of the two speeds, to one scale. No forces: the problem asks the reader to draw them.
"""

from _s14_02a import open_arrow
from _s14_11a import canopy
from _s14_11c import CG_V0, CG_V1

from phb.figlib import figure, style

assert f"{CG_V0:.1f} {CG_V1:.2f}" == "49.5 6.07"
K = 0.032                # units of the drawing for each m/s
W, H = 0.5, 0.36         # the width and the height of the crate


def crate(c, x, y):
    """The crate with the middle of its top at (x, y)."""
    c.path([(x - W / 2, y - H), (x + W / 2, y - H), (x + W / 2, y), (x - W / 2, y)], color="ink",
           width=style.VECTOR, closed=True, fill="muted!30")
    c.path([(x - W / 2, y - H), (x + W / 2, y)], color="ink", width=0.5)
    c.path([(x - W / 2, y), (x + W / 2, y - H)], color="ink", width=0.5)


ALT = ("Two panels, each with a crate and an open arrow beside it that points down, marked velocity. (a) A small "
       "packed bundle sits on top of the crate, marked canopy closed, and the arrow is long. (b) A "
       "wide dome of cloth, marked canopy, hangs above the crate on four lines, and the arrow is short.")


@figure("s14-11-exr-cargo", size=(4.4, 2.3), panels=2, share=True, alt=ALT)
def cargo(a, b):
    a.caption = "before the canopy opens"
    crate(a, 0.0, 0.0)
    a.path([(-0.13, 0.0), (0.13, 0.0), (0.11, 0.16), (-0.11, 0.16)], color="ink", width=style.CTRL, closed=True,
           fill="muted!50")
    a.text((0.0, 0.16), "canopy closed", pos="above", gap=4)
    a.text((-W / 2, -H / 2), "crate", pos="left", gap=5)
    x0, y0 = 0.8, 0.3
    open_arrow(a, (x0, y0), (x0, y0 - K * CG_V0), color="ink", w=0.03, head=0.12)
    a.text((x0, y0 - K * CG_V0 / 2), "velocity", pos="right", gap=5)

    b.caption = "under the open canopy"
    crate(b, 0.0, -0.5)
    canopy(b, (0.0, 0.55), half=0.62, h=0.34, hands=[(-W / 2, -0.5), (W / 2, -0.5)])
    b.text((0.0, 0.89), "canopy", pos="above", gap=4)
    b.text((-W / 2, -0.5 - H / 2), "crate", pos="left", gap=5)
    open_arrow(b, (x0, -0.5), (x0, -0.5 - K * CG_V1), color="ink", w=0.03, head=0.12)
    b.text((x0, -0.5 - K * CG_V1 / 2), "velocity", pos="right", gap=5)
    for p in (a, b):
        p.view(-1.0, 1.5, -1.35, 1.05)
