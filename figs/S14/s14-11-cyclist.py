"""S14, Chapter 11, fig:drg-cyclist (01-drg-air-pushes). A cyclist at 10 m/s in still air (CYC_V of _s14_11a.py),
(a) upright, b about 0.30 kg/m, drag 30 N, (b) crouched, b about 0.20 kg/m, drag 20 N (CYC_F). The drag of the air is
drawn from the back of the rider, pointing back, to one scale for both panels; the velocity is an open arrow above.
No numbers.
"""

from _s14_02a import open_arrow
from _s14_11a import CYC_F, cyclist

from phb.figlib import figure
from phb.figlib import physics as ph

assert [round(f) for f in CYC_F] == [30, 20]
K = 0.03                 # units of the drawing for each newton

ALT = ("Two panels. In each, a cyclist rides a racing bicycle to the right on a level road, and an open arrow above "
       "her points to the right, marked velocity. A red arrow marked drag of the air points to the left from her "
       "body. (a) She sits upright, and her body reaches high. (b) She crouches low over the handlebars, with her "
       "back almost level, and the drag arrow is shorter.")


@figure("s14-11-cyclist", size=(5.3, 1.9), panels=2, share=True, alt=ALT)
def cyclists(a, b):
    for p, pose, f, cap in ((a, "upright", CYC_F[0], "upright"), (b, "crouched", CYC_F[1], "crouched")):
        p.caption = cap
        ph.ground(p, -0.75, 0.9, 0.0)
        (fx, fy), top = cyclist(p, (0.0, 0.0), pose=pose)
        tail = (-0.12, 0.95) if pose == "upright" else (-0.2, 0.74)
        tip = ph.force(p, tail, (-K * f, 0.0), kind="drag")
        p.text((tail[0] - 0.72, tail[1] + 0.03), "drag of the air", pos="above", gap=3,
               color=ph.FORCES["drag"])
        open_arrow(p, (-0.1, 1.55), (0.55, 1.55), color="ink", w=0.03, head=0.12)
        p.text((0.55, 1.55), "velocity", pos="right", gap=4)
        p.view(-1.45, 1.2, -0.1, 1.7)
