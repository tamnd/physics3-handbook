"""M1, Chapter 9, fig:torque-changes-l. In a short time the torque adds dL = tau dt to L: (a) along L, (b) against L,
(c) at right angles to L, which turns L and keeps its size to first order."""

from phb.figlib import FULL, figure, style

ALT = ("Three vector drawings. Left: an arrow L points up, and a short arrow tau dt continues it upward; the new L is "
       "longer. Middle: the short arrow tau dt points down, beside the tip of L; the new L is shorter. Right: the short "
       "arrow tau dt points to the right at the tip of L; the new L, dashed, goes to the tip of tau dt: it is "
       "tilted to the right, and its tip lies close to a dashed arc through the tip of L, so its length is almost "
       "the same.")


@figure("m1-09-torque-changes-l", size=(FULL, 2.2), panels=3, alt=ALT)
def torque(a, b, c):
    o = (0.0, 0.0)
    L = 2.0
    d = 0.6
    for cv in (a, b, c):
        cv.view(-0.7, 1.5, -0.1, 2.9)
    # (a) along
    a.arrow(o, (0, L), label=r"\mathbf{L}", pos="left", at=0.5)
    a.arrow((0, L), (0, L + d), color="accent", width=style.CURVE, label=r"\boldsymbol{\tau}\,\mathrm{d}t",
            pos="right", at=0.5)
    a.segment((0.6, 0), (0.6, L + d), color="muted", width=style.CTRL, dash="dashed")
    a.label((0.6, L + d), r"\mathbf{L} + \mathrm{d}\mathbf{L}", pos="above right", color="muted")
    a.caption = r"along $\mathbf{L}$: $L$ grows"
    # (b) against
    b.arrow(o, (0, L), label=r"\mathbf{L}", pos="left", at=0.5)
    b.helper((0, L), (0.15, L))
    b.arrow((0.15, L), (0.15, L - d), color="accent", width=style.CURVE, label=r"\boldsymbol{\tau}\,\mathrm{d}t",
            pos="right", at=0.5)
    b.segment((0.45, 0), (0.45, L - d), color="muted", width=style.CTRL, dash="dashed")
    b.label((0.45, L - d), r"\mathbf{L} + \mathrm{d}\mathbf{L}", pos="below right", color="muted")
    b.caption = r"against $\mathbf{L}$: $L$ shrinks"
    # (c) at right angles
    c.arrow(o, (0, L), label=r"\mathbf{L}", pos="left", at=0.5)
    c.arrow((0, L), (d, L), color="accent", width=style.CURVE, label=r"\boldsymbol{\tau}\,\mathrm{d}t",
            pos="above")
    c.arrow(o, (d, L), color="muted", width=style.CTRL, dash="dashed")
    c.arc(o, L, 60, 100, color="muted", width=style.CONSTR, dash="dashed")
    c.label((0.6 * d, 0.6 * L), r"\mathbf{L} + \mathrm{d}\mathbf{L}",
            pos="right", color="muted")
    c.caption = r"across $\mathbf{L}$: $\mathbf{L}$ turns"
