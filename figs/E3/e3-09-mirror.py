"""E3, Chapter 9, fig:fpi-mirror. The reflectance of quarter-wave stacks of titanium dioxide (nH = 2.35) and silica
(nL = 1.46) on glass (ns = 1.52), made for lambda_0 = 550 nm, against the wavelength from 400 to 750 nm, along the
normal, for N = 2, 5 and 10 pairs, H outside. The model is that of _e3_09b (lossless films, no dispersion), the same
as calc.py of the writer; at 550 nm the three stacks reflect 0.675, 0.978 and 0.9998 (asserted).

The shaded band is the stop band of eq:fpi-stop-band, Delta nu / nu_0 = (4 / pi) arcsin((nH - nL)/(nH + nL)) = 0.300,
from 0.85 nu_0 to 1.15 nu_0, that is from 550 / 1.15 = 478 to 550 / 0.85 = 647 nm (asserted). Inside it ten pairs
reflect more than 0.99 from 485 to 635 nm (asserted). The dashed line is aluminium, drawn flat at 0.92, the value of
the text.
"""

import math

import numpy as np

from _e3_09b import N_H, N_L, N_S, W, quarter, stack
from phb.figlib import figure, style
from phb.figlib import physics as ph

BAND = 4 / math.pi * math.asin((N_H - N_L) / (N_H + N_L))
LO, HI = 550 / (1 + BAND / 2), 550 / (1 - BAND / 2)
assert round(BAND, 3) == 0.300 and round(LO) == 478 and round(HI) == 647
AL = 0.92
LAM = np.linspace(400, 750, 3501)
CURVES = {N: stack(quarter(N), N_S, LAM, 550.0)[0] for N in (2, 5, 10)}
assert [round(float(stack(quarter(N), N_S, 550.0, 550.0)[0][0]), 4) for N in (2, 5, 10)] == [0.6748, 0.9777, 0.9998]
_in = (LAM >= 485) & (LAM <= 635)
assert float(CURVES[10][_in].min()) > 0.99

ALT = ("A graph of the reflectance, from 0 to 1, against the wavelength from 400 to 750 nanometres, for stacks of "
       "titanium dioxide and silica on glass made for 550 nanometres. A shaded band from 478 to 647 nanometres marks "
       "the stop band. Two pairs give a broad low hump, 0.67 at its top. Five pairs reach 0.98 in the middle of the "
       "band and fall at its edges. Ten pairs stay close to 1 across the band, with steep edges, and swing up and "
       "down in side lobes outside it. A dashed flat line at 0.92 is aluminium.")

STYLES = {2: ("muted", "solid"), 5: ("ink", "solid"), 10: ("accent", "solid")}


@figure("e3-09-mirror", size=(W(1.0), 2.4), alt=ALT)
def mirror(c):
    f = ph.Frame(c, (400, 750), (0, 1), box=(0, 0, 4.6, 2.1))
    c.region([f(LO, 0), f(HI, 0), f(HI, 1), f(LO, 1)], color="accent", k=0.88)
    f.axes(r"\lambda", "R", r"\mathrm{nm}", "", xticks=[400, 450, 500, 550, 600, 650, 700, 750],
           yticks=[0, 0.5, 1], grid=False, over=0.2)
    c.segment(f(400, AL), f(750, AL), color="ink", width=style.VECTOR, dash="dashed")
    for N in (2, 5, 10):
        col, dash = STYLES[N]
        f.curve((LAM, CURVES[N]), color=col, width=style.CURVE if N == 10 else style.VECTOR, dash=dash)
    c.text(f(0.5 * (LO + HI), 0.1), "stop band", pos="center")
    # the key, right of the plot
    x0 = 4.95
    for i, (words, col, dash, wd) in enumerate((("10 pairs", "accent", "solid", style.CURVE),
                                                 ("5 pairs", "ink", "solid", style.VECTOR),
                                                 ("2 pairs", "muted", "solid", style.VECTOR),
                                                 ("aluminium", "ink", "dashed", style.VECTOR))):
        y = 2.0 - 0.3 * i
        c.segment((x0, y), (x0 + 0.3, y), color=col, width=wd, dash=dash)
        c.text((x0 + 0.3, y), words, pos="right", gap=3)
