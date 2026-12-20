"""E1, Chapter 11, fig:lac-toroid. A toroid with a rectangular cross-section. (a) From above: N turns wound evenly
round a ring of inner radius a and outer radius b; the field lines are circles inside the ring. (b) The cut of the
ring: a rectangle from r = a to r = b, of height h, and a thin strip of width dr at the radius r, through which the
flux is B h dr."""

import math

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

A, B, H = 1.0, 1.5, 0.7

ALT = ("Two panels. The first shows a ring seen from above, with many turns of wire wound round it and a dashed "
       "circle inside the ring for a field line, with an arrow. The inner radius is a and the outer radius b. The "
       "second shows the cut through the ring: a rectangle between the radii a and b, of height h, with a thin "
       "shaded strip of width d r at the radius r.")


@figure("e1-11-toroid", size=(FULL, 2.4), panels=2, share=False, alt=ALT)
def toroid(p, q):
    p.circle((0, 0), A, color="ink", width=style.VECTOR)
    p.circle((0, 0), B, color="ink", width=style.VECTOR)
    n = 40
    for k in range(n):
        t = 2 * math.pi * (k + 0.5) / n
        p.segment((A * math.cos(t), A * math.sin(t)), (B * math.cos(t), B * math.sin(t)), color="ink",
                  width=style.CTRL)
    rm = (A + B) / 2
    p.arc((0, 0), rm, 100, 440, color="accent", width=style.VECTOR, dash="dashed")
    p.arrow((rm * math.cos(math.radians(80)), rm * math.sin(math.radians(80))),
            (rm * math.cos(math.radians(95)), rm * math.sin(math.radians(95))), color="accent")
    p.label((0, rm), r"\mathbf{B}", pos="above", color="accent")
    p.segment((0, 0), (A * math.cos(math.radians(-36)), A * math.sin(math.radians(-36))), color="muted",
              width=style.CONSTR)
    p.label((0.5 * A * math.cos(math.radians(-36)), 0.5 * A * math.sin(math.radians(-36))), "a", pos="above right")
    p.segment((0, 0), (B * math.cos(math.radians(-126)), B * math.sin(math.radians(-126))), color="muted",
              width=style.CONSTR)
    p.label((0.45 * B * math.cos(math.radians(-126)), 0.45 * B * math.sin(math.radians(-126))), "b",
            pos="above left")
    p.point((0, 0), color="muted", r=1.2)
    p.caption = "from above"

    q.segment((0, -0.2), (0, H + 0.3), color="muted", width=style.CONSTR, dash="dashed")
    q.text((0, H + 0.3), "axis", pos="above", size="small", color="mutedtext")
    q.path([(A, 0), (B, 0), (B, H), (A, H)], color="ink", width=style.VECTOR, closed=True)
    r, dr = 1.22, 0.08
    q.region([(r, 0), (r + dr, 0), (r + dr, H), (r, H)], color="accent", k=0.6)
    ph.dimension(q, (0, -0.25), (A, -0.25), "a")
    ph.dimension(q, (0, -0.6), (B, -0.6), "b")
    ph.dimension(q, (B + 0.2, 0), (B + 0.2, H), "h")
    q.label((r + dr / 2, H), r"r", pos="above")
    q.label((r + dr, H / 2), r"\mathrm{d}r", pos="right")
    q.caption = "the cut"
