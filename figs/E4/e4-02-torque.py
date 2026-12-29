"""E4, Chapter 2, fig:mpl-torque. A dipole in a uniform field and near a point charge.

(a) A uniform field E to the right (grey arrows) and a dipole of length 1.2 at 40 degrees above E: the force qE on
+q and -qE on -q (accent) are equal and opposite, so the net force is zero, and the torque p x E (the curved arrow)
turns p down toward E. (b) A charge +Q at the origin and a dipole on the x axis pointing away from it, -q at x = 2.0
and +q at x = 2.8. The field of Q is k Q / x^2; the force on -q (toward Q) is (2.8/2.0)^2 = 1.96 times the force on
+q (away from Q), so the net force pulls the dipole in, as (p . grad) E = p dE/dx < 0 says. The arrows are drawn
with lengths 0.9 / x^2 * 4. Asserted: the ratio of (b).
"""

import math

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ANG = math.radians(40)
L = 1.2
F = 0.7
XM, XP = 2.0, 2.8
ratio = (XP / XM) ** 2
assert abs(ratio - 1.96) < 1e-12


def fb(x):
    return 4 * 0.9 / x ** 2


ALT = ("(a) Grey arrows of a uniform field point to the right. A dipole, a short rod with a minus charge at the "
       "lower left end and a plus charge at the upper right end, tilts 40 degrees above the field. An accent arrow "
       "on the plus charge points right and one on the minus charge points left, of equal length; a curved arrow "
       "shows the rod turning down toward the field. (b) A plus charge Q on the left with grey field lines going "
       "out. A dipole on the line to its right points away from it, minus end nearer. A long accent arrow on the "
       "minus end points toward Q and a shorter one on the plus end points away, so the dipole is pulled in.")


@figure("e4-02-torque", size=(FULL, 1.9), panels=2, ratios=(1.0, 1.25), alt=ALT)
def torque(a, b):
    a.view(-1.6, 1.8, -1.05, 1.1)
    for y in (-0.85, 0.0, 0.85):
        a.arrow((-1.5, y), (1.7, y), color="muted", width=style.CONSTR)
    a.label((1.7, 0.85), "\\mathbf{E}", pos="above left", color="muted")
    u = (math.cos(ANG), math.sin(ANG))
    m = (-L / 2 * u[0], -L / 2 * u[1])
    p = (L / 2 * u[0], L / 2 * u[1])
    a.segment((m[0] + 0.12 * u[0], m[1] + 0.12 * u[1]), (p[0] - 0.12 * u[0], p[1] - 0.12 * u[1]), color="ink",
              width=style.CURVE)
    ph.charge(a, p, 1, r=0.12)
    ph.charge(a, m, -1, r=0.12)
    a.arrow((p[0] + 0.14, p[1]), (p[0] + 0.14 + F, p[1]), color="accent", width=style.CURVE)
    a.label((p[0] + 0.14 + F, p[1]), "q\\mathbf{E}", pos="above", color="accent", size="footnotesize")
    a.arrow((m[0] - 0.14, m[1]), (m[0] - 0.14 - F, m[1]), color="accent", width=style.CURVE)
    a.label((m[0] - 0.14 - F, m[1]), "-q\\mathbf{E}", pos="below", color="accent", size="footnotesize")
    a.arc((0, 0), 0.55, 6, 28, color="ink", width=style.CURVE, arrow="<-")
    a.label((0.56, 0.12), "\\mathbf{p}\\times\\mathbf{E}", pos="right", size="footnotesize")
    a.caption = "uniform field"

    b.view(-0.5, 4.0, -1.05, 1.1)
    for k in range(12):
        t = 2 * math.pi * (k + 0.5) / 12
        b.segment((0.2 * math.cos(t), 0.2 * math.sin(t)), (1.15 * math.cos(t), 1.15 * math.sin(t)),
                  color="muted", width=style.CONSTR, arrow="->")
    ph.charge(b, (0, 0), 1, r=0.15)
    b.label((-0.12, 0.12), "Q", pos="above left", size="footnotesize", halo=True)
    b.segment((XM + 0.12, 0), (XP - 0.12, 0), color="ink", width=style.CURVE)
    ph.charge(b, (XM, 0), -1, r=0.12)
    ph.charge(b, (XP, 0), 1, r=0.12)
    b.arrow((XM, 0.25), (XM - fb(XM), 0.25), color="accent", width=style.CURVE)
    b.arrow((XP, 0.25), (XP + fb(XP), 0.25), color="accent", width=style.CURVE)
    b.label((XM - fb(XM) / 2, 0.25), "-q\\mathbf{E}(x_-)", pos="above", color="accent", size="footnotesize")
    b.label((XP + fb(XP) / 2, 0.25), "q\\mathbf{E}(x_+)", pos="above", color="accent", size="footnotesize")
    b.arrow((XM + 0.1, -0.35), (XP - 0.1, -0.35), color="ink", width=style.VECTOR, label="\\mathbf{p}", at=0.5,
            pos="below")
    b.caption = "near a charge"
