"""E1, Chapter 13, fig:emw-phone-lab. The set-up of lab:emw-malus-phone, from the side, not to scale.

Phone A lies face up on a paper protractor on the table. Two stacks of books about 10 cm high stand on each side.
One lens of the sunglasses lies on the stacks over the centre of the screen. Phone B lies face down on the lens,
with its light sensor over the centre. Arrows show the light going up from the screen through the lens.
"""

from phb.figlib import FULL, figure, style

ALT = ("A side view of the set-up. On a table, phone A lies flat on a paper protractor, screen up. On each side "
       "stands a stack of books. A thin lens from the sunglasses bridges the gap on top of the stacks, about 10 "
       "centimetres above the screen. Phone B lies face down on the lens, with a dot for its light sensor over the "
       "middle. Three arrows go up from the screen of phone A through the lens. The heights are not to scale.")


@figure("e1-13-phone-lab", size=(FULL * 0.85, 2.2), alt=ALT)
def phone_lab(c):
    c.view(-5.0, 5.0, -0.7, 3.0)
    c.segment((-4.8, 0), (4.8, 0), color="ink", width=style.VECTOR)
    c.text((4.2, 0), "table", pos="below", size="small")
    c.segment((-1.6, 0.03), (1.6, 0.03), color="muted", width=style.CURVE)
    c.text((0, 0), "protractor", pos="below", size="small")
    c.rounded_rect(-1.2, 0.06, 1.2, 0.3, 0.06, color="ink", width=style.VECTOR, fill="light")
    c.segment((-1.05, 0.3), (1.05, 0.3), color="ink", width=style.CURVE)
    c.text((1.2, 0.18), "phone A", pos="right", size="small")
    for x0, x1 in ((-4.4, -2.9), (2.9, 4.4)):
        for k in range(4):
            c.rounded_rect(x0 + 0.05 * (k % 2), 0.45 * k, x1 - 0.05 * (k % 2), 0.45 * (k + 1), 0.04,
                           color="muted", width=style.CTRL, fill="light")
    c.text((-4.4, 0.9), "books", pos="left", size="small")
    c.region([(-3.2, 1.8), (3.2, 1.8), (3.2, 1.9), (-3.2, 1.9)], color="muted", k=0.6, edge="ink")
    c.text((3.2, 1.9), "lens", pos="above right", size="small")
    c.rounded_rect(-1.2, 1.92, 1.2, 2.16, 0.06, color="ink", width=style.VECTOR, fill="light")
    c.point((0, 1.95), color="ink", r=2.0)
    c.text((-1.2, 2.04), "phone B", pos="left", size="small")
    c.segment((0.05, 1.93), (1.5, 1.45), color="muted", width=style.CONSTR)
    c.text((1.5, 1.45), "sensor", pos="right", size="small")
    for x in (-0.6, 0.0, 0.6):
        c.arrow((x, 0.4), (x, 1.7), color="accent", width=style.CTRL)
    c.arrow((-1.6, 0.3), (-1.6, 1.8), color="muted", width=style.CTRL, both=True)
    c.label((-1.6, 1.05), "\\approx 10\\,\\mathrm{cm}", pos="left", size="small")
