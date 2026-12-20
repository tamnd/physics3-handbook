"""E1, Chapter 12, fig:mxw-ampere-loop. The Ampere-Maxwell law (eq:mxw-int-ampere) on a loop C in space, seen from a
little above, with a flat surface on C and its normal n up (anticlockwise seen from above, the right-hand rule).
(a) A current I up through the surface: B goes round C anticlockwise seen from above. (b) No current, but a uniform E
up through the surface that grows: B goes round C in the same sense, the plus sign of the law."""

from _e1_12 import hloop, hloop_arrow

from phb.figlib import FULL, figure, style

ALT = ("Two panels, each with a horizontal loop C seen from a little above, carrying a flat shaded surface. Arrow "
       "heads of the magnetic field on the loop go anticlockwise as seen from above. (a) A straight wire goes up "
       "through the middle of the surface and carries a current I upward. (b) There is no wire; upward arrows of "
       "an electric field that grows pass through the surface, and B goes round in the same sense as in (a).")

CTR = (0.0, 0.15)
R = 1.0
K = 0.35


def loop(c):
    hloop(c, CTR, R, k=K, color="ink", fill="muted")


def b_arrows(c):
    for ang in (300, 120):
        hloop_arrow(c, CTR, R, ang, k=K, ccw=True, color="accent", width=style.CURVE)
    c.label((0.5, CTR[1] - K * R * 0.87), r"\mathbf{B}", pos="below right", color="accent")
    c.label((CTR[0] - R, CTR[1]), "C", pos="left")


@figure("e1-12-ampere-loop", size=(FULL, 2.4), panels=2, cols=2, alt=ALT)
def ampere_loop(a, b):
    for p in (a, b):
        p.view(-1.6, 1.6, -1.25, 1.25)

    loop(a)
    a.segment((0, -1.15), (0, CTR[1]), color="ink", width=2.0)
    a.arrow((0, CTR[1]), (0, 1.1), color="ink", width=2.0)
    a.label((0, 0.9), "I", pos="right")
    b_arrows(a)
    a.caption = "a current through C"

    loop(b)
    for x in (-0.8, -0.25, 0.15, 0.8):
        b.arrow((x, -0.75), (x, 1.05), color="ink")
    b.label((0.8, 1.05), r"\mathbf{E}", pos="right")
    b.text((1.25, 0.75), "grows", size="footnotesize")
    b_arrows(b)
    b.caption = "a growing E through C"
