"""E1, Chapter 4, fig:pot-bead-work. The work of the electric force and the work of your hand (ex:pot-bead-work).

A ball with Q = 50 nC is fixed. You carry a bead with q = 2.0 nC slowly from r_A = 0.30 m to r_B = 0.10 m. By
eq:pot-work-point the electric force does W_E = kqQ (1/r_A - 1/r_B) = -6.0 uJ on the bead. The bead moves slowly, so
its kinetic energy does not change and the work of your hand is W_hand = -W_E = +6.0 uJ. The potential energy of the
pair, kqQ/r, grows from 3.0 uJ to 9.0 uJ, by the work of your hand. (a) The path with the two forces on the bead at
r = 0.20 m, equal and opposite. (b) The two works and the two potential energies as bars, in uJ.
"""

from _e1_04 import K

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph
from phb.figlib.tikz import tint

Q, q, RA, RB = 50e-9, 2.0e-9, 0.30, 0.10
W_E = K * q * Q * (1 / RA - 1 / RB) * 1e6          # uJ
W_HAND = -W_E                                      # the kinetic energy does not change
U_A, U_B = K * q * Q / RA * 1e6, K * q * Q / RB * 1e6
assert round(W_E, 1) == -6.0 and round(W_HAND, 1) == 6.0
assert round(U_A, 1) == 3.0 and round(U_B, 1) == 9.0 and abs(U_B - U_A - W_HAND) < 1e-12

S = 10.0                                           # drawing units per metre in (a)
FLEN = 0.75                                        # the length of each force arrow; they are equal, the sum is zero

ALT = ("Two panels. The first shows a fixed charged ball Q and a bead q carried along a straight line from A, 0.30 "
       "metres from the ball, to B, 0.10 metres from it. On the bead, half way, the electric force points away from "
       "the ball and the push of the hand points toward it, with the same length. The second is a bar chart in "
       "microjoules: the work of the electric force is a bar down to minus 6.0, the work of the hand a bar up to plus "
       "6.0, and the potential energy of the pair is a bar of 3.0 at A and a bar of 9.0 at B.")


@figure("e1-04-bead-work", size=(FULL, 2.2), panels=2, share=False, ratios=(1.15, 1.0), alt=ALT)
def bead_work(a, b):
    a.view(-0.5, 4.0, -1.05, 1.1)
    ph.charge(a, (0, 0), 1.0, r=0.17)
    a.label((0, 0), "Q", pos="left", gap=9)
    xa, xb = S * RA, S * RB
    a.path([(xa - 0.12, 0), (xb + 0.12, 0)], color="muted", width=style.VECTOR, dash="dashed", arrow="->")
    for x, name in ((xa, "A"), (xb, "B")):
        a.point((x, 0), color="ink", r=2.2)
        a.label((x, 0), name, pos="below", gap=4)
    xm = S * 0.20                                  # the bead half way, at r = 0.20 m
    ph.charge(a, (xm, 0.45), 1.0, r=0.11)
    a.label((xm, 0.45), "q", pos="above", gap=7)
    ph.force(a, (xm + 0.11, 0.45), (FLEN, 0), r"\mathbf{F}_E")
    ph.force(a, (xm - 0.11, 0.45), (-FLEN, 0), r"\mathbf{F}_\mathrm{hand}", color="ink")
    a.path([(xb, -0.32), (xb, -0.5)], color="muted", width=style.CONSTR)
    a.path([(xa, -0.32), (xa, -0.95)], color="muted", width=style.CONSTR)
    a.path([(0, -0.2), (0, -0.95)], color="muted", width=style.CONSTR)
    ph.dimension(a, (0, -0.42), (xb, -0.42), None)
    a.label((xb, -0.42), r"0.10\ \mathrm{m}", pos="right", gap=3, size="footnotesize")
    ph.dimension(a, (0, -0.85), (xa, -0.85), None)
    a.label((xa, -0.85), r"0.30\ \mathrm{m}", pos="right", gap=3, size="footnotesize")
    a.caption = "the bead moved from A to B"

    b.view(-1.4, 4.6, -1.6, 2.0)
    sc = 0.17                                      # drawing units per uJ
    bars = ((0.0, W_E, "accent", "W_E"), (0.8, W_HAND, "ink", r"W_\mathrm{hand}"),
            (2.4, U_A, "muted", "U_A"), (3.2, U_B, "muted", "U_B"))
    w = 0.5
    b.path([(-0.3, 0), (3.2 + w + 0.3, 0)], color="ink", width=style.AXIS)
    for x, v, col, name in bars:
        b.polygon([(x, 0), (x + w, 0), (x + w, sc * v), (x, sc * v)], fill=tint(col, 0.65), color=col,
                  width=style.CTRL)
        b.label((x + w / 2, sc * v), f"{v:+.1f}" if name.startswith("W") else f"{v:.1f}",
                pos="above" if v > 0 else "below", gap=2, size="footnotesize")
        b.label((x + w / 2, 0), name, pos="below" if v > 0 else "above", gap=3)
    # the rise of U from A to B equals the work of the hand
    b.path([(2.4 + w, sc * U_A), (3.2 + w + 0.25, sc * U_A)], color="muted", width=style.CONSTR, dash="dashed")
    b.path([(3.2 + w + 0.18, sc * U_A), (3.2 + w + 0.18, sc * U_B)], color="ink", width=style.CTRL, arrow="<->")
    b.label((3.2 + w + 0.18, sc * (U_A + U_B) / 2), r"+6.0", pos="right", gap=2, size="footnotesize")
    b.label((-1.3, 1.8), r"W,\ U\ (\mu\mathrm{J})", pos="right", gap=0)
    b.caption = "the works and the energies"
