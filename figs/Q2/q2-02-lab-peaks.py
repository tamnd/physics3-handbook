"""Q2, Chapter 2, fig:sst-lab-peaks. The level at the microphone against the frequency, simulated with the model of
_q2_02b.py: one pipe of 300 mm, and two pipes joined by a hole of 6.4, 8.4 and 10.5 mm, each curve 25 dB below the one
above it. The peaks are those of tbl:sst-lab (asserted to 2 Hz).
"""

import math
import sys

from phb.figlib import FULL, figure
from phb.figlib import physics as ph

sys.path.insert(0, "figs/Q2")
from _q2_02b import peaks, sound  # noqa: E402

HOLES = (0.0, 0.0064, 0.0084, 0.0105)
for d, want in zip(HOLES, ((572,), (572, 698), (571, 732), (572, 760))):
    assert len(peaks(d)) == len(want) and all(abs(p - w) <= 2 for p, w in zip(peaks(d), want))
FS = [500 + i / 2 for i in range(601)]
ALT = ("Four curves above each other against the frequency from 500 to 800 hertz. The top curve, of one pipe, "
       "has one peak at 572 hertz. Each of the other three has two peaks. The left one stays at 572 hertz. The "
       "right one lies at 698 hertz for the hole of 6.4 millimetres, at 732 for 8.4 and at 760 for 10.5.")


@figure("q2-02-lab-peaks", size=(FULL, 2.9), alt=ALT)
def lab_peaks(c):
    g = ph.Frame(c, (500, 800), (-82, 42), box=(0, 0, 9.0, 5.2))
    g.axes("f", "", "Hz", "", xticks=[500, 550, 600, 650, 700, 750, 800], yticks=[-80, -60, -40, -20, 0, 20, 40],
           yticklabels=[""] * 7, over=(0.2, 0.1))
    c.text(g(500, 42), "level, one mark is 20 dB", pos="above right", size="footnotesize", gap=5)
    for k, d in enumerate(HOLES):
        ys = [20 * math.log10(sound(f, d)) - 25 * k for f in FS]
        g.curve((FS, ys), color="accent" if d else "ink")
        name = rf"{1000 * d:.1f}\,\mathrm{{mm}}" if d else r"0"
        if d:
            c.label(g(800, ys[-1]), name, pos="right", size="footnotesize", gap=5)
        else:
            c.text(g(800, ys[-1]), "one pipe", pos="right", size="footnotesize", gap=5)
