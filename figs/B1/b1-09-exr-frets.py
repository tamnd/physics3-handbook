"""B1, Chapter 9, fig:mus-exr-frets, exr:mus-frets. The neck of a guitar of swinging length L = 650 mm, from the
nut to the bridge, with its first twelve frets to scale: fret j lies L (1 - 2^(-j/12)) from the nut, so the
swinging length is L_j = L 2^(-j/12). Fret 1 is 36.5 mm from the nut, and fret 12 at 325.0 mm, halfway. The gap
from fret 1 to fret 2 is 34.4 mm, and from fret 11 to fret 12 is 19.3 mm, as in the solution."""

from phb.figlib import figure
from phb.figlib import physics as ph

ALT = ("A long narrow strip, the neck of a guitar, from a nut on the left to a bridge on the right. Twelve thin "
       "vertical lines, the frets, cross the left half; they start wide apart near the nut and get closer towards "
       "the middle. Frets 1, 3, 5, 7, 9 and 12 are numbered, and the twelfth sits halfway along. A string runs the "
       "whole length. Under the strip a dimension line from the nut to the bridge is labelled L; over it one from "
       "fret 3 to the bridge is labelled L_j.")

LMM = 650.0
S = 5.0 / LMM              # drawing units per millimetre
POS = [LMM * (1 - 2 ** (-j / 12)) for j in range(13)]
assert round(POS[1], 1) == 36.5 and round(POS[12], 1) == 325.0
assert round(POS[2] - POS[1], 1) == 34.4 and round(POS[12] - POS[11], 1) == 19.3
HW = 0.22


@figure("b1-09-exr-frets", size=(5.2, 1.6), alt=ALT)
def exr_frets(c):
    end = LMM * S
    c.polyline([(0.0, -HW), (end, -HW)], color="ink", width=0.9)
    c.polyline([(0.0, HW), (end, HW)], color="ink", width=0.9)
    c.segment((0.0, -HW), (0.0, HW), color="ink", width=2.6)
    c.segment((end, -HW), (end, HW), color="ink", width=2.6)
    c.segment((0.0, 0.0), (end, 0.0), color="accent", width=0.8)
    for j in range(1, 13):
        x = POS[j] * S
        c.segment((x, -HW), (x, HW), color="ink", width=0.8)
        if j in (1, 3, 5, 7, 9, 12):
            c.text((x, HW), str(j), pos="above")
    c.text((0.0, -HW), "nut", pos="below")
    c.text((end, -HW), "bridge", pos="below")
    ph.dimension(c, (0.0, -HW - 0.55), (end, -HW - 0.55), label="L")
    ph.dimension(c, (POS[3] * S, HW + 0.55), (end, HW + 0.55), label="L_j")
    c.view(-0.2, end + 0.3, -HW - 0.9, HW + 0.9)
