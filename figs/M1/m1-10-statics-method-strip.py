"""M1, Chapter 10, fig:statics-method-strip. The five steps of the method on the sign of ex:sign-cable: (1) the body cut
free; (2) each force at its point; (3) the axes and the point for the torques, the hinge; (4) the three equations; (5)
the check about the far end. The forces have the directions of the example; their lengths are not to scale."""

import math

from _m1_10 import SUPPORT, TENSION, WEIGHT, add, beam, force, hinge, polar

from phb.figlib import FULL, figure, style, tint

LR = 0.9
GAP = 1.25
TH = 40.0

ALT = ("Five small panels in a row, numbered 1 to 5. 1: the rod by itself, cut free from the wall and the cable. 2: the "
       "rod with its forces: the tension along the cable, two weights, and two parts of the hinge force. 3: the same, "
       "with x and y axes and a circle around the hinge, the point for the torques. 4: three equations, the sum of the "
       "x forces, the sum of the y forces and the sum of the torques about the hinge, each equal to zero. 5: the sum "
       "of the torques about the far end equals zero, with a dashed circle around the far end.")


def rod(c, x0):
    beam(c, x0, x0 + LR, 0.04, h=0.08, fill=tint("ink", 0.88))
    hinge(c, (x0, 0.0), r=0.045)


def forces(c, x0):
    force(c, (x0 + LR, 0.0), polar(0.5, 180 - TH), "F_T", color=TENSION, pos="above")
    force(c, (x0 + LR / 2, 0.0), (0, -0.25), None, color=WEIGHT)
    force(c, (x0 + LR, 0.0), (0, -0.4), None, color=WEIGHT)
    force(c, (x0, 0.0), (0.3, 0), None, color=SUPPORT)                # from the hinge, along the rod
    c.label((x0 + 0.15, -0.04), "H_x", pos="below", color=SUPPORT)
    force(c, (x0, 0.0), (0, 0.22), "H_y", color=SUPPORT, pos="left")


def head(c, x, n, words):
    c.label((x + LR / 2, 0.95), f"\\mathbf{{{n}}}", pos="center")
    c.text((x + LR / 2, -0.75), words, pos="center")


@figure("m1-10-statics-method-strip", size=(FULL, 1.9), alt=ALT)
def strip(c):
    x = 0.0
    rod(c, x)
    head(c, x, 1, "cut free")
    x += GAP
    rod(c, x)
    forces(c, x)
    head(c, x, 2, "forces")
    x += GAP
    rod(c, x)
    forces(c, x)
    c.arrow((x - 0.3, 0.5), (x + 0.02, 0.5), color="ink", width=style.CTRL)
    c.arrow((x - 0.3, 0.5), (x - 0.3, 0.8), color="ink", width=style.CTRL)
    c.label((x + 0.02, 0.5), "x", pos="right")
    c.label((x - 0.3, 0.8), "y", pos="left")
    c.circle((x, 0.0), 0.13, color="ink", width=style.VECTOR, dash="dashed")
    head(c, x, 3, "axes, point")
    x += GAP
    c.label((x + LR / 2, 0.45), "\\textstyle\\sum F_x = 0", pos="center")
    c.label((x + LR / 2, 0.1), "\\textstyle\\sum F_y = 0", pos="center")
    c.label((x + LR / 2, -0.25), "\\textstyle\\sum \\tau_\\text{hinge} = 0", pos="center")
    head(c, x, 4, "equations")
    x += GAP
    rod(c, x)
    c.circle((x + LR, 0.0), 0.13, color="ink", width=style.VECTOR, dash="dashed")
    c.label((x + LR / 2, 0.45), "\\textstyle\\sum \\tau_\\text{end} = 0", pos="center")
    head(c, x, 5, "check")
