"""F5, Chapter 1, fig:gop-loop. The loop of work on a program and the faults that each stage stops.

Four boxes, edit, compile, run and test, joined by arrows into a loop. Under compile, run and test is the kind of
fault each one stops: a wrong type, a crash, a wrong number. A dashed arrow from test to a box of results marks the
path of a fault that passes all three checks.
"""

from phb.figlib import FULL, figure, style, tint

ALT = ("Four rounded boxes in a row, labelled edit, compile, run and test, with arrows from each to the next and a "
       "long arrow above them from test back to edit. Under compile is written: stops a wrong type. Under run: stops a "
       "crash. Under test: stops a wrong number. To the right a dashed arrow leads from test to a fifth box, "
       "labelled results, with the words: a fault that passes all three.")

W, HB, Y0 = 1.05, 0.5, 0.9           # the width and height of a box, and its lower edge
XS = [0.1, 1.55, 3.0, 4.45]          # the left edges of the four boxes
XR = 6.05                            # the left edge of the box of results


@figure("f5-01-loop", size=(FULL, 1.9), aspect="auto", alt=ALT)
def loop(c):
    names = ["edit", "compile", "run", "test"]
    stops = [None, "a wrong type", "a crash", "a wrong number"]
    for x, name, stop in zip(XS, names, stops):
        c.rounded_rect(x, Y0, x + W, Y0 + HB, 0.08, color="ink", width=style.VECTOR, fill=tint("accent", 0.85))
        c.text((x + W / 2, Y0 + HB / 2), name)
        if stop:
            c.text((x + W / 2, Y0 - 0.03), "stops", pos="below")
            c.text((x + W / 2, Y0 - 0.17), stop, pos="below")
    for x0, x1 in zip(XS[:-1], XS[1:]):
        c.path([(x0 + W + 0.04, Y0 + HB / 2), (x1 - 0.04, Y0 + HB / 2)], color="ink", width=style.VECTOR, arrow="->")
    top = Y0 + HB + 0.3
    c.path([(XS[3] + W / 2, Y0 + HB + 0.04), (XS[3] + W / 2, top), (XS[0] + W / 2, top),
            (XS[0] + W / 2, Y0 + HB + 0.04)], color="ink", width=style.VECTOR, arrow="->")
    c.rounded_rect(XR, Y0, XR + W, Y0 + HB, 0.08, color="ink", width=style.VECTOR)
    c.text((XR + W / 2, Y0 + HB / 2), "results")
    c.path([(XS[3] + W + 0.04, Y0 + HB / 2), (XR - 0.04, Y0 + HB / 2)], color="accent", width=style.VECTOR,
           dash="dashed", arrow="->")
    c.text((XR + W / 2, Y0 + HB + 0.08), "a fault that passes all three", pos="above")
