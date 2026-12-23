"""A1, Chapter 10, fig:mwy-structure. The parts of the galaxy today, seen edge-on and drawn to scale, from the best
values of the review of Bland-Hawthorn and Gerhard (blandhawthorn2016).

(a) The whole: the disk, drawn out to 15 kpc from the centre; the bulge, a box about 1.8 kpc long each side and
1.1 kpc high (it is the inner part of the bar, seen here end-on); and the stellar halo, drawn to 30 kpc, though it
reaches 100 kpc and more. The Sun is 8.2 kpc from the centre. The small box is the part drawn in (b).
(b) A piece of the disk around the Sun, 6 kpc long and 3 kpc high, enlarged: the thin disk, whose stars thin out by a factor e every
300 pc from the mid-plane, and the thick disk, every 900 pc, each drawn to that height. The Sun is 25 pc above the
mid-plane, too little to show at this scale.
"""

import numpy as np

from phb.figlib import FULL, figure, style, tint

from _a1_10 import R0

T = np.linspace(0, 2 * np.pi, 181)
SA = 1 / 12.0                    # drawing units per kpc in (a)
SB = 0.6                         # drawing units per kpc in (b)
OA = np.array([3.0, 1.8])        # the centre of the galaxy in (a)
OB = np.array([8.8, 1.8])        # the Sun in (b)

ALT = ("Two panels, to scale. Left: the galaxy seen edge-on, a pale round halo of stars about 60 kiloparsecs across "
       "around a flat thin disk 30 kiloparsecs across with a small bulge at its centre. The Sun is marked in the "
       "disk 8.2 kiloparsecs from the centre, inside a small box. Right: that box enlarged, 6 kiloparsecs "
       "of the disk around the Sun: a dark thin layer of stars 0.3 kiloparsecs thick each side of the mid-plane, "
       "inside a paler thick disk 0.9 kiloparsecs each side, with the Sun on the mid-plane.")


def a(x: float, z: float) -> np.ndarray:
    """The drawing point of (a) at x, z kpc from the centre."""
    return OA + SA * np.array([x, z])


def b(x: float, z: float) -> np.ndarray:
    """The drawing point of (b) at x, z kpc from the Sun."""
    return OB + SB * np.array([x, z])


def ellipse(c, f, x0, z0, ax, az, **kw):
    c.polygon([f(x0 + ax * np.cos(t), z0 + az * np.sin(t)) for t in T], **kw)


@figure("a1-10-structure", size=(FULL, 2.25), alt=ALT)
def structure(c):
    c.circle(OA, SA * 30, fill=tint("ink", 0.93), color="muted", width=style.CONSTR, dash="dashed")
    ellipse(c, a, 0, 0, 15.0, 0.9, fill=tint("ink", 0.75), color=None)
    ellipse(c, a, 0, 0, 15.0, 0.3, fill=tint("ink", 0.45), color=None)
    ellipse(c, a, 0, 0, 1.8, 1.1, fill=tint("ink", 0.35), color=None)
    c.point(a(R0, 0), color="accent", r=1.8)
    c.polygon([a(R0 - 3, -1.5), a(R0 + 3, -1.5), a(R0 + 3, 1.5), a(R0 - 3, 1.5)], color="accent", width=style.CONSTR)
    c.path([a(R0 + 3, 1.5), b(-3, 1.5)], color="accent", width=style.CONSTR, dash="dotted")
    c.path([a(R0 + 3, -1.5), b(-3, -1.5)], color="accent", width=style.CONSTR, dash="dotted")
    c.text(a(-21, 21), "halo", pos="above left", gap=1)
    c.path([a(-12, 0.4), a(-14, 6)], color="muted", width=style.CONSTR)
    c.text(a(-14, 6), "disk", pos="above", gap=1)
    c.path([a(-1, 1), a(-4, 12)], color="muted", width=style.CONSTR)
    c.text(a(-4, 12), "bulge", pos="above", gap=1)
    c.text(a(R0, -1.5), "Sun", pos="below", gap=2, color="accent")
    c.path([a(-15, -24), a(15, -24)], color="ink", width=style.CTRL, arrow="<->")
    c.text(a(0, -24), "30 kpc", pos="below", gap=2)
    c.text(a(-36, 27), "(a)", pos="right", gap=0)

    c.polygon([b(-3, -1.5), b(3, -1.5), b(3, 1.5), b(-3, 1.5)], color="accent", width=style.CONSTR)
    c.polygon([b(-3, -0.9), b(3, -0.9), b(3, 0.9), b(-3, 0.9)], fill=tint("ink", 0.75), color=None)
    c.polygon([b(-3, -0.3), b(3, -0.3), b(3, 0.3), b(-3, 0.3)], fill=tint("ink", 0.45), color=None)
    c.point(b(0, 0.025), color="accent", r=1.8)
    c.path([b(0, 0.025), b(0.8, 1.2)], color="accent", width=style.CONSTR)
    c.text(b(0.8, 1.2), "Sun", pos="right", gap=2, color="accent")
    c.text(b(3, 0.6), "thick disk", pos="right", gap=3)
    c.text(b(3, 0.0), "thin disk", pos="right", gap=3)
    c.path([b(-3.5, 0), b(-3.5, 0.9)], color="ink", width=style.CONSTR, arrow="<->")
    c.text(b(-3.5, 0.45), "0.9 kpc", pos="left", gap=2)
    c.path([b(-3, -1.9), b(3, -1.9)], color="ink", width=style.CTRL, arrow="<->")
    c.text(b(0, -1.9), "6 kpc", pos="below", gap=2)
    c.text(b(-5.5, 2.6), "(b)", pos="right", gap=0)
