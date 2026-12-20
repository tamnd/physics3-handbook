"""M2, Chapter 8, fig:stw-exr-sawtooth (exr:stw-sawtooth). The ramp y_0(x) = h x/L on [0, L] (ink), its odd 2L-periodic
extension on [-L, 0) and (L, 2L] (grey dashed), and the partial sum of 10 modes, b_n = (-1)^(n+1) 2h/(n pi) (accent).
h = 1, L = 1."""

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

from _m2_08 import odd_extension, series

ALT = ("A graph from minus L to 2L. On 0 to L a straight ramp rises from 0 to h. Outside, dashed copies continue the "
       "pattern: the ramp from minus h to 0 on minus L to 0, and on L to 2L a ramp from minus h back up toward 0, so "
       "the whole is a sawtooth that jumps from h to minus h at x = L. The sum of 10 modes follows the sawtooth, "
       "wiggles next to the jump and passes through zero at x = L.")


@figure("m2-08-exr-sawtooth", size=(FULL, 2.0), alt=ALT)
def exr_sawtooth(c):
    fr = ph.Frame(c, (-1.1, 2), (-1.3, 1.3), box=(0, 0, 8, 2.4))
    fr.axes("x", "y", xticks=[-1, 0, 1, 2], xticklabels=["-L", "0", "L", "2L"], yticks=[-1, 0, 1],
            yticklabels=["-h", "0", "h"], xat=0, yat=-1.1)
    ramp = lambda x: x
    for x0, x1 in ((-1, -1e-9), (1 + 1e-9, 2)):
        xs = np.linspace(x0, x1, 100)
        fr.curve((xs, odd_extension(ramp, xs)), color="muted", width=style.VECTOR, dash="dashed")
    xs = np.linspace(0, 1, 100)
    fr.curve((xs, xs), color="ink", width=style.CURVE)
    n = np.arange(1, 11)
    b = (-1.0) ** (n + 1) * 2 / (n * np.pi)
    xa = np.linspace(-1, 2, 1201)
    s = series(xa, b)
    assert abs(series([1.0], b)[0]) < 1e-12
    fr.curve((xa, s), color="accent", width=style.VECTOR)
