"""E4, Chapter 1, fig:bnd-exr-probe. The probe of two pins near a tin.

A sketch, not to scale, in units of a = 1: the tin of radius 1 at the origin (ink, tinted), the field E0 from left
to right (arrow at the top left). On the axis in front of the bare tin the probe has its centre at (-s, 0) with
s = 1.8 and its pins at (-s -+ delta, 0), delta = 0.18 (ink dots); at the side of the taped tin its centre is at
(0, s) and its pins at (-+ delta, s), along the field (accent dots). The distance s from the axis of the tin to the
centre of the probe is marked by a line with arrows below the axis, 2 delta by a bracket above the side probe.
"""

from phb.figlib import FULL, figure, style, tint

S, DL = 1.8, 0.18

ALT = ("A sketch of a dark disc, the tin, of radius a, with a field E0 pointing to the right. On the line of the "
       "field to the left of the disc sit two ink dots close together, the probe in front of the bare tin, with a "
       "line from the centre of the disc to the middle of the pair marked s. Above the disc, at the same distance "
       "s, sit two accent dots side by side along the field, the probe at the side of the taped tin; the gap "
       "between the dots is marked 2 delta.")


@figure("e4-01-exr-probe", size=(FULL * 0.8, 2.0), alt=ALT)
def probe(c):
    c.view(-2.8, 1.8, -1.5, 2.5)
    c.segment((-2.7, 0.0), (1.7, 0.0), color="muted", width=style.GRID, dash="dashed")
    c.segment((0.0, -1.4), (0.0, 2.4), color="muted", width=style.GRID, dash="dashed")
    c.circle((0, 0), 1.0, color="ink", width=style.CURVE, fill=tint("ink", 0.6))
    c.segment((0, 0), (0.71, -0.71), color="ink", width=style.VECTOR)
    c.label((0.36, -0.36), "a", pos="below left", halo=True)
    c.arrow((-2.6, 2.2), (-1.6, 2.2), color="ink", width=style.CURVE, label="E_0", pos="right")
    for x in (-S - DL, -S + DL):
        c.point((x, 0.0), color="ink")
    for x in (-DL, DL):
        c.point((x, S), color="accent")
    c.arrow((0.0, -1.25), (-S, -1.25), color="ink", width=style.VECTOR, both=True, label="s", pos="below", at=0.5)
    c.segment((-S, -0.15), (-S, -1.35), color="ink", width=style.GRID)
    c.arrow((1.3, 0.0), (1.3, S), color="accent", width=style.VECTOR, both=True, label="s", pos="right", at=0.5)
    c.segment((DL + 0.15, S), (1.4, S), color="accent", width=style.GRID)
    c.segment((-DL, S + 0.15), (-DL, S + 0.3), color="accent", width=style.GRID)
    c.segment((DL, S + 0.15), (DL, S + 0.3), color="accent", width=style.GRID)
    c.segment((-DL, S + 0.225), (DL, S + 0.225), color="accent", width=style.GRID)
    c.label((0.0, S + 0.3), "2\\delta", pos="above", color="accent")
    c.label((-S - 0.1, 0.0), "\\text{bare, front}", pos="above", size="footnotesize")
    c.label((-DL, S), "\\text{taped, side}", pos="left", color="accent", size="footnotesize")
