"""E1, Chapter 3, fig:gau-exr-div-field. The field of the exercise exr:gau-div-plane, E = (alpha x, beta y, 0) with
alpha = 3.0e3 N/(C m) and beta = -1.0e3 N/(C m), drawn as arrows in the plane z = 0 over -1 m to 1 m. The arrows are
scaled to the largest field in the drawing. The divergence alpha + beta is the same everywhere (assert by a finite
difference)."""

import numpy as np

from phb.figlib import figure, style

AL, BE = 3.0e3, -1.0e3


def f(x, y):
    return AL * x, BE * y


h = 1e-4
for x, y in ((0.3, -0.2), (-0.7, 0.5)):
    d = (f(x + h, y)[0] - f(x - h, y)[0] + f(x, y + h)[1] - f(x, y - h)[1]) / (2 * h)
    assert abs(d - (AL + BE)) < 1e-6

ALT = ("An arrow map of a field in the plane over a square from minus 1 to 1 metre. The arrows point away from the "
       "vertical axis, strongly, and toward the horizontal axis, more weakly: the field spreads out along x and "
       "comes together along y.")


@figure("e1-03-exr-div-field", size=(2.6, 2.4), alt=ALT)
def divf(c):
    g = np.linspace(-0.9, 0.9, 6)
    rows = (-0.85, -0.55, -0.25, 0.25, 0.55, 0.85)  # no row at y = +-0.18, where the arrows would hit the tick labels
    s = 0.15 / AL
    for x in g:
        for y in rows:
            vx, vy = f(x, y)
            if abs(vx) + abs(vy) < 1e-9:
                c.point((x, y), r=1.0)
                continue
            c.arrow((x - s * vx, y - s * vy), (x + s * vx, y + s * vy), color="ink", width=style.CTRL)
    c.axes(-1.2, 1.2, -1.2, 1.2, xlabel=r"x\ (\mathrm{m})", ylabel=r"y\ (\mathrm{m})", xticks=(-1, 1), yticks=(-1, 1))
