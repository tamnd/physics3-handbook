"""R1, Chapter 3, fig:tdl-rod and der:tdl-contraction. A rod of length L0 at rest on the platform and a clock that
passes it at v = 0.6c, so gamma = 1.25 and the rod is 0.8 L0 long in the frame of the clock.

Each panel has two rows: the clock at the rear end of the rod (start) and at its front end (end).
(a) The frame of the platform: the rod is L0 long and the clock moves to the right; the trip takes L0/v and the clock
advances L0/(gamma v).
(b) The frame of the clock: the rod moves to the left and is L0/gamma = 0.8 L0 long; its two ends pass the clock
L0/(gamma v) apart. Both panels use one scale and one window.
"""

from _r1_03 import G_T

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

L0 = 2.4                          # the rod in the drawing
L1 = L0 / G_T                     # its length in the frame of the clock
Y0, Y1 = 0.75, 0.0                # the rows: start and end
WIN = (-L1 - 0.7, L0 + 0.4, -0.75, Y0 + 0.5)
assert abs(L1 / L0 - 0.8) < 1e-12

ALT = ("Two panels, one above the other, each with two rows: the start above and the end below. In the first, the "
       "frame of the platform, a rod of length L0 lies at rest. At the start a clock at its left end reads 0 and "
       "moves to the right at 0.6 c. At the end the clock is at the right end and reads L0 over gamma v. In the "
       "second, the frame of the clock, the clock stays at one place and the rod moves to the left. The rod is L0 "
       "over gamma long, 0.8 L0. At the start its left end is at the clock, which reads 0. At the end its right end "
       "is at the clock, which reads L0 over gamma v.")


def rod(c, x0, x1, y):
    c.rounded_rect(x0, y - 0.05, x1, y + 0.05, 0.02, color="ink", width=ph.PART, fill="white")


def clock(c, x, y, read):
    c.point((x, y + 0.24), color="accent", r=3.4)
    c.label((x, y + 0.24), read, pos="above", color="accent", gap=5)


@figure("r1-03-rod", size=(FULL, 3.2), panels=2, cols=1, alt=ALT)
def rod_plot(a, b):
    for c in (a, b):
        c.view(*WIN)
        c.text((WIN[0], Y0), "start", pos="right")
        c.text((WIN[0], Y1), "end", pos="right")
    # (a) the frame of the platform
    for y in (Y0, Y1):
        rod(a, 0.0, L0, y)
    clock(a, 0.0, Y0, "0")
    a.arrow((0.15, Y0 + 0.24), (0.7, Y0 + 0.24), color="accent", width=style.VECTOR, label=r"v = 0.6c", pos="right")
    clock(a, L0, Y1, r"L_0/(\gamma v)")
    ph.dimension(a, (0.0, -0.35), (L0, -0.35), r"L_0", offset=-0.0001, ext=False)
    a.caption = "the frame of the platform"
    # (b) the frame of the clock
    rod(b, 0.0, L1, Y0)
    clock(b, 0.0, Y0, "0")
    b.arrow((L1 + 0.1, Y0 + 0.24), (L1 - 0.45, Y0 + 0.24), color="ink", width=style.VECTOR, label=r"v", pos="left")
    rod(b, -L1, 0.0, Y1)
    clock(b, 0.0, Y1, r"L_0/(\gamma v)")
    ph.dimension(b, (-L1, -0.35), (0.0, -0.35), r"L_0/\gamma = 0.8L_0", offset=-0.0001, ext=False)
    b.caption = "the frame of the clock"
