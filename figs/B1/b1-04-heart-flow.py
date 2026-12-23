"""B1, Chapter 4, fig:bdy-heart-flow, Section 5 (heart and breath). The circuit of the blood as a diagram, not to
scale: the left heart pumps Q = 75 x 70 mL/min = 5.25 L/min (eq:bdy-cardiac-output, Betts et al. 2022) into the
arteries of the body at a mean pressure of 80 + 40/3 = 93.3 mmHg; the blood comes back to the right heart at a
pressure taken as zero (a model value); the right heart pumps the same flow through the lungs and back to the left
heart."""

from phb.figlib import figure

Q = 75 * 70 / 1000
MAP = 80 + 40 / 3
assert Q == 5.25 and round(MAP, 1) == 93.3

ALT = ("A diagram of four boxes in a loop. At the top a box labelled lungs, at the bottom a box labelled body, on "
       "the left a box labelled right heart and on the right a box labelled left heart. Arrows run around the loop: "
       "from the left heart down to the body, labelled 93.3 mmHg, mean; from the body to the right heart, labelled "
       "about 0; from the right heart up to the lungs; and from the lungs to the left heart. In the middle: Q = "
       "5.25 L/min.")


def box(c, x, y, w, h, name):
    c.rounded_rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 0.08, color="ink", width=0.8)
    c.text((x, y), name, pos="center")


@figure("b1-04-heart-flow", size=(4.0, 2.4), alt=ALT)
def heart_flow(c):
    box(c, 0.0, 1.0, 1.3, 0.4, "lungs")
    box(c, 0.0, -1.0, 1.3, 0.4, "body")
    box(c, -1.7, 0.0, 1.0, 0.4, "right heart")
    box(c, 1.7, 0.0, 1.0, 0.4, "left heart")
    c.path([(1.7, -0.22), (1.7, -1.0), (0.7, -1.0)], color="accent", width=1.2, arrow="->")
    c.path([(-0.7, -1.0), (-1.7, -1.0), (-1.7, -0.22)], color="accent", width=1.2, arrow="->")
    c.path([(-1.7, 0.22), (-1.7, 1.0), (-0.7, 1.0)], color="accent", width=1.2, arrow="->")
    c.path([(0.7, 1.0), (1.7, 1.0), (1.7, 0.22)], color="accent", width=1.2, arrow="->")
    c.label((1.7, -0.6), r"93.3\ \mathrm{mmHg},\ \text{mean}", pos="right")
    c.label((-1.7, -0.6), r"\approx 0", pos="left")
    c.label((0.0, 0.0), r"Q = 5.25\ \mathrm{L/min}", pos="center")
