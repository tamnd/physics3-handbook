"""F2, Chapter 12, fig:sys-blind. The steps of a blind analysis with a hidden offset, as a time line.

The analysts add a secret offset to the result before they look at the data. They choose the cuts, find the
corrections and run the cross-checks on the blinded result, then freeze the analysis. Only then is the offset
removed, and the result is published as it stands. The shaded span marks the time in which the result is hidden.
"""

from phb.figlib import FULL, figure, style

STEPS = ((0.3, r"\text{plan the analysis}", "below"),
         (1.3, r"\text{add a secret offset}", "above"),
         (2.6, r"\text{corrections and checks}", "below"),
         (3.9, r"\text{freeze}", "above"),
         (4.6, r"\text{remove the offset}", "below"),
         (5.5, r"\text{publish}", "above"))
assert [x for x, _, _ in STEPS] == sorted(x for x, _, _ in STEPS)

ALT = ("A horizontal arrow pointing right, labelled time, with six marks. From left to right they are labelled plan "
       "the analysis, add a secret offset, corrections and checks, freeze, remove the offset, and publish, the "
       "labels alternately below and above the arrow. A shaded band along the arrow runs from the mark add a secret "
       "offset to the mark remove the offset and is labelled result hidden.")


@figure("f2-12-blind", size=(FULL, 1.2), aspect="equal", alt=ALT)
def blind(c):
    x_hide, x_open = STEPS[1][0], STEPS[4][0]
    c.region([(x_hide, -0.09), (x_open, -0.09), (x_open, 0.09), (x_hide, 0.09)], color="accent", k=0.75)
    c.label((STEPS[2][0], 0.09), r"\text{result hidden}", pos="above", color="accent")
    c.arrow((0.0, 0.0), (6.1, 0.0), color="ink", width=style.AXIS)
    c.label((6.1, 0.0), r"\text{time}", pos="right")
    for x, txt, pos in STEPS:
        c.segment((x, -0.12), (x, 0.12), color="ink", width=style.VECTOR)
        c.label((x, 0.12 if pos == "above" else -0.12), txt, pos=pos)
