"""E1, Chapter 12, fig:mxw-mis-c-defined, for mis:mxw-c-defined. What is measured and what follows, then and now.
(a) 1856 (xp:mxw-weber-kohlrausch): eps0 from the force between charges at rest and mu0 from the force between
currents are measured, and the speed 1/sqrt(mu0 eps0) follows. (b) Since 2019: c = 299 792 458 m/s is exact (since
1983) and defines the metre, mu0 is measured, and eps0 = 1/(mu0 c^2) follows."""

from _e1_12 import box

from phb.figlib import FULL, figure, style

ALT = ("Two diagrams of boxes. (a) 1856: a box for the force between charges at rest gives epsilon nought, and a "
       "box for the force between currents gives mu nought; arrows from both lead to a box in the accent colour, "
       "c equal to 1 over the root of mu nought epsilon nought, which is the result. (b) Since 2019: a box says "
       "that c is exactly 299 792 458 metres per second, and a box says that mu nought is measured; arrows from "
       "both lead to a box in the accent colour, epsilon nought equal to 1 over mu nought c squared, which is the "
       "result.")


def diagram(p, left, right, out):
    p.view(-1.8, 1.8, -1.05, 1.0)
    box(p, (-0.9, 0.52), 1.72, 0.76, left, gap=0.2)
    box(p, (0.9, 0.52), 1.72, 0.76, right, gap=0.2)
    box(p, (0, -0.65), 1.7, 0.5, out, color="accent", tone=0.86)
    p.arrow((-0.6, 0.1), (-0.25, -0.38), color="ink", width=style.CURVE)
    p.arrow((0.6, 0.1), (0.25, -0.38), color="ink", width=style.CURVE)


@figure("e1-12-mis-c-defined", size=(FULL, 2.0), panels=2, cols=2, alt=ALT)
def mis_c_defined(a, b):
    diagram(a, [("text", "charges at rest"), ("math", r"\varepsilon_0")],
            [("text", "currents"), ("math", r"\mu_0")],
            [("math", r"c = 1/\sqrt{\mu_0\varepsilon_0}")])
    a.caption = "1856: c is measured"
    diagram(b, [("text", "exact,"), ("text", "defines the metre"), ("math", r"c = 299\,792\,458\ \mathrm{m/s}")],
            [("text", "measured"), ("math", r"\mu_0")],
            [("math", r"\varepsilon_0 = 1/(\mu_0 c^2)")])
    b.caption = "since 2019: c is exact"
