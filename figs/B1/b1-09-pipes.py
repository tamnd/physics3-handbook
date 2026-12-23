"""B1, Chapter 9, fig:mus-pipes, Section 3 (pipes). The first three modes of (a) a pipe of length L open at both
ends and (b) a pipe closed at the left end. Ink: the envelope of the motion of the air along the pipe, +-|cos| or
+-|sin| shapes, largest at an open end and zero at a closed end. Accent: the envelope of the change of pressure,
zero at an open end and largest at a closed end. The open pipe has n half wavelengths (n = 1, 2, 3), the closed
pipe n quarter wavelengths (n = 1, 3, 5) (eq:mus-open-pipe, eq:mus-closed-pipe)."""

import math

from phb.figlib import figure

ALT = ("Two panels, each with three pipes drawn one above the other as pairs of horizontal lines. Panel a: pipes "
       "open at both ends. Panel b: pipes closed at the left end by a thick wall. Inside each pipe two pairs of mirror "
       "curves show the modes: ink curves for the motion of the air and accent curves for the change of pressure. In "
       "panel a the ink curves are widest at both ends and the accent curves pinch to zero there; the rows are "
       "labelled n = 1, 2 and 3. In panel b the ink curves pinch to zero at the closed end and are widest at the open "
       "end, and the accent curves do the opposite; the rows are labelled n = 1, 3 and 5.")

LEN = 3.0
HW = 0.3          # the half width of a pipe
ROW = 1.0


def pipe(c, y0, closed):
    for s in (-1, 1):
        c.segment((0.0, y0 + s * HW), (LEN, y0 + s * HW), color="muted", width=1.8)
    if closed:
        c.segment((0.0, y0 - HW), (0.0, y0 + HW), color="ink", width=2.4)


def pair(c, y0, f, color, dash="solid"):
    pts = [(LEN * k / 90, f(k / 90)) for k in range(91)]
    c.curve([(x, y0 + 0.72 * HW * v) for x, v in pts], color=color, width=0.9, dash=dash)
    c.curve([(x, y0 - 0.72 * HW * v) for x, v in pts], color=color, width=0.9, dash=dash)


@figure("b1-09-pipes", size=(5.2, 2.6), panels=2, share=False, alt=ALT)
def pipes(a, b):
    for i, n in enumerate((1, 2, 3)):
        y0 = (2 - i) * ROW
        pipe(a, y0, False)
        pair(a, y0, lambda s, n=n: abs(math.cos(n * math.pi * s)), "ink")
        pair(a, y0, lambda s, n=n: abs(math.sin(n * math.pi * s)), "accent")
        a.label((LEN + 0.15, y0), "n = %d" % n, pos="right")
    a.view(-0.2, LEN + 0.9, -0.5, 2 * ROW + 0.5)
    a.caption = "open at both ends"
    for i, n in enumerate((1, 3, 5)):
        y0 = (2 - i) * ROW
        pipe(b, y0, True)
        pair(b, y0, lambda s, n=n: abs(math.sin(n * math.pi * s / 2)), "ink")
        pair(b, y0, lambda s, n=n: abs(math.cos(n * math.pi * s / 2)), "accent")
        b.label((LEN + 0.15, y0), "n = %d" % n, pos="right")
    b.view(-0.2, LEN + 0.9, -0.5, 2 * ROW + 0.5)
    b.caption = "closed at the left end"
