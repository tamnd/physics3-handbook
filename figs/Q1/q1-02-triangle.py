"""Q1, Chapter 2, fig:fst-triangle. The energy-momentum relation E^2 = (pc)^2 + (m c^2)^2 as right triangles for an
electron at pc = 0.3, 1.42 and 5.49 MeV, all to one scale.

pc 1.42 MeV is the electron of K = 1 MeV and pc 5.49 MeV the electron of K = 5 MeV (ex:fst-five-mev). The program
checks the numbers of the alt text and the labels: E = 0.59, 1.51 and 5.51 MeV.
"""

import math

from _q1_02 import MEC2

from phb.figlib import WIDE, figure, style

PCS = [0.3, math.sqrt((1 + MEC2) ** 2 - MEC2 ** 2), math.sqrt((5 + MEC2) ** 2 - MEC2 ** 2)]
ES = [math.hypot(p, MEC2) for p in PCS]
assert [f"{p:.2f}" for p in PCS] == ["0.30", "1.42", "5.49"]
assert [f"{e:.2f}" for e in ES] == ["0.59", "1.51", "5.51"]

ALT = ("Three right triangles for an electron, one above the other, all to one scale. Each has a vertical side m c "
       "squared of the same length 0.511 MeV, a horizontal side p c, and a slanted side E. In the first, p c is 0.3"
       " MeV; in the second, 1.42 MeV; in the third, 5.49 MeV. The longer p c is, the closer the slanted side E is "
       "to p c in length.")


@figure("q1-02-triangle", size=(WIDE, 2.6), alt=ALT)
def triangle(c):
    y0 = 0.0
    for k, (pc, e) in enumerate(zip(PCS, ES)):
        y = y0 + (2 - k) * 1.25
        pts = [(0, y), (pc, y), (0, y + MEC2)]
        c.polygon(pts, color="ink", fill="#F6E3DC", width=style.VECTOR)
        c.segment((0, y), (0, y + MEC2), color="series5", width=style.CURVE)
        c.segment((0, y), (pc, y), color="series1", width=style.CURVE)
        c.right_angle((0, y), (1, y), (0, y + 1), s=4.0)
        c.label((0, y + MEC2 / 2), r"mc^2", pos="left", size="footnotesize", color="series5")
        c.label((pc / 2, y), rf"pc = {pc:.2f}", pos="below", size="footnotesize", color="series1")
        c.label((pc / 2, y + MEC2 / 2), rf"E = {e:.2f}", pos="above right", size="footnotesize")
    c.text((5.6, -0.45), "all in MeV", pos="left", size="footnotesize")
