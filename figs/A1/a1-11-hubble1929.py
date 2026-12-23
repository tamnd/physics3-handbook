"""A1, Chapter 11, fig:hub-hubble1929. Hubble's data of 1929 (Table 1 of hubble1929, in the data set hubble1929): the
radial velocity of 24 objects against his distances. The solid line is the plain fit through the origin of the sim
hubblefit, v = 423.9 d, with an error of 42.2 km/s/Mpc. The dashed line is the slope of 500 km/s/Mpc that Hubble
adopted as round numbers between his two fits with the motion of the Sun (465 and 513, hubble1929, p. 170).

The program checks that its own plain fit agrees with fits.csv of hubblefit, and the numbers of the text: 24 objects,
19 that move away, the rms of 224 km/s and the residuals from -412 to +496 km/s.
"""

import numpy as np

from phb.figlib import figure, style
from phb.figlib import physics as ph

from _a1_04 import legend
from _a1_11 import fit_origin, hubble, sim_fit, sim_residuals

H = hubble()
R = np.array([r["r_mpc"] for r in H])
V = np.array([r["v_kms"] for r in H])
K, EK, _ = fit_origin(R, V)
SIM = sim_fit("hubble1929", "plain")
assert (round(K, 2), round(EK, 2)) == (SIM["h"], SIM["sigma_h"]) and SIM["rms_kms"] == 224
RES = [r["residual_kms"] for r in sim_residuals("hubble1929")]
assert len(V) == 24 and int((V > 0).sum()) == 19 and (min(RES), max(RES)) == (-412, 496)
XR, YR = (0.0, 2.2), (-400.0, 1200.0)

ALT = ("A graph of radial velocity, from minus 400 to plus 1200 kilometres per second, against distance from 0 to "
       "2.2 megaparsecs, with 24 dots. Near the origin, within 0.3 megaparsecs, six dots lie between minus 220 and "
       "plus 290. Further out the dots rise and scatter, to four dots at 2 megaparsecs, the Virgo cluster, between "
       "500 and 1090. A solid straight line from the origin, the fit with a slope of 424, runs through the cloud of "
       "dots. A dashed line from the origin with the slope of 500 runs a little steeper. A legend at the lower right "
       "names the two lines.")


@figure("a1-11-hubble1929", size=(4.25, 2.6), aspect="auto", alt=ALT)
def plot(c):
    f = ph.Frame(c, XR, YR, box=(0.0, 0.0, 3.5, 2.2))
    f.axes("d", "v", "Mpc", "km/s", xticks=[0, 0.5, 1.0, 1.5, 2.0], yticks=[-400, 0, 400, 800, 1200], grid=False,
           over=(0.12, 0.1))
    c.path([f(0, 0), f(2.2, 0)], color="muted", width=style.GRID)
    f.curve(lambda x: K * x, 0.0, 2.2, color="ink", width=style.CURVE)
    f.curve(lambda x: 500.0 * x, 0.0, 2.2, color="muted", width=style.CURVE, dash="dashed")
    for r, v in zip(R, V):
        c.point(f(r, v), color="series1", r=1.9)
    c.text(f(2.0, 1090), "Virgo cluster", pos="left", gap=5, size="footnotesize")
    legend(c, f(1.0, -170), [("fit, 424 km/s/Mpc", "ink", "solid", style.CURVE),
                              ("Hubble, 500 km/s/Mpc", "muted", "dashed", style.CURVE)], step=0.2, length=0.3)
