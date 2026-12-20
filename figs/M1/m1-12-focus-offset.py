"""M1, Chapter 12, fig:focus-offset. The offset of the focus is of first order in e, the flattening of second order.

For an ellipse of eccentricity e, the focus is off the centre by c/a = e, and the ellipse is flattened by
1 - b/a = 1 - sqrt(1 - e^2), close to e^2/2 for small e. (a) Both against e on linear scales. (b) Both on logarithmic
scales, where they are lines of slope 1 and (for small e) slope 2. The mark is Mars, from the perihelion and the
aphelion distances that Horizons gives for its orbit on 1 January 2025 (the numbers of Section 12.1). The program
checks a = 1.5237 au, e = 0.0934, 1 - b/a = 0.0044 and ae = 0.142 au.
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style

RP, RA = 1.38137, 1.66610          # au, Mars, Horizons, 2025-01-01
A = (RP + RA) / 2
E = (RA - RP) / (RA + RP)
FLAT = 1 - math.sqrt(1 - E * E)
assert round(A, 4) == 1.5237 and round(E, 4) == 0.0934 and round(FLAT, 4) == 0.0044 and round(A * E, 3) == 0.142


def flat(e):
    return 1 - math.sqrt(1 - e * e)


ALT = ("Two graphs against the eccentricity e. Two curves: c over a, the offset of the focus, a straight line equal "
       "to e; and 1 minus b over a, the flattening, which stays well below the line and rises steeply only near "
       "e = 1. Left: linear scales from 0 to 1. Right: logarithmic scales, where the offset is a line of slope 1 and "
       "the flattening is close to a line of slope 2 for small e. A dashed line marks Mars at e = 0.0934: offset "
       "0.0934, flattening 0.0044.")

L = math.log10


@figure("m1-12-focus-offset", size=(FULL, 2.4), panels=2, share=False, aspect="auto", alt=ALT)
def focus_offset(pa, pb):
    pa.view(-0.2, 1.3, -0.2, 1.22)
    pa.axes(0, 1, 0, 1, xlabel="e", ylabel="", xticks=(0, 0.5, 1), yticks=(0.5, 1), over=0.1)
    pa.function(lambda e: e, 0, 1, color="accent", width=style.CURVE)
    pa.function(flat, 0, 0.99999, n=400, color="ink", width=style.VECTOR)
    pa.label((0.62, 0.62), "c/a = e", pos="above left", size="footnotesize", color="accent")
    pa.label((0.8, flat(0.8)), "1 - b/a", pos="below right", size="footnotesize")
    pa.segment((E, 0), (E, 1), color="muted", width=style.CTRL, dash="dashed")
    pa.label((E, 0.9), "Mars", pos="right", size="footnotesize", math=False)
    pa.point((E, E), r=1.9, color="accent")
    pa.point((E, FLAT), r=1.9)
    pa.caption = "linear scales"

    x0, x1, y0, y1 = -2, 0, -4, 0
    pb.view(x0 - 0.55, x1 + 0.4, y0 - 0.6, y1 + 0.45)
    pb.axes(x0, x1, y0, y1, xlabel="e", ylabel="", xticks=(-2, -1, 0), yticks=(-4, -3, -2, -1, 0),
            xticklabels=["0.01", "0.1", "1"], yticklabels=["10^{-4}", "10^{-3}", "0.01", "0.1", "1"],
            origin=(x0, y0), zero="", over=0.12)
    les = np.linspace(x0, x1, 300)
    pb.curve(np.column_stack([les, les]), color="accent", width=style.CURVE)
    pts = [(le, L(flat(10 ** le))) for le in les if L(flat(10 ** le)) >= y0]
    pb.path(pts, color="ink", width=style.VECTOR)
    pb.segment((L(E), y0), (L(E), L(E)), color="muted", width=style.CTRL, dash="dashed")
    pb.point((L(E), L(E)), r=1.9, color="accent")
    pb.point((L(E), L(FLAT)), r=1.9)
    pb.label((L(E), L(E)), f"{E:.4f}", pos="left", size="footnotesize", color="accent")
    pb.label((L(E), L(FLAT)), f"{FLAT:.4f}", pos="right", size="footnotesize")
    pb.label((-0.75, -0.75), r"\text{slope } 1", pos="above left", size="footnotesize", color="accent")
    pb.label((-0.6, L(flat(10 ** -0.6))), r"\text{slope } 2", pos="below right", size="footnotesize")
    pb.caption = "logarithmic scales"
