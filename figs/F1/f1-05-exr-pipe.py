"""F1, Chapter 5, fig:bpi-exr-pipe. A straight pipe of inner diameter D, drawn in section, with a slow steady flow Q of
a liquid of viscosity eta. The pressure falls from p_1 at the left end to p_2 at the right end, over the length l.
"""

from phb.figlib import WIDE, figure, style

X0, X1, YB, YT = 0.4, 3.4, 0.3, 0.8

ALT = ("A straight horizontal pipe drawn in section, with the liquid in it shaded. Arrows inside the pipe point to "
       "the right, longest on the axis and shorter near the walls. The left end is marked p 1 and the right end p 2. "
       "A double arrow across the pipe at the right is marked D. A double arrow under the pipe from end to end is "
       "marked l. An arrow at the right end is marked Q, and the liquid is marked eta.")


@figure("f1-05-exr-pipe", size=(WIDE, 1.5), alt=ALT)
def exr_pipe(c):
    c.region([(X0, YB), (X1, YB), (X1, YT), (X0, YT)], color="accent", k=0.8)
    for y in (YB, YT):
        c.path([(X0, y), (X1, y)], color="ink", width=1.2)
    ym, hw = (YB + YT) / 2, (YT - YB) / 2
    for f in (-0.7, -0.35, 0.0, 0.35, 0.7):
        y = ym + f * hw
        c.arrow((1.5, y), (1.5 + 0.6 * (1 - f * f), y), color="accent", width=0.6)
    c.label((X0, ym), "p_1", pos="left", gap=4)
    c.label((X1 + 0.5, ym), "p_2", pos="right", gap=4)
    c.arrow((X1, ym), (X1 + 0.45, ym), width=0.8)
    c.label((X1 + 0.22, ym), "Q", pos="above", gap=3)
    c.arrow((X1 - 0.2, YB), (X1 - 0.2, YT), both=True, width=0.5)
    c.label((X1 - 0.2, ym), "D", pos="left", gap=2)
    c.arrow((X0, YB - 0.15), (X1, YB - 0.15), both=True, width=0.5)
    c.label(((X0 + X1) / 2, YB - 0.15), "l", pos="below", gap=2)
    c.label((0.9, ym), r"\eta", pos="center", gap=0)
    c.path([(X0, YB - 0.22), (X0, YB - 0.05)], color="muted", width=style.CTRL)
    c.path([(X1, YB - 0.22), (X1, YB - 0.05)], color="muted", width=style.CTRL)
