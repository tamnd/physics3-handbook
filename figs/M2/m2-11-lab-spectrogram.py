"""M2, Chapter 11, fig:wsp-lab-spectrogram. The spectrogram that the recording phone would show for run 2 of the
simulated readings of lab:wsp-doppler-swing: computed from a simulated sound, not recorded. The sound is the tone
of 4000.6 Hz with the delay of each part from the phone on the circle to the recording phone, an amplitude that
falls as 1/distance and a small noise (_m2_11f.signal). Windows of 2048 samples at 16 kHz (128 ms) with a Hann
window, one column each 40 ms; the shades are steps of 6 dB below the loudest cell, down to -30 dB."""

import numpy as np

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

from _m2_11f import F_TRUE, RUN, T_SHOW, f_heard_max, f_heard_min, spectrogram

ALT = ("Simulated readings, not a measurement: a spectrogram, time from 0 to 4.4 seconds across, frequency from 3860 "
       "to 4140 hertz up. A dark band waves up and down like a wave of period 1.46 seconds, between about 3930 and "
       "4074 hertz, about the steady tone of 4000.6 hertz. The band is a little darker where the phone is nearest "
       "to the recording phone.")

F_LO, F_HI = 3860.0, 4140.0
LEVELS = (-6, -12, -18, -24, -30)


@figure("m2-11-lab-spectrogram", size=(FULL, 2.4), alt=ALT)
def spec(c):
    f = ph.Frame(c, (0, T_SHOW), (F_LO, F_HI), box=(0, 0, 8.0, 3.2))
    times, freqs, db = spectrogram()
    sel = (freqs > F_LO) & (freqs < F_HI)
    fr, dbs = freqs[sel], db[:, sel]
    df, dt = fr[1] - fr[0], times[1] - times[0]
    for i, t0 in enumerate(times):
        lev = np.full(fr.size, -1)
        for k, L in enumerate(LEVELS):
            lev[(lev < 0) & (dbs[i] >= L)] = k
        j = 0
        while j < fr.size:
            k = lev[j]
            j1 = j
            while j1 + 1 < fr.size and lev[j1 + 1] == k:
                j1 += 1
            if k >= 0:
                y0, y1 = fr[j] - df / 2, fr[j1] + df / 2
                x0, x1 = max(0.0, t0 - dt / 2), min(T_SHOW, t0 + dt / 2)
                c.polygon([f(x0, y0), f(x1, y0), f(x1, y1), f(x0, y1)], fill=tint("ink", 0.12 + 0.17 * k), color=None,
                          layer=0)
            j = j1 + 1
    f.axes("t", "f", "s", "Hz", xticks=[0, 1, 2, 3, 4], yticks=[3880, 3920, 3960, 4000, 4040, 4080, 4120],
           grid=False)
    for y, lab in ((f_heard_max(RUN["u_true"]), "f'_\\mathrm{max}"), (f_heard_min(RUN["u_true"]), "f'_\\mathrm{min}"),
                   (F_TRUE, "f")):
        c.path([f(0, y), f(T_SHOW, y)], color="accent", width=style.CONSTR, dash="dashed")
        c.label(f(T_SHOW, y), lab, pos="right", gap=4)
    assert abs(f_heard_max(RUN["u_true"]) - 4073.6) < 0.05 and abs(f_heard_min(RUN["u_true"]) - 3930.2) < 0.05
