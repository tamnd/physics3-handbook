"""M1, Chapter 13, fig:rotating-vector-derivative. A vector Q fixed in a frame that turns at the angular velocity
Omega. Its tip moves on a circle round the axis; in a short time dt it moves by (Omega x Q) dt, at right angles to
both Omega and Q. The turn drawn is 40 degrees, much more than a short time gives, so that the change shows."""

import math

import numpy as np

from phb.figlib import HALF, figure, style

ALT = ("A vertical arrow Omega is the axis of the turn. A vector Q leaves the same origin, tilted from the axis by "
       "the angle alpha. Its tip lies on a dashed horizontal circle round the axis. A second copy of Q, a little "
       "further round, and a short arrow from the first tip to the second, labelled Omega cross Q dt, along the "
       "circle.")

Q, AL, P0, DP = 1.5, math.radians(50), math.radians(-20), math.radians(40)


def tip(phi):
    return np.array([Q * math.sin(AL) * math.cos(phi), Q * math.sin(AL) * math.sin(phi), Q * math.cos(AL)])


@figure("m1-13-rotating-vector-derivative", size=(HALF, 2.6), view=(-35, 20), alt=ALT)
def derivative(c):
    o = np.zeros(3)
    h = Q * math.cos(AL)
    ring = [np.array([Q * math.sin(AL) * math.cos(t), Q * math.sin(AL) * math.sin(t), h])
            for t in np.linspace(0, 2 * math.pi, 121)]
    for k in range(len(ring) - 1):
        c.segment3(ring[k], ring[k + 1], color="muted", width=style.CTRL, dash="dashed")
    c.segment3((0, 0, h), tip(P0), color="muted", width=style.CONSTR, dash="dotted")
    c.arrow3(o, (0, 0, 1.9), color="ink", label="\\boldsymbol{\\Omega}", pos="left")
    c.arrow3(o, tip(P0), color="ink", label="\\mathbf{Q}(t)", pos="below right")
    c.segment3(o, tip(P0 + DP), color="muted", width=style.VECTOR, arrow=True)
    c.label(tip(P0 + DP), "\\mathbf{Q}(t+\\mathrm{d}t)", pos="right", color="mutedtext")
    c.arrow3(tip(P0), tip(P0 + DP), color="accent", width=1.2)
    c.label((tip(P0) + tip(P0 + DP)) / 2, "(\\boldsymbol{\\Omega}\\times\\mathbf{Q})\\,\\mathrm{d}t", pos="above",
            color="accent")
    c.angle(o, tip(P0), (0, 0, 1.0), "\\alpha", r=16)
    c.point(o)
