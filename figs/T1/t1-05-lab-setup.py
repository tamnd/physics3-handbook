"""T1, Chapter 5, fig:htr-lab-setup. The two mugs of lab:htr-cup-cooling with their probes and the Arduino. A sketch."""

from _t1_05 import rect

from phb.figlib import WIDE, figure, style, tint
ALT = ("A sketch. Two equal mugs of hot water stand on two wooden boards. The mug on the left has a lid, and a "
       "probe goes through the lid into the water. The mug on the right is open, vapour rises from it, and a "
       "probe hangs in its water from a clip on the rim. The cables of both probes go to an Arduino on the "
       "right.")


def mug(c, x):
    """A mug with its left wall at x, 0.95 wide, on a board."""
    rect(c, x - 0.12, -0.1, x + 1.07, 0, fill=tint("series2", 0.6), color="ink", width=style.CTRL)
    rect(c, x + 0.05, 0.05, x + 0.9, 0.95, fill=tint("series1", 0.8), color=None)
    c.path([(x + 0.05, 0.95), (x + 0.9, 0.95)], color="series1", width=style.CTRL)
    c.polygon([(x, 0), (x + 0.95, 0), (x + 0.95, 1.12), (x + 0.9, 1.12), (x + 0.9, 0.05), (x + 0.05, 0.05), (x + 0.05, 1.12),
               (x, 1.12)], fill=tint("muted", 0.7), color="ink", width=style.CTRL)


def probe(c, x):
    c.rounded_rect(x - 0.035, 0.38, x + 0.035, 0.86, 0.03, color="ink", width=style.VECTOR, fill=tint("muted", 0.6))


@figure("t1-05-lab-setup", size=(WIDE, 2.3), alt=ALT)
def setup(c):
    mug(c, 0)
    rect(c, -0.05, 1.12, 1.0, 1.2, fill=tint("muted", 0.4), color="ink", width=style.CTRL)
    probe(c, 0.475)
    c.path([(0.475, 0.86), (0.475, 1.85), (3.35, 1.85), (3.35, 0.7)], color="ink", width=style.CTRL)
    mug(c, 1.55)
    probe(c, 2.02)
    c.path([(2.02, 0.86), (2.02, 1.3), (2.55, 1.3), (2.55, 1.6), (3.15, 1.6), (3.15, 0.7)], color="ink", width=style.CTRL)
    for x in (1.72, 2.2):
        c.path([(x + 0.04 * s, 1.0 + 0.09 * i) for i, s in enumerate((0, 1, 0, -1, 0, 1, 0))], color="muted",
               width=style.CTRL, smooth=True)
    c.rounded_rect(2.85, 0.25, 3.65, 0.7, 0.05, color="ink", width=style.VECTOR, fill=tint("muted", 0.85))
    c.text((3.25, 0.475), "Arduino", size="small")
    c.text((-0.05, 1.16), "lid", pos="left", gap=4, size="small")
    c.text((0.475, -0.1), "with the lid", pos="below", gap=3, size="small")
    c.text((2.02, -0.1), "open", pos="below", gap=3, size="small")
