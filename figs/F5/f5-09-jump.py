"""F5, Chapter 9, fig:bvp-jump. The ground level of the square well of the LED, with grid points on the walls.

(a) A sketch of the potential near the wall at w/2 = 1.5 nm on a grid of step h = 0.1 nm: -0.5 eV inside, 0 outside,
and on the wall point either 0 (open circle) or the mean -0.25 eV (accent dot); a thin dashed line at 1.45 nm marks
where the grid with V = 0 on the wall seems to end. (b) As Example_jump of wells_test.go (hamiltonian, eigenvalue
and square_levels of _f5_09): log10 of the error of the ground level against log10 h for 200, 400, ..., 3200
intervals on [-10, 10] nm, with V = 0 on the wall points (open circles), with the mean (accent dots), and the shift
of a well narrower by h from the matching condition (dashed). The first falls as h, the second as h^2.
"""

import math

from _f5_09 import eigenvalue, hamiltonian, square_levels, well_c

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

C, V0, W = well_c(), 0.5, 3.0
E0, _ = square_levels(V0, W, C)
assert f"{E0:.6f}" == "-0.389829"


def wall(on_wall):
    def v(z):
        d = abs(z) - W / 2
        if abs(d) < 1e-9:
            return on_wall
        if d < 0:
            return -V0
        return 0.0
    return v


ROWS = []
for n in (200, 400, 800, 1600, 3200):
    d, e, h = hamiltonian(wall(0.0), C, -10, 10, n - 1)
    dm, em, _ = hamiltonian(wall(-V0 / 2), C, -10, 10, n - 1)
    ROWS.append((h, eigenvalue(d, e, 0) - E0, eigenvalue(dm, em, 0) - E0))
assert [f"{v:.3e}" for v in ROWS[0][1:]] == ["4.878e-03", "1.347e-04"]
assert [f"{v:.3e}" for v in ROWS[3][1:]] == ["6.150e-04", "2.110e-06"]
assert f"{square_levels(V0, W - 0.1, C)[0] - E0:.3e}" == "5.090e-03"
assert f"{ROWS[3][1] / ROWS[3][2]:.0f}" == "291"
NARROW = [(x, square_levels(V0, W - 10 ** x, C)[0] - E0) for x in [-2.35 + 0.05 * i for i in range(30)]]


def lg(v):
    return math.log10(abs(v))


ALT = ("Two plots side by side. Left, a sketch of the potential energy from -0.6 to 0.1 eV against z from 1.15 to "
       "1.85 nm. A black line runs at -0.5 up to z = 1.5, rises straight up there, and runs on at 0. Black dots sit "
       "on it at steps of 0.1 nm: three at -0.5 to the left, three at 0 to the right. On the wall point at 1.5 an "
       "open circle sits at 0 and an accent dot at -0.25. A thin dashed vertical line at 1.45 marks where the grid "
       "seems to end. Right, log10 of the error of the ground level, from -6.5 to -2, against h from 0.005 to 0.15 "
       "nm on a logarithmic scale. Open circles fall along a line of slope 1, from about -2.3 at h = 0.1 to about "
       "-3.5 at h = 0.006, and lie on a dashed line just above them. Accent dots fall along a steeper line of "
       "slope 2, from about -3.9 at h = 0.1 to about -6.3.")


@figure("f5-09-jump", size=(FULL, 2.4), panels=2, share=False, alt=ALT)
def jump_fig(a, b):
    g = ph.Frame(a, (1.15, 1.88), (-0.62, 0.12), box=(0, 0, 2.3, 1.8))
    g.axes("z", "V", "nm", "eV", xticks=[1.2, 1.3, 1.4, 1.5, 1.6, 1.7, 1.8],
           xticklabels=["1.2", "", "1.4", "1.5", "1.6", "", "1.8"], yticks=[-0.5, -0.25, 0], grid=False,
           xat=-0.62, yat=1.15)
    a.polyline([g(1.15, -0.5), g(1.5, -0.5), g(1.5, 0), g(1.88, 0)], color="ink", width=style.CURVE)
    a.segment(g(1.45, -0.6), g(1.45, 0.08), color="muted", width=style.CTRL, dash="dashed")
    for z in (1.2, 1.3, 1.4):
        g.point(z, -0.5, r=1.9)
    for z in (1.6, 1.7, 1.8):
        g.point(z, 0, r=1.9)
    g.point(1.5, 0, r=2.2, hollow=True)
    g.point(1.5, -0.25, r=2.2, color="accent")
    a.label(g(1.52, 0.0), "V = 0", pos="above right")
    a.text(g(1.53, -0.25), "mean", pos="right", color="accent")
    a.label(g(1.45, 0.08), "w/2 - h/2", pos="left", color="mutedtext")
    a.caption = "the wall point, $h = 0.1$ nm"
    h = ph.Frame(b, (-2.4, -0.75), (-6.7, -1.8), box=(0, 0, 2.3, 1.8))
    h.axes("h", "\\log_{10}\\lvert\\text{error}\\rvert", "nm", "", xticks=[-2, -1.5, -1],
           xticklabels=["0.01", "", "0.1"], yticks=[-6, -5, -4, -3, -2], grid=False, xat=-6.7, yat=-2.4)
    h.curve(([x for x, _ in NARROW], [lg(v) for _, v in NARROW]), color="ink", width=style.CTRL, dash="dashed")
    for hh, e, em in ROWS:
        h.point(math.log10(hh), lg(e), r=1.9, hollow=True)
        h.point(math.log10(hh), lg(em), r=1.9, color="accent")
    b.label(h(-1.5, -2.6), "V = 0", pos="above left")
    b.text(h(-1.4, -4.9), "mean", pos="below right", color="accent")
    b.caption = "the error of the ground level"
