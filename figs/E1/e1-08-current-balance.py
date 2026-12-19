"""E1, Chapter 8, fig:bsv-current-balance. A current balance, as a sketch: a beam on a pivot; from its left arm hangs a
flat coil between two fixed coils, from its right arm a pan with a mass. The same current I flows through all three
coils (drawn as flat rectangles seen edge on, with dots and crosses for the current). The magnetic force on the
hanging coil, which grows as I^2, balances the weight mg. A drawing, with no numbers."""

from _e1_08 import wire_in, wire_out

from phb.figlib import WIDE, figure, style

ALT = ("A balance beam on a triangular pivot. From the left end hangs a flat coil, seen edge on, between a fixed "
       "coil above it and a fixed coil below it; each coil shows a dot in a circle on one side and a cross in a circle "
       "on the other for the current I. An arrow F on the hanging coil points down. From the right end hangs a pan "
       "with a mass m, and an arrow mg points down.")


def coil_edge(c, x, y, w=1.1, fixed=True):
    """A flat coil seen edge on: a thin rectangle with the current out of the page on the left and into it on the
    right."""
    c.path([(x - w / 2, y - 0.06), (x + w / 2, y - 0.06), (x + w / 2, y + 0.06), (x - w / 2, y + 0.06)],
           color="ink", width=style.VECTOR, closed=True, fill="light" if fixed else "white")
    wire_out(c, (x - w / 2, y), r=0.09)
    wire_in(c, (x + w / 2, y), r=0.09)


@figure("e1-08-current-balance", size=(WIDE, 2.3), alt=ALT)
def balance(c):
    c.path([(-0.18, -0.35), (0.18, -0.35), (0, 0)], color="ink", width=style.VECTOR, closed=True, fill="light")
    c.segment((-2.4, 0.0), (2.4, 0.0), color="ink", width=style.CURVE)
    c.segment((-2.2, 0.0), (-2.2, -1.2), color="muted", width=style.CTRL)
    coil_edge(c, -2.2, -1.2, fixed=False)
    coil_edge(c, -2.2, -0.75)
    coil_edge(c, -2.2, -1.65)
    c.text((-1.45, -0.75), "fixed", pos="right", size="small", gap=3)
    c.text((-1.45, -1.65), "fixed", pos="right", size="small", gap=3)
    c.label((-2.75, -1.2), "I", pos="left", gap=4)
    c.arrow((-2.2, -1.3), (-2.2, -2.0), color="accent", width=style.CURVE, label="F", pos="left")
    c.segment((2.2, 0.0), (2.2, -1.0), color="muted", width=style.CTRL)
    c.segment((1.8, -1.0), (2.6, -1.0), color="ink", width=style.VECTOR)
    c.path([(1.95, -1.0), (2.45, -1.0), (2.45, -0.62), (1.95, -0.62)], color="ink", width=style.VECTOR, closed=True,
           fill="light")
    c.label((2.2, -0.81), "m", pos="center", gap=0)
    c.arrow((2.2, -1.05), (2.2, -1.75), color="ink", width=style.CURVE, label="mg", pos="right")
