"""E1, Chapter 12, fig:mxw-four. The four equations of Maxwell as pictures. (a) Gauss's law: lines of E leave a
closed surface round a positive charge. (b) No magnetic charge: the closed lines of B of a small bar magnet (the
lines outside are those of two poles at x = +-0.55, and an arrow inside the magnet closes them), and a closed surface round one end. (c) Faraday's
law: B out of the page and growing; E circles it clockwise (the minus sign, Lenz). (d) The Ampere-Maxwell law: a
current I out of the page, or a growing E out of the page; B circles it anticlockwise (the right-hand rule)."""


import numpy as np
from _e1_12 import loop_arrow, odot

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

ALT = ("Four panels. (a) Gauss's law: straight field lines of E leave a positive charge and cross a dashed closed "
       "surface round it. (b) No magnetic charge: a bar magnet with its north end on the right; closed lines of B "
       "leave the north end, curve round and enter the south end, and continue through the magnet. A dashed closed "
       "surface round the north end has as many lines going in as coming out. (c) Faraday's law: dots show a "
       "magnetic field out of the page that grows, and a circle of E goes clockwise round it. (d) The Ampere-Maxwell "
       "law: a current, or an electric field that grows, comes out of the page at the centre, and a circle of B goes "
       "anticlockwise round it.")


@figure("e1-12-four", size=(FULL, 3.6), panels=4, cols=2, alt=ALT)
def four(a, b, c, d):
    for p in (a, b, c, d):
        p.view(-1.6, 1.6, -1.15, 1.15)

    ph.field_lines(a, [(1, (0, 0))], n=10, box=(-1.6, 1.6, -1.15, 1.15), start=0.2)
    a.circle((0, 0), 0.7, color="mutedtext", width=style.VECTOR, dash="dashed")
    a.label((0.5, -0.5), "S", pos="below right", color="mutedtext")
    a.caption = "Gauss's law"

    ph.field_lines(b, [(1, (0.55, 0)), (-1, (-0.55, 0))], n=10, box=(-5, 5, -4, 4), start=0.05, phase=0.5,
                   color="accent", draw_charges=False)
    b.rounded_rect(-0.7, -0.17, 0.7, 0.17, 0.03, color="ink", width=style.VECTOR, fill=tint("muted", 0.85))
    b.segment((0, -0.17), (0, 0.17), color="ink", width=style.CTRL)
    b.text((0.42, 0.06), "N", size="footnotesize")
    b.text((-0.42, 0.06), "S", size="footnotesize")
    b.arrow((-0.6, -0.09), (0.6, -0.09), color="accent", width=style.CTRL)
    b.circle((0.6, 0), 0.34, color="mutedtext", width=style.VECTOR, dash="dashed")
    b.label((1.2, 0.85), r"\mathbf{B}", pos="right", color="accent")
    b.caption = "no magnetic charge"

    for x in np.arange(-0.6, 0.61, 0.3):
        for y in np.arange(-0.6, 0.61, 0.3):
            if x * x + y * y < 0.75 ** 2:
                odot(c, (x, y), r=0.055, color="accent")
    c.circle((0, 0), 0.95, color="ink", width=style.VECTOR)
    for ang in (90, 210, 330):
        loop_arrow(c, (0, 0), 0.95, ang, cw=True, color="ink")
    c.label((0.67, 0.67), r"\mathbf{E}", pos="above right")
    c.text((1.05, -0.85), "B grows", pos="right", color="accent")
    c.caption = "Faraday's law"

    odot(d, (0, 0), r=0.1, color="ink")
    d.label((0, -0.1), r"I \text{ or } \partial\mathbf{E}/\partial t", pos="below")
    for r in (0.6, 0.95):
        d.circle((0, 0), r, color="accent", width=style.VECTOR)
        for ang in (90, 210, 330):
            loop_arrow(d, (0, 0), r, ang + (30 if r < 0.7 else 0), cw=False, color="accent")
    d.label((0.67, 0.67), r"\mathbf{B}", pos="above right", color="accent")
    d.caption = "Ampère-Maxwell law"
