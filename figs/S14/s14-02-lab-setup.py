"""S14, Chapter 2, fig:vel-lab-setup. The set-up of the toy car lab, seen from above (not to scale).

A metre stick lies on the floor; the car rolls along a taped line beside it, to the right. A phone on a stack of books,
about 1.5 m from the line, films at right angles to the path; two dashed lines show the edges of its view.
"""

from phb.figlib import figure, style
from phb.figlib import physics as ph

STICK_Y, LINE_Y = 1.75, 1.95
PHONE = (2.5, 0.0)

ALT = ("A plan view of a floor. Across the top runs a metre stick with marks, and just above it a dashed taped line. "
       "A toy car seen from above sits on the taped line at the left, with an arrow to the right. At the bottom middle "
       "a phone lies on a stack of books, facing up the page, and two dashed lines spread from it to the two ends of "
       "the stick. A dimension line between the phone and the stick is marked about 1.5 m.")


@figure("s14-02-lab-setup", size=(5.0, 2.6), alt=ALT)
def setup(c):
    # the metre stick with a mark each 10 cm
    c.path([(0.5, STICK_Y - 0.05), (4.5, STICK_Y - 0.05), (4.5, STICK_Y + 0.05), (0.5, STICK_Y + 0.05)],
           color="ink", width=style.CTRL, closed=True, fill="muted!40")
    for k in range(11):
        x = 0.5 + 0.4 * k
        c.path([(x, STICK_Y - 0.05), (x, STICK_Y + (0.05 if k % 5 == 0 else 0.0))], color="ink", width=style.CTRL)
    c.text((2.5, STICK_Y - 0.05), "metre stick", pos="below", gap=3)
    # the taped line and the car on it
    c.path([(-0.3, LINE_Y), (5.3, LINE_Y)], color="muted", width=style.VECTOR, dash="dashed")
    c.text((5.3, LINE_Y), "tape", pos="above left", gap=3)
    c.rounded_rect(0.0, LINE_Y - 0.1, 0.42, LINE_Y + 0.1, 0.04, color="ink", width=style.VECTOR, fill="accent!45")
    for x in (0.08, 0.34):
        for y in (LINE_Y - 0.13, LINE_Y + 0.1):
            c.path([(x - 0.04, y), (x + 0.04, y), (x + 0.04, y + 0.03), (x - 0.04, y + 0.03)], color=None,
                   closed=True, fill="ink")
    c.arrow((0.8, LINE_Y + 0.28), (1.55, LINE_Y + 0.28), color="accent", width=style.VECTOR)
    c.text((0.21, LINE_Y + 0.1), "toy car", pos="above", gap=4)
    # the phone on the books, and its field of view
    x, y = PHONE
    c.rounded_rect(x - 0.4, y - 0.25, x + 0.4, y + 0.25, 0.03, color="ink", width=style.CTRL, fill="muted!30")
    c.rounded_rect(x - 0.12, y - 0.2, x + 0.12, y + 0.2, 0.04, color="ink", width=style.VECTOR, fill="ink!70")
    c.circle((x, y + 0.14), 0.03, color=None, fill="white")
    for xe in (0.5, 4.5):
        c.helper((x, y + 0.2), (xe, STICK_Y - 0.06))
    c.text((x + 0.45, y), "phone on books", pos="right", gap=3)
    ph.dimension(c, (4.9, y + 0.22), (4.9, STICK_Y - 0.06), r"\text{about } 1.5\,\mathrm{m}")
