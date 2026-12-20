"""M2, Chapter 9, fig:fou-bursts. Bursts of 3, 10 and 30 cycles of a tone at 100 Hz (left) and their amplitude
spectra divided by the value at 100 Hz (right), from sims/M2/fourier (burst.csv). The first zeros are at
100 Hz +- 1/t_w, with t_w = 0.03, 0.1 and 0.3 s."""

import os

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

from _m2_09 import HERE

ALT = ("Three rows. On the left, bursts of a tone of 100 hertz with 3, 10 and 30 cycles, 0.03, 0.1 and 0.3 seconds "
       "long. On the right, the spectrum of each burst from 0 to 200 hertz, a peak at 100 hertz with smaller side "
       "lobes. The peak of the shortest burst is the widest, with its first zeros 33 hertz on each side; the peak of "
       "the longest burst is the narrowest, with its first zeros 3.3 hertz on each side.")


@figure("m2-09-bursts", size=(FULL, 3.3), panels=2, ratios=(1, 1.15), share=True, alt=ALT)
def bursts(a, b):
    d = ph.read_table(os.path.join(HERE, "..", "..", "sims", "M2", "fourier", "out", "burst.csv"))
    for i, n in enumerate((3, 10, 30)):
        y0 = 4.4 - i * 2.2
        tw = n / 100
        fa = ph.Frame(a, (0, 0.32), (-1.1, 1.1), box=(0, y0, 4.4, y0 + 1.3))
        a.segment(fa(0, 0), fa(0.32, 0), color="light", width=style.GRID)
        t = np.linspace(0, tw, 40 * n + 1)
        fa.curve((t, np.sin(2 * np.pi * 100 * t)), color="ink", width=0.5 if n == 30 else style.VECTOR)
        a.label(fa(0.32, 1.05), f"{n}\\ \\text{{cycles}}", pos="above left", gap=2)
        if i == 2:
            fa.axes("t", "", "s", "", xticks=[0, 0.1, 0.2, 0.3], yticks=[], grid=False, xat=-1.1)
        fb = ph.Frame(b, (0, 200), (0, 1.1), box=(0, y0, 4.8, y0 + 1.5))
        b.segment(fb(0, 0), fb(200, 0), color="ink", width=style.AXIS)
        s = d[f"burst_{n}_cycles"]
        fb.curve((d["f_Hz"], s), color="accent", width=style.VECTOR)
        z = 1 / tw
        # the first zero is at 1/t_w from the tone
        k = (d["f_Hz"] > 100) & (d["f_Hz"] < 100 + 1.5 * z)
        f0 = d["f_Hz"][k][np.argmin(s[k])]
        assert abs(f0 - 100 - z) <= 0.5
        for sgn in (-1, 1):
            fb.point(100 + sgn * z, 0, color="ink", r=1.4)
        if n < 30:
            b.label(fb(100 + z, 0), {3: "133", 10: "110"}[n], pos="below right", gap=1)
        if i == 2:
            fb.axes("f", "", "Hz", "", xticks=[0, 50, 100, 150, 200], yticks=[], grid=False)
    a.caption = "the bursts"
    b.caption = "their spectra"
