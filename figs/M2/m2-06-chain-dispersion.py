"""M2, Chapter 6, fig:weq-chain-dispersion. The dispersion relation of the chain tends to the line omega = v k.

(a) omega = (2v/a) |sin(ka/2)| for the spacings a, a/2 and a/4 at the same v, each drawn up to the edge k = pi/spacing
of its range, and the line omega = v k (dashed) of the string. (b) The speed omega/k of a wave on the chain, as a
fraction of v, against a/lambda: sin(pi a/lambda)/(pi a/lambda). At lambda = 10 a it is 0.984, short of v by 1.6
percent; for small a/lambda the shortfall is close to (ka)^2/24.
"""

import math

from _m2_06 import S1, S2, S3, chain_omega

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("(a) The angular frequency against the wave number for three chains with the spacings a, a over 2 and a over "
       "4, and the straight line omega equals v k of the string. Each chain curve starts on the line and bends below "
       "it; the curve of the closest beads stays on the line the longest. (b) The wave speed on a chain as a fraction "
       "of v against the spacing over the wavelength. It is 1 for long waves and falls to about 0.64 when the "
       "wavelength is two spacings. A dot marks a wavelength of ten spacings, where the speed is a little below v.")


def ratio(s):
    """omega/(v k) for a/lambda = s."""
    return 1.0 if s == 0 else math.sin(math.pi * s) / (math.pi * s)


assert abs(ratio(0.1) - 0.984) < 0.0005


@figure("m2-06-chain-dispersion", size=(FULL, 2.3), panels=2, share=False, alt=ALT)
def chain_dispersion(a, b):
    f = ph.Frame(a, (0, 2 * math.pi), (0, 2 * math.pi), box=(0, 0, 3.4, 2.4))
    f.axes("k", "\\omega", xticks=(0, math.pi, 2 * math.pi), xticklabels=("0", "\\pi/a", "2\\pi/a"),
           yticks=(0, 2), yticklabels=("0", "2v/a"), over=0.25)
    f.curve(lambda k: k, 0, 2 * math.pi, color="ink", width=style.VECTOR, dash="dashed")
    for sp, col, name in ((1.0, S1, "a"), (0.5, S2, "a/2"), (0.25, S3, "a/4")):
        kmax = min(math.pi / sp, 2 * math.pi)
        pts = f.curve(lambda k, sp=sp: float(chain_omega(k, sp)), 0, kmax, color=col)
        a.label(pts[-1], name, pos="right" if sp < 1 else "above", color=col, gap=3)
    a.label(f(1.55 * math.pi, 1.55 * math.pi), "\\omega = vk", pos="above left", gap=3)
    a.caption = "three spacings"

    g = ph.Frame(b, (0, 0.5), (0.5, 1.05), box=(0, 0, 3.4, 2.4))
    g.axes("a/\\lambda", "\\omega/(vk)", xticks=(0, 0.1, 0.25, 0.5), xticklabels=("0", "0.1", "0.25", "0.5"),
           yticks=(0.6, 0.8, 1.0), yticklabels=("0.6", "0.8", "1"), over=0.25)
    g.curve(lambda s: 1.0, 0, 0.5, color="mutedtext", width=style.CONSTR, dash="dotted")
    g.curve(ratio, 0, 0.5, color=S1)
    g.point(0.1, ratio(0.1), color=S1, r=2.2)
    b.segment(g(0.1, ratio(0.1)), g(0.16, 0.86), color="muted", width=style.CONSTR)
    b.label(g(0.16, 0.86), "\\lambda = 10a", pos="below", gap=2)
    b.caption = "the speed on a chain"
