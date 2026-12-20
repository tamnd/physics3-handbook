"""M2, Chapter 4, fig:cpl-wilberforce. (a) The Wilberforce pendulum: a bob on a long coil spring, with two arms and an
adjustable nut on each arm. It bounces with the displacement z and turns with the angle theta. (b) The bounce z(t)
and the turn theta(t) when the two frequencies are tuned to be equal: beats between the two normal modes, z =
cos(Delta t/2) cos(omega t) and theta = sin(Delta t/2) sin(omega t), with a mean frequency of 0.8 Hz and a beat
period of 25 s, values of the order of a demonstration model. Each trace has its own scale."""

import math

import numpy as np

from phb.figlib import FULL, figure, tint
from phb.figlib import physics as ph

ALT = ("Part a: a long coil spring hangs from a support, with a cylindrical bob at its lower end. A thin rod "
       "through the bob sticks out on both sides, with a nut on each side. A double arrow beside the bob is marked "
       "z, and a curved arrow around the axis below the bob is marked theta. Part b: two traces against time. The "
       "bounce z starts large, shrinks to zero and grows again, while the turn theta grows from zero, is largest "
       "when z is zero, and shrinks again.")

F, TB = 0.8, 25.0


@figure("m2-04-wilberforce", size=(FULL, 3.0), alt=ALT)
def wilberforce(c):
    c.view(0, 10.6, 0, 6.0)
    # (a) the pendulum
    x = 1.5
    ph.ceiling(c, 0.6, 2.4, 5.7)
    ph.spring(c, (x, 5.7), (x, 2.4), coils=14, width=0.36, lead=0.2)
    ph.block(c, (x, 2.05), 0.5, 0.7, fill="muted")
    c.path([(x - 1.1, 2.05), (x + 1.1, 2.05)], color="ink", width=0.9)
    for s in (-1, 1):
        c.polygon([(x + s * 0.75, 1.92), (x + s * 0.95, 1.92), (x + s * 0.95, 2.18), (x + s * 0.75, 2.18)],
                  fill=tint("muted", 0.6), color="ink", width=0.6)
    ph.dimension(c, (x + 0.6, 2.7), (x + 0.6, 3.5), "z", offset=-0.25)
    c.arc((x, 1.25), 0.45, 200, 340, color="ink", width=0.7, arrow="->")
    c.label((x, 0.8), r"\theta", pos="below")
    c.path([(x, 1.65), (x, 0.9)], color="muted", width=0.4, dash="dotted")
    c.text((0.1, 5.85), "(a)", pos="right")
    # (b) the traces
    t = np.linspace(0, 40, 3000)
    w, h = 2 * math.pi * F, math.pi / TB
    z = np.cos(h * t) * np.cos(w * t)
    th = np.sin(h * t) * np.sin(w * t)
    for (y0, y1), data, name in (((3.4, 5.4), z, "z"), ((0.5, 2.5), th, r"\theta")):
        f = ph.Frame(c, (0, 40), (-1.2, 1.2), box=(4.0, y0, 9.6, y1))
        f.axes("t", name, "s", "", xticks=[0, 10, 20, 30, 40], yticks=[0], xat=-1.2, grid=False,
               xticklabels=["", "10", "20", "30", "40"], yticklabels=["0"])
        f.curve((t, data), color="ink", width=0.5)
    c.text((3.3, 5.85), "(b)", pos="right")
