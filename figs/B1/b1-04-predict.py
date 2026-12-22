"""B1, Chapter 4, fig:bdy-predict, the opening questions. Left: a banana of 118 g beside a building of floors, with
a question mark: how many floors could a person of 60 kg climb with its energy? Right: the food power of a cyclist
splits into the work on the pedals and the heat; the shares are question marks. The answers are in Sections 1 and
3. The drawing is not to scale."""

import numpy as np

from phb.figlib import figure
from phb.figlib import physics as ph

FLOORS = 8
ALT = ("Two drawings. Left: the curved outline of a banana labelled 118 g beside a tall building of eight "
       "floors, with a stick person at the foot of the building and a question mark beside the floors. Right: a box "
       "labelled food with an arrow that splits in two, one branch labelled work with a question mark and the other "
       "labelled heat with a question mark.")


@figure("b1-04-predict", size=(4.4, 2.3), alt=ALT)
def predict(c):
    ph.ground(c, -0.2, 2.6, 0.0)
    t = np.radians(np.linspace(200, 340, 30))
    outer = [(0.45 + 0.5 * np.cos(a), 0.95 + 0.5 * np.sin(a)) for a in t]
    inner = [(0.45 + 0.42 * np.cos(a), 1.05 + 0.4 * np.sin(a)) for a in t[::-1]]
    c.path(outer + inner, color="ink", width=0.8, closed=True)
    c.text((0.45, 0.25), "118 g", pos="center")
    w, fh = 0.7, 0.22
    for i in range(FLOORS):
        c.path([(1.6, i * fh), (1.6 + w, i * fh), (1.6 + w, (i + 1) * fh), (1.6, (i + 1) * fh)], color="ink",
               width=0.5, closed=True)
    ph.person(c, (1.3, 0.0), h=0.45)
    c.label((1.6 + w, FLOORS * fh * 0.6), "?", pos="right", color="accent", size="large")
    x0 = 3.4
    c.path([(x0, 0.75), (x0 + 0.7, 0.75), (x0 + 0.7, 1.15), (x0, 1.15)], color="ink", width=0.8, closed=True)
    c.text((x0 + 0.35, 0.95), "food", pos="center")
    c.arrow((x0 + 0.7, 0.95), (x0 + 1.5, 1.45), color="ink", width=0.8)
    c.arrow((x0 + 0.7, 0.95), (x0 + 1.5, 0.45), color="ink", width=0.8)
    c.text((x0 + 1.55, 1.45), "work", pos="right")
    c.text((x0 + 1.55, 0.45), "heat", pos="right")
    c.label((x0 + 1.55, 1.2), "?", pos="right", color="accent", size="large")
    c.label((x0 + 1.55, 0.2), "?", pos="right", color="accent", size="large")
