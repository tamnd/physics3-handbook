"""M2, Chapter 10, fig:dsp-stiff-dispersion. (a) omega(k) of a stiff string, omega^2 = v^2 k^2 + beta k^4 (accent), and
of the ideal string omega = v k (dashed). (b) The phase velocity sqrt(v^2 + beta k^2) and the group velocity
(v^2 + 2 beta k^2)/sqrt(v^2 + beta k^2), against k, in units where v = 1 and beta = 1."""

import math

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("Left: the angular frequency against the wave number. For the ideal string it is a straight line through the "
       "origin. For the stiff string it starts on that line and then bends upward. Right: the phase velocity and the "
       "group velocity of the stiff string against the wave number. Both start at the speed v of the ideal string "
       "and grow; the group velocity grows faster and stays above the phase velocity.")


def om(k):
    return math.sqrt(k * k + k ** 4)


def vp(k):
    return math.sqrt(1 + k * k)


def vg(k):
    return (1 + 2 * k * k) / math.sqrt(1 + k * k)


assert abs(vg(1.0) - (om(1.0 + 1e-6) - om(1.0 - 1e-6)) / 2e-6) < 1e-6


@figure("m2-10-stiff-dispersion", size=(FULL, 2.3), panels=2, share=False, alt=ALT)
def dispersion(a, b):
    f = ph.Frame(a, (0, 1.6), (0, 3.0), box=(0, 0, 3.6, 2.6))
    f.axes("k", "\\omega", xticks=(), yticks=(), over=0.25)
    f.curve(lambda k: k, 0, 1.6, color="ink", width=style.VECTOR, dash="dashed")
    f.curve(om, 0, 1.6)
    a.label(f(1.45, 1.45), "\\omega = v k", pos="below right", gap=3)
    a.label(f(1.2, om(1.2)), "\\omega^2 = v^2 k^2 + \\beta k^4", pos="left", color="accent", gap=5)
    a.caption = "the dispersion relation"
    g = ph.Frame(b, (0, 1.6), (0, 4.0), box=(0, 0, 3.6, 2.6))
    g.axes("k", "\\text{speed}", xticks=(), yticks=(1,), yticklabels=("v",), over=0.25)
    g.curve(lambda k: 1.0, 0, 1.6, color="mutedtext", width=style.CONSTR, dash="dotted")
    g.curve(vp, 0, 1.6, color="accent")
    g.curve(vg, 0, 1.45, color="ink", width=style.VECTOR, dash="dashed")
    b.label(g(1.6, vp(1.6)), "v_\\mathrm{p}", pos="right", color="accent", gap=3)
    b.label(g(1.45, vg(1.45)), "v_\\mathrm{g}", pos="right", gap=3)
    b.caption = "phase and group velocity"
