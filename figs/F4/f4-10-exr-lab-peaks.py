"""F4, Chapter 10, fig:bsl-exr-lab-peaks. The peaks of exr:bsl-lab-peaks for the three strikes.

Each peak is a vertical line at its frequency, from 100 to 360 Hz, of height 1, or 0.35 for the weak peak at 271 Hz
after the strike at H. (a) At C: 112, 271. (b) At H: 112, 189, 253, 271 (weak), 314, 345. (c) At H with a fingertip
at C: 189, 253, 314, 345. Each panel has an x axis alone (xaxis() of _f4_10b).
"""

from _f4_10b import xaxis

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

PEAKS = {"C": [(112, 1), (271, 1)],
         "H": [(112, 1), (189, 1), (253, 1), (271, 0.35), (314, 1), (345, 1)],
         "HF": [(189, 1), (253, 1), (314, 1), (345, 1)]}

ALT = ("Three panels of vertical lines along a frequency axis from 100 to 360 hertz. (a) Two lines, at 112 and 271. "
       "(b) Six lines, at 112, 189, 253, 271, 314 and 345, the one at 271 short. (c) Four lines, at 189, 253, 314 "
       "and 345; the lines at 112 and 271 are gone.")


def chart(c, peaks):
    f = ph.Frame(c, (100, 360), (0, 1.3), box=(0, 0, 1.2, 1.0))
    xaxis(c, f, 100, 360, [100, 200, 300], "f", "Hz", over=0.12)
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
