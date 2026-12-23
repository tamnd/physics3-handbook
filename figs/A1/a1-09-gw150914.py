"""A1, Chapter 9, fig:die-gw150914. The first gravitational wave seen, GW150914, on 14 September 2015, as recorded by
the two LIGO detectors at Hanford (H1) and Livingston (L1): the files of Fig. 1 of abbott2016 from the Gravitational
Wave Open Science Center (abbott2021), in data/A1/gw150914 (every 4th sample, CC BY 4.0).

Each panel shows the strain h, in units of 1e-21, against the time after 09:50:45 UTC, from 0.25 to 0.46 s: the data
of the detector after the band-pass filter of 35 to 350 Hz and the band-reject filters of the paper, and over it the
numerical relativity waveform of the paper, filtered in the same way. The two panels share the time axis and are not
shifted: the signal reached L1 first and H1 6.9 ms later. The program checks that the largest |h| of each data
series and of each waveform lies between 0.9e-21 and 1.3e-21, after 0.39 s.
"""

import os

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

from _a1_09 import DATA, legend, rows

HERE = os.path.join(DATA, "gw150914", "extract")
OBS = rows(os.path.join(HERE, "gw150914-observed.csv"))
WAVE = rows(os.path.join(HERE, "gw150914-waveform.csv"))
T = np.array([r["t_s"] for r in OBS])
SERIES = {
    "H1": (T, np.array([r["h1_strain_e21"] for r in OBS]),
           np.array([r["t_h1_s"] for r in WAVE]), np.array([r["h1_strain_e21"] for r in WAVE])),
    "L1": (T, np.array([r["l1_strain_e21"] for r in OBS]),
           np.array([r["t_l1_s"] for r in WAVE]), np.array([r["l1_strain_e21"] for r in WAVE])),
}
for t, h, tw, hw in SERIES.values():
    for tt, hh in ((t, h), (tw, hw)):
        k = int(np.argmax(np.abs(hh)))
        assert 0.9 < abs(hh[k]) < 1.3 and tt[k] > 0.39
        assert abs(hh).max() < 1.5 and tt.min() >= 0.25 and tt.max() < 0.46

ALT = ("Two graphs, one above the other, of the strain of gravitational waves in units of ten to the minus 21 "
       "against time from 0.25 to 0.46 seconds. Top, Hanford; bottom, Livingston. In each, the measured strain, a "
       "thin blue line, wobbles by less than half a unit until about 0.35 seconds, then swings faster and wider up "
       "to about one unit near 0.41 to 0.42 seconds, and dies away within a few hundredths of a second. A thicker "
       "orange line, the waveform computed for two merging black holes, follows the swings.")

PANELS = [("H1", "Hanford, Washington (H1)", (0, 3.4, 8.6, 6.0)), ("L1", "Livingston, Louisiana (L1)", (0, 0, 8.6, 2.6))]
XT = [0.25, 0.30, 0.35, 0.40, 0.45]


@figure("a1-09-gw150914", size=(FULL, 3.4), aspect="auto", alt=ALT)
def gw150914(c):
    for key, name, box in PANELS:
        f = ph.Frame(c, (0.25, 0.46), (-1.4, 1.9), box=box)
        bottom = key == "L1"
        f.axes("t" if bottom else "", "h", r"\mathrm{s}" if bottom else "", r"10^{-21}", xticks=XT,
               yticks=[-1, 0, 1], xticklabels=None if bottom else [""] * len(XT), grid=False)
        c.path([f(0.25, 0), f(0.46, 0)], color="light", width=style.CONSTR)
        t, h, tw, hw = SERIES[key]
        f.curve((t, h), color="series1", width=style.CTRL)
        f.curve((tw, hw), color="series2", width=style.CURVE)
        c.text(f(0.256, -1.4), name, pos="above right", gap=1)
        if not bottom:
            x, y = f(0.256, 1.72)
            legend(c, (x, y), [("measured", "series1", "solid", style.CTRL),
                               ("computed for two merging black holes", "series2", "solid", style.CURVE)],
                   step=0.4, length=0.5)
