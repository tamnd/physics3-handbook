"""M2, Chapter 5, fig:chn-mirror. The five modes of a chain of five masses, u_j = sin(j n pi/6), with the dashed mirror
line through block 3. Top row: modes 1, 3, 5, symmetric. Bottom row: modes 2 and 4, antisymmetric, block 3 at rest."""

from _m2_05 import mode_panel
from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("Five small panels, the modes of a chain of five masses between two walls, each with a vertical dashed line "
       "through the middle block. Top row, the modes 1, 3 and 5: each side is the mirror image of the other. "
       "Bottom row, the modes 2 and 4: each side is the mirror image of the other turned upside down, and the "
       "middle block sits on the axis.")

N = 5


@figure("m2-05-mirror", size=(FULL, 2.3), alt=ALT)
def mirror(c):
    W, H, G = 1.55, 0.75, 0.25
    c.view(-0.1, 3 * W + 2 * G + 0.1, -0.1, 2 * H + 1.0)
    for row, ns in ((1, (1, 3, 5)), (0, (2, 4))):
        x0 = 0 if row else (W + G) / 2
        yb = row * (H + 0.5)
        for i, n in enumerate(ns):
            xb = x0 + i * (W + G)
            f = ph.Frame(c, (0, N + 1), (-1.1, 1.1), box=(xb, yb, xb + W, yb + H))
            c.path([f(3, -1.25), f(3, 1.25)], color="accent", width=style.CTRL, dash="dashed")
            mode_panel(c, f, N, n, r=2.0)
            c.text((xb + W / 2, yb + H + 0.02), f"mode {n}", pos="above")
