"""E1, Chapter 12, fig:mxw-mis-matter, for mis:mxw-vacuum-only. In matter the four equations do not change: written
with D and H (eq:mxw-matter-gauss, eq:mxw-matter-ampere) they are the same equations with the bound charges and
currents counted inside D and H. What belongs to one material is the tie between the fields (eq:mxw-linear), a model
that holds for one material, for fields that are not too strong and for one range of frequency. The laws and the
model together give E and B."""

from _e1_12 import box

from phb.figlib import FULL, figure, style

ALT = ("A diagram of three boxes. The left box, the laws for every material, lists the four equations in matter: "
       "the divergence of D is the free charge density, the divergence of B is zero, the curl of E is minus the "
       "rate of change of B, and the curl of H is the free current density plus the rate of change of D. The "
       "right box, the model for one material, lists D equal to kappa epsilon nought E, B equal to mu r mu nought "
       "H, and J free equal to sigma E. Arrows from both boxes lead to a third box below: the fields E and B.")


@figure("e1-12-mis-matter", size=(FULL, 2.0), alt=ALT)
def mis_matter(c):
    c.view(-3.6, 3.6, -1.3, 1.25)
    box(c, (-1.75, 0.45), 2.9, 1.3, [("text", "the laws: every material"),
                                      ("math", r"\nabla\cdot\mathbf{D} = \rho_\mathrm{f},\quad \nabla\cdot\mathbf{B} = 0"),
                                      ("math", r"\nabla\times\mathbf{E} = -\partial\mathbf{B}/\partial t"),
                                      ("math", r"\nabla\times\mathbf{H} = \mathbf{J}_\mathrm{f} + \partial\mathbf{D}/\partial t")],
        gap=0.28)
    box(c, (1.85, 0.45), 2.5, 1.3, [("text", "the model: one material"),
                                     ("math", r"\mathbf{D} = \kappa\varepsilon_0\mathbf{E}"),
                                     ("math", r"\mathbf{B} = \mu_\mathrm{r}\mu_0\mathbf{H}"),
                                     ("math", r"\mathbf{J}_\mathrm{f} = \sigma\mathbf{E}")],
        color="accent", tone=0.88, gap=0.28)
    box(c, (0.05, -0.95), 1.6, 0.45, [("text", "the fields E and B")])
    c.arrow((-1.2, -0.22), (-0.4, -0.7), color="ink", width=style.CURVE)
    c.arrow((1.3, -0.22), (0.5, -0.7), color="ink", width=style.CURVE)
