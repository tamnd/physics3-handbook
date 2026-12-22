"""F3, Chapter 14, fig:fsr-misc-pitch. The wave that phone A plays and the wave that phone B hears.

(a) The square wave of 200 Hz, two periods of 5 ms. (b) The same wave at the microphone, through the chain of
_f3_14_lab: the fundamental is weak, so the wave is a sharp spike at each jump with a ringing after it, and it no
longer looks like a square wave, yet it still repeats every 5 ms (asserted: the samples one period apart agree, since 48000/200 = 240 samples).
"""

import numpy as np
from _f3_14_lab import F0, FS, received

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

T, Y = received("square", F0)
PER = int(round(FS / F0))
assert PER == 240 and np.allclose(Y[PER:3 * PER], Y[:2 * PER], atol=1e-9)
MS = T[:2 * PER + 1] * 1000
SQ = np.where((MS % 5.0) < 2.5, 1.0, -1.0)
REC = Y[:2 * PER + 1] / np.abs(Y).max()

ALT = ("Two graphs against the time from 0 to 10 milliseconds. (a) The square wave that phone A plays: plus 1 for "
       "2.5 milliseconds, then minus 1, twice. (b) The wave at the microphone of phone B, scaled to a peak of 1: a "
       "sharp spike up or down at each jump of the square wave, followed by a small ringing that dies out, and "
       "nothing like a square; but the pattern repeats every 5 milliseconds, as a dashed line marks.")


def panel(c, y, cap, sharp):
    f = ph.Frame(c, (0, 10.5), (-1.3, 1.3), box=(0, 0, 2.3, 1.5))
    f.axes("", "", xticks=(0, 5, 10), yticks=(-1, 0, 1), xat=-1.3)
    c.label(f(10.5, -1.3) + (0.2, 0), r"t\;(\mathrm{ms})", pos="right", gap=2)
    if sharp:
        pts = [(0, 1)]
        for x in (2.5, 5.0, 7.5):
            pts += [(x, pts[-1][1]), (x, -pts[-1][1])]
        pts.append((10, pts[-1][1]))
        c.path([f(x, v) for x, v in pts], color="accent", width=style.CURVE)
    else:
        f.curve((MS, y), color="accent")
    c.path([f(5, -1.25), f(5, 1.25)], color="muted", width=style.CONSTR, dash="dashed")
    c.caption = cap


@figure("f3-14-misc-pitch", size=(FULL, 2.0), panels=2, share=False, alt=ALT)
def misc_pitch(a, b):
    panel(a, SQ, "played by phone A", True)
    panel(b, REC, "heard by phone B", False)
