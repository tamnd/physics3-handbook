"""S14, Chapter 12, fig:spr-thick-thin (sec:spr-materials). A model of two wires of one material and one length as
chains of atoms joined by springs (the atoms of fig:wgt-atoms), hanging from a ceiling, not to scale. A light bar joins
the lowest atoms, and the same load hangs from the middle of the bar. (a) A thin wire: two chains of two links; each
link stretches by EXT. (b) A wire with twice the area: four chains of two links; each chain carries half as much, so
each link stretches by EXT/2. Dashed lines mark the lower end with no load; double arrows mark the extensions Delta L
and Delta L / 2. No numbers.
"""

from _s14_12b import EXT, LINK, chain

from phb.figlib import figure, style
from phb.figlib import physics as ph

GAP = 0.24               # the spacing of the chains
BW, BH = 0.40, 0.26      # the load

ALT = ("Two drawings side by side, each hanging from a ceiling. (a) Two chains side by side, each of two springs with "
       "a small ball below each spring. A bar joins the two lowest balls, and a block marked load hangs from the "
       "middle of the bar. A dashed line a little above the bar marks the lower end with no load, and a double arrow "
       "between the dashed line and the bar is marked delta L. (b) Four such chains side by side, joined by a longer "
       "bar with the same block below it. Its bar sits closer to its dashed line, and the double arrow is marked "
       "delta L over 2.")


def wire(c, n, ext, label):
    xs = [k * GAP for k in range(n)]
    x0, x1 = xs[0] - 0.18, xs[-1] + 0.18
    ph.ceiling(c, x0 - 0.05, x1 + 0.05, 0.0)
    for x in xs:
        low = chain(c, x, 0.0, 2, ext)
    yb = low[1]
    c.path([(xs[0] - 0.06, yb), (xs[-1] + 0.06, yb)], color="ink", width=style.VECTOR)
    xm = (xs[0] + xs[-1]) / 2
    c.path([(xm, yb), (xm, yb - 0.16)], color="ink", width=style.CTRL)
    c.rounded_rect(xm - BW / 2, yb - 0.16 - BH, xm + BW / 2, yb - 0.16, 0.03, color="ink", width=style.CTRL,
                   fill="muted!20")
    c.text((xm + BW / 2, yb - 0.16 - BH / 2), "load", pos="right", gap=4)
    y0 = -2 * LINK
    c.path([(x0, y0), (x1, y0)], color="muted", width=style.CTRL, dash="dashed")
    xd = x1 + 0.12
    ph.dimension(c, (xd, y0), (xd, yb), None)
    c.label((xd, (y0 + yb) / 2), label, pos="right", gap=4)


@figure("s14-12-thick-thin", size=(4.2, 2.5), panels=2, ratios=(1, 1.4), aspect="equal", alt=ALT)
def thick_thin(a, b):
    a.caption = "thin wire"
    b.caption = "twice the area"
    wire(a, 2, EXT, r"\Delta L")
    wire(b, 4, EXT / 2, r"\Delta L/2")
