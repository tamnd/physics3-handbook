"""M2, front matter, fig:m2-ready-setups. The set-ups of Questions 1, 3 and 4 of the test "Are you ready?": (a) a mass
of 0.50 kg at rest on a spring of 40 N/m, (b) a simple pendulum of length 0.80 m, (c) a spring of 200 N/m pressed in
by 0.10 m against a ball of 0.050 kg on a level surface. The drawings are not to scale and show no answer: the stretch
in (a) is marked only by its symbol.
"""

import math

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("Three drawings. In the first, a block of 0.50 kilograms hangs at rest from a spring with spring constant 40 "
       "newtons per metre under a ceiling; a double arrow marks the stretch delta x. In the second, a small ball hangs "
       "on a string of length 0.80 metres from a ceiling and swings through a small angle theta. In the third, a "
       "spring of 200 newtons per metre fixed to a wall is pressed in by 0.10 metres, and a ball of 0.050 kilograms "
       "rests against its free end on a level floor.")


@figure("m2-front-ready-setups", size=(FULL, 1.75), panels=3, share=True, alt=ALT)
def ready_setups(a, b, c):
    # (a) Question 1
    ph.ceiling(a, -1.0, 1.0, 0.0)
    ph.spring(a, (0, 0), (0, -2.0), coils=7, width=0.35, label="k = 40\\ \\mathrm{N/m}", pos="right")
    ph.block(a, (0, -2.35), w=1.0, h=0.7)
    a.label((0, -2.35), "0.50\\ \\mathrm{kg}", pos="right", gap=18)
    a.path([(-0.9, -1.4), (-0.6, -1.4)], color="muted", width=style.CONSTR, dash="dashed")
    ph.dimension(a, (-0.75, -1.4), (-0.75, -2.0), label="\\Delta x")
    a.path([(-0.9, -2.0), (-0.5, -2.0)], color="muted", width=style.CONSTR)
    a.caption = "Question 1"
    a.view(-1.6, 2.6, -2.9, 0.4)
    # (b) Question 3
    th = math.radians(12)
    ph.ceiling(b, -0.8, 0.8, 0.0)
    bob = (2.4 * math.sin(th), -2.4 * math.cos(th))
    b.path([(0, 0), (0, -2.4)], color="muted", width=style.CONSTR, dash="dashed")
    b.path([(0, 0), bob], color="ink", width=style.VECTOR)
    ph.ball(b, bob, r=0.15)
    b.angle((0, 0), (0, -1), bob, r=22)
    b.label((0.1, -0.9), "\\theta", pos="right", gap=2)
    b.label((bob[0] / 2, bob[1] / 2), "0.80\\ \\mathrm{m}", pos="right", gap=6)
    b.caption = "Question 3"
    b.view(-1.6, 2.6, -2.9, 0.4)
    # (c) Question 4
    ph.wall(c, -1.4, -2.6, -1.4, side="left")
    ph.ground(c, -1.4, 2.4, -2.6)
    ph.spring(c, (-1.4, -2.3), (0.2, -2.3), coils=7, width=0.3, label="200\\ \\mathrm{N/m}", pos="above")
    ph.ball(c, (0.45, -2.35), r=0.25)
    c.label((1.05, -2.35), "0.050\\ \\mathrm{kg}", pos="right", gap=2)
    ph.dimension(c, (0.2, -1.6), (1.0, -1.6))
    c.path([(0.2, -2.3), (0.2, -1.5)], color="muted", width=style.CONSTR, dash="dashed")
    c.path([(1.0, -2.3), (1.0, -1.5)], color="muted", width=style.CONSTR, dash="dashed")
    c.label((0.6, -1.6), "0.10\\ \\mathrm{m}", pos="above", gap=3)
    c.caption = "Question 4"
    c.view(-1.6, 2.6, -2.9, 0.4)
