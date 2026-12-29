"""E2, Chapter 7, fig:nse-welch. A simulated white noise of 4 k_B T R for 10 kohm at 293.15 K, 1.62e-16 V^2/Hz, at
48 000 samples each second (_e2_07.white, seed 21, scaled to the rms value of that density over the full band of
24 kHz), and its spectral density by Welch's method (_e2_07.welch) in segments of 0.1 s, bins of 10 Hz, shown from
0 to 5 kHz. (a) One segment, (b) the mean of 20 segments, (c) the mean of 400 segments. The relative scatter of the
bins from 10 Hz to 20 kHz is about 1, 0.22 and 0.05 (checked below); the dashed line is the true density.
"""

import math

import numpy as np
from _e2_07 import FS, johnson, welch, white

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

SEG = FS // 10
S0 = johnson(1e4)
X = white(400 * SEG, 21, rms=math.sqrt(S0 * FS / 2))
EST = {m: welch(X[:m * SEG], SEG) for m in (1, 20, 400)}
SCAT = {}
for m_, (f_, s_) in EST.items():
    keep = f_ <= 20000
    SCAT[m_] = float(np.std(s_[keep]) / S0)
assert abs(SCAT[1] - 1.0) < 0.06 and abs(SCAT[20] - 0.224) < 0.015 and abs(SCAT[400] - 0.05) < 0.004
assert abs(S0 - 1.62e-16) < 0.005e-16
PEAK = {m_: float(s_[f_ <= 5000].max()) / 1e-16 for m_, (f_, s_) in EST.items()}
TOP1 = math.ceil(PEAK[1] + 0.3)
TOP20 = math.ceil(PEAK[20] + 0.1)
assert 6 <= TOP1 <= 14 and 3 <= TOP20 <= 4 and PEAK[400] < PEAK[20]

ALT = ("Three graphs, one above the other, of the spectral density of the same white noise against the frequency "
       "from 0 to 5 kilohertz, in units of 10 to the minus 16 volts squared per hertz. A dashed line marks the true "
       "value, 1.62. In the first, from one segment, the points scatter wildly, from near zero to several times the "
       "true value. In the second, the mean of 20 segments, they scatter by about a fifth. In the third, the mean "
       "of 400 segments, they lie close to the dashed line.")


@figure("e2-07-welch", size=(FULL, 2.9), alt=ALT)
def welch_fig(c):
    names = {1: "(a) 1 segment", 20: "(b) 20 segments", 400: "(c) 400 segments"}
    tops = {1: TOP1, 20: TOP20, 400: TOP20}
    for k, m in enumerate((1, 20, 400)):
        y0 = 2 * 1.05 - k * 1.05
        f_, s_ = EST[m]
        keep = f_ <= 5000
        top = tops[m]
        fr = ph.Frame(c, (0, 5), (0, top), box=(0, y0, 3.8, y0 + 0.8))
        last = k == 2
        fr.axes("f" if last else "", r"S_V" if k == 0 else "", "kHz" if last else "",
                r"10^{-16}\ V^2/Hz" if k == 0 else "", xticks=[0, 1, 2, 3, 4, 5],
                xticklabels=None if last else ["", "", "", "", "", ""], yticks=[0, top], grid=False)
        fr.curve((list(f_[keep] / 1000), list(s_[keep] / 1e-16)), color="accent", width=0.5)
        c.path([fr(0, S0 / 1e-16), fr(5, S0 / 1e-16)], color="ink", dash="dashed", width=style.VECTOR)
        c.text(fr(5, top) + (0.12, 0), names[m], pos="right", size="footnotesize")
