"""M2, Chapter 9, fig:fou-square-saw. Two signals of period T and their two-sided spectra |c_n|/A for -9 <= n <= 9:
the square wave (c_n = -2iA/(pi n) for odd n, 0 for even n) and the sawtooth A(2t/T - 1) on 0 < t < T
(c_n = iA/(pi n) for n != 0)."""

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("Top: a square wave and a sawtooth over two periods. Bottom: their spectra as bars at whole multiples of the "
       "fundamental frequency, from minus 9 to 9, with no bar at 0. The bars are the same on both sides of 0. The "
       "square wave has bars only at the odd multiples, falling as 1 over n from about 0.64. The sawtooth has bars "
       "at every multiple, falling as 1 over n from about 0.32.")


def square(t):
    return np.where((t % 1) < 0.5, 1.0, -1.0)


def saw(t):
    return 2 * (t % 1) - 1


def cn_square(n):
    return np.where(n % 2 == 1, 2 / (np.pi * np.maximum(np.abs(n), 1)), 0.0)


def cn_saw(n):
    return np.where(n != 0, 1 / (np.pi * np.maximum(np.abs(n), 1)), 0.0)


@figure("m2-09-square-saw", size=(FULL, 3.2), panels=2, share=True, alt=ALT)
def square_saw(a, b):
    t = np.linspace(0, 2, 2001)
    n = np.arange(-9, 10)
    for c, sig, cn, cap, jumps in ((a, square, cn_square, "the square wave", (0.5, 1.0, 1.5)),
                                   (b, saw, cn_saw, "the sawtooth", (1.0,))):
        ft = ph.Frame(c, (0, 2), (-1.2, 1.2), box=(0, 3.3, 4.4, 5.0))
        ft.axes("t/T", "", xticks=[0, 1, 2], yticks=[-1, 1], yticklabels=["-A", "A"], grid=False, xat=0)
        x = sig(t)
        cut = np.nonzero(np.abs(np.diff(x)) > 0.5)[0]
        for seg in np.split(np.arange(len(t)), cut + 1):
            ft.curve((t[seg], x[seg]), color="ink", width=style.CURVE)
        fs = ph.Frame(c, (-9.8, 9.8), (0, 0.7), box=(0, 0, 4.4, 2.5))
        fs.axes("n", "|c_n|/A", xticks=[-9, -5, -1, 1, 5, 9], yticks=[0, 0.2, 0.4, 0.6], grid=False, yat=-9.8)
        v = cn(n)
        for k, h in zip(n, v):
            if h > 1e-12:
                c.polygon([fs(k - 0.28, 0), fs(k + 0.28, 0), fs(k + 0.28, h), fs(k - 0.28, h)], fill="accent",
                          color=None)
        c.caption = cap
    # the coefficients by a sum over one period agree with the formulas
    tt = (np.arange(20000) + 0.5) / 20000
    for sig, cn in ((square, cn_square), (saw, cn_saw)):
        for k in (1, 2, 3, 5):
            num = np.mean(sig(tt) * np.exp(-2j * np.pi * k * tt))
            assert abs(abs(num) - cn(np.array(k))) < 1e-3
