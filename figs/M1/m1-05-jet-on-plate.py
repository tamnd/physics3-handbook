"""M1, Chapter 5, fig:jet-on-plate. A jet on a flat plate, and on a cup that turns the water back."""

from phb.figlib import FULL, figure, style, tint

ALT = ("Left: a jet of water comes from a nozzle at the left, hits a flat plate and spreads up and down along it; "
       "the jet pushes the plate to the right with the force m-dot v. Right: a cup turns the water back to the "
       "left at the same speed, and the force doubles to 2 m-dot v.")


def nozzle(c, x, y):
    c.polygon([(x - 0.9, y - 0.28), (x, y - 0.12), (x, y + 0.12), (x - 0.9, y + 0.28)], color="ink",
              fill=tint("muted", 0.6))


@figure("m1-05-jet-on-plate", size=(FULL, 2.0), panels=2, alt=ALT)
def jet(a, b):
    nozzle(a, 0.0, 0.0)
    a.polygon([(0.0, -0.1), (2.0, -0.1), (2.0, 0.1), (0.0, 0.1)], color=None, fill=tint("series2", 0.55))
    a.arrow((0.3, 0.35), (1.4, 0.35), color="series2", label="v", pos="above")
    a.label((0.6, -0.1), "\\dot{m}", pos="below")
    a.polygon([(2.0, -1.2), (2.15, -1.2), (2.15, 1.2), (2.0, 1.2)], color="ink", fill=tint("ink", 0.6))
    for s in (-1, 1):
        a.arrow((1.85, s * 0.3), (1.85, s * 1.1), color="series2", width=style.CTRL)
    a.arrow((2.15, 0.0), (3.2, 0.0), color="series1", width=1.2, label="F = \\dot{m} v", pos="below")
    a.caption = "flat plate"
    nozzle(b, 0.0, 0.0)
    b.polygon([(0.0, -0.1), (1.8, -0.1), (1.8, 0.1), (0.0, 0.1)], color=None, fill=tint("series2", 0.55))
    b.arc((1.8, 0.0), 0.75, -90, 90, color="ink", width=2.4)
    for s in (-1, 1):
        b.arrow((1.6, s * 0.55), (0.5, s * 0.75), color="series2", width=style.CTRL)
    b.label((0.5, 0.75), "v", pos="above", color="series2")
    b.label((0.5, -0.75), "v", pos="below", color="series2")
    b.arrow((2.55, 0.0), (4.3, 0.0), color="series1", width=1.2, label="F = 2\\dot{m} v", pos="below")
    b.caption = "cup"
