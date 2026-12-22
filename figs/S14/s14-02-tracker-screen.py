"""S14, Chapter 2, fig:vel-tracker-screen. A sketch of the Tracker screen for the toy car lab.

Left: the video frame, with the metre stick, the car, the calibration stick along the stick, the axes with the origin
at the zero of the stick, and a mark at the front of the car in each sixth frame. Right: the first rows of the table
of t and x, from the simulated readings LAB_T and LAB_X of _s14_02b.py.
"""

from _s14_02b import LAB_T, LAB_X

from phb.figlib import figure, style

STICK_Y = 0.9
X0, PX_PER_M = 0.4, 3.0        # the zero of the stick in the drawing, and the drawing units per metre
ROWS = 4

ALT = ("A sketch of a program window. On the left a video frame shows a floor with a metre stick and a toy car. A "
       "coloured line along the stick has a mark at each end and is labelled calibration stick 1.000 m. Two arrows "
       "start at the zero of the stick: x to the right and y up. A row of small marks runs along the path of the car. "
       "On the right a table has the columns t (s) and x (m), with the rows 0 and 0.146, 0.2 and 0.223, 0.4 and "
       "0.294, 0.6 and 0.366.")


@figure("s14-02-tracker-screen", size=(5.0, 2.4), alt=ALT)
def screen(c):
    c.rounded_rect(-0.1, -0.1, 5.4, 2.25, 0.06, color="ink", width=style.VECTOR, fill="white")
    c.path([(-0.1, 2.0), (5.4, 2.0)], color="ink", width=style.CTRL)
    c.rounded_rect(0.0, 0.0, 3.85, 1.9, 0.02, color="ink", width=style.CTRL, fill="muted!20")
    # floor, metre stick and car
    c.path([(X0, STICK_Y - 0.04), (X0 + PX_PER_M, STICK_Y - 0.04), (X0 + PX_PER_M, STICK_Y + 0.04),
            (X0, STICK_Y + 0.04)], color="ink", width=style.CTRL, closed=True, fill="muted!50")
    c.path([(X0, STICK_Y + 0.12), (X0 + PX_PER_M, STICK_Y + 0.12)], color="accent", width=style.VECTOR)
    for x in (X0, X0 + PX_PER_M):
        c.path([(x, STICK_Y + 0.05), (x, STICK_Y + 0.19)], color="accent", width=style.VECTOR)
    c.label((X0 + PX_PER_M / 2, STICK_Y + 0.12), r"\text{calibration stick } 1.000\,\mathrm{m}", pos="above",
            color="accent", gap=2)
    xc = X0 + PX_PER_M * LAB_X[6]
    c.rounded_rect(xc - 0.36, 0.3, xc, 0.52, 0.04, color="ink", width=style.CTRL, fill="accent!45")
    for x in (xc - 0.28, xc - 0.08):
        c.circle((x, 0.29), 0.05, color=None, fill="ink")
    for x in LAB_X:
        xm = X0 + PX_PER_M * x
        c.path([(xm - 0.04, 0.41), (xm, 0.45), (xm + 0.04, 0.41), (xm, 0.37)], color="ink", width=0.4, closed=True)
    # the axes of Tracker at the zero of the stick
    c.arrow((X0, STICK_Y), (X0 + 0.6, STICK_Y), color="ink", width=style.VECTOR)
    c.arrow((X0, STICK_Y), (X0, STICK_Y + 0.6), color="ink", width=style.VECTOR)
    c.label((X0 + 0.6, STICK_Y), "x", pos="below", gap=2)
    c.label((X0, STICK_Y + 0.6), "y", pos="left", gap=2)
    # the table
    c.label((4.25, 1.75), r"t\;(\mathrm{s})", pos="center")
    c.label((4.95, 1.75), r"x\;(\mathrm{m})", pos="center")
    c.path([(3.95, 1.6), (5.3, 1.6)], color="ink", width=style.CTRL)
    for k in range(ROWS):
        y = 1.42 - 0.3 * k
        c.label((4.25, y), f"{LAB_T[k]:g}", pos="center")
        c.label((4.95, y), f"{LAB_X[k]:.3f}", pos="center")
    c.label((4.6, 1.42 - 0.3 * ROWS), r"\vdots", pos="center")
