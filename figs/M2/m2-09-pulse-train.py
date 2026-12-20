"""M2, Chapter 9, fig:fou-pulse-train. A train of rectangular pulses of height 1 and width t_w with the period
T = 2 t_w, 4 t_w and 8 t_w (left), and T c_n = t_w sinc(n t_w/T) at the frequencies n/T (right, bars), under the
envelope t_w sinc(f t_w) (dashed), with sinc(u) = sin(pi u)/(pi u)."""

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("Three rows. On the left, a train of rectangular pulses of the same width, with the pulses 2, 4 and 8 widths "
       "apart from the top row to the bottom row. On the right, the spectrum of each train as bars under the same "
       "dashed curve, which has its peak at zero frequency and its first zeros at plus and minus one over the width. "
       "From row to row the bars come twice as close together, and in the last row they almost fill the curve.")


@figure("m2-09-pulse-train", size=(FULL, 3.4), panels=2, ratios=(1, 1.1), share=True, alt=ALT)
def pulse_train(a, b):
    for i, k in enumerate((2, 4, 8)):
        y0 = 4.4 - i * 2.2
        fa = ph.Frame(a, (-9, 9), (0, 1.2), box=(0, y0, 4.4, y0 + 1.1))
        xs, ys = [-9.0], [0.0]
        for m in range(-6, 7):
            c0 = m * k
            if -9 < c0 - 0.5 and c0 + 0.5 < 9:
                xs += [c0 - 0.5, c0 - 0.5, c0 + 0.5, c0 + 0.5]
                ys += [0, 1, 1, 0]
        xs.append(9.0)
        ys.append(0.0)
        fa.curve((np.array(xs), np.array(ys)), color="ink", width=style.VECTOR)
        a.label(fa(9, 0.55), f"T = {k}t_\\mathrm{{w}}", pos="right", gap=4)
        if i == 2:
            fa.axes("t/t_\\mathrm{w}", "", xticks=[-8, -4, 0, 4, 8], yticks=[], grid=False)
        fb = ph.Frame(b, (-4.2, 4.2), (-0.3, 1.15), box=(0, y0, 4.8, y0 + 1.6))
        b.segment(fb(-4.2, 0), fb(4.2, 0), color="ink", width=style.AXIS)
        fb.curve(lambda f: np.sinc(f), -4.2, 4.2, color="muted", width=style.CTRL, dash="dashed", n=400)
        n = np.arange(-4 * k, 4 * k + 1)
        for m in n:
            f = m / k
            h = np.sinc(f)
            b.segment(fb(f, 0), fb(f, h), color="accent", width=style.VECTOR)
        if i == 2:
            fb.axes("f t_\\mathrm{w}", "", xticks=[-4, -2, 0, 2, 4], yticks=[], grid=False, xat=-0.3)
    a.caption = "the pulses"
    b.caption = r"the spectrum, $T c_n$"
