"""M1, Chapter 4, fig:sledge-angle. The pull that keeps a sledge moving at constant speed against the angle of the rope.

Left: the sledge with its free-body diagram: tension F_T at the angle phi above the snow, weight, normal force and
kinetic friction. Right: the pull F_T(phi) = mu_k m g / (cos phi + mu_k sin phi), as a share of the level pull mu_k m g,
for mu_k = 0.10 and mu_k = 0.50. Each curve has its least value 1/sqrt(1 + mu_k^2) at tan phi = mu_k: 5.7 degrees and
26.6 degrees.
"""

import math

from _m1_04 import FRICTION, NORMAL, TENSION, WEIGHT, Frame, add, force, ground, mul, polar

from phb.figlib import FULL, figure, style, tint


def share(phi, mu):
    r = math.radians(phi)
    return 1 / (math.cos(r) + mu * math.sin(r))


MUS = [0.10, 0.50]
assert abs(math.degrees(math.atan(0.1)) - 5.71) < 0.01 and abs(share(math.degrees(math.atan(0.5)), 0.5) - 0.8944) < 1e-4

ALT = ("Left: a sledge on snow pulled by a rope at the angle phi above the snow, with four forces: the tension along "
       "the rope, the weight down, the normal force up, and the friction backward. Right: a graph of the pull needed, "
       "as a share of the pull on a level rope, against the angle of the rope from 0 to 60 degrees, for two "
       "coefficients of friction, 0.10 and 0.50. Each curve dips a little below 1 and has its lowest point at the "
       "angle whose tangent is the coefficient, then rises.")


@figure("m1-04-sledge-angle", size=(FULL, 2.4), panels=2, ratios=(1.0, 1.15), share=False, alt=ALT)
def sledge(a, b):
    ground(a, -2.2, 2.6, 0)
    a.polygon([(-1.2, 0.18), (1.0, 0.18), (1.0, 0.5), (-1.2, 0.5)], fill=tint("series2", 0.8), color="ink",
              width=style.VECTOR)
    a.path([(-1.3, 0.05), (1.1, 0.05), (1.35, 0.3)], color="ink", width=style.VECTOR)
    for x in (-0.9, 0.7):
        a.segment((x, 0.05), (x, 0.18), color="ink", width=style.VECTOR)
    phi = 30.0
    start = (1.0, 0.4)
    a.segment(start, add(start, polar(1.6, phi)), color="muted", width=style.CTRL)
    c0 = (0, 0.35)
    force(a, add(start, polar(0.05, phi)), polar(1.3, phi), "\\mathbf{F}_T", color=TENSION, pos="above left")
    force(a, c0, (0, -1.3), "\\mathbf{F}_g", color=WEIGHT, pos="right")
    force(a, (-0.4, 0.05), (0, 1.0), "\\mathbf{F}_N", color=NORMAL, pos="left")
    force(a, (-1.3, 0.12), (-0.5, 0), "\\mathbf{F}_{f,k}", color=FRICTION, pos="left")
    a.arc(start, 0.7, 0, phi, color="ink", width=style.CTRL)
    a.label(add(start, polar(0.7, phi / 2)), "\\phi", pos="right", size="footnotesize")

    f = Frame(b, (0, 60), (0.8, 1.6), (0, 0, 7.0, 4.2))
    f.axes(xlabel="\\phi\\,(^\\circ)", ylabel="F_T/(\\mu_k m g)", xticks=[0, 10, 20, 30, 40, 50, 60],
           yticks=[0.8, 1.0, 1.2, 1.4, 1.6])
    for mu, col, dash in ((0.10, "series1", "solid"), (0.50, "series3", "dashed")):
        b.curve(f.fn(lambda p: share(p, mu), 0, 60), color=col, dash=dash)
        pm = math.degrees(math.atan(mu))
        b.point(f(pm, share(pm, mu)), color=col, r=2.0)
    b.label(f(60, share(60, 0.10)), "\\mu_k = 0.10", pos="left", size="footnotesize", color="series1")
    b.label(f(42, 0.86), "\\mu_k = 0.50", pos="right", size="footnotesize", color="series3")
