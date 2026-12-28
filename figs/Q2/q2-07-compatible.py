"""Q2, Chapter 7, fig:agm-compatible. Which of the five quantities of a central force commute.
"""

from phb.figlib import WIDE, figure, style

AT = {r"\hat{H}": (2.4, 1.75), r"\hat{L}^2": (2.4, -1.75), r"\hat{L}_x": (0, 0), r"\hat{L}_y": (2.4, 0), r"\hat{L}_z": (4.8, 0)}
ALT = ("Five discs with names. The energy H is at the top, the square L squared at the bottom, and Lx, Ly and Lz stand in a row "
       "between them. Lines join H and L squared with each of the three components, and a bent line joins H with L squared. "
       "No line joins two of the three components. The lines between H, L squared and Lz are red.")


@figure("q2-07-compatible", size=(WIDE, 2.4), alt=ALT)
def compatible(c):
    top, low = AT[r"\hat{H}"], AT[r"\hat{L}^2"]
    for n in (r"\hat{L}_x", r"\hat{L}_y", r"\hat{L}_z"):
        z = n == r"\hat{L}_z"
        for p in (top, low):
            c.segment(p, AT[n], color="accent" if z else "ink", width=style.CURVE if z else style.VECTOR)
    c.path([(2.4, 1.75), (4.4, 1.7), (5.9, 1.0), (6.2, 0), (5.9, -1.0), (4.4, -1.7), (2.4, -1.75)], color="accent",
           width=style.CURVE, smooth=True)
    for n, p in AT.items():
        c.circle(p, 0.42, color="ink", width=style.VECTOR, fill="white")
        c.label(p, n, pos="center")
