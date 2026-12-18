"""M1, Chapter 4, fig:hooke-data. The force on a steel spring against its stretch, with the fit of Hooke's law.

A simulated run, not a measurement: a spring with k = 24.5 N/m carries loads of 0 to 0.60 kg in steps of 50 g, so the
force is F = m g. Up to 4.9 N the stretch is F/k; past this elastic limit the spring stretches by 0.04 (F - 4.9)^2 m
more. Each stretch has a reading noise of 1 mm (Noise(11)), the error bar of the figure. The weighted fit of
x = F/k + c to the first 11 points gives k = 24.4 +- 0.1 N/m, the value of the text.

The bars of 1 mm are smaller than the dots on the scale of the left panel, so the right panel draws the residuals: the
measured stretch minus the stretch of the fit, in mm, against the force, with the same bars. The first 11 points
scatter about zero within their bars (chi-square about 6 for 9 degrees of freedom); the last two lie 9 mm and 39 mm
to the right of the line, and the last is off the scale (an arrow).
"""

from _m1_04 import G, TENSION, Frame, Noise, wfit

from phb.figlib import FULL, figure, style

K, LIMIT, SD = 24.5, 4.9, 0.001
LOADS = [0.05 * i for i in range(13)]
FORCE = [m * G for m in LOADS]
rng = Noise(11)
STRETCH = [f / K + 0.04 * max(f - LIMIT, 0) ** 2 + rng.normal(SD) for f in FORCE]   # in m

m, c, sm, sc, chi2 = wfit(FORCE[:11], STRETCH[:11], [SD] * 11)
KFIT, SKFIT = 1 / m, sm / m ** 2
assert abs(KFIT - 24.4) < 0.05 and abs(SKFIT - 0.1) < 0.03, (KFIT, SKFIT)
RES = [1000 * (x - (F * m + c)) for x, F in zip(STRETCH, FORCE)]   # mm
assert all(abs(r) < 2.5 for r in RES[:11]) and 7 < RES[11] < 11 and 35 < RES[12] < 42 and chi2 < 12

ALT = ("A graph of the force on a spring in newtons, from 0 to 6, against its stretch in centimetres, from 0 to 30. "
       "Thirteen points with short horizontal error bars of 1 millimetre. The first eleven points lie on a straight "
       "line through the origin with the slope 24.4 newtons per metre. The last two points, above about 5 newtons, "
       "lie to the right of the line: the spring has passed its elastic limit. A note says that the run is simulated. "
       "Right: the residuals, the measured stretch minus the stretch of the line in millimetres, against the force. "
       "The first eleven scatter about zero within their error bars of 1 millimetre; the next one is 9 millimetres "
       "above zero, and the last, at 39 millimetres, is off the scale.")


@figure("m1-04-hooke-data", size=(FULL, 2.4), panels=2, ratios=(1.35, 1.0), share=False, alt=ALT)
def hooke_data(cv, rv):
    f = Frame(cv, (0, 30), (0, 6.5), (0, 0, 8.0, 4.2))
    f.axes(xlabel="x\\,(\\mathrm{cm})", ylabel="F\\,(\\mathrm{N})", xticks=[0, 5, 10, 15, 20, 25, 30],
           yticks=[0, 1, 2, 3, 4, 5, 6])
    # the fit line F = (x - c)/m, over the range of the fitted points and a little past it
    cv.curve([f(100 * x, (x - c) / m) for x in (c, 0.215)], color=TENSION, width=style.VECTOR)
    for i, (x, F) in enumerate(zip(STRETCH, FORCE)):
        f.errbar(100 * x, F, sx=100 * SD)
        f.point(100 * x, F, hollow=i >= 11)
    cv.label(f(15.0, 2.7), "k = 24.4 \\pm 0.1\\ \\mathrm{N/m}", pos="right", size="footnotesize", color=TENSION)
    cv.text(f(27.0, 5.25), "elastic limit", pos="below", size="footnotesize")
    cv.segment(f(26.0, 5.25), f(23.6, 5.35), color="ink", width=style.CTRL)
    cv.text(f(29.5, 0.4), "simulated run", pos="left", size="scriptsize", color="muted")

    g = Frame(rv, (0, 6.5), (-3, 12), (0, 0, 6.0, 4.2))
    g.axes(xlabel="F\\,(\\mathrm{N})", ylabel="x - x_\\text{fit}\\,(\\mathrm{mm})", xticks=[0, 1, 2, 3, 4, 5, 6],
           yticks=[-2, 0, 2, 4, 6, 8, 10])
    rv.segment(g(0, 0), g(6.5, 0), color="muted", width=style.CTRL, dash="dashed")
    for i, (F, r) in enumerate(zip(FORCE[:12], RES[:12])):
        g.errbar(F, r, sy=1000 * SD)
        g.point(F, r, hollow=i >= 11)
    rv.arrow(g(FORCE[12], 9.5), g(FORCE[12], 12), color="ink", width=style.CTRL)
    rv.label(g(FORCE[12], 12), "39\\,\\mathrm{mm}", pos="left", size="footnotesize")
