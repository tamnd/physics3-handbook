"""E1, Chapter 5, fig:cap-exr-constant-v. Two plates joined to a battery V, first at the gap d, then pulled apart to
the gap 2d with the battery still joined; an arrow from the first circuit to the second."""

from phb.figlib import FULL, figure
from phb.figlib import physics as ph

ALT = ("Two circuits side by side. Left: a battery V joined to two horizontal plates a gap d apart. Right: the same "
       "battery joined to the same plates, now a gap 2 d apart; the upper plate has an arrow pointing up. An arrow "
       "leads from the left circuit to the right one.")


def _circuit(c, x0, gap, pulled):
    xa, xb = x0 + 0.9, x0 + 2.3
    xm = (xa + xb) / 2
    c.segment((xa, gap), (xb, gap), color="accent", width=2.4)
    c.segment((xa, 0), (xb, 0), color="ink", width=2.4)
    ph.battery(c, (x0, -0.1), (x0, 1.0), label="V", side=1)
    ph.wire(c, [(x0, 1.0), (x0, gap + 0.4), (xm, gap + 0.4), (xm, gap)])
    ph.wire(c, [(x0, -0.1), (x0, -0.35), (xm, -0.35), (xm, 0)])
    ph.dimension(c, (xb, 0), (xb, gap), "2d" if pulled else "d", offset=-0.25)
    if pulled:
        ph.force(c, (xb - 0.25, gap), (0, 0.45), label=None, color="muted")


@figure("e1-05-exr-constant-v", size=(0.6 * FULL, 1.4), alt=ALT)
def exr_constant_v(c):
    c.view(-0.6, 7.2, -0.6, 2.6)
    _circuit(c, 0.0, 0.8, False)
    _circuit(c, 4.1, 1.6, True)
    c.arrow((3.0, 0.8), (3.7, 0.8), color="muted", width=0.8)
