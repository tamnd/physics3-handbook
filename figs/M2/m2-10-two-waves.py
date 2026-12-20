"""M2, Chapter 10, fig:dsp-two-waves. (a) Two waves of equal amplitude A and close wave numbers, 1.1 and 0.9 times
the mean, at t = 0, in step at x = 5. (b) Their sum 2A cos(Dk x/2 - Dw t/2) cos(k x - w t) at t = 0 (grey) and at a later time t_1
(accent), with the envelope dashed. The example takes v_g = v_p/2, as for deep water: in the time t_1 the envelope
moves 1.25 mean wavelengths and a crest moves 2.5. Units: x in mean wavelengths."""

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

K = 2 * np.pi
DK = 0.2 * K
DG, DP = 1.25, 2.5            # shifts of the envelope and of a crest in the time t_1
assert abs(DP / DG - 2) < 1e-12

ALT = ("Top: two waves of the same amplitude and slightly different wavelengths, drawn over each other. They are in "
       "step in some places and out of step in others. Bottom: their sum is a wave whose amplitude rises and falls in "
       "groups, inside a dashed envelope. The sum is drawn at two times. In the time between them, the envelope "
       "moves 1.25 wavelengths to the right and a crest moves 2.5 wavelengths.")


def env(x, d):
    return 2 * np.cos(DK * (x - 5 - d) / 2)      # the group in the middle has its peak at x = 5 + d


def total(x, dg, dp):
    return env(x, dg) * np.cos(K * (x - 5 - dp))


@figure("m2-10-two-waves", size=(FULL, 3.4), panels=2, cols=1, ratios=None, share=True, alt=ALT)
def two_waves(a, b):
    xs = np.linspace(0, 10, 1200)
    fa = ph.Frame(a, (0, 10), (-1.2, 1.2), box=(0, 0, 11, 1.3))
    fa.axes("x", "", xticks=[], yticks=[], grid=False, xat=0)
    fa.curve((xs, np.cos(1.1 * K * (xs - 5))), color="accent", width=style.VECTOR)
    fa.curve((xs, np.cos(0.9 * K * (xs - 5))), color="ink", width=style.CTRL, dash="dashed")
    # (a) adds up to the grey curve of (b)
    assert np.allclose(np.cos(1.1 * K * (xs - 5)) + np.cos(0.9 * K * (xs - 5)), total(xs, 0, 0))
    a.label(fa(0.0, 1.0), "k_1", pos="left", color="accent", gap=3)
    a.label(fa(0.0, -1.0), "k_2", pos="left", color="ink", gap=3)
    a.caption = "two waves of close wave numbers"
    fb = ph.Frame(b, (0, 10), (-2.4, 3.2), box=(0, 0, 11, 2.7))
    fb.axes("x", "", xticks=[], yticks=[], grid=False, xat=0)
    fb.curve((xs, total(xs, 0, 0)), color="muted", width=style.CONSTR)
    fb.curve((xs, total(xs, DG, DP)), color="accent", width=style.VECTOR)
    for s in (1, -1):
        fb.curve((xs, s * np.abs(env(xs, DG))), color="ink", width=style.CTRL, dash="dashed")
    assert total(5.0, 0, 0) == 2.0 and abs(total(5 + DP, DG, DP) - np.sqrt(2)) < 1e-12     # a crest at t = 0 and at t_1
    # the moves of the envelope peak and of one crest
    for x0, x1, yy, lab, col in ((5, 5 + DG, 2.35, "v_\\mathrm{g} t_1", "ink"),
                                 (5, 5 + DP, 2.95, "v_\\mathrm{p} t_1", "accent")):
        b.arrow(fb(x0, yy), fb(x1, yy), color=col, width=style.CTRL)
        b.label(fb(x1, yy), lab, pos="right", color=col, gap=3)
    b.path([fb(5, 0), fb(5, 3.0)], color="mutedtext", width=style.CONSTR, dash="dotted")
    b.path([fb(5 + DG, 2.0), fb(5 + DG, 2.4)], color="ink", width=style.CONSTR, dash="dotted")
    b.path([fb(5 + DP, 1.0), fb(5 + DP, 3.0)], color="accent", width=style.CONSTR, dash="dotted")
    b.caption = "their sum at $t = 0$ (grey) and at $t_1$"
