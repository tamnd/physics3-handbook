"""A1, Chapter 5, fig:spc-photon-energy. The energy of one photon against its wavelength, E = hc/lambda
(eq:spc-photon-energy), with hc = 1239.84 eV nm from the exact SI values of h, c and e, on linear axes from 100 nm to
1000 nm, with the visible band shaded in colour. Dots mark four lines of the text: Lyman alpha (121.567 nm, in
vacuum), the sodium line D2 (588.995 nm in air), H-alpha (656.279 nm in air) and the strongest mercury line in the
green (546.075 nm in air). For the dots the program uses the wavelength in vacuum, the air value times 1.000277.
"""

import numpy as np

from _a1_05 import HC_EV_NM
from _a1_05 import wl_colour_b as wl_colour

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

N_AIR = 1.000277
DOTS = [(r"\mathrm{Ly}\alpha", 121.56701, 1.0), (r"\mathrm{Hg}", 546.075 * N_AIR, 1.0),
        (r"\mathrm{Na\ D}", 588.995095 * N_AIR, 1.0), (r"\mathrm{H}\alpha", 656.279 * N_AIR, 1.0)]
assert [f"{HC_EV_NM / w:.2f}" for _, w, _ in DOTS] == ["10.20", "2.27", "2.10", "1.89"]

ALT = ("A curve of the energy of a photon, in electronvolts, against its wavelength from 100 nm to 1000 nm. The "
       "curve falls steeply from 12.4 eV at 100 nm and flattens out to 1.24 eV at 1000 nm. The visible band from "
       "380 nm to 700 nm is shaded in the colours of the rainbow along the axis. Four dots on the curve: Lyman "
       "alpha at 122 nm and 10.2 eV, the green mercury line at 2.27 eV, the sodium D line at 2.10 eV and "
       "H-alpha at 1.89 eV.")


@figure("a1-05-photon-energy", size=(WIDE, 2.4), aspect="auto", alt=ALT)
def photon_energy(c):
    g = ph.Frame(c, (100, 1000), (0, 13), box=(0, 0, 6.0, 3.3))
    for w in np.arange(380.0, 700.01, 1.0):
        c.segment(g(w, 0), g(w, 0.5), color=wl_colour(w), width=1.0)
    g.axes(r"\lambda", r"E", "nm", "eV", xticks=[100, 200, 400, 600, 800, 1000], yticks=[0, 2, 4, 6, 8, 10, 12],
           over=(0.3, 0.25))
    g.curve(lambda w: HC_EV_NM / w, 100, 1000, color="accent")
    for lab, w, _ in DOTS:
        g.point(w, HC_EV_NM / w, r=2.2, color="ink")
    c.label(g(DOTS[0][1], HC_EV_NM / DOTS[0][1]), DOTS[0][0], pos="right", gap=4)
    c.label(g(DOTS[1][1], HC_EV_NM / DOTS[1][1]), DOTS[1][0], pos=135, gap=4)
    c.label(g(DOTS[2][1], HC_EV_NM / DOTS[2][1]), DOTS[2][0], pos="below left", gap=4)
    c.label(g(DOTS[3][1], HC_EV_NM / DOTS[3][1]), DOTS[3][0], pos="above right", gap=4)
