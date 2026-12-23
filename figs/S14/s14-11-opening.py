"""S14, Chapter 11, fig:drg-opening (index.md). (a) Raindrops on a window: small round drops, and three large drops
that run down and leave a trail. (b) A small drop and a large drop falling through still air at their terminal speeds,
each with its weight (from its centre, down) and the drag of the air (from its top, up), of equal length. The large
drop is flattened below, as large drops are. The arrows of the two drops are not drawn to one scale. No numbers.
"""

import math

from _s14_11a import drop

from phb.figlib import figure
from phb.figlib import physics as ph

ALT = ("Two panels. (a) A window pane with many small round drops on it, and three larger drops that have run down "
       "the pane and left a thin trail above them. (b) A small round drop and a larger drop, flattened at its base. "
       "On each drop an arrow marked weight points down from the centre, and an arrow marked drag of the air points "
       "up from the top. On each drop the two arrows have the same length; the arrows of the larger drop are longer.")

SMALL = [(-0.78, 1.5), (-0.55, 0.62), (-0.3, 1.2), (-0.05, 0.35), (0.12, 1.62), (0.35, 0.95), (0.62, 1.35),
         (0.7, 0.3), (-0.82, 0.22), (-0.6, 1.0), (0.05, 0.75), (0.5, 0.55), (-0.25, 0.48), (0.8, 0.85)]
RUNS = [(-0.42, 1.55, 0.42), (0.25, 1.7, 0.5), (0.58, 1.08, 0.12)]   # x, top of the trail, the drop


@figure("s14-11-opening", size=(5.3, 2.1), panels=2, share=True, alt=ALT)
def opening(a, b):
    a.caption = "on a window"
    a.rounded_rect(-1.0, 0.0, 1.0, 1.9, 0.03, color="ink", width=1.6, fill="muted!8")
    for p in SMALL:
        drop(a, p, 0.035)
    for x, y0, y1 in RUNS:
        pts = [(x + 0.025 * math.sin(7 * (y0 - y)), y) for y in [y0 - (y0 - y1) * k / 30 for k in range(31)]]
        a.path(pts, color="muted", width=1.0)
        drop(a, (pts[-1][0], y1 - 0.02), 0.06, flat=0.15)
    b.caption = "falling at a steady speed"
    for x, r, flat, k, side in ((-0.3, 0.07, 0.0, 0.45, -1), (0.45, 0.17, 0.25, 0.75, 1)):
        y = 0.95
        drop(b, (x, y), r, flat=flat)
        top = y + r * (1 - 0.3 * flat)
        up = ph.force(b, (x, top), (0.0, k), kind="drag")
        dn = ph.force(b, (x, y), (0.0, -k), kind="weight")
        pos = "left" if side < 0 else "right"
        b.text((x, top + 0.6 * k), "drag of the air", pos=pos, gap=4, color=ph.FORCES["drag"])
        b.text((x, y - 0.6 * k), "weight", pos=pos, gap=4, color=ph.FORCES["weight"])
    b.view(-1.25, 1.4, 0.0, 1.9)
