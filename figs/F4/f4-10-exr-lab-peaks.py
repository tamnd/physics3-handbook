"""F4, Chapter 10, fig:bsl-exr-lab-peaks. The peaks of exr:bsl-lab-peaks for the three strikes.

The peaks are invented readings for a frame drum 40 cm across with a skin of 0.50 kg/m^2, loaded by the air (the
row "frame drum, estimated" of f4-10-lab-ratios). Each peak is a vertical line at its frequency, from 100 to 380 Hz,
of height 1, or 0.35 for the weak peak at 281 Hz after the strike at H. (a) At C: 112, 281. (b) At H: 112, 189, 260,
281 (weak), 328, 363. (c) At H with a fingertip at C: 189, 260, 328, 363. Each panel has an x axis alone (xaxis() of _f4_10b).
"""

from _f4_10b import xaxis

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

PEAKS = {"C": [(112, 1), (281, 1)],
         "H": [(112, 1), (189, 1), (260, 1), (281, 0.35), (328, 1), (363, 1)],
         "HF": [(189, 1), (260, 1), (328, 1), (363, 1)]}

ALT = ("Three panels of vertical lines along a frequency axis from 100 to 380 hertz. (a) Two lines, at 112 and 281. "
       "(b) Six lines, at 112, 189, 260, 281, 328 and 363, the one at 281 short. (c) Four lines, at 189, 260, 328 "
       "and 363; the lines at 112 and 281 are gone.")


def chart(c, peaks):
    f = ph.Frame(c, (100, 380), (0, 1.3), box=(0, 0, 1.2, 1.0))
    xaxis(c, f, 100, 380, [100, 200, 300], "f", "Hz", over=0.12)
    for x, h in peaks:
        c.path([f(x, 0), f(x, h)], color="accent", width=style.CURVE)
    return f


@figure("f4-10-exr-lab-peaks", size=(FULL, 1.4), panels=3, share=False, alt=ALT)
def exr_lab_peaks(a, b, d):
    chart(a, PEAKS["C"])
    a.caption = "at C"
    chart(b, PEAKS["H"])
    b.caption = "at H"
    chart(d, PEAKS["HF"])
    d.caption = "at H, finger at C"
