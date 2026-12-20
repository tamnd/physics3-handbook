"""M2, Chapter 11, fig:wsp-opening. (a) Chladni figures of a square plate free at its edges at four rising
frequencies: the sand gathers on the nodal lines. The lines are the zero set of the classic model
cos(m pi x) cos(n pi y) + s cos(n pi x) cos(m pi y) on the unit square, s = +1 or -1, for (m, n, s) = (0, 2, +),
(1, 3, -), (2, 4, +) and (1, 5, -); the frequency of a plate rises with m^2 + n^2 (4, 10, 20, 26). A model, not a
photograph. (b) The frequency f' heard from the horn of a car (f = 400 Hz) that passes at u = 30 m/s on a straight
road 10 m from the listener, with v = 343 m/s, against the time of hearing (t = 0 when the car passes the nearest
point): f' = f/(1 - (u/v) cos theta) at the time of emission. Computed. Far away it is 438 Hz before and 368 Hz after."""

import math

import numpy as np

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

F0, U, VS, D = 400.0, 30.0, 343.0, 10.0
F_IN, F_OUT = F0 / (1 - U / VS), F0 / (1 + U / VS)
assert round(F_IN) == 438 and round(F_OUT) == 368

PLATES = ((0, 2, 1), (1, 3, -1), (2, 4, 1), (1, 5, -1))

ALT = ("Left: four square plates seen from above, with sand on them. Each plate vibrates at one frequency, and the "
       "sand gathers along the lines that do not move. The patterns get finer as the frequency rises, from two "
       "simple lines to a lace of curves. Right: the computed frequency heard from the 400 hertz horn of a car that "
       "passes at 30 metres per second, 10 metres away, against time. The frequency is near 438 hertz while the car "
       "comes, drops quickly as it passes, and is near 368 hertz as it goes away.")


def heard():
    te = np.linspace(-3.4, 3.4, 1601)          # the time of emission, s
    x = U * te
    r = np.hypot(x, D)
    t = te + r / VS - D / VS                     # the time of hearing, 0 when the sound from the nearest point comes
    f = F0 / (1 - U / VS * (-x / r))
    keep = (t >= -3) & (t <= 3)
    return t[keep], f[keep]


@figure("m2-11-opening", size=(FULL, 2.5), panels=2, ratios=(1, 1.15), share=False, alt=ALT)
def opening(a, b):
    # (a) four plates in a 2 x 2 grid, the frequency rising left to right and top to bottom
    side, gap = 1.0, 0.22
    for k, (m, n, s) in enumerate(PLATES):
        x0 = (k % 2) * (side + gap)
        y0 = (1 - k // 2) * (side + gap + 0.18)
        a.path([(x0, y0), (x0 + side, y0), (x0 + side, y0 + side), (x0, y0 + side)], closed=True, color="ink",
               width=0.8, fill=tint("muted", 0.82))

        def z(x, y, m=m, n=n, s=s):
            return (math.cos(m * math.pi * x) * math.cos(n * math.pi * y)
                    + s * math.cos(n * math.pi * x) * math.cos(m * math.pi * y))
        for pts in ph.contour(z, (0, 1, 0, 1), 0.0, n=120):
            if len(pts) > 1:
                a.path([(x0 + p[0] * side, y0 + p[1] * side) for p in pts], color="ink", width=1.6)
        a.label((x0 + side / 2, y0), f"f_{k + 1}", pos="below", gap=2)
    a.caption = "Chladni figures, $f_1 < f_2 < f_3 < f_4$"
    # (b) the frequency heard from a passing car
    f = ph.Frame(b, (-3, 3), (360, 445), box=(0, 0, 3.4, 2.4))
    f.axes("t", "f'", "s", "Hz", xticks=(-3, -2, -1, 0, 1, 2, 3), yticks=(360, 380, 400, 420, 440))
    for val in (F_IN, F_OUT):
        b.path([f(-3, val), f(3, val)], color="mutedtext", width=style.CTRL, dash="dashed")
    t, fr = heard()
    f.curve((t, fr), color="accent")
    b.label(f(-1.6, F_IN), "438\\ \\mathrm{Hz}", pos="below", gap=3)
    b.label(f(1.6, F_OUT), "368\\ \\mathrm{Hz}", pos="above", gap=3)
    b.text(f(-1.6, 410), "coming", color="mutedtext")
    b.text(f(1.6, 395), "going", color="mutedtext")
    b.caption = "a horn passing at 30 m/s"
