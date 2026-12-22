"""B1, Chapter 5, fig:bik-lab-setup, lab:bik-riderless. The riderless lab from above, not to scale, the run going
to the right. The bicycle is pushed from the left and let go at the release line; a line 2 m after it gives the
speed, and chalk lines every 5 m after that give the distance before the fall. The run of 30 m ends on grass. A
phone in a clamp on the frame records the roll rate, a phone on a tripod behind the release line films the run, and
the friend stands to the side at the end. The drawing is in arbitrary units: 1 unit for 2 m before the first 5 m
line, then 0.9 unit for each 5 m."""

import sys
from pathlib import Path

from phb.figlib import figure
from phb.figlib import physics as ph

sys.path.insert(0, str(Path(__file__).parent))
from _b1_05 import top  # noqa: E402

X0, X2 = 1.0, 2.0                                    # the release line and the line 2 m after it
XS = [X2 + 0.9 * k for k in range(1, 6)]             # the lines at 7, 12, 17, 22 and 27 m
XEND = X0 + 2.0 + 0.9 * 28 / 5                       # the end of the run, 30 m after the release line
assert len(XS) == 5 and XS[-1] < XEND

ALT = ("A long straight run seen from above, with the motion to the right. On the left, a tripod with a phone stands "
       "behind a bicycle, which is drawn from above and points to the right. A small rectangle on the frame is the "
       "phone in its clamp. A line across the run marks the release, and a second line 2 metres after it; then five "
       "more lines follow, with 5 metres between them. At the right end, after 30 metres, is an area of grass. A "
       "small circle below the run, near its end, is the friend.")


@figure("b1-05-lab-setup", size=(4.4, 1.5), alt=ALT)
def lab_setup(c):
    y0, y1 = -0.45, 0.45
    c.path([(0.0, y0), (XEND, y0)], color="ink", width=0.8)
    c.path([(0.0, y1), (XEND, y1)], color="ink", width=0.8)
    c.region([(XEND, y0 - 0.15), (XEND + 0.9, y0 - 0.15), (XEND + 0.9, y1 + 0.15), (XEND, y1 + 0.15)],
             color="series3", k=0.7)
    c.label((XEND + 0.45, 0.0), "grass", math=False, pos="center")
    for x in [X0, X2] + XS:
        c.path([(x, y0), (x, y1)], color="muted", width=0.9)
    c.label((X0, y1), "release", math=False, pos="above")
    ph.dimension(c, (X0, y0), (X2, y0), r"2\ \mathrm{m}", offset=-0.22)
    ph.dimension(c, (XS[0], y0), (XS[1], y0), r"5\ \mathrm{m}", offset=-0.22)
    ph.dimension(c, (X0, y1), (XEND, y1), r"30\ \mathrm{m}", offset=0.42)
    top(c, (0.12, 0.0), psi=-90.0, s=0.8)
    c.path([(0.42, -0.05), (0.58, -0.05), (0.58, 0.05), (0.42, 0.05)], color="ink", width=0.8, closed=True,
           fill="white")
    c.path([(-0.75, -0.12), (-0.55, 0.0), (-0.75, 0.12)], color="ink", width=0.8)
    c.path([(-0.75, 0.0), (-0.55, 0.0)], color="ink", width=0.8)
    c.point((-0.55, 0.0), r=2.2)
    c.label((-0.75, 0.0), "tripod", math=False, pos="left")
    c.circle((XEND - 0.6, y0 - 0.3), 0.12, color="ink", width=1.0, fill="white")
    c.label((XEND - 0.75, y0 - 0.3), "friend", math=False, pos="left")
    c.view(-1.5, XEND + 0.95, -0.95, 1.15)
