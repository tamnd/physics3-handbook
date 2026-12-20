"""M2, Chapter 8, fig:stw-flute-clarinet. (a) A flute as a tube open at both ends and a clarinet as a tube of the same
length closed at the reed, each with the largest displacement in its lowest mode. (b) The modes below 1500 Hz of a tube
L = 0.60 m long with v = 343 m/s: open, n v/(2L) = 286, 572, 858, 1143, 1429 Hz; closed, n v/(4L) for odd n = 143,
429, 715, 1000, 1286 Hz. The arrows are the jump when the player blows harder (2 f_1 and 3 f_1)."""

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

V, L = 343.0, 0.60
F_OPEN = [n * V / (2 * L) for n in range(1, 6)]
F_CLOSED = [n * V / (4 * L) for n in (1, 3, 5, 7, 9)]

ALT = ("Left: two tubes of the same length. The flute is open at both ends and its lowest mode has the largest "
       "displacement at both ends. The clarinet is closed at the reed end and its lowest mode has zero displacement "
       "there. Right: two rows of marks on a frequency axis from 0 to 1500 hertz. The flute has five modes, at 286, "
       "572, 858, 1143 and 1429 hertz, evenly spaced. The clarinet also has five, at 143, 429, 715, 1000 and 1286 "
       "hertz: its lowest is an octave below the flute's, and only the odd harmonics appear. An arrow on each row "
       "shows the jump when the player blows harder: to twice the lowest frequency for the flute and to three "
       "times for the clarinet.")


@figure("m2-08-flute-clarinet", size=(FULL, 2.4), panels=2, cols=2, ratios=(1, 1.5), share=False, alt=ALT)
def flute_clarinet(a, b):
    cs = (a, b)
    xs = np.linspace(0, 1, 201)
    for row, (closed, word) in enumerate(((False, "flute"), (True, "clarinet"))):
        y0 = -row * 1.6
        fr = ph.Frame(a, (0, 1), (-1.2, 1.2), box=(0, y0, 3.2, y0 + 1.0))
        for yw in (-1.2, 1.2):
            a.path([fr(0, yw), fr(1, yw)], color="ink", width=style.CURVE)
        if closed:
            a.path([fr(0, -1.2), fr(0, 1.2)], color="ink", width=style.CURVE * 2)
            s = np.sin(np.pi * xs / 2)
        else:
            s = np.cos(np.pi * xs)
        fr.curve((xs, s), color="ink", width=style.CURVE)
        fr.curve((xs, -s), color="muted", width=style.VECTOR)
        a.text(fr(0.5, 1.2), word, pos="above", size="small")
    a.caption = "the lowest mode of each"
    assert [round(f) for f in F_OPEN] == [286, 572, 858, 1143, 1429]
    assert [round(f) for f in F_CLOSED] == [143, 429, 715, 1000, 1286]
    fr = ph.Frame(b, (0, 1800), (0, 3), box=(0, 0, 5, 2.6))
    fr.axes("f", "", "Hz", "", xticks=[0, 500, 1000, 1500], yticks=[], grid=False)
    for yrow, fs, word, col in ((2.1, F_OPEN, "flute", "ink"), (0.7, F_CLOSED, "clarinet", "accent")):
        for f in fs:
            b.path([fr(f, yrow - 0.3), fr(f, yrow + 0.3)], color=col, width=style.CURVE)
            b.label(fr(f, yrow - 0.3), f"{f:.0f}", pos="below", size="footnotesize", color=col, gap=1)
        b.text(fr(1480, yrow), word, pos="right", size="small", color=col)
        b.arrow(fr(fs[0], yrow + 0.38), fr(fs[1], yrow + 0.38), color=col, width=style.CONSTR)
    b.caption = "the modes below 1500 Hz"
