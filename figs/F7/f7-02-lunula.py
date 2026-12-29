"""F7, Chapter 2, fig:nas-lunula, Section 2 (The ellipse). The lunula of Kepler's page 400: the crescent between the
circle and the ellipse of Mars, at its widest 429 parts of a radius of 100 000 (Frisch, Opera omnia III, 1860,
pp. 353 and 400). The width is drawn 25 times too large: the drawn ellipse has b = 1 - 25 x 0.00429. The Sun is at
the focus of the drawn ellipse, sqrt(1 - b^2) from the centre."""

import math

from phb.figlib import figure

W, K = 0.00429, 25
B = 1 - K * W
F = math.sqrt(1 - B * B)
assert round(B, 5) == 0.89275 and round(F, 3) == 0.451

ALT = ("A circle and an ellipse inside it that touches it at the left and right ends of a horizontal diameter. The "
       "crescent between them at the top and bottom is shaded and labelled lunula, 429 parts. A filled point on the "
       "horizontal axis inside the ellipse, off the centre, is labelled Sun. A note says the width of the lunula is "
       "drawn 25 times too large.")


@figure("f7-02-lunula", size=(3.1, 3.0), alt=ALT)
def lunula(c):
    c.view(-1.25, 1.25, -1.45, 1.3)
    n = 90
    for s in (1, -1):
        top = [(math.cos(math.pi * k / n), s * math.sin(math.pi * k / n)) for k in range(n + 1)]
        inner = [(math.cos(math.pi * k / n), s * B * math.sin(math.pi * k / n)) for k in range(n, -1, -1)]
        c.region(top + inner, color="accent", k=0.7)
    c.circle((0, 0), 1.0, color="ink", width=0.8)
    c.path([(math.cos(2 * math.pi * k / 180), B * math.sin(2 * math.pi * k / 180)) for k in range(180)],
           color="accent", width=1.0, closed=True)
    c.segment((-1, 0), (1, 0), color="muted", width=0.4)
    c.text((0, 1.0), "lunula, 429 parts", pos="above", gap=3)
    c.point((F, 0), r=2.2)
    c.text((F, 0), "Sun", pos="below", gap=3)
    c.text((0, -1.0), "width drawn 25 times too large", pos="below", gap=5)
