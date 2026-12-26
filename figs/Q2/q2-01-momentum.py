"""Q2, Chapter 1, fig:wfn-momentum. Two Gaussian states of an electron, s = 0.1 and 0.2 nm: the density in position and the
density in momentum, a Gaussian with the width hbar/(2s) = 5.27 and 2.64 in 10^-25 kg m/s (eq:wfn-gaussian-dp, asserted).
"""

import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, "figs/Q2")
from _q2_01b import HB, bell  # noqa: E402

ALT = ("Four panels in two rows. Upper row: a narrow high bell over the position x on the left, and a broad low bell "
       "over the momentum p on the right. Lower row: a bell twice as broad and half as high over x on the left, and a "
       "bell half as broad and twice as high over p on the right. In each panel a double arrow marks one standard "
       "deviation to both sides.")
WIDTHS = [(0.1, HB / 2 / 0.1e-9 * 1e25), (0.2, HB / 2 / 0.2e-9 * 1e25)]
assert [f"{p:.2f}" for _, p in WIDTHS] == ["5.27", "2.64"]


@figure("q2-01-momentum", size=(FULL, 3.4), panels=4, cols=2, share=True, alt=ALT)
def momentum(*panels):
    for row, (s, dp) in enumerate(WIDTHS):
        for c, w, span, top, names, ticks in (
                (panels[2 * row], s, 0.65, 4.4, ("x", r"|\Psi|^2", "nm"), [-0.4, -0.2, 0, 0.2, 0.4]),
                (panels[2 * row + 1], dp, 17, 0.167, ("p", r"|\Phi|^2", r"10^{-25}\,kg\,m/s"), [-15, 0, 15])):
            g = ph.Frame(c, (-span, span), (0, top), box=(0, 0, 5.0, 2.1))
            c.region([g(-span + k * span / 60, bell(-span + k * span / 60, w)) for k in range(121)], color="accent",
                     k=0.75)
            g.axes(names[0], names[1], names[2], "", xticks=ticks, yticks=[], over=(0.05, 0.1))
            g.curve(lambda x, w=w: bell(x, w), n=241, color="accent", width=style.VECTOR)
            y = bell(w, w)
            c.arrow(g(0, y), g(w, y), color="series2")
            c.arrow(g(0, y), g(-w, y), color="series2")
            c.label(g(w, y), r"\Delta " + names[0], pos="right", color="series2", gap=5)
