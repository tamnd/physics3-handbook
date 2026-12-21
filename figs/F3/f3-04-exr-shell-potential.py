"""F3, Chapter 4, fig:mul-exr-shell-potential. The potential of a thin shell, cut into rings (exr:mul-shell-potential).

(a) The section of a shell of radius R with its centre O and the point P outside on the axis at the distance r from O.
One ring of the shell at the polar angle theta = 50 degrees about the axis OP, a thin grey ellipse in perspective, and
the line of length ell from the ring to P. (b) The potential energy per mass, Phi = -G times the integral of dm/ell,
in units of GM/R, against r/R from 0 to 4: -1 inside (solid) and -R/r outside (accent), continuous at r = R with a
kink; the thin dashed line r = R is the shell. The integral over the rings, -(1/2) times the integral of
sin(theta) R dtheta/ell, is done by quadrature at r/R = 0.5, 1, 2 and 4 and gives -1, -1, -0.5 and -0.25 (asserted): -1
at r = R from both sides and -0.25 at r = 4R.
"""

import math

import numpy as np
from phb.figlib import figure, style
from phb.figlib import physics as ph


XG, WG = np.polynomial.legendre.leggauss(48)    # Gauss-Legendre nodes and weights on [-1, 1]


def quad(f, a, b):
    """The integral of f from a to b by Gauss-Legendre quadrature of 48 points."""
    x = (a + b) / 2 + (b - a) / 2 * XG
    return (b - a) / 2 * float(np.dot(WG, [f(t) for t in x]))


def phi_rings(r):
    """Phi in units of GM/R at the distance r (units of R), summed over the rings of the shell."""
    return -0.5 * quad(lambda t: math.sin(t) / math.sqrt(1 + r * r - 2 * r * math.cos(t)), 0, math.pi)


def phi(r):
    return -1.0 if r <= 1 else -1.0 / r


for x in (0.5, 1.0, 2.0, 4.0):
    assert abs(phi_rings(x) - phi(x)) < 1e-7
assert phi(1.0) == -1.0 and abs(phi(1 + 1e-12) + 1) < 1e-9 and phi(4.0) == -0.25

TH = math.radians(50)                            # the ring of the drawing
RP = 2.1                                         # the distance of P in the drawing, in units of R
FLAT = 0.3                                       # the ratio of the axes of a ring seen in perspective

ALT = ("(a) A circle of radius R, the section of a thin spherical shell, with its centre O. A point P lies outside on "
       "a horizontal axis through O, at the distance r. One ring of the shell, at the angle theta from the axis as "
       "seen from O, is drawn as a thin grey ellipse standing across the axis. A radius R runs from O to the top of "
       "the ring, and a line of length ell from there to P. (b) The potential energy per mass, in units of G M over "
       "R, against r over R from 0 to 4. Inside the shell it is flat at minus 1; outside, in the accent colour, it "
       "rises as minus R over r, to minus 0.25 at r = 4 R. The two parts meet at r = R, marked by a thin dashed "
       "vertical line labelled shell, with a kink.")


@figure("f3-04-exr-shell-potential", size=(4.45, 2.0), panels=2, ratios=(1.05, 1.2), share=False, alt=ALT)
def shell(a, b):
    a.circle((0, 0), 1.0, color="ink", width=style.VECTOR)
    a.segment((-1.2, 0), (RP + 0.15, 0), color="muted", width=style.CONSTR, dash="dashed")
    cx, rr = math.cos(TH), math.sin(TH)
    t = np.linspace(0, 2 * math.pi, 145)
    a.path(np.stack([cx + FLAT * rr * np.cos(t), rr * np.sin(t)], axis=1), color="muted", width=3.0, closed=True)
    q = np.array([cx, rr])
    a.segment((0, 0), q, color="ink", width=style.CTRL)
    a.label(q / 2, "R", pos="above left", gap=1.5)
    a.angle((0, 0), (1, 0), q, label="\\theta", r=8)
    a.segment(q, (RP, 0), color="ink", width=style.CTRL)
    a.label((q + (RP, 0)) / 2, "\\ell", pos="above right", gap=1.5)
    a.point((0, 0), r=1.6)
    a.label((0, 0), "O", pos="below left", gap=2)
    a.point((RP, 0), r=1.8)
    a.label((RP, 0), "P", pos="above right", gap=2)
    ph.dimension(a, (0, 0), (RP, 0), offset=-1.18, ext=False)
    a.label((RP / 2, -1.18), "r", pos="below", gap=1.5)
    a.caption = "a ring of the shell"

    f = ph.Frame(b, (0, 4), (-1.1, 0), box=(0, 0, 3.0, 2.0))
    f.axes("r/R", "\\Phi R/(GM)", xticks=[0, 1, 2, 3, 4], yticks=[-1, -0.5], xat=0,
           xticklabels=["", "1", "2", "3", "4"], over=(0.3, 0.25))
    b.segment(f(1, -1.1), f(1, 0), color="muted", width=style.CONSTR, dash="dashed")
    b.text(f(1, -0.26), "shell", pos="right", gap=2)
    f.curve(phi, 0, 1, color="ink", width=style.CURVE)
    f.curve(phi, 1, 4, color="accent", width=style.CURVE)
    b.label(f(3.2, phi(3.2)), "-R/r", pos="below right", color="accent", gap=3)
    b.caption = "the potential"
