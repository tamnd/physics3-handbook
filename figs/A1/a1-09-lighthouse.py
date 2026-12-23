"""A1, Chapter 9, fig:die-lighthouse. The lighthouse model of a pulsar (gold1968), a diagram not to scale.

(a) A neutron star turns about its rotation axis. Its magnetic axis is tilted by the angle alpha (here 55 degrees)
and a narrow beam of radio waves leaves each magnetic pole along it. As the star turns, the tip of each beam runs
round a cone about the rotation axis (the dashed ellipse). The Earth lies on that cone, so the beam sweeps over it
once each turn; it is drawn at the moment the beam points at the Earth.
(b) What the Earth receives: one short pulse each turn, so the pulses are one period P apart. The width of a pulse
is the fraction of the turn for which the beam covers the Earth (schematic here).
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

from _a1_09 import not_to_scale

ALPHA = math.radians(55)         # the tilt of the magnetic axis from the rotation axis
HALF = math.radians(9)           # the half width of a beam
L = 1.5                          # the length of a beam in the drawing
O = np.array([1.6, 1.5])         # the centre of the star
R = 0.25                         # the radius of the star in the drawing
U = np.array([math.sin(ALPHA), math.cos(ALPHA)])
EARTH = O + 2.45 * U

ALT = ("Two panels. Left, a diagram not to scale: a small dark sphere, the neutron star, with a vertical dashed "
       "rotation axis through it. A magnetic axis tilted by the angle alpha from the rotation axis carries two "
       "narrow beams, one up and to the right, one down and to the left. A dashed ellipse around the rotation axis "
       "shows where the tip of the upper beam goes as the star turns, with an arrow for the sense of turning. The "
       "upper beam points at a small Earth. Right: the signal at the Earth against time, one narrow pulse each "
       "period P, evenly spaced.")


def wedge(d: np.ndarray) -> list:
    """The beam from the surface of the star along the direction d."""
    a = math.atan2(d[1], d[0])
    pts = [O + R * np.array([math.cos(a), math.sin(a)])]
    for t in np.linspace(a - HALF, a + HALF, 9):
        pts.append(O + L * np.array([math.cos(t), math.sin(t)]))
    return pts


@figure("a1-09-lighthouse", size=(FULL, 2.6), alt=ALT)
def lighthouse(c):
    top = O + (0, L * math.cos(ALPHA))
    rx, ry = L * math.sin(ALPHA), 0.24
    ell = [top + (rx * math.cos(t), ry * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 121)]
    c.path(ell, color="muted", width=style.CTRL, dash="dashed")
    front = [top + (rx * math.cos(t), ry * math.sin(t)) for t in np.linspace(-2.9, -2.1, 20)]
    c.path(front, color="ink", width=style.VECTOR, arrow="->")
    for d in (U, -U):
        c.polygon(wedge(d), fill=tint("accent", 0.55), color="accent", width=style.CTRL)
    c.path([O - 1.7 * U, O + 1.7 * U], color="muted", width=style.CONSTR)
    c.path([O - (0, 1.45), O + (0, 1.45)], color="ink", width=style.CTRL, dash="dashed")
    c.circle(O, R, fill=tint("ink", 0.35), color="ink", width=style.CTRL)
    c.angle(O, O + U, O + (0, 1), r"\alpha", r=24)
    c.text(O + (0, 1.45), "rotation axis", pos="above", gap=2)
    c.text(O - 1.7 * U, "magnetic axis", pos="below", gap=2)
    c.text(O + (R * 0.7, -R * 0.7), "neutron star", pos="below right", gap=2)
    c.path([O + L * U, EARTH - 0.13 * U], color="accent", width=style.CTRL, dash="dotted")
    c.circle(EARTH, 0.13, fill=tint("ink", 0.8), color="ink", width=style.CTRL)
    c.text(EARTH, "Earth", pos="right", gap=6)
    c.text((-0.3, 3.45), "(a)", pos="right", gap=0)
    not_to_scale(c, (3.6, 0.2))

    f = ph.Frame(c, (0, 3.5), (0, 1.3), box=(5.6, 0.7, 9.6, 2.5))
    f.axes(r"t", "", xticks=[0, 1, 2, 3], xticklabels=["0", "P", "2P", "3P"], yticks=[], grid=False,
           over=(0.2, 0.15))
    ts = np.linspace(0, 3.5, 701)
    f.curve((ts, sum(np.exp(-0.5 * ((ts - 0.4 - k) / 0.035) ** 2) for k in range(4))), color="accent",
            width=style.VECTOR)
    c.path([f(2.4, 1.12), f(3.4, 1.12)], color="ink", width=style.CTRL, arrow="<->")
    c.label(f(2.9, 1.12), "P", pos="above", gap=2)
    c.text(f(0, 1.3) + (0, 0.15), "signal at the Earth", pos="right", gap=4)
    c.text((5.3, 3.45), "(b)", pos="right", gap=0)
