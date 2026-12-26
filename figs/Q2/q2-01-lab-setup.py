"""Q2, Chapter 1, fig:wfn-lab-setup. The lab from the side, not to scale: the laser on a book, the slide against a ruler at the
edge of the table, the wall 3 m away with the pattern spread up and down.
"""

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

ALT = ("A side view. On a table lies a book with a laser on it. Its level beam meets an upright slide that stands against "
       "a ruler near the edge of the table. Behind the slide the light spreads up and down and reaches a wall far to "
       "the right, where short bright stripes lie one above the other. A dimension arrow marks the distance L from the "
       "slide to the wall.")


@figure("q2-01-lab-setup", size=(FULL, 2.1), alt=ALT)
def lab_setup(c):
    c.polygon([(-0.4, -0.15), (5.0, -0.15), (5.0, 0), (-0.4, 0)], fill="muted!50", color="muted")
    c.segment((0.2, -0.15), (0.2, -1.1), color="muted", width=1.8)
    c.segment((4.6, -0.15), (4.6, -1.1), color="muted", width=1.8)
    c.polygon([(0.2, 0), (2.1, 0), (2.1, 0.42), (0.2, 0.42)], fill=tint("series1", 0.25), color="series1")
    c.text((1.15, 0.2), "book", pos="center", size="footnotesize")
    c.polygon([(0.4, 0.42), (1.9, 0.42), (1.9, 0.74), (0.4, 0.74)], fill="ink!80", color="ink")
    c.text((1.15, 0.74), "laser", pos="above", size="footnotesize", gap=3)
    y = 0.58
    c.segment((1.9, y), (4.3, y), color="series2", width=style.VECTOR)
    c.region([(4.36, y), (11.2, y + 1.1), (11.2, y - 1.1)], color="series2", k=0.8)
    c.polygon([(4.3, 0), (4.38, 0), (4.38, 1.15), (4.3, 1.15)], fill="ink", color=None)
    c.text((4.34, 1.15), "slide", pos="above", size="footnotesize", gap=3)
    c.polygon([(4.12, 0), (4.3, 0), (4.3, 0.12), (4.12, 0.12)], fill="muted", color="muted")
    c.text((4.1, 0.1), "ruler", pos="above left", size="footnotesize", gap=2)
    c.segment((11.2, -1.1), (11.2, 2.0), color="ink", width=1.8)
    c.text((11.2, 2.0), "wall", pos="left", size="footnotesize", gap=4)
    for k in range(-4, 5):
        c.segment((11.1, y + 0.25 * k - 0.06), (11.1, y + 0.25 * k + 0.06), color="series2", width=2.4)
    ph.dimension(c, (4.38, -0.75), (11.2, -0.75), "L", offset=0)
