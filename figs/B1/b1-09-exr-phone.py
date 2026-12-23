"""B1, Chapter 9, fig:mus-exr-phone, exr:mus-phone. A simulated spectrum, not a measurement: the note D3 on a
clarinet as a phone app might show it, with the level in dB against the strongest peak. Peaks at k x 147 Hz for k =
1 to 8, gaussian in amplitude with sigma = 6 Hz; the odd harmonics at 0, -5, -11 and -17 dB, the even ones at -34,
-37, -40 and -43 dB, over a floor near -62 dB with a small random ripple (seed 9)."""

import math
import random

from phb.figlib import figure
from phb.figlib import physics as ph

ALT = ("A graph of the level in decibels, from minus 70 to 0, against the frequency in hertz, from 0 to 1300. A "
       "noisy floor near minus 62 dB carries eight narrow peaks, evenly spaced from about 147 to 1176 hertz. The "
       "first, third, fifth and seventh peaks are tall, falling from 0 to about minus 17 dB. The second, fourth, "
       "sixth and eighth are short, near minus 34 to minus 43 dB.")

F1 = 147.0
LEV = [0, -34, -5, -37, -11, -40, -17, -43]
SIG = 6.0
rng = random.Random(9)
FS = [2.0 * k for k in range(651)]
RIP = [rng.gauss(0, 1) for _ in FS]


def level(f, rip):
    a = sum(10 ** (lv / 20) * math.exp(-((f - k * F1) ** 2) / (2 * SIG ** 2)) for k, lv in enumerate(LEV, start=1))
    return 20 * math.log10(a + 10 ** ((-62 + 1.5 * rip) / 20))


PTS = [(f, level(f, r)) for f, r in zip(FS, RIP)]
PEAKS = [max(PTS[int(k * F1 / 2) - 3:int(k * F1 / 2) + 4], key=lambda p: p[1]) for k in range(1, 9)]
assert all(abs(p[0] - k * F1) <= 2 for k, p in zip(range(1, 9), PEAKS))
assert max(p[1] for p in PTS) < 0.5 and min(p[1] for p in PTS) > -70
assert all(PEAKS[k][1] > PEAKS[k + 1][1] + 15 for k in (0, 2, 4))


@figure("b1-09-exr-phone", size=(4.4, 2.5), aspect="auto", alt=ALT)
def exr_phone(c):
    ph.plot_frame(c, 0, 1300, -70, 4, x="f", xunit="Hz", y=r"\text{level}", yunit="dB",
                  xticks=[0, 200, 400, 600, 800, 1000, 1200], yticks=[-70, -60, -50, -40, -30, -20, -10, 0], grid=True)
    c.polyline(PTS, color="accent", width=0.8)
