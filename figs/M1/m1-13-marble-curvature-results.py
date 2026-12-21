"""M1, Chapter 13, fig:marble-curvature-results. The sample record of lab:rotating-marble (_m1_13.lab_record and
lab_sensor). (a) The curvature kappa of the path in the frame of the turntable against 2 Omega / v for the five video
runs, with error bars of one standard uncertainty, and the line of slope 1. (b) The centrifugal acceleration that
phyphox reads, against Omega^2, for phone A at 0.12 m from the axis, and the fitted line a = r Omega^2 through the
origin, r = 0.122 +- 0.001 m."""

from phb.figlib import FULL, figure, style

from _m1_13 import LAB_R_FIT, LAB_R_FIT_S, Frame, lab_record, lab_sensor

ALT = ("A simulated record, not a measurement. "
       "Two graphs. Left: the curvature of the path in the frame of the turntable against two Omega over v, for five "
       "runs between 8 and 14 per metre. The points with their error bars lie close to the line of slope 1. Right: "
       "the acceleration read by the phone against Omega squared, for five rates of the turn; the five points rise "
       "from 0.07 to 0.70 metres per second squared and lie on a straight line through the origin with the slope "
       "0.122 metres.")

REC = lab_record()
SENS, _, _ = lab_sensor()
assert abs(LAB_R_FIT - 0.122) < 0.0005 and abs(LAB_R_FIT_S - 0.001) < 0.0002
assert all(6 < r[4] < 16 and 6 < r[2] < 16 for r in REC)


@figure("m1-13-marble-curvature-results", size=(FULL, 2.4), panels=2, share=False, alt=ALT)
def results(a, b):
    f = Frame(a, (6, 16), (6, 16), (0.0, 0.0, 3.6, 3.0))
    f.axes(xlabel="2\\Omega/v\\,(\\mathrm{m^{-1}})", ylabel="\\kappa\\,(\\mathrm{m^{-1}})",
           xticks=[6, 8, 10, 12, 14], yticks=[6, 8, 10, 12, 14, 16], xat=6)
    a.path([f(6, 6), f(16, 16)], color="ink", width=style.CTRL, dash="dashed")
    a.label(f(15.2, 15.2), "\\text{slope }1", pos="below right", gap=3)
    for _, _, k, sk, x in REC:
        f.errbar(x, k, sy=sk, color="accent")
        a.point(f(x, k), color="accent", r=2.0)
    a.caption = "curvature of the path"
    g = Frame(b, (0, 6.4), (0, 0.8), (0.0, 0.0, 3.6, 3.0))
    g.axes(xlabel="\\Omega^2\\,(\\mathrm{s^{-2}})", ylabel="a\\,(\\mathrm{m/s^2})", xticks=[0, 2, 4],
           yticks=[0.2, 0.4, 0.6, 0.8])
    b.path([g(0, 0), g(6.4, LAB_R_FIT * 6.4)], color="ink", width=style.CTRL, dash="dashed")
    for w, acc in SENS:
        b.point(g(w * w, acc), color="accent", r=2.0)
    b.label(g(3.2, LAB_R_FIT * 3.2), "r = 0.122\\ \\mathrm{m}", pos="above left", gap=4)
    b.caption = "centrifugal acceleration"
