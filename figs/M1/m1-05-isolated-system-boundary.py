"""M1, Chapter 5, fig:isolated-system-boundary. The boundary of a system of two cars: inside forces and outside
forces."""

from phb.figlib import WIDE, figure

from _m1_05 import cart, ground

ALT = ("Two cars on a floor inside a dashed boundary. The forces of the cars on each other are inside the "
       "boundary. The weights point down and the normal forces of the floor point up; they cross the boundary. "
       "Each weight is cancelled by a normal force, so the net outside force is zero.")


@figure("m1-05-isolated-system-boundary", size=(WIDE, 2.2), alt=ALT)
def boundary(c):
    ground(c, -0.5, 6.0, 0.0)
    cart(c, 1.0, 0.0, w=2.2, h=0.7, color="series1")
    cart(c, 3.2, 0.0, w=2.2, h=0.7, color="series2")
    c.rounded_rect(0.6, 0.05, 5.8, 1.6, 0.3, color="ink", dash="dashed", width=0.6)
    c.text((3.2, 1.6), "system", pos="above", size="footnotesize")
    y = 0.57
    c.arrow((3.2, y), (2.5, y), color="series1", label="\\mathbf{F}_{BA}", pos="above")
    c.arrow((3.2, y), (3.9, y), color="series2", label="\\mathbf{F}_{AB}", pos="above")
    for x, xn in ((2.1, 1.25), (4.3, 5.15)):
        c.arrow((x, 0.55), (x, -0.95), color="muted", label="m\\mathbf{g}", pos="right")
        c.arrow((xn, 0.0), (xn, 1.45), color="muted")
        c.label((xn, 1.2), "\\mathbf{F}_N", pos="left" if xn < 3 else "right", color="muted")
    c.text((6.2, 1.0), "inside forces cancel in pairs", pos="right", size="footnotesize")
    c.text((6.2, 0.5), "outside forces sum to zero", pos="right", size="footnotesize", color="muted")
