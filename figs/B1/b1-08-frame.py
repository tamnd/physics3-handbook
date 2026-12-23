"""B1, Chapter 8, fig:srf-frame, Section 1 (a force on each metre of edge). A U of wire with a sliding wire across
its arms and a soap film between them, not to scale. Left: the frame seen face on. The film pulls the sliding wire
towards the bottom of the U with the force F = 2 gamma l (eq:srf-wire), and a hand on a handle holds it. Moving the
wire by dx adds the area l dx to each side of the film. Right: the film seen from the side, with its two surfaces
pulling on the wire."""

from phb.figlib import figure
from phb.figlib import physics as ph

ALT = ("Two drawings of a soap film on a wire frame. Left: a U of wire lies on its side with its bottom on the "
       "left, and a straight wire of length l lies across its two arms. The film, shaded, fills the space between "
       "the bottom of the U and the straight wire. An arrow labelled F points from the straight wire to the left. "
       "A handle runs from the wire to the right to a hand. A dashed line a distance delta x to the right of the "
       "wire marks a new place of the wire, and the strip between is labelled l delta x. Right: the film seen from "
       "the side as two close parallel lines ending on the round section of the wire, with an arrow along each "
       "line pulling the wire to the left, each labelled gamma l.")

UX0, UX1, Y0, Y1 = 0.0, 3.6, 0.0, 1.6     # the U: its bottom at x = UX0, its arms along y = Y0 and y = Y1
WX, DX = 2.4, 0.62                         # the sliding wire and the step


@figure("b1-08-frame", size=(4.4, 1.9), panels=2, share=False, ratios=(2.3, 1.0), alt=ALT)
def frame(a, b):
    a.region([(UX0, Y0), (WX, Y0), (WX, Y1), (UX0, Y1)], color="accent", k=0.85)
    a.region([(WX, Y0), (WX + DX, Y0), (WX + DX, Y1), (WX, Y1)], color="accent", k=0.93)
    a.polyline([(UX1, Y0), (UX0, Y0), (UX0, Y1), (UX1, Y1)], color="ink", width=1.6)
    a.segment((WX, Y0 - 0.15), (WX, Y1 + 0.15), color="ink", width=1.6)
    a.segment((WX + DX, Y0 - 0.05), (WX + DX, Y1 + 0.05), color="muted", width=0.7, dash="dashed")
    a.text((WX + DX / 2, Y1 - 0.32), r"$\ell\,\Delta x$", pos="center")
    ph.dimension(a, (WX + DX, Y0 - 0.32), (WX, Y0 - 0.32), r"\Delta x")
    ph.dimension(a, (WX - 0.25, Y1), (WX - 0.25, Y0), r"\ell")
    a.arrow((WX, 0.55), (WX - 1.1, 0.55), color="accent", width=1.4)
    a.label((WX - 1.1, 0.55), "F", pos="left")
    a.segment((WX, 1.05), (UX1 + 0.55, 1.05), color="ink", width=1.0)
    a.rounded_rect(UX1 + 0.55, 0.8, UX1 + 1.05, 1.3, 0.15, color="ink", width=0.8, fill="white")
    a.text((UX1 + 0.8, 0.8), "hand", pos="below")
    a.text((1.0, 1.05), "film", pos="center")
    a.view(-0.3, UX1 + 1.3, -0.75, Y1 + 0.35)

    t = 0.22
    b.region([(0.0, -t), (1.6, -t), (1.6, t), (0.0, t)], color="accent", k=0.85)
    b.segment((0.0, t), (1.6, t), color="accent", width=0.8)
    b.segment((0.0, -t), (1.6, -t), color="accent", width=0.8)
    b.circle((1.75, 0.0), 0.27, color="ink", width=1.0, fill="white")
    for y in (t, -t):
        b.arrow((1.5, y), (0.75, y), color="accent", width=1.0)
    b.label((0.75, t), r"\gamma\ell", pos="above")
    b.label((0.75, -t), r"\gamma\ell", pos="below")
    b.text((1.75, 0.3), "wire", pos="above")
    b.view(-0.15, 2.2, -0.9, 0.9)
