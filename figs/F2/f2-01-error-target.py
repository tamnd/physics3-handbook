"""F2, Chapter 1, fig:msr-error-target. Error and uncertainty side by side on a line of mass.

The caption gives no numbers, so the figure draws a true value of 500.0 g (hollow and faint, since nobody knows
where it is) and a measured value of 502.5 g with a standard uncertainty of 1.5 g. The error is 2.5 g, larger than
the uncertainty (asserted), so that the bar of the measured value does not reach the true value and the two words
point at two different lengths.
"""

from phb.figlib import figure, style
from phb.figlib import physics as ph

TRUE, MEAS, U = 500.0, 502.5, 1.5
assert MEAS - TRUE > U

M0, M1, W = 496.0, 507.0, 3.4          # the line: 496 g to 507 g over 3.4 in


def X(m):
    return (m - M0) * W / (M1 - M0)


ALT = ("A line of mass from 496 g to 506 g. A faint hollow circle at 500 g is labelled true value, not known. A dot "
       "at 502.5 g is labelled measured value, with a bar from 501 g to 504 g and a brace under the bar labelled "
       "uncertainty: known. Above them an arrow from the hollow circle to the dot is labelled error: fixed, not "
       "known. The bar does not reach the hollow circle.")


@figure("f2-01-error-target", size=(4.45, 1.55), alt=ALT)
def error_target(c):
    y = 0.0
    c.path([(X(M0), y), (X(M1), y)], color="ink", width=style.AXIS, arrow="->")
    for t in range(496, 507, 2):
        c.tick((X(t), y), (0, 1))
        c.label((X(t), y), str(t), pos="below", size="footnotesize", gap=2.6, tick=True)
    c.label((X(M1), y), ph.quantity("m", "g"), pos="right", gap=3)
    yv = 0.55
    c.point((X(TRUE), yv), color="light", hollow=True, r=3.0)
    c.text((X(TRUE) - 0.08, yv), "true value, not known", pos="left", color="mutedtext")
    ph.errorbars(c, [X(MEAS)], [yv], xerr=U * W / (M1 - M0), r=2.4)
    c.text((X(MEAS + U) + 0.08, yv), "measured value", pos="right")
    c.brace((X(MEAS + U), yv - 0.07), (X(MEAS - U), yv - 0.07), "", amplitude=3.0)
    c.text((X(MEAS), yv - 0.2), "uncertainty: known", pos="below")
    c.arrow((X(TRUE), yv + 0.2), (X(MEAS), yv + 0.2), color="accent", width=style.VECTOR)
    c.helper((X(TRUE), yv + 0.06), (X(TRUE), yv + 0.26))
    c.helper((X(MEAS), yv + 0.06), (X(MEAS), yv + 0.26))
    c.text((X((TRUE + MEAS) / 2), yv + 0.22), "error: fixed, not known", pos="above", color="accent")
