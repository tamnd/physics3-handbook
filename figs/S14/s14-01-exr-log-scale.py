"""S14, Chapter 1, fig:msr-exr-log-scale. A time axis on a log scale with five marks P to T (exr:msr-log-scale).

The marks are at 10^-1 s (P), 10^0 s (Q), 10^2 s (R), 10^3 s (S) and 10^4 s (T). The answers: a heartbeat, 0.8 s, is
closest to Q; a 400 m run, 70 s, to R; a night's sleep, 8 h, to T.
"""

from _s14_01 import log_axis

from phb.figlib import figure

MARKS = [(-1, "P"), (0, "Q"), (2, "R"), (3, "S"), (4, "T")]

ALT = ("A horizontal time axis on a log scale from 10 to the minus 2 seconds to 10 to the 5 seconds, with a tick at "
       "each power of ten. Five letters above the axis: P at 10 to the minus 1, Q at 10 to the 0, R at 10 to the 2, "
       "S at 10 to the 3 and T at 10 to the 4.")


@figure("s14-01-exr-log-scale", size=(4.8, 1.1), alt=ALT)
def scale(c):
    log_axis(c, -2, 5, unit=0.6)
    c.label((5 * 0.6 + 0.2, 0), r"t\;(\mathrm{s})", pos="right", gap=4)
    for n, name in MARKS:
        c.point((n * 0.6, 0), color="accent", r=2.4)
        c.label((n * 0.6, 0.05), name, pos="above", color="accent")
