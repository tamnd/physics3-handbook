"""M3, Chapter 1, fig:cns-virtual-real. The bead on the turning hoop of @eq:cns-turning-hoop, at the angle TH from
the lowest point. (a) In the plane of the hoop at one instant: the virtual displacement lies along the wire, at right
angles to the push of the wire in that plane. (b) Seen from above: the hoop is a line through the axle, drawn at the
time t and, dashed, a moment later, turned by EPS (much larger than in a real moment, to be seen). The virtual
displacement stays on the line of the time t; the real one ends on the turned line. The push across the hoop points
the way the hoop turns, along the part of the real displacement that leaves the line."""

import math

import numpy as np

import _m3_01 as k
from phb.figlib import FULL, figure, style

TH = math.radians(40)
EPS = math.radians(18)
D = 0.3          # the length of the drawn displacements, in units of the radius

ALT = ("(a) A circle, the hoop, with a dashed vertical axle through its centre and a bead on its lower right part. "
       "A dotted arrow from the bead along the wire is marked delta r. A dashed arrow from the bead toward the "
       "centre is marked push of the wire, at a right angle to the dotted arrow. (b) The same hoop seen from above: "
       "a line through a dot, the axle, marked hoop at t, and a dashed line turned a little counterclockwise, "
       "marked hoop at t plus d t. A curved arrow round the axle is marked capital omega. From the bead on the "
       "first line, a dotted arrow delta r runs along that line, and a solid arrow d r ends on the turned line. A "
       "dashed arrow from the bead points across the line, in the direction of the turn, marked push across the "
       "hoop.")


def rot(v, a):
    return np.array([v[0] * math.cos(a) - v[1] * math.sin(a), v[0] * math.sin(a) + v[1] * math.cos(a)])


@figure("m3-01-virtual-real", size=(0.7 * FULL, 2.2), panels=2, alt=ALT)
def virtual_real(a, b):
    # (a) the plane of the hoop
    a.view(-1.35, 1.35, -1.45, 1.35)
    a.segment((0, -1.4), (0, 1.3), color="muted", width=style.CTRL, dash="dashed")
    k.hoop(a, stand=False)
    p = k.on_hoop(TH)
    et = np.array([math.cos(TH), math.sin(TH)])
    a.arrow(p, p + 0.42 * et, color="ink", width=style.VECTOR, dash="dotted")
    a.label(p + 0.42 * et, r"\delta\mathbf{r}", pos="right", gap=2)
    a.arrow(p, p - 0.55 * p, color="accent", width=style.VECTOR, dash="dashed")
    a.text(p - 0.55 * p + np.array([-0.32, 0.04]), "push of the wire", pos="above", gap=2, color="accent", halo=True)
    a.right_angle(p, p + et, p - p)
    k.bead(a, p)
    a.caption = "in the plane of the hoop"

    # (b) seen from above
    b.view(-1.35, 1.35, -0.75, 1.1)
    s = math.sin(TH)
    b.segment((-1, 0), (1, 0), color="ink", width=style.CURVE)
    b.segment(rot((-1, 0), EPS), rot((1, 0), EPS), color="muted", width=style.CTRL, dash="dashed")
    b.point((0, 0), color="ink", r=2.2)
    b.arc((0, 0), 0.25, 10, 65, color="ink", width=style.VECTOR, arrow="->")
    b.label(rot((0.25, 0), math.radians(38)), r"\Omega", pos="above right", gap=2)
    b.text((-1.34, 0), "hoop at $t$", pos="above right", gap=3)
    b.text(rot((-1, 0), EPS), r"hoop at $t + \mathrm{d}t$", pos="below right", gap=3, color="mutedtext")
    p = np.array([s, 0.0])
    dv = np.array([D * math.cos(TH), 0.0])
    b.arrow(p, p + dv, color="ink", width=style.VECTOR, dash="dotted")
    b.label(p + dv, r"\delta\mathbf{r}", pos="below right", gap=2)
    q = rot(p + dv, EPS)
    b.arrow(p, q, color="ink", width=style.VECTOR)
    b.label(q, r"\mathrm{d}\mathbf{r}", pos="above right", gap=2)
    b.arrow(p, p + np.array([0.0, 0.5]), color="accent", width=style.VECTOR, dash="dashed")
    b.text(p + np.array([0.0, 0.5]), "push across the hoop", pos="above", gap=2, color="accent")
    k.bead(b, p, r=0.06)
    b.caption = "seen from above"
