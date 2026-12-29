"""F6, Chapter 5, fig:mcm-traces. Three step sizes on the posterior of the supernovae.

The trace of q0 over the first 2000 steps of three Metropolis chains from the mean, with the step 2.38/sqrt 2 times the
standard deviation of each parameter (middle), times 1/20 (top) and times 20 (bottom), from sims/F6/mcmc/out. The
timid chain accepts 92.7 percent of its proposals and drifts; the bold chain accepts 0.08 percent and stands still.
The middle chain accepts 21.4 percent and crosses the posterior many times. The dashed lines are the mean and two
standard deviations of q0 from the grid of Chapter 4.
"""
from _f6_05 import SUMMARY, table

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

T = table("traces.csv")
SN = SUMMARY["sn"]
assert (SN["scale_0.05_acceptance"], SN["scale_1_acceptance"], SN["scale_20_acceptance"]) == (0.927, 0.2136, 0.0008)

ALT = ("Three traces of q0, each from -0.56 to -0.34, against the step from 0 to 2000, stacked. Top, step times "
       "1/20: a smooth line that wanders slowly from -0.45 up to -0.37 and back. Middle, the tuned step: a dense "
       "jagged band that fills the space between the dashed lines at -0.50 and -0.40. Bottom, step times 20: a "
       "flat line at -0.45 with one jump to -0.42.")
ROWS = (("0.05", "step $\\times\\,1/20$: 92.7\\% accepted"), ("1", "tuned step: 21.4\\% accepted"),
        ("20", "step $\\times\\,20$: 0.08\\% accepted"))


@figure("f6-05-traces", size=(FULL, 2.7), aspect="auto", alt=ALT)
def traces(c):
    for k, (key, words) in enumerate(ROWS):
        y0 = 1.7 - 0.85 * k
        f = ph.Frame(c, (0, 2000), (-0.56, -0.34), box=(0, y0, 4.0, y0 + 0.62))
        f.axes("\\text{step}" if k == 2 else "", "q_0" if k == 0 else "", "", "",
               xticks=[0, 1000, 2000], xticklabels=None if k == 2 else ["", "", ""], yticks=[-0.5, -0.4],
               grid=False, over=0.05)
        for v in (-0.449 - 0.054, -0.449, -0.449 + 0.054):
            c.segment(f(0, v), f(2000, v), color="muted", width=style.GRID, dash="dashed")
        c.path(f.pts(T["step"], T["q0_" + key]), color="accent" if key == "1" else "ink", width=0.3)
        c.text(f(2000, -0.34) + (0.1, 0), words, pos="below right", size="footnotesize")
