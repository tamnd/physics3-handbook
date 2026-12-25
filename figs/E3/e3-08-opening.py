"""E3, Chapter 8, the opening figure (fig:coh-opening). The irradiance at the centre of a Michelson interferometer
against the move d of one mirror, from -20 to +20 um (equal paths at d = 0, path difference 2 d), over its largest
value.

(a) A laser pointer, 650 nm, with a coherence length of about 0.8 mm. The largest path difference here is 40 um,
1/20 of the coherence length, so the fringes keep their full contrast and I/I_max = (1 + cos(4 pi d / lambda)) / 2.
There are 4 x 20 um / 650 nm = 123 fringes over the range (asserted), drawn as one thin line that reads as a band.

(b) A white LED, the spectrum of _e3_08 (a blue peak at 450 nm, 20 nm FWHM, 0.35 of the power, and the phosphor at
560 nm, 120 nm FWHM, 0.65 of the power, Gaussians in wavelength): I(d) = sum over lambda of
s(lambda) (1 + cos(4 pi d / lambda)) / 2, computed on a grid of 0.5 nm (led_irr). A few fringes near d = 0 (the
first dark one falls to below 0.15, asserted), the small fringes of the narrow blue peak out to about 5 um, then a
flat grey at 1/2: |I - 1/2| < 0.01 for |d| > 8 um (asserted).
"""

import math

import numpy as np

from _e3_07 import W
from _e3_08 import led_irr
from phb.figlib import figure, style
from phb.figlib import physics as ph

LAM = 650.0                 # nm
LC = 800.0                  # um, the coherence length of the laser pointer
DM = 20.0                   # um
assert round(4 * DM * 1000 / LAM) == 123 and 2 * DM / LC == 0.05

DS = np.linspace(-DM, DM, 4801)
LASER = 0.5 * (1 + np.cos(4 * math.pi * DS * 1000 / LAM))
LED = led_irr(DS)
LED = LED / LED.max()
assert LED.min() < 0.15 and np.all(np.abs(LED[np.abs(DS) > 8] - 0.5) < 0.01)

ALT = ("Two graphs, one above the other, of the irradiance at the centre of a Michelson interferometer over its "
       "largest value, from 0 to 1, against the move d of one mirror from minus 20 to 20 micrometres. (a) With a "
       "laser pointer the fringes are so close that they fill a solid band from 0 to 1 over the whole range: the "
       "contrast stays full. (b) With a white LED there are a few bright and dark fringes near d = 0, the central "
       "one reaching 1, small ripples out to about 5 micrometres, and then a flat line at one half on both sides.")


@figure("e3-08-opening", size=(W(1.0), 2.9), panels=2, cols=1, share=True, alt=ALT)
def opening(a, b):
    for c, ys, w in ((a, LASER, style.CTRL), (b, LED, style.VECTOR)):
        f = ph.Frame(c, (-DM, DM), (0, 1), box=(0, 0, 6.4, 1.25))
        f.axes(r"d\;(\mu\mathrm{m})", r"I/I_\mathrm{max}", xticks=[-20, -10, 0, 10, 20], yticks=[0, 0.5, 1],
               grid=False, yat=-DM)
        f.curve((DS, ys), color="accent", width=w)
    a.caption = "laser pointer"
    b.caption = "white LED"
