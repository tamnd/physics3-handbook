"""M2, Chapter 10, fig:dsp-lab-results. Simulated readings of lab:dsp-ripples, not a measurement (see _m2_10d).
(a) v_p = f lambda against lambda, with 2 percent error bars, and the prediction for clean water at 20 C on deep
water (gamma_s = 0.0728 N/m). (b) omega^2/k against k^2 with the least squares line: intercept g = 9.21(86) m/s^2,
slope gamma_s/rho = 7.23(12)e-5 m^3/s^2."""

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

from _m2_10d import FIT, RECORD, VPS, X, Y, vp_deep

ALT = ("Simulated readings, not a measurement: two graphs of the simulated readings of the ripple lab. Left: the "
       "phase velocity against the wavelength, from 0.5 to 3.2 centimetres. Ten points with small error bars "
       "follow the predicted curve for clean water: the speed falls from about 0.31 metres per second at 0.5 "
       "centimetres to a lowest value near 0.23 metres per second at about 1.7 centimetres, then rises a little. "
       "Right: omega squared over k against k squared. The points lie on a straight line that crosses the vertical "
       "axis near 9 metres per second squared.")


@figure("m2-10-lab-results", size=(FULL, 2.5), panels=2, share=False, alt=ALT)
def results(a, b):
    f = ph.Frame(a, (0.4, 3.3), (0.20, 0.33), box=(0, 0, 3.6, 2.7))
    f.axes("\\lambda", "v_\\mathrm{p}", "cm", "m/s", xticks=(1, 2, 3), yticks=(0.20, 0.25, 0.30), over=0.25)
    f.curve(lambda x: vp_deep(x / 100), 0.45, 3.3)
    for (fr, lam), v in zip(RECORD, VPS):
        f.errorbars([100 * lam], [v], yerr=[0.02 * v])
    a.label(f(0.52, VPS[-1]), "60\\ \\mathrm{Hz}", pos="right", gap=4)
    a.label(f(3.09, VPS[0]), "8\\ \\mathrm{Hz}", pos="above", gap=5)
    a.caption = "speed against wavelength"
    g = ph.Frame(b, (0, 150), (0, 125), box=(0, 0, 3.6, 2.7))
    g.axes("k^2", "\\omega^2/k", "10^4\\ \\mathrm{rad^2/m^2}", "m/s^2", xticks=(0, 50, 100, 150),
           yticks=(0, 40, 80, 120), over=0.25)
    g.curve(lambda x: FIT["a"] + FIT["b"] * 1e4 * x, 0, 150, color="accent")
    for x, y in zip(X, Y):
        g.errorbars([x / 1e4], [y], yerr=[0.02 * y])
    b.caption = "the straight line"
    assert f"{FIT['a']:.1f}" == "9.2" and f"{FIT['b'] * 998:.4f}" == "0.0722"
