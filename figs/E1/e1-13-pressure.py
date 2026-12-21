"""E1, Chapter 13, fig:emw-pressure. The momentum that light gives to a black sheet and to a mirror.

The light falls at a right angle. (a) The black sheet takes the momentum p of the light. (b) The mirror sends the
light back with -p, so the change of the momentum of the light is -2p and the mirror takes +2p.
"""

import numpy as np

from phb.figlib import FULL, figure, style

P = 1.0                     # the length of the arrow p in drawing units
assert P - (-P) == 2 * P    # the mirror takes twice the momentum

ALT = ("Two panels. In the first, a wavy arrow of light labelled p comes from the left and ends on a dark vertical "
       "sheet, labelled black sheet; an arrow p on the far side of the sheet points to the right. In the second, the "
       "light comes in the same way, labelled p, hits a vertical mirror, labelled mirror, and goes back to the left "
       "as a wavy arrow labelled minus p, below it; an arrow 2 p, twice as long, points to the right from the mirror.")


def wave(c, y, x0, x1, label, pos):
    xs = np.linspace(x0, x1, 120)
    pts = np.stack([xs, y + 0.09 * np.sin(2 * np.pi * (xs - x0) / 0.35)], axis=1)
    c.curve(pts, color="ink", width=style.VECTOR)
    d = np.sign(x1 - x0)
    c.arrow((x1 - 0.05 * d, y), (x1 + 0.12 * d, y), color="ink", width=style.VECTOR)
    c.label(((x0 + x1) / 2, y), label, pos=pos, gap=6)


def sheet(c, black):
    if black:
        c.region([(0, -0.9), (0.18, -0.9), (0.18, 0.9), (0, 0.9)], color="ink", k=0.35)
    else:
        c.segment((0, -0.9), (0, 0.9), color="ink", width=style.CURVE)
        for y in np.linspace(-0.85, 0.75, 9):
            c.segment((0, y), (0.14, y + 0.12), color="ink", width=style.CONSTR)


@figure("e1-13-pressure", size=(FULL, 1.75), panels=2, alt=ALT)
def pressure(a, b):
    for k in (a, b):
        k.view(-2.2, 2.4, -1.25, 1.2)
    wave(a, 0.0, -2.0, -0.2, "\\mathbf{p}", "above")
    sheet(a, True)
    a.arrow((0.3, 0), (0.3 + P, 0), color="ink", width=style.CURVE, label="\\mathbf{p}", pos="above")
    a.text((0.09, -0.9), "black sheet", pos="below", size="small")
    a.caption = "absorbed"
    wave(b, 0.35, -2.0, -0.2, "\\mathbf{p}", "above")
    wave(b, -0.35, -0.2, -2.0, "-\\mathbf{p}", "below")
    sheet(b, False)
    b.arrow((0.3, 0), (0.3 + 2 * P, 0), color="ink", width=style.CURVE, label="2\\mathbf{p}", pos="above")
    b.text((0.05, -0.9), "mirror", pos="below", size="small")
    b.caption = "reflected"
