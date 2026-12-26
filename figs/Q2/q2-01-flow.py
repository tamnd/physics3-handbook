"""Q2, Chapter 1, fig:wfn-flow. The packet of _q2_01b at 4.0, 7.5 and 10 fs, with two marks at 3 and 6 nm, the probability
between them (shaded) and the currents at the marks as arrows. Asserted: the numbers of the text.
"""

import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, "figs/Q2")
from _q2_01b import cur, inside, rho  # noqa: E402

ALT = ("Three panels with the same bell-shaped density over x and two upright dashed marks at 3 and 6 nanometres. At "
       "4 femtoseconds the front of the bell has passed the left mark, and an arrow to the right stands there. At 7.5 "
       "femtoseconds the bell is between the marks, and two short equal arrows to the right stand at them. At 10 "
       "femtoseconds most of the bell has reached the right mark, and an arrow stands only there. The part between "
       "the marks is shaded.")
X1, X2 = 3.0, 6.0
TIMES = [(4.0, "4.0"), (7.5, "7.5"), (10.0, "10")]
P = [inside(X1, X2, t) for t, _ in TIMES]
J = [(cur(X1, t), cur(X2, t)) for t, _ in TIMES]
assert [f"{p:.2f}" for p in P] == ["0.27", "0.83", "0.52"]
assert [f"{a - b:.2f}" for a, b in J] == ["0.19", "0.00", "-0.20"], J


@figure("q2-01-flow", size=(FULL, 2.4), panels=3, share=True, alt=ALT)
def flow(*panels):
    for c, (t, name), p, js in zip(panels, TIMES, P, J):
        g = ph.Frame(c, (-1, 10.5), (0, 0.5), box=(0, 0, 3.9, 2.6))
        c.region([g(X1, 0)] + [g(X1 + k * 0.05, rho(X1 + k * 0.05, t)) for k in range(61)] + [g(X2, 0)],
                 color="accent", k=0.7)
        g.axes("x", r"|\Psi|^2" if c is panels[0] else "", "nm", "", xticks=[0, 3, 6, 9], yticks=[], over=(0.05, 0.08))
        g.curve(lambda x, t=t: rho(x, t), n=241, color="accent", width=style.VECTOR)
        for x, j in zip((X1, X2), js):
            c.segment(g(x, 0), g(x, 0.5), color="muted", dash="dashed", width=style.CTRL)
            if j > 0.02:
                c.arrow(g(x, 0.45), g(x + 14 * j, 0.45), color="series2")
        c.label(g(4.5, 0), f"{p:.2f}", pos="above", size="footnotesize", gap=4)
        c.caption = rf"$t = \qty{{{name}}}{{fs}}$"
