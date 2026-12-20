"""E1, Chapter 12, fig:mxw-mis-independent, for mis:mxw-independent. What follows from what (sec:mxw-conservation).
Top row: the divergence of Faraday's law gives d(div B)/dt = 0, so div B = 0 stays true once it holds. Bottom row:
the divergence of the Ampere-Maxwell law, with Gauss's law, gives the continuity equation (eq:mxw-continuity): the
conservation of charge is not a fifth law."""

from _e1_12 import box

from phb.figlib import FULL, figure, style

ALT = ("A diagram in two rows. Top row: a box with Faraday's law, the curl of E equal to minus the rate of change "
       "of B, has an arrow marked divergence to a box that says the rate of change of the divergence of B is "
       "zero. Bottom row: a box with the Ampere-Maxwell law and a box with Gauss's law, joined by a plus sign, have "
       "an arrow marked divergence to a box in the accent colour with the continuity equation, the rate of change "
       "of rho plus the divergence of J equal to zero: the conservation of charge.")


@figure("e1-12-mis-independent", size=(FULL, 1.9), alt=ALT)
def mis_independent(c):
    c.view(-3.7, 3.7, -1.15, 1.05)
    box(c, (-2.0, 0.55), 2.6, 0.5, [("math", r"\nabla\times\mathbf{E} = -\partial\mathbf{B}/\partial t")])
    box(c, (2.2, 0.55), 2.4, 0.5, [("math", r"\partial(\nabla\cdot\mathbf{B})/\partial t = 0")])
    c.arrow((-0.65, 0.55), (0.95, 0.55), color="ink", width=style.CURVE)
    c.label((0.15, 0.55), r"\nabla\cdot", pos="above", size="footnotesize")

    box(c, (-2.45, -0.55), 2.3, 0.5, [("math", r"\nabla\times\mathbf{B} = \mu_0\mathbf{J} + \mu_0\varepsilon_0\,\partial\mathbf{E}/\partial t")])
    c.text((-1.05, -0.55), "+", size="footnotesize")
    box(c, (-0.3, -0.55), 1.3, 0.5, [("math", r"\nabla\cdot\mathbf{E} = \rho/\varepsilon_0")])
    box(c, (2.2, -0.55), 2.4, 0.7, [("math", r"\partial\rho/\partial t + \nabla\cdot\mathbf{J} = 0"),
                                     ("text", "charge is conserved")], color="accent", tone=0.86, gap=0.2)
    c.arrow((0.4, -0.55), (0.95, -0.55), color="ink", width=style.CURVE)
    c.label((0.67, -0.55), r"\nabla\cdot", pos="above", size="footnotesize")
