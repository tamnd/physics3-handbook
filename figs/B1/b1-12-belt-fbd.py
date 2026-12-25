"""B1, Chapter 12, fig:saf-belt-fbd, Section 2 (crumple zones). The free-body diagram of a belted driver while the
car stops; the car moves to the right. The lap strap and the shoulder strap pull back on the body, and the airbag
pushes back on the chest: three thin arrows, whose lengths are not to scale, because the test did not measure the
split. Their sum is the thick arrow from the centre of mass, 13 times the weight, the mean of ex:saf-belt-force
(13.1 g). The weight m g and the push of the seat N are drawn to the same scale as the sum."""

import numpy as np

from phb.figlib import figure
from phb.figlib import physics as ph

MG = 0.13  # drawing units for the weight
SUM = 13 * MG
assert round(SUM / MG) == round(128 / 9.807)

ALT = ("A side view of a seated person, facing right, drawn in grey. A small arrow above, labelled car moving, "
       "points right. Three thin arrows point back, to the left: the lap strap from the hips, the shoulder strap "
       "from the shoulder, and the airbag pushing on the chest from in front. A long thick arrow from the middle "
       "of the body points left and is labelled 13 m g. A short arrow points down from the middle of the body, "
       "labelled m g, and a short arrow points up from under the thighs, labelled N.")

HIP, SHOULDER, KNEE, FOOT = np.array([0.0, 0.45]), np.array([0.14, 1.05]), np.array([0.5, 0.52]), np.array(
    [0.55, 0.05])
CM = np.array([0.12, 0.7])


@figure("b1-12-belt-fbd", size=(4.25, 2.3), aspect="equal", alt=ALT)
def belt_fbd(c):
    for p, q in ((HIP, SHOULDER), (HIP, KNEE), (KNEE, FOOT)):
        c.segment(p, q, color="muted", width=5.0)
    c.circle(SHOULDER + (0.06, 0.22), 0.13, color="muted", width=0.8, fill="white")
    c.text(ph.force(c, HIP, (-0.38, -0.08), None, color="ink", width=0.8), "lap strap", pos="left")
    c.text(ph.force(c, SHOULDER, (-0.38, 0.1), None, color="ink", width=0.8), "shoulder strap", pos="left")
    ph.force(c, (0.68, 0.92), (-0.38, 0.0), None, color="ink", width=0.8)
    c.text((0.68, 0.92), "airbag", pos="right")
    ph.force(c, CM, (-SUM, 0.0), r"13\,m\mathbf{g}", color="accent", width=1.6, pos="below")
    ph.force(c, CM, (0.0, -MG), r"m\mathbf{g}", color="ink", pos="right")
    ph.force(c, (0.3, 0.42), (0.0, MG), r"\mathbf{N}", color="ink", pos="below right")
    c.arrow((0.4, 1.65), (1.0, 1.65), color="ink", width=0.6)
    c.text((1.0, 1.65), "car moving", pos="right")
    c.view(-2.6, 1.9, -0.05, 1.8)
