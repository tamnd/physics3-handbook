"""M1, Chapter 5, fig:misconception-heavier-wins. A truck and a car in a head-on collision: equal forces, equal
changes of momentum, very different changes of velocity."""

from phb.figlib import FULL, figure, style, tint

ALT = ("Top: a truck of 10 000 kg and a car of 1000 kg touch in a head-on collision; the force of the car on the "
       "truck and the force of the truck on the car have the same size and opposite directions. Bottom: their "
       "changes of momentum are equal and opposite, but the arrow of the change of velocity of the car is ten "
       "times as long as that of the truck.")


def truck(c, x, y):
    c.rounded_rect(x, y + 0.25, x + 2.6, y + 1.35, 0.08, color="series1", width=style.VECTOR,
                   fill=tint("series1", 0.75))
    c.rounded_rect(x + 2.6, y + 0.25, x + 3.4, y + 1.05, 0.08, color="series1", width=style.VECTOR,
                   fill=tint("series1", 0.6))
    for wx in (x + 0.5, x + 1.9, x + 3.0):
        c.circle((wx, y + 0.2), 0.2, color="ink", width=style.CTRL, fill=tint("ink", 0.55))


def car(c, x, y):
    c.rounded_rect(x, y + 0.15, x + 1.5, y + 0.55, 0.1, color="series2", width=style.VECTOR,
                   fill=tint("series2", 0.75))
    c.polygon([(x + 0.3, y + 0.55), (x + 0.5, y + 0.85), (x + 1.1, y + 0.85), (x + 1.3, y + 0.55)],
              color="series2", fill=tint("series2", 0.85))
    for wx in (x + 0.35, x + 1.15):
        c.circle((wx, y + 0.13), 0.13, color="ink", width=style.CTRL, fill=tint("ink", 0.55))


@figure("m1-05-misconception-heavier-wins", size=(FULL, 2.8), alt=ALT)
def heavier(c):
    truck(c, 0.0, 2.6)
    car(c, 3.4, 2.6)
    # equal lengths; the label of -F goes right of its tip, inside the body of the car
    c.arrow((3.4, 3.1), (2.4, 3.1), color="ink", width=1.2, label="\\mathbf{F}", pos="above")
    c.arrow((3.4, 2.95), (4.4, 2.95), color="ink", width=1.2, label="-\\mathbf{F}", pos="right")
    c.text((1.3, 4.0), "10 000 kg", pos="above")
    c.text((4.15, 3.5), "1000 kg", pos="above")
    # bottom: the changes of momentum and of velocity
    c.text((-0.2, 1.5), "truck", pos="left")
    c.text((-0.2, 0.5), "car", pos="left")
    c.arrow((1.2, 1.5), (0.0, 1.5), color="series1", width=1.2, label="\\Delta\\mathbf{p}", pos="above")
    c.arrow((0.0, 0.5), (1.2, 0.5), color="series2", width=1.2, label="-\\Delta\\mathbf{p}", pos="above")
    c.arrow((2.8, 1.5), (2.45, 1.5), color="series1", width=1.2, label="\\Delta\\mathbf{v}_\\text{truck}",
            pos="left")
    c.arrow((2.8, 0.5), (6.3, 0.5), color="series2", width=1.2, label="\\Delta\\mathbf{v}_\\text{car}",
            pos="right")
