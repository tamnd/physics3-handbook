"""A1, Chapter 7, fig:str-exr-langley (exr:str-langley). The flux of sunlight on a high mountain at four air masses,
on a log scale of flux, with the straight line of F = F0 exp(-tau X) through them, drawn back to zero air mass.

The four readings are made up for the problem from F0 = 1340 W/m^2 and tau = 0.19 per air mass, rounded to whole
watts per square metre: 1067, 1008, 916 and 758 at X = 1.2, 1.5, 2.0 and 3.0. The program checks that a fit of
ln F against X gives back tau = 0.190 and F0 = 1340 W/m^2.
"""

import math

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

F0, TAU = 1340.0, 0.19
XS = [1.2, 1.5, 2.0, 3.0]
FS = [round(F0 * math.exp(-TAU * x)) for x in XS]
assert FS == [1067, 1008, 916, 758], FS
_n = len(XS)
_mx, _my = sum(XS) / _n, sum(math.log(v) for v in FS) / _n
SLOPE = sum((x - _mx) * (math.log(v) - _my) for x, v in zip(XS, FS)) / sum((x - _mx) ** 2 for x in XS)
FIT0 = math.exp(_my - SLOPE * _mx)
assert abs(-SLOPE - 0.190) < 0.001 and abs(FIT0 - 1340) < 1.5, (SLOPE, FIT0)

XR, YR = (0.0, 3.2), (math.log10(700.0), math.log10(1500.0))
TICKS = [700, 800, 900, 1000, 1200, 1400]

ALT = ("A plot of the flux of sunlight, on a log scale from 700 to 1500 watts per square metre, against the air mass "
       "from 0 to 3.2. Four points fall on a straight line: 1067 at air mass 1.2, 1008 at 1.5, 916 at 2.0 and 758 "
       "at 3.0. A dashed line through them goes back to air mass zero, where it meets the flux axis near 1340.")


@figure("a1-07-exr-langley", size=(WIDE, 2.3), aspect="auto", alt=ALT)
def langley(c):
    f = ph.Frame(c, XR, YR, box=(0, 0, 5.0, 2.8))
    f.axes(r"\text{air mass}\ X", r"F\ (\mathrm{W/m^2})", xticks=[0, 1, 2, 3],
           yticks=[math.log10(v) for v in TICKS], yticklabels=[str(v) for v in TICKS], grid=True)
    f.curve(lambda x: math.log10(FIT0 * math.exp(SLOPE * x)), 0.0, 3.2, color="ink", dash="dashed",
            width=style.VECTOR)
    for x, v in zip(XS, FS):
        f.point(x, math.log10(v), color="accent", r=2.2)
