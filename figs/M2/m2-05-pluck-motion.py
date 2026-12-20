"""M2, Chapter 5, fig:chn-pluck-motion. The chain of 20 masses plucked at block 5 (block 5 at 1, straight lines to the
walls, at rest), from the program `chain` (pluck.csv), at the six times omega_0 t = 0, 2.63, 5.25, 10.51, 15.76 and
21.02 (0, 1/16, 1/8, 1/4, 3/8 and 1/2 of the period 2 pi/omega_1 = 42.03/omega_0 of mode 1). Straight lines join the
blocks."""

from _m2_05 import table
from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("Six small panels of a chain of 20 masses between two walls, at six times. At the start the chain is a tent "
       "with a sharp corner at block 5, height 1. Next the corner has split in two, with a flat top between two "
       "corners that move apart. The left corner reaches the wall and comes back upside down: at the fourth time "
       "the chain is below the axis on the left and above it on the right, and at the fifth it is all below the "
       "axis. At half a period of mode 1, the last panel, the chain is the start turned upside down and mirrored, "
       "with its lowest point, about minus 0.95, near block 15.")

ROWS = (0, 1, 2, 4, 6, 8)


@figure("m2-05-pluck-motion", size=(FULL, 2.3), panels=6, cols=3, alt=ALT)
def pluck_motion(*cs):
    d = table("pluck.csv")
    times = sorted(set(d["t"].tolist()))
    for cv, k in zip(cs, ROWS):
        t = times[k]
        m = abs(d["t"] - t) < 1e-6
        xs, ys = d["bead"][m], d["x"][m]
        cv.view(-0.8, 21.8, -4.3, 4.3)
        f = ph.Frame(cv, (0, 21), (-1.1, 1.1), box=(0, -4.0, 21, 4.0))
        cv.path([f(0, 0), f(21, 0)], color="muted", width=style.CONSTR, dash="dotted")
        for x in (0, 21):
            cv.path([f(x, -0.6), f(x, 0.6)], color="ink", width=style.AXIS)
        f.curve((xs, ys), color="ink", width=style.VECTOR)
        for x, y in zip(xs[1:-1], ys[1:-1]):
            f.point(x, y, r=1.3)
        cv.caption = f"$\\omega_0 t = {t:.1f}$" if k else "$t = 0$"
