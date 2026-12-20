"""E1, Chapter 12, fig:mxw-steps. How the four equations work together (the section on the equations that are not
independent). At the start the fields must meet the two divergence equations. The two curl equations give the rates
dE/dt and dB/dt and so carry the fields from one time to the next. The divergence equations then stay true at every
later time, if charge is conserved: they are conditions on the start, not extra equations of motion."""

from _e1_12 import box

from phb.figlib import FULL, figure, style

ALT = ("A row of three boxes for three times, t0, t1 and t2, along a time axis. The first box, the start, lists the "
       "two divergence equations: the divergence of E is rho over epsilon nought, and the divergence of B is zero. "
       "Arrows between the boxes are labelled with the two curl equations, which give the rates of change of E and "
       "B and carry the fields forward. The later boxes say that the two divergence equations are still true.")

XS = (-2.6, 0.0, 2.6)
W, H = 1.7, 0.85


@figure("e1-12-steps", size=(FULL, 1.6), alt=ALT)
def steps(c):
    c.view(-3.6, 3.6, -1.05, 0.75)
    div = [("math", r"\nabla\cdot\mathbf{E} = \rho/\varepsilon_0"), ("math", r"\nabla\cdot\mathbf{B} = 0")]
    box(c, (XS[0], 0.1), W, H, [("text", "the start")] + div, color="accent", tone=0.86, gap=0.22)
    for x in XS[1:]:
        box(c, (x, 0.1), W, H, div + [("text", "still true")], gap=0.22)
    for x0, x1 in zip(XS[:-1], XS[1:], strict=True):
        c.arrow((x0 + W / 2 + 0.05, 0.1), (x1 - W / 2 - 0.05, 0.1), color="ink", width=style.CURVE)
        c.label(((x0 + x1) / 2, 0.1), r"\nabla\times", pos="above", size="footnotesize")
    c.text(((XS[0] + XS[1]) / 2, -0.12), "curl", size="footnotesize")
    c.text(((XS[1] + XS[2]) / 2, -0.12), "curl", size="footnotesize")
    c.arrow((-3.5, -0.7), (3.5, -0.7), color="mutedtext", width=style.AXIS)
    for x, name in zip(XS, ("t_0", "t_1", "t_2"), strict=True):
        c.tick((x, -0.7), (0, 1))
        c.label((x, -0.7), name, pos="below", size="footnotesize", tick=True)
    c.label((3.5, -0.7), "t", pos="right")
