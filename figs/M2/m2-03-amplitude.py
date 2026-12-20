"""M2, Chapter 3, fig:rsn-amplitude. The amplitude of the steady motion against the drive frequency.

A/(F0/k) = 1/sqrt((1 - u^2)^2 + u^2/Q^2) with u = omega/omega0 (@eq:rsn-amplitude), for Q = 1, 2, 5, 10 and 30, on a
logarithmic scale. Below resonance every curve starts at 1, the static stretch F0/k. At omega0 each curve passes Q.
Far above it falls as (omega0/omega)^2 whatever Q is. The dots are the peaks, at omega0 sqrt(1 - 1/2Q^2), of height
Q/sqrt(1 - 1/4Q^2): 0.707 and 1.155 for Q = 1, 0.990 and 5.025 for Q = 5 (the simulation `driven` agrees to 2e-7).
"""

import math

import numpy as np
from _m2_03 import QS, amp, peak

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

U = np.concatenate([np.linspace(0.02, 0.9, 300), np.linspace(0.9, 1.1, 900), np.linspace(1.1, 3.0, 300)])
assert abs(peak(1)[0] - 0.707107) < 1e-6 and abs(peak(30)[1] - 30.004168) < 1e-6

ALT = ("A graph of the amplitude, in units of the static stretch, against the drive frequency over the natural "
       "frequency from 0 to 3. The amplitude is on a logarithmic scale from 0.1 to 50, for quality factors 1, 2, 5, "
       "10 and 30. All curves start at 1 at low frequency. Each rises to a peak near 1 whose height is about Q: a "
       "low hump for Q equal to 1 and a tall narrow spike for Q equal to 30. Above the peak all curves fall together"
       " along a line that goes as one over the frequency squared.")


@figure("m2-03-amplitude", size=(FULL, 2.9), alt=ALT)
def amplitude(c):
    f = ph.Frame(c, (0, 3), (-1, math.log10(50)), box=(0, 0, 8.4, 3.6))
    f.axes(r"\omega/\omega_0", r"A/(F_0/k)", xticks=[0, 0.5, 1, 1.5, 2, 2.5, 3], yticks=[-1, 0, 1],
           yticklabels=["0.1", "1", "10"], over=0.2)
    for i, q in enumerate(QS):
        col = f"series{i + 1}"
        f.curve((U, np.log10(amp(U, q))), color=col, width=style.VECTOR if q != 5 else style.CURVE)
        if q > 0.75:
            up, ap = peak(q)
            f.point(up, math.log10(ap), color=col, r=1.8)
        f.point(1, math.log10(q), color=col, r=1.6, hollow=True)
        yl = 1.5 - 0.16 * (len(QS) - 1 - i)          # a legend in the empty top left corner
        c.segment(f(0.08, yl), f(0.22, yl), color=col, width=style.VECTOR if q != 5 else style.CURVE)
        c.label(f(0.22, yl), rf"Q = {q}", pos="right", color=col, gap=3)
    f.curve(lambda u: math.log10(1 / (u * u - 1)), 1.6, 3.0, color="muted", width=style.CTRL, dash="dashed")
    c.label(f(2.3, math.log10(1 / (2.3**2 - 1))), r"(\omega_0/\omega)^2", pos="above right", color="mutedtext")
