"""Z0, the gallery of the physics kit (docs/figures.md): plots. Data with error bars and a weighted straight-line fit
(the extension of a spring against the load), and a computed curve in a frame with units (a damped oscillator)."""

import math

from phb.figlib import FULL, figure
from phb.figlib import physics as ph

G = 9.81
MASS = [0.05, 0.10, 0.15, 0.20, 0.25, 0.30]            # kg, the masses that hang on the spring
EXT = [2.1, 3.8, 6.0, 7.7, 10.0, 11.6]                   # cm, the extensions read on a ruler
DEXT = 0.3                                               # cm, the uncertainty of one reading


@figure("z0-data", size=(FULL, 2.2), panels=2, aspect="auto", share=False,
        alt="Left: the extension of a spring in centimetres against the load in newtons, six points with error "
            "bars and the fitted line, k about 25 N/m. Right: the position of a damped oscillator against time.")
def data(a, b):
    load = [m * G for m in MASS]
    fit = ph.linear_fit(load, EXT, DEXT)
    k = 100 / fit.slope                                  # N/m, from the slope in cm/N
    dk = 100 * fit.slope_err / fit.slope ** 2
    assert 24 < k < 27 and dk < 1 and fit.dof == 4 and fit.chi2 < 2 * fit.dof
    ph.plot_frame(a, 0, 3.2, 0, 13, x="F", xunit="N", y="x", yunit="cm", xticks=[0, 1, 2, 3],
                  yticks=[0, 4, 8, 12])
    ph.fit_line(a, fit, 0.2, 3.1, label=rf"k = {k:.1f} \pm {dk:.1f}\ \mathrm{{N/m}}", at=0.55,
                pos="below right")
    ph.errorbars(a, load, EXT, DEXT)
    a.caption = "data and a fit"
    ts = [i * 0.01 for i in range(101)]
    ph.plot_frame(b, 0, 1, -1.2, 1.2, x="t", xunit="s", y="x", yunit="m", xticks=[0, 0.25, 0.5, 0.75, 1],
                  yticks=[-1, -0.5, 0, 0.5, 1])
    b.curve([(t, math.exp(-1.5 * t) * math.cos(2 * math.pi * 3 * t)) for t in ts])
    for sign in (1, -1):                                 # the envelope
        b.function(lambda t, s=sign: s * math.exp(-1.5 * t), 0, 1, color="muted", width=0.5, dash="dashed")
    b.caption = "a computed curve"
