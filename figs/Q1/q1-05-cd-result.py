"""Q1, Chapter 5, fig:xry-cd-result. The simulated record of lab:xry-cd-grating: sin(theta_n) from tan(theta_n) =
D_n/(2L) against n lambda with lambda = 650 nm, for the CD (orders 1 and 2, L = 80.0 mm) and the DVD (order 1,
L = 60.0 mm). The lines have the slopes 1/d of the nominal track pitches, 1.6 um (ECMA-130) and 0.74 um (ECMA-267);
the shaded wedges are their tolerances, 1.5 to 1.7 um and 0.71 to 0.77 um. A grating has an order only where
sin(theta) <= 1, the dotted line."""

import math

from phb.figlib import WIDE, figure, style  # noqa: E402
from phb.figlib import physics as ph  # noqa: E402

ALT = ("A plot of the sine of the angle, from 0 to 1, against n times lambda in micrometres, from 0 to 1.5. A "
       "dotted horizontal line at 1 is labelled sine theta = 1. A thin shaded wedge from the origin rises to the "
       "right across the plot, with a solid line in its middle labelled CD 1.6 micrometres; two dots lie on it, at "
       "0.65 and 0.41 and at 1.30 and 0.82. A steeper thin wedge from the origin, with a dashed line in its middle "
       "labelled DVD 0.74 micrometres, ends at the dotted line near 0.74; one open circle lies on it at 0.65 and 0.89.")

LAM = 0.650                                     # um
CD = [(1, 80.0, 71.0), (2, 80.0, 228.5)]        # order, L (mm), D_n (mm)
DVD = [(1, 60.0, 229.0)]


def sin_theta(L: float, D: float) -> float:
    return D / math.hypot(D, 2 * L)


assert [f"{sin_theta(L, D):.3f}" for _, L, D in CD + DVD] == ["0.406", "0.819", "0.886"]


@figure("q1-05-cd-result", size=(WIDE, 2.6), alt=ALT)
def cd_result(c):
    g = ph.Frame(c, (0, 1.5), (0, 1.1), box=(0, 0, 5.2, 3.0))
    g.axes(r"n\lambda", r"\sin\theta", "µm", "", xticks=[0, 0.5, 1, 1.5], yticks=[0, 0.2, 0.4, 0.6, 0.8, 1])
    c.region([g(0, 0), g(1.5, 1.5 / 1.7), g(1.5, 1.0)], color="series1", k=0.8, edge=None)
    c.region([g(0, 0), g(0.77, 1.0), g(0.71, 1.0)], color="series2", k=0.8, edge=None)
    g.curve(lambda x: x / 1.6, 0, 1.5, color="series1", width=style.VECTOR, n=2)
    g.curve(lambda x: x / 0.74, 0, 0.74, color="series2", width=style.VECTOR, dash="dashed", n=2)
    c.segment(g(0, 1), g(1.5, 1), color="ink", width=style.CTRL, dash="dotted")
    c.label(g(1.5, 1), r"\sin\theta = 1", pos="above left", gap=3)
    for n, L, D in CD:
        g.point(n * LAM, sin_theta(L, D), color="series1", r=2.0)
    for n, L, D in DVD:
        g.point(n * LAM, sin_theta(L, D), color="series2", hollow=True, r=2.2)
    c.text(g(1.1, 1.1 / 1.6), "CD 1.6 µm", pos="below right", color="series1", gap=5)
    c.text(g(0.3, 0.3 / 0.74), "DVD 0.74 µm", pos="above left", color="series2", gap=5)
