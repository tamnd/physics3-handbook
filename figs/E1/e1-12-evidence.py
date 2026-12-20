"""E1, Chapter 12, fig:mxw-evidence. One test of each equation of Maxwell, drawn as a sketch. (a) Gauss's law: two
concentric metal shells, the outer one driven by a high voltage, and a detector inside that finds no field (Williams,
Faller and Hill 1971). (b) No magnetic charge: a bar magnet broken in two gives two magnets, each with a north and a
south end. (c) Faraday's law: a magnet falls slowly through a copper pipe. (d) The Ampere-Maxwell law: the field
inside a charging capacitor, measured by a small coil in the gap (Bartlett and Corle 1985)."""

from _e1_12 import loop_arrow

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

ALT = ("Four sketches. (a) Gauss's law: two concentric metal shells. The outer one is joined to a high voltage, and "
       "a detector on the inner one finds no field. (b) No magnetic charge: a bar magnet broken in two makes two "
       "shorter magnets, each with a north and a south end. (c) Faraday's law: a magnet falls slowly down a vertical "
       "copper pipe, and circles in the wall show the currents that the moving magnet drives. (d) The "
       "Ampere-Maxwell law: a capacitor while it charges, with a small coil between the plates that picks up the "
       "magnetic field in the gap.")


def magnet(c, x0, x1, y=0.0, h=0.26, north_right=True):
    xm = 0.5 * (x0 + x1)
    c.rounded_rect(x0, y - h / 2, xm, y + h / 2, 0.02, color="ink", width=style.VECTOR,
                   fill=tint("muted", 0.85) if north_right else tint("accent", 0.75))
    c.rounded_rect(xm, y - h / 2, x1, y + h / 2, 0.02, color="ink", width=style.VECTOR,
                   fill=tint("accent", 0.75) if north_right else tint("muted", 0.85))
    c.text((0.5 * (x0 + xm), y), "S" if north_right else "N", size="footnotesize")
    c.text((0.5 * (xm + x1), y), "N" if north_right else "S", size="footnotesize")


@figure("e1-12-evidence", size=(FULL, 3.4), panels=4, cols=2, alt=ALT)
def evidence(a, b, c, d):
    for p in (a, b, c, d):
        p.view(-1.6, 1.6, -1.05, 1.05)

    a.circle((0, 0), 0.95, color="ink", width=style.CURVE, fill=tint("muted", 0.88))
    a.circle((0, 0), 0.6, color="ink", width=style.CURVE, fill="white")
    ph.wire(a, [(0.95, 0), (1.35, 0), (1.35, -0.6)])
    a.text((1.35, -0.6), "high V", pos="below")
    ph.meter(a, (-0.3, 0.12), (0.3, 0.12), kind="V", r=0.16)
    a.label((0, -0.28), r"\mathbf{E} = 0", pos="center", color="mutedtext")
    a.caption = "Gauss's law"

    magnet(b, -1.0, 1.0, y=0.5)
    magnet(b, -1.35, -0.15, y=-0.5)
    magnet(b, 0.15, 1.35, y=-0.5)
    b.arrow((0, 0.28), (0, -0.25), color="muted")
    b.text((0.1, 0.0), "broken in two", pos="right", color="mutedtext")
    b.caption = "no magnetic charge"

    for x in (-0.35, 0.35):
        c.segment((x, -1.0), (x, 1.0), color="ink", width=1.6)
    c.region([(-0.35, -1.0), (-0.25, -1.0), (-0.25, 1.0), (-0.35, 1.0)], color="accent", k=0.6)
    c.region([(0.25, -1.0), (0.35, -1.0), (0.35, 1.0), (0.25, 1.0)], color="accent", k=0.6)
    c.rounded_rect(-0.11, -0.05, 0.11, 0.45, 0.02, color="ink", width=style.VECTOR, fill=tint("accent", 0.75))
    c.arrow((0.0, -0.15), (0.0, -0.55), color="ink", label="v", pos="right")
    c.text((0.5, 0.6), "copper", pos="right", color="mutedtext")
    for y in (0.75, -0.3):
        ph.ellipse(c, (0, y), 0.3, 0.07, color="accent", width=style.CTRL, dash="dashed")
    c.caption = "Faraday's law"

    ph.wire(d, [(-1.5, 0), (-0.35, 0)])
    ph.wire(d, [(0.35, 0), (1.5, 0)])
    d.segment((-0.35, -0.9), (-0.35, 0.9), color="accent", width=2.2)
    d.segment((0.35, -0.9), (0.35, 0.9), color="ink", width=2.2)
    ph.current(d, (-1.5, 0), (-0.5, 0), label="I", side=1, length=0.45)
    ph.ellipse(d, (0, 0.55), 0.06, 0.2, color="ink", width=style.VECTOR)
    ph.wire(d, [(0, 0.75), (0, 1.0), (0.7, 1.0)])
    d.text((0.7, 1.0), "coil", pos="right", color="mutedtext")
    d.caption = "Ampère-Maxwell law"
