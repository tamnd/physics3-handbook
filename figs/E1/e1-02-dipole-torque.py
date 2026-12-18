"""E1, Chapter 2, fig:efl-dipole-torque. (a) A dipole at the angle theta to a uniform field E. The forces qE on +q
and -qE on -q have the same size and opposite directions, so the net force is zero, but they make a couple: each
acts at the distance (d/2) sin(theta) from the centre, and the torque pE sin(theta) turns p toward E. (b) The
energy U = -pE cos(theta) in units of pE: lowest at theta = 0 (p along E, stable), highest at theta = 180 degrees
(p against E, unstable). Turning the dipole from 0 to 180 degrees takes the work 2pE."""

import math

import numpy as np

from _e1_02 import Frame, charge

from phb.figlib import WIDE, figure

ALT = ("Two panels. In the first, a uniform field E points to the right, shown by faint horizontal lines. A dipole "
       "makes the angle theta with the field: the charge +q is at the upper right and -q at the lower left, with "
       "the moment p from -q to +q. A force qE on +q points right, and a force of the same size on -q points left, so "
       "the dipole turns toward the field. The second panel is a graph of the energy U in units of pE against theta "
       "from -180 to 180 degrees: a cosine curve, -1 at theta = 0 and +1 at plus or minus 180 degrees, marked stable "
       "and unstable, with a brace 2pE between the lowest and the highest value.")

TH = math.radians(55)


@figure("e1-02-dipole-torque", size=(WIDE, 1.95), panels=2, share=False, alt=ALT)
def torque(a, b):
    a.view(-2.3, 2.3, -1.75, 1.85)
    for yv in np.linspace(-1.4, 1.4, 5):
        a.path([(-2.2, yv), (2.2, yv)], color="light", width=0.6)
        a.arrow((1.85, yv), (2.05, yv), color="muted", width=0.6)
    a.label((2.1, 1.4), r"\mathbf{E}", pos="above left", gap=2, color="mutedtext")
    u = np.array([math.cos(TH), math.sin(TH)])
    h = 1.2
    pp, pm = h * u, -h * u
    a.segment(pm, pp, color="ink", width=0.8)
    a.arrow((0, 0) - 0.35 * u, (0, 0) + 0.45 * u, color="ink", width=1.0)
    a.label(0.25 * u, r"\mathbf{p}", pos="above left", gap=4)
    a.helper((0, 0), (1.3, 0))
    a.angle((0, 0), (1.3, 0), u, label=r"\theta", r=13)
    charge(a, pp, 1, r=0.15, label="+q", pos="above left")
    charge(a, pm, -1, r=0.15, label="-q", pos="below right")
    a.arrow(pp + (0.17, 0), pp + (1.0, 0), color="accent", width=1.2, label=r"q\mathbf{E}", pos="above")
    a.arrow(pm - (0.17, 0), pm - (1.0, 0), color="accent", width=1.2, label=r"-q\mathbf{E}", pos="below")
    f = Frame(b, (-180, 180), (-1.25, 1.25), (0, 0, 4.0, 3.2))
    f.axes(xlabel=r"\theta", ylabel=r"U/pE", xticks=(-180, -90, 0, 90, 180), yticks=(-1, 0, 1),
           xticklabels=("-180°", "-90°", "0", "90°", "180°"), grid=False)
    f.hline(0, color="muted")
    th = np.linspace(-180, 180, 181)
    f.curve(th, -np.cos(np.radians(th)))
    b.point(f(0, -1), color="accent", r=2.2)
    b.point(f(180, 1), color="ink", r=2.2, hollow=True)
    b.point(f(-180, 1), color="ink", r=2.2, hollow=True)
    b.text(f(0, -1), "stable", pos="right", gap=5)
    b.text(f(-180, 1), "unstable", pos="above right", gap=3)
    b.brace(f(0, -1), f(0, 1), r"2pE")
    f.hline(1, color="muted", dash="dashed")
