"""Q1, Chapter 7, fig:dcy-geiger-kit. A sketch of the kit of lab:dcy-background-counts, not to scale: a Geiger-Müller
tube held 1 cm above a flat dish of salt substitute, joined by a cable to the counter board, which sends each count to
a phone."""

from phb.figlib import FULL, figure, style

ALT = ("A sketch. On the left a horizontal cylinder labelled Geiger-Müller tube, with a thin wire along its axis "
       "labelled wire at about 400 V, is held by a stand. Below it a flat dish holds a layer of salt, labelled 200 g of "
       "salt substitute, and a double arrow between the tube and the salt is labelled 1 cm. A cable leads from the "
       "tube to a box on the right labelled counter, and an arrow labelled counts leads from the box to a phone "
       "labelled log of counts in 10 s.")


@figure("q1-07-geiger-kit", size=(FULL, 2.2), alt=ALT)
def kit(c):
    # the stand and its arm
    c.region([(0.0, 0.0), (1.2, 0.0), (1.2, 0.1), (0.0, 0.1)], color="muted", k=0.6, edge="ink")
    c.segment((0.3, 0.1), (0.3, 2.1), color="ink", width=style.CURVE)
    c.segment((0.3, 2.1), (1.6, 2.1), color="ink", width=style.CURVE)
    c.segment((1.6, 2.1), (1.6, 1.72), color="ink", width=style.VECTOR)
    # the tube, with its wire
    c.rounded_rect(0.8, 1.32, 4.0, 1.72, 0.18, color="ink", width=style.CURVE)
    c.segment((1.0, 1.52), (3.8, 1.52), color="series1", width=style.CTRL)
    c.text((2.7, 1.72), "Geiger-Müller tube", pos="above")
    c.text((2.4, 1.28), "wire at about 400 V", pos="below", color="series1")
    # the dish of salt
    c.region([(0.9, 0.62), (3.9, 0.62), (3.9, 0.9), (0.9, 0.9)], color="muted", k=0.8, edge="muted")
    c.segment((0.75, 0.95), (0.9, 0.55), color="ink", width=style.CURVE)
    c.segment((0.9, 0.55), (3.9, 0.55), color="ink", width=style.CURVE)
    c.segment((3.9, 0.55), (4.05, 0.95), color="ink", width=style.CURVE)
    c.text((2.4, 0.55), r"200 g of salt substitute", pos="below")
    c.arrow((4.25, 0.9), (4.25, 1.32), color="ink", width=style.CTRL, both=True)
    c.text((4.35, 1.11), "1 cm", pos="right")
    # the cable, the counter and the phone
    c.path([(4.0, 1.6), (4.6, 1.9), (5.3, 1.9)], color="ink", width=style.VECTOR, smooth=True)
    c.rounded_rect(5.3, 1.5, 6.4, 2.2, 0.08, color="ink", width=style.CURVE)
    c.text((5.85, 1.85), "counter", pos="center")
    c.arrow((6.4, 1.85), (7.3, 1.85), color="ink", width=style.VECTOR)
    c.text((6.85, 1.85), "counts", pos="above")
    c.rounded_rect(7.3, 0.9, 8.1, 2.3, 0.1, color="ink", width=style.CURVE)
    for i, y in enumerate((2.05, 1.85, 1.65, 1.45, 1.25)):
        c.segment((7.45, y), (7.45 + (0.5 if i % 2 else 0.35), y), color="muted", width=style.CTRL)
    c.text((7.7, 0.9), r"log of counts in 10 s", pos="below")
