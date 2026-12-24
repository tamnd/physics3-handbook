"""S15, Chapter 3, fig:kpe-launcher (sec:kpe-springs), the still of the moving figure kpe-spring at its start values.
A level spring launcher on a table (LA_* of _s15_03b.py, not to scale). (a) before: a catch holds the ball against
the spring, squashed by x from its natural length (the dotted line); the bars show U_s = 0.50 J and no K. (b) after:
the spring is back at its natural length and the ball has left the tube with the speed v (an open arrow); the bars
show K = 0.50 J and no U_s. The bars carry no numbers: both stand 0.50 J high on one scale. The launcher is level, so
U_g does not change and has no bar.
"""

from _s15_03a import open_arrow
from _s15_03b import LA_US, stage_bars, tube_launcher

from phb.figlib import figure, style
from phb.figlib import physics as ph

R = 0.17          # the ball
L = 2.3           # the tube
NAT = 1.35        # the natural length of the spring in the drawing
CMP = 0.55        # the compression in the drawing (not to scale)
DX = 3.3          # the shift of panel (b)
TY = 1.25         # the table top
S = 1.7           # drawing units per joule for the bars

ALT = ("Two panels side by side, each with a level tube on a table top, closed on the left by a hatched plate, with "
       "a spring inside it along its axis. (a) before: the spring is squashed by x, marked by a double arrow from a "
       "dotted line at its natural length to its end. A ball sits against the spring, held by a small catch. Below, "
       "a bar chart has no bar K and a tall bar U_s. (b) after: the spring reaches the dotted line, and the ball is "
       "outside the open end of the tube with an open arrow v pointing right. Below, the bar K has the height that "
       "U_s had in (a), and U_s has no bar.")


@figure("s15-03-launcher", size=(5.2, 2.7), alt=ALT)
def launcher(c):
    for i, (xe, title) in enumerate(((NAT - CMP, "(a)~before"), (NAT, "(b)~after"))):
        x0 = i * DX
        c.path([(x0 - 0.15, TY), (x0 + L + 0.35, TY)], color="ink", width=style.VECTOR)
        cen = tube_launcher(c, x0, TY, L, x0 + xe, R, ball=(i == 0), catch=(i == 0))
        c.path([(x0 + NAT, cen[1] - R - 0.12), (x0 + NAT, cen[1] + R + 0.32)], color="muted", width=style.CTRL,
               dash="dotted")
        c.text((x0 - 0.2, TY + 0.95), title, pos="right")
        if i == 0:
            ph.dimension(c, (x0 + xe, cen[1] + R + 0.22), (x0 + NAT, cen[1] + R + 0.22), "x")
        else:
            bx = x0 + L + 0.3
            ph.ball(c, (bx, cen[1]), r=R, fill="muted", k=0.7)
            open_arrow(c, (bx + R + 0.06, cen[1]), (bx + R + 0.66, cen[1]))
            c.label((bx + R + 0.4, cen[1] + 0.08), "v", pos="above", gap=2)
    stage_bars(c, [1.1, 1.1 + DX], 0.0, [{"Us": LA_US}, {"K": LA_US}], keys=("K", "Us"), scale=S, w=0.34, gap=0.16)
