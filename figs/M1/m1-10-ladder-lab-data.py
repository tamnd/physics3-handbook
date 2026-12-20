"""M1, Chapter 10, fig:ladder-lab-data and lab:ladder-slip. A simulated run, not a measurement: the measured slip
angle against the one that eq:ladder-slip predicts from the measured coefficients, for three pairs of surfaces. The
means and standard errors of the coefficients are those of the table of the lab; the predicted uncertainty is the
propagation of their errors, and the measured angles are the simulated means of ten runs with their standard
errors. The diagonal is the line of agreement."""

import math

from _m1_10 import Frame, ladder_slip_deg

from phb.figlib import FULL, figure, style

# foot and top, mu_f, s(mu_f), mu_w, s(mu_w), measured angle, its standard error
RUNS = [("paper, box", 0.35, 0.01, 0.30, 0.01, 50.9, 0.5),
        ("cloth, box", 0.55, 0.02, 0.30, 0.01, 36.4, 0.6),
        ("paper, plastic", 0.35, 0.01, 0.15, 0.01, 52.7, 0.5)]


def predicted(mf, smf, mw, smw, h=1e-6):
    t = ladder_slip_deg(mf, mw)
    df = (ladder_slip_deg(mf + h, mw) - ladder_slip_deg(mf - h, mw)) / (2 * h)
    dw = (ladder_slip_deg(mf, mw + h) - ladder_slip_deg(mf, mw - h)) / (2 * h)
    return t, math.hypot(df * smf, dw * smw)


PRED = [predicted(*r[1:5]) for r in RUNS]
assert [round(t, 1) for t, _ in PRED] == [52.0, 37.2, 53.5] and [round(s, 1) for _, s in PRED] == [0.9, 1.2, 0.8]
DIFF = [r[5] - t for r, (t, _) in zip(RUNS, PRED)]
assert all(-1.2 < d < -0.7 for d in DIFF)
assert abs((ladder_slip_deg(0.35 + 1e-6, 0.30) - ladder_slip_deg(0.35 - 1e-6, 0.30)) / 2e-6 + 89) < 1

ALT = ("A simulated run, not a measurement. A graph of the measured slip angle, from 34 to 56 degrees, against the "
       "predicted slip angle on the same scale. A diagonal line marks where the two agree. Three points with error "
       "bars in both directions: cloth on box near 37 predicted and 36 measured, paper on box near 52 and 51, and "
       "paper on plastic near 53.5 and 52.7. All three lie about one degree below the diagonal.")


@figure("m1-10-ladder-lab-data", size=(FULL, 2.6), alt=ALT)
def data(c):
    lo, hi = 34, 56
    f = Frame(c, (lo, hi), (lo, hi), (0.0, 0.0, 2.4, 2.4))
    ticks = [35, 40, 45, 50, 55]
    lab = [f"{t}^\\circ" for t in ticks]
    f.axes(xlabel="\\text{predicted}", ylabel="\\text{measured}", xticks=ticks, yticks=ticks, xticklabels=lab,
           yticklabels=lab)
    c.curve([f(lo, lo), f(hi, hi)], color="muted", width=style.CTRL, dash="dashed")
    places = (("below right", 2.2), ("below right", 2.2), ("right", 10))   # clear of the dashed line
    for (name, *_, m, sm), (t, st), (pos, gap) in zip(RUNS, PRED, places):
        f.errbar(t, m, sx=st, sy=sm, color="accent")
        f.point(t, m, color="accent", r=2.2)
        c.text(f(t, m), name, pos=pos, color="ink", size="footnotesize", gap=gap)
    c.text((3.2, 1.2), "simulated run,", pos="right", color="mutedtext")
    c.text((3.2, 0.9), "not a measurement", pos="right", color="mutedtext")
