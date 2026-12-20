"""M2, Chapter 9, fig:fou-phasor-sum. The square wave of amplitude A as a sum of turning arrows: (a) at t = 0.1 T
the arrows 2 c_n e^{i n omega_1 t} for n = 1, 3, 5, 7 (c_n = -2iA/(pi n)) put head to tail in the complex plane; the
real part of the tip is the partial sum S_7(t). (b) S_7 against t over one period, on the square wave."""

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

T0 = 0.1
NS = (1, 3, 5, 7)

ALT = ("(a) Four arrows in the complex plane, the real axis across, put head to tail from the origin. The first and "
       "longest points down and to the right; the shorter ones turn by larger angles. A dashed line drops from the "
       "tip of the last arrow to the real axis, where the partial sum is marked. (b) The partial sum with four terms "
       "over one period: it wiggles about the square wave, plus A for the first half and minus A for the second. A "
       "dot at one tenth of the period sits at the height that panel (a) gives.")


def arrows(t):
    return [4 / (np.pi * n) * np.exp(1j * (2 * np.pi * n * t - np.pi / 2)) for n in NS]


def s7(t):
    return sum(4 / (np.pi * n) * np.sin(2 * np.pi * n * t) for n in NS)


@figure("m2-09-phasor-sum", size=(FULL, 2.5), panels=2, ratios=(0.9, 1.3), share=False, alt=ALT)
def phasor_sum(a, b):
    fa = ph.Frame(a, (-0.3, 1.6), (-1.6, 0.35), box=(0, 0, 3.8, 3.9))
    a.path([fa(-0.3, 0), fa(1.6, 0)], color="ink", width=style.AXIS, arrow="->")
    a.path([fa(0, -1.6), fa(0, 0.35)], color="ink", width=style.AXIS, arrow="->")
    a.label(fa(1.6, 0), "\\mathrm{Re}", pos="below left")
    a.label(fa(0, 0.35), "\\mathrm{Im}", pos="right")
    z = 0j
    for n, v in zip(NS, arrows(T0)):
        p, q = fa(z.real, z.imag), fa((z + v).real, (z + v).imag)
        a.arrow(p, q, color="accent", width=style.VECTOR)
        mid = 0.5 * (p + q)
        a.label(mid, f"n = {n}", pos={1: "left", 3: "below", 5: "right", 7: "above"}[n], size="footnotesize")
        z += v
    assert abs(z.real - s7(T0)) < 1e-12
    a.segment(fa(z.real, z.imag), fa(z.real, 0), color="muted", width=style.CTRL, dash="dashed")
    a.point(fa(z.real, 0), color="accent")
    a.label(fa(z.real, 0), "S_7", pos="above right")
    a.caption = r"the arrows at $t = 0.1T$"
    t = np.linspace(0, 1, 801)
    fb = ph.Frame(b, (0, 1), (-1.45, 1.45), box=(0, 0, 5, 3.4))
    fb.axes("t/T", "S_7/A", xticks=[0, 0.5, 1], yticks=[-1, 0, 1], grid=False, xat=0)
    sq = np.where(t < 0.5, 1.0, -1.0)
    fb.curve((t[t < 0.5], sq[t < 0.5]), color="muted", width=style.CTRL, dash="dashed")
    fb.curve((t[t > 0.5], sq[t > 0.5]), color="muted", width=style.CTRL, dash="dashed")
    fb.curve((t, s7(t)), color="ink", width=style.CURVE)
    fb.point(T0, s7(T0), color="accent")
    b.caption = "the sum over one period"
