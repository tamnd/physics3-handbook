"""E1, Chapter 12, fig:mxw-bound-density. Where the bound charge density rho_b = -div P (eq:mxw-bound-density) comes
from. A polarized slab is cut into four equal cells along x. Each cell carries the bound charge -P on its left face
and +P on its right face (eq:cap-bound, per area), so the net charge on a face between two cells is
P(left cell) - P(right cell). (a) Uniform P = 2 (in any unit): the inner faces carry nothing, and the charge sits on
the two outer faces, -2 and +2. (b) P = 1, 2, 3, 4: each inner face carries -1, so the bound charge inside the slab
is negative where P grows, as -dP/dx < 0 says; the outer faces carry -1 and +4, and the total is zero. Each sign
stands for one unit of charge."""

from phb.figlib import FULL, figure, style

ALT = ("Two panels, each a slab cut into four cells side by side, with an arrow of P in each cell. Plus and minus "
       "signs on the faces between the cells give the bound charge, one sign per unit. (a) The four arrows of P "
       "are equal. Two minus signs sit on the left outer face and two plus signs on the right outer face, and the "
       "inner faces carry no charge. (b) The arrows grow from left to right, as 1, 2, 3 and 4. Each inner face "
       "carries one minus sign, the left outer face one minus sign, and the right outer face four plus signs.")

W = 0.6
X0 = -1.2
H = 0.45
GAP = 0.19


def slab(c, ps):
    c.view(-1.6, 1.6, -0.95, 0.85)
    n = len(ps)
    for i, p in enumerate(ps):
        x = X0 + i * W
        c.region([(x, -H), (x + W, -H), (x + W, H), (x, H)], color="muted", k=0.9, edge="muted")
        xm = x + W / 2
        c.arrow((xm - 0.06 * p, 0), (xm + 0.06 * p, 0), color="ink", width=style.CURVE)
    for j in range(n + 1):
        left = ps[j - 1] if j > 0 else 0
        right = ps[j] if j < n else 0
        q = left - right
        sign, col = ("+", "accent") if q > 0 else ("−", "ink")
        x = X0 + j * W
        for k in range(abs(q)):
            y = (k - (abs(q) - 1) / 2) * GAP
            c.text((x, y), sign, color=col, size="footnotesize", halo=True)
    c.label((X0 + W / 2, H), r"\mathbf{P}", pos="above")


@figure("e1-12-bound-density", size=(FULL, 1.9), panels=2, cols=2, alt=ALT)
def bound_density(a, b):
    slab(a, (2, 2, 2, 2))
    a.caption = "uniform P: charge on the faces"
    slab(b, (1, 2, 3, 4))
    b.caption = "growing P: charge inside"
