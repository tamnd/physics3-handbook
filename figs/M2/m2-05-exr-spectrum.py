"""M2, Chapter 5, fig:chn-exr-spectrum (exr:chn-spectrum). The six measured frequencies 4.6, 8.9, 12.7, 16.2, 18.4
and 20.1 Hz against the mode number, with error bars of +-0.2 Hz. No fit is drawn: finding it is the exercise."""

from phb.figlib import FULL, figure
from phb.figlib import physics as ph

ALT = ("A graph of the frequency in hertz, from 0 to 25, against the mode number from 1 to 6. Six points with short "
       "error bars: 4.6, 8.9, 12.7, 16.2, 18.4 and 20.1 hertz. They rise in nearly equal steps at first, and the "
       "steps get smaller toward mode 6.")

F = [4.6, 8.9, 12.7, 16.2, 18.4, 20.1]


@figure("m2-05-exr-spectrum", size=(FULL * 0.75, 2.4), alt=ALT)
def exr_spectrum(c):
    f = ph.Frame(c, (0, 6.6), (0, 24), box=(0, 0, 3.2, 2.1))
    f.axes("n", "f", "", "Hz", xticks=[0, 1, 2, 3, 4, 5, 6], yticks=[0, 5, 10, 15, 20], grid=True)
    f.errorbars(list(range(1, 7)), F, yerr=0.2, r=1.1, cap=5.0)
