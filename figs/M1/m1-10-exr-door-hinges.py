"""M1, Chapter 10, fig:exr-door-hinges and exr:door-hinges. A door of 24 kg, 0.90 m wide, on two hinges 1.60 m apart on
its left side, seen from the front, with its weight at its centre. The figure gives the data, not the forces of the
hinges, which the problem asks for: 66 N each, horizontal (the solution)."""

from _m1_10 import G, WEIGHT, cg_mark, dim, force, hinge, wall

from phb.figlib import HALF, figure, style, tint

M, W, D, HD = 24.0, 0.90, 1.60, 2.0     # kg, width, the distance of the hinges, the height of the door (m)
FH = M * G * (W / 2) / D
assert abs(FH - 66.2) < 0.05
K = 0.0035    # units of the drawing for each newton

ALT = ("A door seen from the front, hung on two hinges, 1 and 2, on its left edge, 1.60 metres apart; the door is "
       "0.90 metres wide. An arrow points down from the centre of the door: its weight, 24 kilograms times g.")


@figure("m1-10-exr-door-hinges", size=(HALF, 2.6), alt=ALT)
def door(c):
    y0 = (HD - D) / 2
    wall(c, -0.06, -0.05, HD + 0.1, step=0.2, depth=0.1, side=-1)
    c.polygon([(0.0, 0.0), (W, 0.0), (W, HD), (0.0, HD)], fill=tint("ink", 0.9), color="ink", width=style.VECTOR)
    c.circle((W - 0.1, HD / 2), 0.03, color="ink", width=style.VECTOR, fill="white")
    for y, name in ((y0 + D, "1"), (y0, "2")):
        c.polygon([(-0.06, y - 0.08), (0.04, y - 0.08), (0.04, y + 0.08), (-0.06, y + 0.08)], fill="white",
                  color="ink", width=style.VECTOR)
        hinge(c, (-0.01, y), r=0.025)
        c.text((-0.12, y), name, pos="left")
    cg_mark(c, (W / 2, HD / 2), r=0.05)
    force(c, (W / 2, HD / 2), (0, -K * M * G), "mg", color=WEIGHT, pos="right")
    dim(c, (0.0, 0.0), (W, 0.0), "0.90\\,\\mathrm{m}", off=(0, -0.18), pos="below")
    dim(c, (W, y0), (W, y0 + D), "1.60\\,\\mathrm{m}", off=(0.3, 0), pos="right")
    for y in (y0, y0 + D):
        c.segment((0.04, y), (W + 0.35, y), color="muted", width=style.CONSTR, dash="dotted")
