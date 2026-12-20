"""E1, Chapter 11, fig:lac-exr-series-coils (exr:lac-series-coils). Two coils L_1 and L_2 in series between the
terminals A and B, close enough that each passes flux through the other (mutual inductance M). The dot marks the
end of each coil where the current must go in for its flux through the other coil to add to that coil's own flux.
(a) The current goes in at both dots: the fluxes add, L = L_1 + L_2 + 2M. (b) Coil 2 is turned round: the current
goes in at one dot and out at the other, L = L_1 + L_2 - 2M."""

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

ALT = ("Two circuits, each with two inductors in series between terminals A and B along a straight line, labelled "
       "L 1 and L 2, with a double-headed arrow labelled M between them. In the first each coil has a dot at its left "
       "end, where the current goes in. In the second the second coil has its dot at the right end.")


def panel(c, flip: bool, cap: str):
    c.view(-0.4, 4.4, -0.75, 0.9)
    ph.junction(c, (0, 0), "A", pos="left")
    ph.inductor(c, (0, 0), (1.8, 0), "L_1", size=1.0, loops=4)
    ph.wire(c, [(1.8, 0), (2.2, 0)])
    ph.inductor(c, (2.2, 0), (4.0, 0), "L_2", size=1.0, loops=4)
    ph.junction(c, (4.0, 0), "B", pos="right")
    c.point((0.4, -0.17), color="ink", r=1.5)
    c.point((3.6, -0.17) if flip else (2.6, -0.17), color="ink", r=1.5)
    c.arrow((1.3, -0.45), (2.7, -0.45), color="muted", width=style.CTRL)
    c.arrow((2.7, -0.45), (1.3, -0.45), color="muted", width=style.CTRL)
    c.label((2.0, -0.45), "M", pos="below")
    ph.current(c, (0, 0), (0.4, 0), "I", t=0.5, side=1, length=0.3)
    c.caption = cap


@figure("e1-11-exr-series-coils", size=(WIDE, 1.6), panels=2, share=False, alt=ALT)
def exr_series_coils(a, b):
    panel(a, False, "fluxes add")
    panel(b, True, "fluxes oppose")
