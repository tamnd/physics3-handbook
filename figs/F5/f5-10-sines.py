"""F5, Chapter 10, fig:fft-sines. The transform of 8 samples, ex:fft-eight.

(a) x(t) = 1 + 2 cos 2 pi t + sin 4 pi t over 1 s, and its samples at t = j/8 (dots), as Example_eight of
dft_test.go. (b) The real parts (accent) and the imaginary parts (black) of X_0 to X_7 from dft of _f5_10, as
stems, drawn a little left and right of each bin. The tick labels give the frequency of each bin at f_s = 8 Hz,
with the upper half negative, as Freqs.
"""

import math

from _f5_10 import dft

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph


def x(t):
    return 1 + 2 * math.cos(2 * math.pi * t) + math.sin(4 * math.pi * t)


TS = [i / 400 for i in range(401)]
SAMPLES = [x(j / 8) for j in range(8)]
X = dft([complex(v, 0) for v in SAMPLES])
assert [round(v.real, 9) + 0 for v in X] == [8, 8, 0, 0, 0, 0, 0, 8]
assert [round(v.imag, 9) + 0 for v in X] == [0, 0, -4, 0, 0, 0, 4, 0]

ALT = ("Two plots side by side. Left, x from -2 to 4 against t from 0 to 1 s. A smooth curve starts at 3, rises a "
       "little, falls to about -1.5 near t = 0.4, rises to about 1.4 near t = 0.85 and returns toward 3. Eight dots "
       "on the curve mark the samples at t = 0, 1/8, ..., 7/8. Right, stems for the eight bins, labelled by "
       "frequency 0, 1, 2, 3, 4, -3, -2, -1 Hz. Accent stems of height 8 stand at 0, 1 and -1 Hz. Black stems reach "
       "-4 at 2 Hz and +4 at -2 Hz. All other stems are zero.")


@figure("f5-10-sines", size=(FULL, 2.4), panels=2, share=False, alt=ALT)
def sines_fig(a, b):
    g = ph.Frame(a, (0, 1.05), (-2, 4), box=(0, 0, 2.3, 1.8))
    g.axes("t", "x", "s", "", xticks=[0, 0.25, 0.5, 0.75, 1], xticklabels=["0", "", "0.5", "", "1"],
           yticks=[-1, 0, 1, 2, 3], grid=False, xat=-2)
    g.curve(([0, 1.05], [0, 0]), color="grey", width=style.CONSTR)
    g.curve((TS, [x(t) for t in TS]), color="ink", width=style.CTRL)
    for j, v in enumerate(SAMPLES):
        g.point(j / 8, v, r=2.0, color="accent")
    a.caption = "the function and its 8 samples"
    h = ph.Frame(b, (-0.6, 7.6), (-5, 9.5), box=(0, 0, 2.3, 1.8))
    h.axes("f", "X_k", "Hz", "", xticks=list(range(8)), xticklabels=["0", "1", "2", "3", "4", "-3", "-2", "-1"],
           yticks=[-4, 0, 4, 8], grid=False, xat=-5, yat=-0.6)
    h.curve(([-0.6, 7.6], [0, 0]), color="grey", width=style.CONSTR)
    for k, v in enumerate(X):
        for val, dx, color in ((v.real, -0.12, "accent"), (v.imag, 0.12, "ink")):
            if abs(val) > 1e-9:
                h.curve(([k + dx, k + dx], [0, val]), color=color, width=style.CURVE)
                h.point(k + dx, val, r=1.8, color=color)
    b.text(h(1.4, 8), "real part", pos="right", color="accent")
    b.text(h(2.4, -4), "imaginary part", pos="right")
    b.caption = "the transform"
