"""M2, Chapter 6, fig:weq-two-kinds. A transverse pulse and a longitudinal pulse on a long spring.

Rows of coils, one mark per coil. (a) Transverse: each coil moves up and down, at right angles to the spring, and the
bump moves along it. (b) Longitudinal: each coil x_i moves along the
spring by s(x_i) = DL gauss(x_i - 3) (a smooth push to +x), so the coils crowd together where ds/dx < 0 and spread
where ds/dx > 0; the region of crowded coils moves along it.
"""

import numpy as np

from _m2_06 import gauss

from phb.figlib import FULL, figure, style

ALT = ("(a) A row of short vertical marks for the coils of a spring, with a bump in the middle where the coils are "
       "lifted. A short double arrow, up and down, shows how one coil moves, and a long arrow to the right shows how "
       "the bump moves. (b) A row of tall vertical marks for the coils, evenly spaced except in the middle, where "
       "the coils are closer together on one side and farther apart on the other. A short double arrow, left and "
       "right, shows how one coil moves, and a long arrow to the right shows how the crowded region moves.")

L, DX, W = 6.0, 0.12, 0.6
WL, DL = 1.0, 0.45


@figure("m2-06-two-kinds", size=(FULL, 2.0), panels=2, share=False, alt=ALT)
def two_kinds(a, b):
    xs = np.arange(0.06, L, DX)
    ys = 0.45 * gauss(xs - 3.0, W)
    for x, y in zip(xs, ys):
        a.segment((x, y - 0.12), (x, y + 0.12), color="ink", width=0.9)
    a.path([(x, 0.45 * float(gauss(x - 3.0, W))) for x in np.linspace(0, L, 200)], color="muted", width=0.5)
    a.arrow((3.0, 0.9), (4.6, 0.9), color="ink")
    a.text((3.8, 0.9), "wave", pos="above")
    a.arrow((1.2, -0.25), (1.2, 0.35), color="accent", both=True)
    a.text((1.2, -0.25), "coil", pos="below", color="accent")
    a.view(-0.2, L + 0.2, -0.8, 1.35)
    a.caption = "transverse"

    s = DL * gauss(xs - 3.0, WL)
    for x in xs + s:
        b.segment((x, -0.25), (x, 0.25), color="ink", width=0.9)
    b.arrow((3.0, 0.9), (4.6, 0.9), color="ink")
    b.text((3.8, 0.9), "wave", pos="above")
    b.arrow((0.9, -0.45), (1.5, -0.45), color="accent", both=True)
    b.text((1.2, -0.45), "coil", pos="below", color="accent")
    b.segment((0, -0.32), (L, -0.32), color="muted", width=style.CONSTR)
    b.view(-0.2, L + 0.2, -0.8, 1.35)
    b.caption = "longitudinal"
