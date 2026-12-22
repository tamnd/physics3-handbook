"""F3, Chapter 11, fig:eig-misc-starts. The same peaks after three different taps (simulated readings of @lab:eig-tower).

The readings come from _f3_11 (seed 2032): the amplitude spectrum of the 4 s record of the top floor after the tap on
floor 1, on floor 2 and on floor 3 (series colours 1, 2 and 3), on a log scale from 1e-4 to 3 mm. The dashed lines
are the measured means of the text, 4.422, 12.374 and 17.824 Hz. Asserted: every peak of the top floor lies within
0.06 Hz of its mean; the peak of mode 1 after the tap on floor 3 is 2.2 times that after the tap on floor 1, and the
peak of mode 3 about half of it (0.52).
"""

import numpy as np
from _f3_11 import BANDS, LAB, peak

from phb.figlib import figure, style
from phb.figlib import physics as ph

SPECS = [tp["specs"][2] for tp in LAB["taps"]]
PKS = np.array([[peak(fr, amp, lo, hi) for lo, hi in BANDS] for fr, amp in SPECS])
FMEAN = LAB["fmean"]
assert np.all(np.abs(PKS[:, :, 0] - FMEAN) < 0.06)
assert round(PKS[2, 0, 1] / PKS[0, 0, 1], 1) == 2.2 and round(PKS[2, 2, 1] / PKS[0, 2, 1], 2) == 0.52
COLS = ["series1", "series2", "series3"]

ALT = ("Simulated readings. Three spectra of the top floor, in three colours, after a tap on floor 1, on floor 2 "
       "and on floor 3: the size in millimetres on a log scale from 0.0001 to 1 against the frequency from 0 to 24 "
       "hertz. All three have their peaks on the same three dashed lines, at 4.42, 12.37 and 17.82 hertz; the "
       "heights differ, the first peak from about 0.8 to 1.7 millimetres and the third from about 0.02 to 0.03.")


def lg(v):
    return np.log10(np.maximum(v, 1e-4))


@figure("f3-11-misc-starts", size=(4.2, 2.4), alt=ALT)
def misc_starts(a):
    g = ph.Frame(a, (0, 24), (-4, 0.6), box=(0, 0, 3.4, 2.1))
    g.axes("f", "", "Hz", "", xticks=[0, 5, 10, 15, 20], yticks=[-4, -3, -2, -1, 0],
           yticklabels=["$10^{-4}$", "", "$10^{-2}$", "", "1"], grid=False, over=0.15)
    a.text(g(0, 0.6) + (0, 0.15), "size (mm)", pos="right", gap=4)
    for f0 in FMEAN:
        a.path([g(f0, -4), g(f0, 0.6)], color="muted", width=style.CONSTR, dash="dashed")
    for i, ((fr, amp), col) in enumerate(zip(SPECS, COLS)):
        sel = fr <= 24
        g.curve((fr[sel], lg(amp[sel])), color=col, width=style.CTRL)
        a.text(g(19.5, 0.3 - 0.45 * i), f"tap on floor {i + 1}", pos="right", color=col, size="footnotesize")
