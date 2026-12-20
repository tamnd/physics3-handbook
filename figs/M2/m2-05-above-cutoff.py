"""M2, Chapter 5, fig:chn-above-cutoff. The steady amplitude of the blocks of a long chain whose end is driven with
the amplitude 1, from the program `chain` (drive.csv), on a log scale. At omega_0 and 1.8 omega_0 every block swings
with the amplitude 1. At 2.5 omega_0 the amplitude is 0.25^j (cosh(qa) = omega^2/(2 omega_0^2) - 1 = 2.125 gives
e^{-qa} = 0.25); the line is that formula. The program's numbers follow it down to about 1e-5, its floor, which is
felt from block 8 on (2.0e-5 against 1.5e-5), so the 2.5 omega_0 points are drawn for blocks 1 to 7 and the line
to block 8."""

import math

import numpy as np

from _m2_05 import S1, S2, S3, table
from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("A graph of the amplitude on a logarithmic scale, from 10 to the minus 5 to 1, against the block number from "
       "1 to 12. At omega 0 and at 1.8 omega 0 the points lie on a horizontal row at 1 for all twelve blocks. At "
       "2.5 omega 0 the points fall on a straight line, by a factor 4 from each block to the next, from 0.25 at "
       "block 1 to about 6 times 10 to the minus 5 at block 7.")

LO = -5.3


@figure("m2-05-above-cutoff", size=(FULL * 0.8, 2.7), alt=ALT)
def above_cutoff(c):
    d = table("drive.csv")
    f = ph.Frame(c, (0, 12.5), (LO, 0.4), box=(0, 0, 3.4, 2.3))
    f.axes("j", r"\text{amplitude}", xticks=[1, 2, 4, 6, 8, 10, 12], yticks=[0, -1, -2, -3, -4, -5],
           yticklabels=["1", "10^{-1}", "10^{-2}", "10^{-3}", "10^{-4}", "10^{-5}"], grid=False, xat=LO)
    for y in (-1, -2, -3, -4, -5):
        c.path([f(0, y), f(12.5, y)], color="light", width=style.GRID)
    j = np.arange(1, 9)
    f.curve((np.r_[0.0, j], np.r_[0.0, j * math.log10(0.25)]), color=S3, width=style.CTRL)
    for w, col, kw in ((1.0, S1, dict(r=3.0, hollow=True)), (1.8, S2, dict(r=1.6)), (2.5, S3, dict(r=2.2))):
        m = (np.abs(d["omega"] - w) < 1e-9) & (d["bead"] >= 1) & (d["bead"] <= (7 if w == 2.5 else 12))
        for b, amp in zip(d["bead"][m], d["amp"][m]):
            f.point(b, math.log10(amp), color=col, **kw)
    c.point(f(7.2, -1.3), color=S1, r=3.0, hollow=True)
    c.label(f(7.4, -1.3), r"\omega = \omega_0", pos="right")
    c.point(f(7.2, -1.95), color=S2, r=1.6)
    c.label(f(7.4, -1.95), r"\omega = 1.8\,\omega_0", pos="right")
    c.point(f(7.2, -2.6), color=S3, r=2.2)
    c.label(f(7.4, -2.6), r"\omega = 2.5\,\omega_0", pos="right")
