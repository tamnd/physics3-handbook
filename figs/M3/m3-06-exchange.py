"""M3, Chapter 6, fig:sml-exchange. The beat of ex:sml-wilberforce-detune (omega_z = 7.071 rad/s, beta = 2.22 s^-2
from a beat of 20.0 s at the tuning), computed from the two modes for a pure bounce at the start. (a) The size of the
bounce over 40 s, as a fraction of the first one: tuned, it falls to zero at 10 and 30 s, a beat of 20.0 s; with
omega_theta 2 percent low, it beats every 18.1 s and never falls below 0.41. (b) The beat period over its 20.0 s at
the tuning, and the largest share of the energy that reaches the turn, beta^2/(beta^2 + Delta^2), against
omega_theta/omega_z from 0.94 to 1.06: both peak at 1. At 0.94 the beat is 11.8 s (0.59) and the share 0.37; the
share is one half at 0.9545 and 1.0435 (dots)."""

import numpy as np

import _m3_06b as k
from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

T = np.linspace(0, 40, 2001)
RS = np.linspace(0.94, 1.06, 241)
TBR = np.array([k.beat(r, k.BETA)[0] for r in RS]) / k.TB0
SH = np.array([k.beat(r, k.BETA)[1] for r in RS])
assert round(TBR[0], 2) == 0.59 and round(SH[0], 2) == 0.37 and abs(TBR[120] - 1) < 1e-3
ALT = ("Two graphs. (a) The size of the bounce, from 0 to 1, against time from 0 to 40 seconds. The tuned curve "
       "falls from 1 to zero at 10 seconds, rises to 1 at 20, falls to zero at 30 and rises again. The detuned "
       "curve dips only to 0.41, at about 9 and 27 seconds. (b) Two curves against omega theta over omega z from "
       "0.94 to 1.06, both with a flat peak of 1 at the middle: the beat period over 20 seconds, which falls to "
       "about 0.6 at the ends, and the share of the energy that reaches the turn, which falls to one half at "
       "about 0.955 and 1.044, where dots sit, and to under 0.4 at the ends.")


@figure("m3-06-exchange", size=(FULL, 2.3), panels=2, share=False, ratios=(1.1, 1.0), alt=ALT)
def exchange(a, b):
    f = ph.Frame(a, (0, 41), (0, 1.1), box=(0, 0, 2.9, 2.0))
    f.axes("t", "", "s", "", xticks=[0, 10, 20, 30, 40], yticks=[0, 0.5, 1])
    f.curve((T, k.bounce_size(T, 1.0)), color="series1", width=style.CURVE)
    f.curve((T, k.bounce_size(T, 0.98)), color="series2", width=style.CURVE, dash="dashed")
    a.text(f(12.0, 0.09), "tuned", pos="right", color="series1", gap=0)
    a.label(f(k.TB_DET * 2, 1.0), r"0.98\,\omega_z", pos="above", color="series2", gap=3)
    a.caption = "the size of the bounce"
    g = ph.Frame(b, (0.94, 1.065), (0, 1.1), box=(0, 0, 2.6, 2.0))
    g.axes(r"\omega_\theta/\omega_z", "", "", "", xticks=[0.94, 0.97, 1, 1.03, 1.06], yticks=[0, 0.5, 1])
    g.curve((RS, TBR), color="series1", width=style.CURVE)
    g.curve((RS, SH), color="series2", width=style.CURVE, dash="dashed")
    for r in (k.HALF_LO, k.HALF_HI):
        g.point(r, 0.5, color="series2", r=2.2)
    b.label(g(1.0, 1.0), r"T_\mathrm{b}/(20.0\,\mathrm{s})", pos="above", color="series1", gap=3)
    b.text(g(0.94, SH[0]), "share", pos="below right", color="series2", gap=3)
    b.caption = "against the tuning"
