"""F2, Chapter 12, fig:sys-dots. Random and systematic errors as two dot plots (sec:sys-what).

Ten simulated readings of one length with a steel tape, in mm from the true length. (a) The tape at 20 C, the draws of
DOT_SEED_A with sigma = 1.5 mm. (b) The ten readings of ex:sys-tape at 35 C, shifted by the correction TP_C. A bar
above each row marks the mean with +-2 standard uncertainties of the mean, s/sqrt(10). The asserts check the numbers
of the caption.
"""

import math

from _f2_12 import DOTS_A, DOTS_A_MEAN, DOTS_A_S, DOTS_B, DOTS_B_MEAN, DOTS_B_S, TP_N, hbar, numline

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

X = (-9, 5)
ROWS = ((DOTS_A, DOTS_A_MEAN, DOTS_A_S, "20 °C"), (DOTS_B, DOTS_B_MEAN, DOTS_B_S, "35 °C"))
assert all(X[0] + 1 < v < X[1] - 1 for d, *_ in ROWS for v in d)
assert f"{DOTS_A_S:.1f}" == "1.5" and f"{DOTS_B_MEAN:.1f}" == "-4.9" and f"{DOTS_B_S:.1f}" == "1.5"

ALT = ("Two rows, each a number line in mm from -9 to 5 with a dashed vertical line at 0 labelled true length. (a) "
       "Ten dots spread from about -2 to 3 around 0, with a short bar above them centred near 0. (b) Ten dots spread "
       "from about -7 to -2.5, with a short bar above them centred near -4.9. The two clouds of dots have the same "
       "spread.")


@figure("f2-12-dots", size=(FULL, 2.0), panels=2, cols=1, aspect="auto", share=False, alt=ALT)
def dots(pa, pb):
    for c, (d, m, s, cap) in zip((pa, pb), ROWS):
        f = ph.Frame(c, X, (0, 1), box=(0, 0, 4.2, 0.6))
        numline(c, f, range(-8, 5, 2), r"x - L\;(\mathrm{mm})")
        c.segment(f(0, 0), f(0, 1), color="muted", width=style.CTRL, dash="dashed")
        c.label(f(0, 1), r"\text{true length}", pos="above", color="muted")
        for v in d:
            f.point(float(v), 0.3, r=2.0, color="accent")
        u = s / math.sqrt(TP_N)
        hbar(c, f, m - 2 * u, m + 2 * u, 0.65)
        c.caption = cap
