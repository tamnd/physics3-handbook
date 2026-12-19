"""E1, Chapter 12, fig:mxw-continuity. A small box with its faces at x and x + dx, in an oblique view. The current
density J points along x; the arrows that leave through the right face are longer than those that enter through
the left face, so the charge inside falls."""

from phb.figlib import WIDE, figure, style, tint
from phb.figlib import physics as ph

ALT = ("A small box in an oblique view, shaded. Short arrows of the current density enter its left face, and longer "
       "arrows leave its right face. The left face is at x and the right face at x plus dx. A label inside says the "
       "charge density falls.")

DX, DY, OX, OY = 1.6, 1.0, 0.55, 0.4


@figure("e1-12-continuity", size=(WIDE, 1.9), alt=ALT)
def continuity(c):
    c.view(-1.6, 3.9, -0.5, 1.75)
    front = [(0, 0), (DX, 0), (DX, DY), (0, DY)]
    c.polygon([(0, DY), (DX, DY), (DX + OX, DY + OY), (OX, DY + OY)], fill=tint("accent", 0.85), color="ink")
    c.polygon([(DX, 0), (DX + OX, OY), (DX + OX, DY + OY), (DX, DY)], fill=tint("accent", 0.78), color="ink")
    c.polygon(front, fill=tint("accent", 0.9), color="ink")
    c.path([(0, 0), (OX, OY), (OX, DY + OY)], color="ink", width=style.CTRL, dash="dashed")
    c.path([(OX, OY), (DX + OX, OY)], color="ink", width=style.CTRL, dash="dashed")
    for y in (0.3, 0.7):
        c.arrow((-0.75 + 0.27, y + 0.2), (0.27, y + 0.2), color="ink")
        c.arrow((DX + 0.27, y + 0.2), (DX + 0.27 + 1.3, y + 0.2), color="ink")
    c.label((-0.5, 1.15), r"\mathbf{J}(x)", pos="above")
    c.label((DX + 1.0, 1.15), r"\mathbf{J}(x + \mathrm{d}x)", pos="above")
    ph.dimension(c, (DX, -0.15), (0, -0.15), r"\mathrm{d}x", offset=0)
    c.text((0.95, 0.3), "charge falls", color="ink")
