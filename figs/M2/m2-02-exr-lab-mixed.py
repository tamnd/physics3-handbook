"""M2, Chapter 2, fig:dmp-exr-lab-mixed. The decrement of each block of 20 swings of the simulated run in air
(_m2_02_lab, exr:dmp-lab-mixed). Not a measurement.

For the swings 0 to 20, 20 to 40, ..., 80 to 100, the weighted fit of ln A against n gives the decrement Lambda and
its standard error, plotted against the mean amplitude of the block: 0.00570 at 141.5 mm, 0.00544 at 126.7 mm,
0.00464 at 114.4 mm, 0.00494 at 103.4 mm and 0.00405 at 94.5 mm. No line is drawn; the reader fits it.
"""

from _m2_02_lab import BLOCKS

from phb.figlib import FULL, figure
from phb.figlib import physics as ph

LAM = [b[0] * 1000 for b in BLOCKS]
ERR = [b[1] * 1000 for b in BLOCKS]
ABAR = [b[2] for b in BLOCKS]
assert [round(x, 2) for x in LAM] == [5.70, 5.44, 4.64, 4.94, 4.05]
assert [round(x, 1) for x in ABAR] == [141.5, 126.7, 114.4, 103.4, 94.5]

ALT = ("Simulated readings. A graph of the logarithmic decrement times 1000, from 3 to 7, against the mean "
       "amplitude in millimetres, from 80 to 150. Five points with error bars of about 0.2 to 0.3 rise from about "
       "4.0 at 95 millimetres to about 5.7 at 142 millimetres; the middle points scatter about a rising trend.")


@figure("m2-02-exr-lab-mixed", size=(FULL, 2.6), alt=ALT)
def exr_lab_mixed(c):
    f = ph.Frame(c, (80, 150), (3, 7), box=(0, 0, 4.4, 2.4))
    f.axes(r"\bar{A}", r"\Lambda \times 1000", "mm", "", xticks=[80, 90, 100, 110, 120, 130, 140, 150],
           yticks=[3, 4, 5, 6, 7], over=0.2)
    f.errorbars(ABAR, LAM, yerr=ERR, color="accent", r=2.0)
