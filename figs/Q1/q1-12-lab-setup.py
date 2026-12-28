"""Q1, Chapter 12, fig:wpk-lab-setup. The set-up of lab:wpk-tone-bursts, a sketch not to scale (inches). (a) A
laptop with a speaker plays the tone bursts; three arcs spread to a phone 30 cm away. (b) Side view: a laser pointer
on a pile of books shines through a slit between two razor blades on a card; the beam spreads into a fan on a sheet
of paper on the wall at L = 2.00 m. An inset above the fan shows the card seen along the beam: two blades, one above
the other, with a narrow horizontal gap and the spot of the beam on it.
"""

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("Two panels, not to scale. Panel a: a laptop at the left, labelled computer, with a speaker, from which three "
       "short arcs spread to the right towards a phone standing upright, labelled phone. A dimension line between "
       "them is marked 30 cm. Panel b: a laser pointer lies on a pile of books at the left. Its beam goes to the "
       "right through a card that holds two razor blades with a narrow gap between them, drawn as an inset seen "
       "along the beam. Behind the card the beam spreads into a fan that reaches a sheet of paper on a wall at the "
       "right. A dimension line from the card to the wall is marked L equals 2.00 m.")


def box(c, x0, y0, x1, y1, fill="light", width=style.CTRL):
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=fill, color="ink", width=width)


@figure("q1-12-lab-setup", size=(FULL, 2.2), panels=2, share=False, ratios=(1, 1.7), alt=ALT)
def lab_setup(a, b):
    box(a, 0.0, 0.0, 0.8, 0.06)
    box(a, 0.08, 0.06, 0.72, 0.55)
    a.text((0.4, 0.0), "computer", pos="below", size="footnotesize", gap=3)
    box(a, 0.86, 0.0, 1.02, 0.36)
    a.circle((0.94, 0.18), 0.05, color="ink", width=style.CTRL)
    for r in (0.16, 0.27, 0.38):
        a.arc((1.02, 0.18), r, -32, 32, color="accent", width=style.CTRL)
    a.rounded_rect(1.85, 0.0, 2.0, 0.42, 0.03, color="ink", width=style.CTRL)
    a.text((1.925, 0.42), "phone", pos="above", size="footnotesize", gap=3)
    ph.dimension(a, (1.02, -0.32), (1.85, -0.32), r"30\ \mathrm{cm}")
    a.caption = "the tone bursts"
    for i in range(3):
        box(b, -0.2, 0.15 * i, 0.7, 0.15 * i + 0.13)
    b.text((0.25, 0), "books", pos="below", size="footnotesize", gap=3)
    box(b, 0.0, 0.45, 0.55, 0.57)
    b.text((0.27, 0.57), "laser pointer", pos="above", size="footnotesize", gap=3)
    b.segment((0.55, 0.51), (1.2, 0.51), color="accent", width=style.VECTOR)
    b.segment((1.2, 0.2), (1.2, 0.85), color="ink", width=2.2)
    b.region([(1.2, 0.51), (3.4, 0.95), (3.4, 0.07)], color="accent", k=0.85)
    b.segment((1.2, 0.51), (3.4, 0.51), color="accent", width=style.CTRL)
    b.segment((3.45, -0.1), (3.45, 1.15), color="ink", width=2.4)
    b.segment((3.4, 0.0), (3.4, 1.0), color="muted", width=1.4)
    b.text((3.45, 1.15), "paper on the wall", pos="above left", size="footnotesize", gap=3)
    ph.dimension(b, (1.2, -0.25), (3.4, -0.25), r"L = 2.00\ \mathrm{m}")
    box(b, 1.35, 1.0, 2.05, 1.6, fill=None)
    box(b, 1.45, 1.32, 1.95, 1.5, fill="light")
    box(b, 1.45, 1.1, 1.95, 1.28, fill="light")
    b.circle((1.7, 1.3), 0.03, fill="accent", color="accent", width=style.CONSTR)
    b.path([(1.2, 0.85), (1.35, 1.0)], color="muted", width=style.CONSTR, dash="dashed")
    b.text((1.7, 1.6), "razor blades", pos="above", size="footnotesize", gap=3)
    b.caption = "the slit"
