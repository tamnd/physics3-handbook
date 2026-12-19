"""E1, Chapter 5, fig:cap-exr-two-spheres (exr:cap-two-spheres). Two metal spheres of radii 1.0 cm and 4.0 cm, far
apart, joined by a long thin wire, with the total charge 50 nC. The wire is drawn short and broken."""

from phb.figlib import HALF, figure, tint
from phb.figlib import physics as ph

ALT = ("A small metal sphere of radius 1.0 centimetre on the left and a large one of radius 4.0 centimetres on the "
       "right, joined by a thin wire with a break in it to show that it is long. Together they carry 50 nanocoulombs.")


@figure("e1-05-exr-two-spheres", size=(HALF, 1.3), alt=ALT)
def exr_two_spheres(c):
    c.view(-0.6, 5.4, -1.5, 1.4)
    c.circle((0, 0), 0.3, color="ink", width=1.0, fill=tint("muted", 0.85))
    c.circle((4.0, 0), 1.2, color="ink", width=1.0, fill=tint("muted", 0.85))
    ph.wire(c, [(0.3, 0), (1.5, 0)])
    ph.wire(c, [(1.8, 0), (2.8, 0)])
    for x in (1.5, 1.8):
        c.segment((x - 0.08, -0.15), (x + 0.08, 0.15), color="ink", width=0.8)
    c.segment((0, 0), (0, 0.3), color="ink", width=0.6)
    c.label((0, 0.3), r"1.0\,\mathrm{cm}", pos="above", gap=2)
    c.segment((4.0, 0), (4.0, 1.2), color="ink", width=0.6)
    c.label((4.0, 0.6), r"4.0\,\mathrm{cm}", pos="right", gap=2)
