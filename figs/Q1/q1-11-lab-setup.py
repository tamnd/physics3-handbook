"""Q1, Chapter 11, fig:dbw-lab-setup. The set-up of lab:dbw-hair-mesh, as a schematic, not to scale. (a) Side view:
a laser pointer lying on a pile of books shines through a hair taped across a hole in a card; the pattern falls on
a sheet of paper on the wall at L = 2.00 m. (b) The card seen along the beam: a hole about 10 mm across with the
hair taped across it, and the red spot of the beam, 1 to 2 mm wide, centred on the hair.
"""

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("Two panels. Panel a is a side view, not to scale. At the left a laser pointer lies on a pile of books. "
       "Its beam goes to the right through a card standing upright, labelled hair on card. The beam spreads "
       "into a fan that reaches a sheet of paper on a wall at the right. A dimension line from the card to the "
       "wall is marked L equals 2.00 m. Panel b shows the card seen along the beam, a rectangle with a round "
       "hole. A thin line, the hair, crosses the hole and is held by two strips of tape. A small spot of the "
       "beam sits on the hair in the middle.")


@figure("q1-11-lab-setup", size=(FULL, 2.0), panels=2, share=False, alt=ALT)
def lab_setup(a, b):
    for i in range(3):
        a.polygon([(-0.2, 0.15 * i), (0.7, 0.15 * i), (0.7, 0.15 * i + 0.13), (-0.2, 0.15 * i + 0.13)],
                  fill="light", color="ink", width=style.CTRL)
    a.text((0.25, 0), "books", pos="below", size="footnotesize", gap=3)
    a.polygon([(0.0, 0.45), (0.55, 0.45), (0.55, 0.57), (0.0, 0.57)], fill="light", color="ink", width=style.CTRL)
    a.text((0.27, 0.57), "laser pointer", pos="above", size="footnotesize", gap=3)
    a.segment((0.55, 0.51), (1.2, 0.51), color="accent", width=style.VECTOR)
    a.segment((1.2, 0.2), (1.2, 0.85), color="ink", width=2.2)
    a.text((1.2, 0.85), "hair on card", pos="above", size="footnotesize", gap=3)
    a.region([(1.2, 0.51), (3.4, 0.95), (3.4, 0.07)], color="accent", k=0.85)
    a.segment((1.2, 0.51), (3.4, 0.51), color="accent", width=style.CTRL)
    a.segment((3.45, -0.1), (3.45, 1.15), color="ink", width=2.4)
    a.segment((3.4, 0.0), (3.4, 1.0), color="muted", width=1.4)
    a.text((3.45, 1.15), "paper on the wall", pos="above left", size="footnotesize", gap=3)
    ph.dimension(a, (1.2, -0.25), (3.4, -0.25), r"L = 2.00\ \mathrm{m}")
    b.polygon([(-0.9, -0.6), (0.9, -0.6), (0.9, 0.6), (-0.9, 0.6)], fill="light", color="ink", width=style.CTRL)
    b.circle((0, 0), 0.4, color="ink", width=style.CTRL)
    b.segment((-0.75, -0.05), (0.75, 0.05), color="ink", width=1.0)
    for s in (1, -1):
        b.polygon([(s * 0.5, -0.18), (s * 0.85, -0.18), (s * 0.85, 0.18), (s * 0.5, 0.18)], color="muted",
                  width=style.CONSTR)
    b.circle((0, 0), 0.07, fill="accent", color="accent", width=style.CONSTR)
    b.text((0.0, 0.6), "card", pos="above", size="footnotesize", gap=3)
    b.text((0.67, 0.18), "tape", pos="above", size="footnotesize", gap=2)
    b.text((-0.3, -0.03), "hair", pos="below", size="footnotesize", gap=4)
    a.caption = "side view"
    b.caption = "the card along the beam"
