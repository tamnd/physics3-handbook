"""F6, Chapter 3, fig:nlf-opening. The 35 transmittances of Eckerle4 and two fits of the same model to them.

The points are those of data/F6/nist-strd-nonlinear/extract/eckerle4.csv: the transmittance of a circular interference
filter against the wavelength (NIST StRD; no units in the file, the range is that of wavelengths in nanometres). The
solid curve is the Gaussian line (b1/b2) exp(-((x - b3)/b2)^2 / 2) at the certified values, which the fit by
Levenberg-Marquardt finds from the second starting point of NIST. The dashed curve is where the same program stands
after 1000 steps from the first starting point: a line 5265 nm wide, almost flat at the mean transmittance.
"""
import numpy as np

from _f6_03 import CERT, EX, EY, chi2, eckerle, lm

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

PATH, _, OK = lm(eckerle, EX, EY, 1.0, CERT["start1"])
FAR = PATH[-1]
assert not OK and len(PATH) == 1001 and round(chi2(eckerle, EX, EY, 1.0, FAR), 4) == 0.4982
assert round(float(np.mean(EY)), 4) == 0.0758 and round(float(FAR[1])) == 5265

ALT = ("A graph of transmittance, from 0 to 0.4, against wavelength, from 400 to 500 nm. The 35 points lie near zero "
       "at both ends and rise in a narrow peak to 0.37 near 451.5 nm. A solid curve, a bell-shaped peak, passes "
       "through the points. A dashed curve runs almost flat at about 0.08 across the whole range and misses the "
       "peak and the wings.")


@figure("f6-03-opening", size=(FULL, 2.3), aspect="auto", alt=ALT)
def opening(c):
    f = ph.Frame(c, (400, 500), (0, 0.4), box=(0, 0, 5.0, 1.9))
    f.axes("\\text{wavelength}", "\\text{transmittance}", "nm", "", xticks=[400, 425, 450, 475, 500],
           yticks=[0, 0.1, 0.2, 0.3, 0.4], grid=False, over=0.1)
    f.curve(lambda x: eckerle(x, CERT["b"]), 400, 500, color="accent", n=400)
    f.curve(lambda x: eckerle(x, FAR), 400, 500, color="ink", width=style.VECTOR, dash="dashed")
    for x, y in zip(EX, EY):
        f.point(x, y, r=1.5, color="ink")
