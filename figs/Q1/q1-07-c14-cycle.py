"""Q1, Chapter 7, fig:dcy-c14-cycle. A sketch of the carbon-14 cycle as boxes and arrows: cosmic-ray neutrons make
carbon-14 from nitrogen-14 in the upper air (n + 14N -> 14C + p, about 1.64 atoms per square centimetre each second,
Kovaltsov and others 2012); it burns to carbon dioxide, mixes with the oceans, and goes into plants and, by eating,
into animals and people. After death no new carbon-14 comes in, and the activity falls with the half-life of
5700 years (NUBASE2020). Not to scale."""

from phb.figlib import FULL, figure, style

ALT = ("A sketch of the carbon-14 cycle as six boxes joined by arrows. At the top, a box labelled upper air holds the "
       "reaction n plus nitrogen-14 gives carbon-14 plus p, with the words cosmic rays above it. An arrow labelled "
       "burns leads down to a box labelled carbon dioxide in the air. A double arrow labelled mixing joins it to a box "
       "labelled oceans on the right. An arrow labelled photosynthesis leads down from the air to a box labelled plants, an arrow labelled "
       "eating leads to a box labelled animals and people, and an arrow labelled death leads to a box at the lower "
       "right labelled remains. Under it a note reads no new carbon-14, A falls, half-life 5700 yr.")


def box(c, x0, y0, x1, y1, col="ink"):
    c.rounded_rect(x0, y0, x1, y1, 0.12, color=col, width=style.CTRL)
    return (x0 + x1) / 2, (y0 + y1) / 2


@figure("q1-07-c14-cycle", size=(FULL, 2.5), alt=ALT)
def cycle(c):
    ax, ay = box(c, 0.0, 2.5, 3.8, 3.3)
    c.text((ax, ay + 0.17), "upper air", pos="center")
    c.label((ax, ay - 0.19), r"n + {}^{14}\mathrm{N} \to {}^{14}\mathrm{C} + p", pos="center")
    c.text((ax, 3.3), "cosmic rays", pos="above")
    bx, by = box(c, 0.0, 1.3, 3.8, 1.9, col="series1")
    c.text((bx, by), "carbon dioxide in the air", pos="center", color="series1")
    ox, oy = box(c, 5.4, 1.3, 8.6, 1.9, col="series1")
    c.text((ox, oy), "oceans", pos="center", color="series1")
    c.arrow((ax, 2.5), (bx, 1.9), color="ink")
    c.text((ax + 0.1, 2.2), "burns", pos="right")
    c.arrow((3.8, by), (5.4, oy), color="ink", both=True)
    c.text((4.6, by), "mixing", pos="above")
    px, py = box(c, 0.0, 0.0, 1.9, 0.6)
    c.text((px, py), "plants", pos="center")
    mx, my = box(c, 2.9, 0.0, 5.6, 0.6)
    c.text((mx, my), "animals and people", pos="center")
    rx, ry = box(c, 6.6, 0.0, 8.6, 0.6, col="series2")
    c.text((rx, ry), "remains", pos="center", color="series2")
    c.arrow((px, 1.3), (px, 0.6), color="ink")
    c.text((px + 0.1, 0.95), "photosynthesis", pos="right")
    c.arrow((1.9, py), (2.9, my), color="ink")
    c.text((2.4, py), "eating", pos="above")
    c.arrow((5.6, my), (6.6, ry), color="ink")
    c.text((6.1, my), "death", pos="above")
    c.text((rx, 0.0), "no new carbon-14", pos="below", color="series2")
    c.label((rx, -0.42), r"A\ \mathrm{falls},\ t_{1/2} = 5700\ \mathrm{yr}", pos="below", color="series2")
