"""M2, Chapter 9, fig:fou-tide-zoom. The Hann spectrum of the Boston record (744 h) from 1.75 to 2.15 cycles per day,
in dB below the M2 peak (accent), and the Hann spectrum that M2 by itself would give, a cosine of the same amplitude at its
own frequency over the same hours (dashed). Ticks mark N2, M2 and S2. At S2 the record is 18.2 dB below the M2 peak,
where M2 by itself gives 37 dB below: the shoulder is the S2 line. At N2 the record is 6.8 dB below the peak, close to
the 7.8 dB of M2 by itself: N2 makes no peak and no clear shoulder."""

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

from _m2_09 import FREQ, amplitude, tide

ALT = ("The spectrum of the tide record from 1.75 to 2.15 cycles per day, in decibels below the M2 peak, as a solid "
       "curve, and dashed, the spectrum that the M2 tide by itself would give; a legend in the upper left names them. The "
       "two curves agree near the top of the M2 peak, and near N2, at 1.90 cycles per day, they are close. On the right "
       "side, near 2 cycles per day where S2 sits, the record stays well above the dashed curve: a shoulder on the M2 "
       "peak, with a dot on each curve at S2. Farther from M2 the record lies above the dashed curve, since it holds "
       "other small lines and noise.")


@figure("m2-09-tide-zoom", size=(FULL, 2.6), alt=ALT)
def tide_zoom(c):
    hours, h = tide()
    x = h - h.mean()
    f = np.linspace(1.75, 2.15, 801)
    rec = amplitude(x, 1 / 24, f)
    peak = rec.max()
    assert abs(peak - 1.335) < 0.005 and abs(f[np.argmax(rec)] - 1.932) < 0.002
    m2only = amplitude(peak * np.cos(2 * np.pi * FREQ["M2"] * hours / 24), 1 / 24, f)

    def db(v):
        return np.maximum(20 * np.log10(np.maximum(v / peak, 1e-6)), -50)

    at = {k: (db(amplitude(x, 1 / 24, FREQ[k]))[0],
              db(amplitude(peak * np.cos(2 * np.pi * FREQ["M2"] * hours / 24), 1 / 24, FREQ[k]))[0])
          for k in ("N2", "S2")}
    assert abs(at["S2"][0] + 18.2) < 0.15 and abs(at["N2"][0] + 6.8) < 0.15, at
    fr = ph.Frame(c, (1.75, 2.15), (-50, 3), box=(0, 0, 11, 3.7))
    fr.axes("f", "\\text{level}", "\\text{cycles/day}", "dB", xticks=[1.8, 1.9, 2.0, 2.1],
            yticks=[-50, -40, -30, -20, -10, 0], grid=True)
    fr.curve((f, db(m2only)), color="ink", width=style.VECTOR, dash="dashed")
    fr.curve((f, db(rec)), color="accent", width=style.CURVE)
    for k in ("N2", "M2", "S2"):
        c.tick(fr(FREQ[k], -50), (0, 1), length=6, color="ink")
        c.label(fr(FREQ[k], -50), f"\\mathrm{{{k[0]}}}_{k[1]}", pos="above right", gap=3)
    fr.point(FREQ["S2"], at["S2"][0], color="accent", r=2)
    fr.point(FREQ["S2"], at["S2"][1], color="ink", hollow=True, r=2)
    # a small legend in the empty upper left corner
    for y, col, width, dash, text in ((-5, "accent", style.CURVE, "solid", "\\text{record}"),
                                      (-12, "ink", style.VECTOR, "dashed", "\\mathrm{M}_2\\ \\text{only}")):
        c.segment(fr(1.76, y), fr(1.785, y), color=col, width=width, dash=dash)
        c.label(fr(1.785, y), text, pos="right", color=col, gap=3)
