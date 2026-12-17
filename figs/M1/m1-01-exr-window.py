"""M1, Chapter 1, fig:exr-window. A ball passes a window 1.5 m tall in 0.20 s, for Problem exr:window.

Drawn in metres. The ball is below the window with its velocity up; the dotted line goes on to the highest point, a
height H (about 2.2 m, not marked) above the top of the window.
"""

from _m1_01 import ball

from phb.figlib import figure, style

W, T = 1.5, 0.20
V2 = W / T - 9.81 * T / 2
assert abs(V2 ** 2 / (2 * 9.81) - 2.17) < 0.01

ALT = ("A wall with a window 1.5 metres tall. A ball below the window moves up, with an arrow. A dotted line goes "
       "up past the window to the highest point of the ball, a height H above the top of the window, shown by a "
       "brace. The time to pass the window is 0.20 seconds.")


@figure("m1-01-exr-window", size=(2.2, 2.8), alt=ALT)
def window(c):
    c.polygon([(-2.0, -1.5), (0, -1.5), (0, 5.2), (-2.0, 5.2)], fill="light", color="muted", width=style.CTRL)
    c.polygon([(-1.4, 0), (0, 0), (0, W), (-1.4, W)], fill="white", color="ink", width=style.VECTOR)
    top = W + 2.17
    c.path([(0.6, -0.6), (0.6, top)], color="muted", width=style.CTRL, dash="dotted")
    ball(c, (0.6, -0.9), 0.18)
    c.arrow((0.6, -0.65), (0.6, -0.1), color="ink")
    c.point((0.6, top), color="ink", r=1.6)
    c.helper((0, W), (2.6, W))
    c.helper((0.6, top), (2.6, top))
    c.brace((2.6, top), (2.6, W), "H")
    c.brace((-2.2, 0), (-2.2, W), "1.5\\,\\mathrm{m}")
    c.label((0.6, W / 2), "0.20\\,\\mathrm{s}", pos="right", size="footnotesize")
