"""M2, Chapter 5, fig:chn-shapes. All the modes of the chains of N = 1 to 5 masses with fixed ends: row N has N
panels, for n = 1 to N. The dots are u_j = sin(j n pi/(N + 1)) (eq:chn-sine-shape) and the thin curve is
sin(n pi x/L), L = (N + 1)a, through zero at both walls."""

from _m2_05 import mode_panel
from phb.figlib import FULL, figure
from phb.figlib import physics as ph

ALT = ("A triangle of small panels in five rows. Row N, for N from 1 to 5, has N panels, the modes 1 to N of a chain "
       "of N masses between two walls. Each panel shows a dot for each mass and a thin sine curve through the dots "
       "that is zero at both walls. Down the first column the dots lie on one arch; down the second column on one "
       "up and one down half wave; and so on: mode n always has n half waves. In the last panel of each row, the "
       "highest mode, the dots alternate up and down.")


@figure("m2-05-shapes", size=(FULL, 3.4), alt=ALT)
def shapes(c):
    W, H, GX, GY = 1.8, 0.62, 0.22, 0.3
    x0 = 0.9
    c.view(0, x0 + 5 * W + 4 * GX + 0.05, -0.05, 5 * (H + GY) + 0.35)
    for N in range(1, 6):
        yb = (5 - N) * (H + GY) + GY / 2
        c.label((x0 - 0.15, yb + H / 2), f"N = {N}", pos="left")
        for n in range(1, N + 1):
            xb = x0 + (n - 1) * (W + GX)
            f = ph.Frame(c, (0, N + 1), (-1.1, 1.1), box=(xb, yb, xb + W, yb + H))
            mode_panel(c, f, N, n, r=1.8)
    for n in range(1, 6):
        c.label((x0 + (n - 1) * (W + GX) + W / 2, 5 * (H + GY) + 0.05), f"n = {n}", pos="above")
