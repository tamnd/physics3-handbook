"""F2, Chapter 8, fig:cmb-correlated. Two correlated values of g and their two means (ex:cmb-correlated).

The short and the long pendulum of _f2_08, read with one bent tape hook (simulated): CR_G1 with CR_U1 and CR_G2 with
CR_U2, one row each with a bar of one standard uncertainty, and two thin dashed lines that mark the interval between
them. The filled diamond is the weighted mean with the covariance, CR_M with CR_UM, which lies outside that interval;
the open diamond is the mean that ignores it, CR_M_IND with CR_UM_IND. The online figure (interactive=correlated-pair)
has the slider for r; the still figure draws the start, r = CR_R. The asserts check the printed numbers and the frame.
"""

from _f2_08 import CR_G1, CR_G2, CR_M, CR_M_IND, CR_R, CR_R_EDGE, CR_U1, CR_U2, CR_UM, CR_UM_IND

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

LABS = (f"{CR_G1:.4f}", f"{CR_U1:.4f}", f"{CR_G2:.4f}", f"{CR_U2:.4f}", f"{CR_M:.4f}", f"{CR_UM:.4f}",
        f"{CR_M_IND:.4f}", f"{CR_UM_IND:.4f}", f"{CR_R:.3f}", f"{CR_R_EDGE:.3f}")
assert LABS == ("9.7905", "0.0227", "9.8062", "0.0052", "9.8089", "0.0040", "9.8054", "0.0051", "0.764", "0.229")
assert CR_M > max(CR_G1, CR_G2) and CR_R > CR_R_EDGE      # the mean with the covariance lies outside the interval
assert min(CR_G1, CR_G2) < CR_M_IND < max(CR_G1, CR_G2)    # the mean that ignores it lies inside
X0, X1 = 9.76, 9.83
ROWS = ((CR_G1, CR_U1, 3.5, r"\text{short pendulum (simulated)}", None),
        (CR_G2, CR_U2, 2.5, r"\text{long pendulum (simulated)}", None),
        (CR_M, CR_UM, 1.5, r"\text{with the covariance}", "filled"),
        (CR_M_IND, CR_UM_IND, 0.5, r"\text{ignoring the covariance}", "open"))
assert all(X0 < x - u and x + u < X1 for x, u, *_ in ROWS)
D = 0.055                                                  # half the diagonal of a diamond, in inches

ALT = ("An axis of g in m/s^2 from 9.76 to 9.83 and four rows, each with a horizontal error bar. Short pendulum, "
       "simulated: a dot at 9.7905 with a long bar. Long pendulum, simulated: a dot at 9.8062 with a short bar. Two "
       "thin dashed vertical lines mark these two values. With the covariance: a filled diamond at 9.8089, to the "
       "right of both dashed lines. Ignoring the covariance: an open diamond at 9.8054, between them. A note reads "
       "r = 0.764.")


@figure("f2-08-correlated", size=(FULL, 2.2), alt=ALT)
def correlated(c):
    f = ph.Frame(c, (X0, X1), (0, 4.2), box=(0, 0, 3.3, 1.8))
    for g in (CR_G1, CR_G2):
        c.segment(f(g, 0), f(g, 4.0), color="muted", width=style.CONSTR, dash="dashed")
    c.label(f(X1, 4.0), rf"r = {CR_R:.3f}", pos="left", gap=0)
    c.path([f(X0, 0), f(X1, 0) + (0.1, 0)], color="ink", width=style.AXIS, arrow="->")
    for t in (9.76, 9.77, 9.78, 9.79, 9.80, 9.81, 9.82, 9.83):
        c.tick(f(t, 0), (0, 1))
        c.label(f(t, 0), f"{t:.2f}", pos="below", size="footnotesize", gap=2.6, tick=True)
    c.label(f(X1, 0) + (0.1, 0), ph.quantity("g", "m/s^2"), pos="right", gap=3)
    for x, u, y, name, mark in ROWS:
        if mark is None:
            f.errorbars([x], [y], xerr=[u], color="ink", r=1.8)
        else:
            a, b = f(x - u, y), f(x + u, y)
            c.path([a, b], color="accent", width=style.CTRL)
            for t in (a, b):
                c.tick(t, (0, 1), length=3.0, color="accent", width=style.CTRL)
            p = f(x, y)
            c.polygon([p + (D, 0), p + (0, D), p - (D, 0), p - (0, D)], color="accent", width=style.CTRL,
                      fill="accent" if mark == "filled" else "white")
        c.label(f(X0, y), name, pos="left", gap=4)
        c.label(f(x + u, y), f"{x:.4f}", pos="right", gap=4)
