"""T1, Chapter 5, fig:htr-exr-flask. A thermos flask cut open, not to scale.

Two steel walls that meet at the neck, the vacuum between them, a stopper, and hot water inside.
"""

from phb.figlib import HALF, figure, style, tint

ALT = ("A thermos flask cut open. Two walls of steel meet at the neck, with a vacuum between them. A stopper closes the "
       "neck, and hot water fills the inside.")


def outline(half, y0, neck, shoulder, top):
    return [(-neck, top), (-neck, shoulder + 0.18), (-half, shoulder), (-half, y0), (half, y0), (half, shoulder),
            (neck, shoulder + 0.18), (neck, top)]


@figure("t1-05-exr-flask", size=(HALF, 2.5), alt=ALT)
def flask(c):
    outer = outline(0.45, 0.0, 0.24, 1.55, 1.98)
    inner = outline(0.33, 0.12, 0.17, 1.47, 1.98)
    c.polygon([(-0.33, 0.12), (0.33, 0.12), (0.33, 1.35), (-0.33, 1.35)], fill=tint("series1", 0.8), color=None)
    c.path([(-0.33, 1.35), (0.33, 1.35)], color="series1", width=style.CTRL)
    c.path(outer, color="ink", width=1.6)
    c.path(inner, color="ink", width=1.6)
    for s in (-1, 1):
        c.path([(s * 0.17, 1.98), (s * 0.24, 1.98)], color="ink", width=1.6)
    c.polygon([(-0.155, 1.72), (0.155, 1.72), (0.155, 2.02), (0.24, 2.02), (0.24, 2.15), (-0.24, 2.15), (-0.24, 2.02),
               (-0.155, 2.02)], fill=tint("series2", 0.6), color="ink", width=style.CTRL)
    for y, x, words in ((2.08, 0.2, "stopper"), (1.1, 0.39, "vacuum"), (0.6, 0.2, "hot water")):
        c.path([(x, y), (0.62, y)], color="ink", width=style.CTRL)
        c.text((0.62, y), words, pos="right", gap=2)
