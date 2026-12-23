"""F4, Chapter 6, fig:pde-exr-daily. The daily wave in the ground at Lincoln in summer (exr:pde-daily-wave).

The hourly soil temperature of data/F4/uscrn-soil (Lincoln 11 SW, Nebraska, 2024) from 1 June to 31 August
(days 152 to 243, 2204 hours), less the mean of each day, at 5, 10 and 20 cm (series1, 2, 3). Dots: the mean for
each hour of the day in local standard time (CST = UTC - 6 h). Curves: the least-squares daily harmonic, with the
swings 2.62, 1.045 and 0.69 K and the peaks at 16.0, 19.0 and 20.6 h (asserted).
"""

import math

import numpy as np
from _f4_06 import T_SOIL, V_SOIL

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

SEL = (T_SOIL >= 152) & (T_SOIL < 244)
DAYS = np.floor(T_SOIL).astype(int)
HOUR = np.floor((T_SOIL[SEL] * 24 - 6) % 24).astype(int)
H = np.linspace(0, 24, 241)
assert int(SEL.sum()) == 2204


def daily(k):
    x = V_SOIL[:, k].copy()
    for d in np.unique(DAYS):
        m = DAYS == d
        x[m] -= x[m].mean()
    x = x[SEL]
    t = T_SOIL[SEL]
    c = np.linalg.lstsq(np.column_stack([np.cos(2 * np.pi * t), np.sin(2 * np.pi * t)]), x, rcond=None)[0]
    amp, peak = math.hypot(*c), ((math.atan2(c[1], c[0]) / (2 * np.pi)) % 1 * 24 - 6) % 24
    return amp, peak, np.array([x[HOUR == j].mean() for j in range(24)])


ROWS = [daily(k) for k in range(3)]
assert [round(ROWS[0][0], 2), round(ROWS[1][0], 3), round(ROWS[2][0], 2)] == [2.62, 1.045, 0.69]
assert [round(r[1], 1) for r in ROWS] == [16.0, 19.0, 20.6]
NAMES = ("5\\,\\mathrm{cm}", "10\\,\\mathrm{cm}", "20\\,\\mathrm{cm}")

ALT = ("The temperature less its daily mean against the hour of the day from 0 to 24, in summer at Lincoln, at three "
       "depths. At 5 centimetres the dots swing from about minus 2.5 to about plus 3 kelvin, with the top in the "
       "afternoon. At 10 centimetres the swing is about 1 kelvin and the top comes near 19 hours; at 20 centimetres "
       "it is about 0.7 kelvin with the top near 21 hours. A smooth wave runs through each set of dots.")


@figure("f4-06-exr-daily", size=(FULL, 2.0), alt=ALT)
def exr_daily(c):
    f = ph.Frame(c, (0, 24), (-3, 3.5), box=(0, 0, 3.8, 1.6))
    f.axes("t", "T - \\bar T", "h", "K", xticks=[0, 6, 12, 18, 24], yticks=[-3, -2, -1, 0, 1, 2, 3], grid=False)
    for k, (amp, peak, hm) in enumerate(ROWS):
        col = f"series{k + 1}"
        f.curve((H, amp * np.cos(2 * np.pi * (H - peak) / 24)), color=col, width=style.VECTOR,
                dash=style.SERIES_DASH[k])
        for j in range(24):
            f.point(j + 0.5, float(hm[j]), r=1.1, color=col)
    for k, (x, y, pos) in enumerate(((10.5, 2.4, "left"), (24.0, 0.9, "right"), (24.0, 0.25, "right"))):
        c.label(f(x, y), NAMES[k], pos=pos, size="small", gap=4, color=f"series{k + 1}")
