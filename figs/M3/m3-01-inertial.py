"""M3, Chapter 1, fig:cns-inertial. D'Alembert's principle for the bead on a fixed hoop. The bead was let go at rest
at TH0 from the lowest point and is now at TH; by the energy, theta'^2 = 2 (g/R)(cos TH - cos TH0), and theta'' =
-(g/R) sin TH. The forces are drawn to scale, in units of the weight: the weight mg (accent, applied), the inertial
force -m r'' (ink), and the push of the wire (dashed accent, a force of constraint), which is R theta'^2 + g cos TH
toward the centre. The virtual displacement is dotted, along the wire."""

import math

import numpy as np

import _m3_01 as k
from phb.figlib import FULL, figure, style

TH0, TH = math.radians(120), math.radians(50)
W2 = 2 * (math.cos(TH) - math.cos(TH0))        # theta'^2 in units of g/R
TT = -math.sin(TH)                             # theta'' in units of g/R
S = 0.3                                        # the length of an arrow of one weight

ALT = ("A circle, the hoop, with a bead on its lower right part. From the bead: a short arrow m g straight down; a "
       "longer arrow minus m r double dot pointing outward from the centre and a little back along the wire; and "
       "a dashed arrow, the push of the wire, pointing toward the centre. A dotted arrow along the wire is marked "
       "delta r.")


@figure("m3-01-inertial", size=(0.6 * FULL, 2.4), alt=ALT)
def inertial(c):
    c.view(-1.25, 1.75, -1.2, 1.2)
    k.hoop(c, stand=False)
    c.point((0, 0), color="ink", r=1.6)
    p = k.on_hoop(TH)
    er = p.copy()                                  # outward unit vector
    et = np.array([math.cos(TH), math.sin(TH)])    # along the wire, theta growing
    acc = TT * et - W2 * er                        # r'' in units of g
    c.arrow(p, p + S * np.array([0, -1.0]), color="accent", width=style.VECTOR, label="m\\mathbf{g}", pos="right")
    c.arrow(p, p - S * acc, color="ink", width=style.VECTOR, label=r"-m\ddot{\mathbf{r}}", pos="right")
    push = W2 + math.cos(TH)
    c.arrow(p, p - S * push * er, color="accent", width=style.VECTOR, dash="dashed")
    c.text(p - 0.5 * S * push * er, "push of the wire", pos="below left", gap=3, color="accent")
    c.arrow(p, p - 0.45 * et, color="ink", width=style.VECTOR, dash="dotted")
    c.label(p - 0.45 * et, r"\delta\mathbf{r}", pos="below", gap=2)
    k.bead(c, p)
