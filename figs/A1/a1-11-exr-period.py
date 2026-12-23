"""A1, Chapter 11, fig:hub-exr-period (exr:hub-trial-period). The 52 Gaia DR3 magnitudes of Z Lac in G
(data/A1/cepheids-gaia) folded with three trial periods: (a) 10.80 days, (b) 10.97 days and (c) 10.886 days, the
period of Gaia DR3 vari_cepheid. Only the right period gives one smooth curve: the measurements span 91 cycles, so
an error of 0.08 days in the period shifts the last points by about 0.7 of a cycle against the first.

The program checks the numbers of the answer: the span of 992 days, and the drifts of 0.73 and 0.70 cycles over the
span for the two wrong periods.
"""

from phb.figlib import figure
from phb.figlib import physics as ph

from _a1_11 import fold, zlac

T, G, PER = zlac()
SPAN = T.max() - T.min()
TRIALS = [("(a)", 10.80), ("(b)", 10.97), ("(c)", PER)]
DRIFT = [abs(SPAN / p - SPAN / PER) for _, p in TRIALS[:2]]
assert round(SPAN) == 992 and [round(d, 2) for d in DRIFT] == [0.73, 0.70]

ALT = ("Three small graphs of the G magnitude of Z Lacertae, brighter upwards, against the phase from 0 to 1, for "
       "three trial periods. (a) 10.80 days and (b) 10.97 days: the dots scatter over the whole box with no clear "
       "pattern. (c) 10.886 days: the dots line up on one smooth wave, with a peak at phase 0 and a dip near phase "
       "0.55.")


@figure("a1-11-exr-period", size=(5.3, 1.8), aspect="auto", alt=ALT)
def trial(c):
    for k, (name, p) in enumerate(TRIALS):
        x0 = 1.8 * k
        f = ph.Frame(c, (0.0, 1.0), (8.45, 7.6), box=(x0, 0.0, x0 + 1.4, 1.2))
        f.axes(r"\mathrm{phase}" if k == 2 else "", "G" if k == 0 else "", "", "", xticks=[0, 0.5, 1],
               xticklabels=["0", "0.5", "1"], yticks=[8.4, 8.0, 7.6],
               yticklabels=None if k == 0 else ["", "", ""], grid=False, over=(0.08, 0.08))
        for ph_, g in zip(fold(T, G, p), G):
            f.point(ph_, g, color="series1", r=1.1)
        c.text(f(0.5, 7.6) + (0.0, 0.12), f"{name} P = {p:.3f} days" if k == 2 else f"{name} P = {p:.2f} days",
               pos="above", size="footnotesize")
