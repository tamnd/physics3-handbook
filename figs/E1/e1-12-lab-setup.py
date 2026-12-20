"""E1, Chapter 12, fig:mxw-lab-setup. The two desk labs that lab:mxw-speed-of-light combines, drawn as diagrams and
not to scale. (a) The foil capacitor of lab:cap-epsilon0: two squares of foil on boards, held apart at the corners by
spacers of N sheets of paper of thickness t, so d = N t; a meter reads C. Its result in Chapter 5 is
eps0 = 8.9(4)e-12 F/m. (b) The coil of lab:bsv-coil-field: 50 turns of radius R on edge, a phone flat on the axis at
the distance z with its magnetometer, and a cell, a resistor and an ammeter in series. Its result is
mu0 = 1.253e-6 T m/A with 1.6 percent, 1.253(20)e-6."""

from _e1_12 import ring

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

ALT = ("Two diagrams. (a) A side view of two boards, one above the other, each with a sheet of foil on its inner "
       "face. Small stacks of paper at the corners hold them apart by the gap d, equal to N times t, and a book "
       "lies on top. Two leads join the foils to a meter that reads the capacitance C. The result is epsilon "
       "nought equal to 8.9 plus or minus 0.4 times 10 to the minus 12 farads per metre. (b) A coil of wire stands "
       "on its edge, and a phone lies flat on its axis at the distance z. A cell, a resistor and an ammeter drive "
       "a current I through the coil. The result is mu nought equal to 1.253 plus or minus 0.020 times 10 to the "
       "minus 6 tesla metres per ampere.")


@figure("e1-12-lab-setup", size=(FULL, 2.4), panels=2, cols=2, alt=ALT)
def lab_setup(a, b):
    a.view(-1.6, 1.6, -1.2, 1.05)
    a.region([(-1.3, -0.55), (0.9, -0.55), (0.9, -0.42), (-1.3, -0.42)], color="muted", k=0.75, edge="ink")
    a.region([(-1.3, 0.12), (0.9, 0.12), (0.9, 0.25), (-1.3, 0.25)], color="muted", k=0.75, edge="ink")
    a.segment((-1.05, -0.40), (0.65, -0.40), color="accent", width=2.0)
    a.segment((-1.05, 0.10), (0.65, 0.10), color="accent", width=2.0)
    for x in (-1.25, 0.72):
        a.region([(x, -0.42), (x + 0.13, -0.42), (x + 0.13, 0.12), (x, 0.12)], color="muted", k=0.9, edge="muted")
    a.region([(-0.9, 0.25), (0.5, 0.25), (0.5, 0.5), (-0.9, 0.5)], color="muted", k=0.6, edge="ink")
    a.text((-0.2, 0.375), "book", size="footnotesize")
    ph.dimension(a, (-0.2, 0.10), (-0.2, -0.40), "d = Nt")
    ph.wire(a, [(0.65, 0.10), (1.3, 0.10), (1.3, -0.05)])
    ph.wire(a, [(0.65, -0.40), (1.3, -0.40), (1.3, -0.3)])
    a.circle((1.3, -0.175), 0.13, color="ink", width=style.VECTOR, fill="white")
    a.text((1.3, -0.175), "C", size="footnotesize")
    a.label((0, -1.05), r"\varepsilon_0 = 8.9(4)\times10^{-12}\ \mathrm{F/m}", pos="center", color="accent")
    a.caption = "the foil capacitor"

    b.view(-1.6, 1.6, -1.2, 1.05)
    ring(b, -0.7, 0.5, k=0.28, color="ink", width=2.0)
    b.rounded_rect(-0.6, -0.06, 0.75, 0.06, 0.03, color="ink", width=style.VECTOR, fill=tint("muted", 0.8))
    b.point((0.1, 0), color="accent", r=2.0)
    b.path([(-0.7, -0.68), (-0.7, -0.84)], color="mutedtext", width=style.CTRL)
    b.path([(0.1, -0.68), (0.1, -0.84)], color="mutedtext", width=style.CTRL)
    b.arrow((-0.7, -0.76), (0.1, -0.76), color="mutedtext", width=style.CTRL)
    b.label((-0.3, -0.76), "z", pos="below", color="mutedtext")
    b.text((0.35, 0.06), "phone", pos="above", size="footnotesize")
    ph.dimension(b, (-1.0, 0.0), (-1.0, 0.5), "R")
    ph.wire(b, [(-0.7, 0.5), (-0.7, 0.85), (0.2, 0.85)])
    ph.resistor(b, (0.2, 0.85), (0.8, 0.85), size=0.5)
    ph.wire(b, [(0.8, 0.85), (1.35, 0.85), (1.35, 0.6)])
    ph.battery(b, (1.35, 0.6), (1.35, 0.2))
    ph.meter(b, (1.35, 0.2), (1.35, -0.3), kind="A")
    ph.wire(b, [(1.35, -0.3), (1.35, -0.55), (-0.7, -0.55), (-0.7, -0.5)])
    b.label((0, -1.05), r"\mu_0 = 1.253(20)\times10^{-6}\ \mathrm{T\,m/A}", pos="center", color="accent")
    b.caption = "the coil and the phone"
