"""S14, Chapter 13, fig:nla-exr-lab-y (exr:nla-lab-readings). The fall y of bottle 2 against the time t from the
moment of release, for the pair of 0.920 kg and 1.080 kg (SIMULATED, LR_* of _s14_13c.py): seven readings, one each
0.2 s from 0.2 s to 1.4 s, with a scatter of 2 mm and rounded to the millimetre. The point at t = 0 is the release.
No curve: the reader fits the line of y against t^2.
"""

from _s14_13c import LR_T, LR_Y

from phb.figlib import figure
from phb.figlib import physics as ph

assert len(LR_T) == 7 and LR_Y.tolist()[-1] == 0.669

ALT = ("A graph of the fall y of bottle 2 in metres, from 0 to 0.7, against the time t in seconds, from 0 to 1.5. "
       "Eight dots start at zero and curve upward ever more steeply, from 0.014 m at 0.2 s to 0.669 m at 1.4 s.")


@figure("s14-13-exr-lab-y", size=(4.0, 2.3), aspect="auto", alt=ALT)
def lab_y(c):
    f = ph.Frame(c, (0, 1.5), (0, 0.7))
    tt = [0, 0.2, 0.4, 0.6, 0.8, 1.0, 1.2, 1.4]
    yt = [0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7]
    f.axes("t", "y", "s", "m", xticks=tt, yticks=yt, xticklabels=[f"{t:.1f}" if t else "0" for t in tt],
           yticklabels=[f"{y:.1f}" if y else "0" for y in yt], over=(0.1, 0.06))
    c.point(f(0.0, 0.0), color="ink", r=1.7)
    for t, y in zip(LR_T, LR_Y, strict=True):
        c.point(f(t, y), color="ink", r=1.7)
