"""M1, Chapter 9, fig:nutation-path. The path of the free end of the axle of the wheel of ex:bicycle-wheel-precession,
spun at omega3 = 20 rad/s (I3 = 0.18 kg m^2, I1 = 0.17 kg m^2), from the program sims/M1/top: the angle beta of the
axle above the level, beta = 90 deg - theta, against the angle of precession phi, for 4 periods of the nodding
(1.18 s). (a) path-slow.csv, let go level and at rest: the axle dips by 5.85 deg with the period 0.294 s, and the
path has cusps on the start level. (b) path-push.csv, pushed back against the precession at the release (phi' =
-1.09 rad/s): the dip is 11.6 deg, phi' changes sign in each period, and the path has loops. The dashed line is the
mean of beta over the time. The model has no friction, so the bobbing does not die away. The figure reads
sims/M1/top/out and checks it."""

import json
import os

from phb.figlib import figure, style
from phb.figlib import physics as ph

from _m1_09 import Frame

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "sims", "M1", "top", "out")

ALT = ("Two graphs of the angle beta of the axle above the level, 0 to -12 degrees, against the angle of precession "
       "phi, 0 to 80 degrees, for a wheel spun at 20 radians per second. Left, let go at rest: the path drops from 0 "
       "to -5.85 degrees and comes back up, four times, in arches whose tops are sharp cusps at 0, at phi = 18, 37 "
       "and 55 degrees. Right, pushed back against the precession: the path dips to -11.6 degrees and makes loops "
       "near the top, where it goes backward in phi for a short time. In both a dashed line shows the mean "
       "level, near half of the dip.")


def panel(c, run, cap):
    tab = ph.read_table(os.path.join(OUT, run["file"]))
    phi = list(tab["phi_deg"])
    beta = [90 - t for t in tab["theta_deg"]]
    assert len(phi) == 801 and abs(min(beta) + run["dip"]) < 1e-3 and max(beta) < 1e-6
    f = Frame(c, (-5, 80), (-13, 1), (0, 0, 3.9, 1.6))
    c.view(-0.75, 4.75, -0.45, 2.15)
    f.axes(xlabel=r"\phi\ (^\circ)", ylabel=r"\beta\ (^\circ)", xticks=[0, 20, 40, 60], yticks=[-12, -8, -4, 0],
           xat=-13, over=0.3)
    mean = sum(beta) / len(beta)
    c.segment(f(-5, mean), f(80, mean), color="ink", width=style.CTRL, dash="dashed")
    c.curve(f.pts(phi, beta), color="accent")
    c.caption = cap
    return mean


@figure("m1-09-nutation-path", size=(4.77, 2.1), panels=2, alt=ALT)
def nutation(a, b):
    with open(os.path.join(OUT, "summary.json"), encoding="utf-8") as fh:
        run = json.load(fh)
    assert (run["i1"], run["i3"], run["theta0"]) == (0.17, 0.18, 90)
    slow, push = (next(p for p in run["paths"] if p["file"] == n) for n in ("path-slow.csv", "path-push.csv"))
    assert slow["omega3"] == push["omega3"] == 20 and slow["dphi0"] == 0 and round(push["dphi0"], 2) == -1.09
    assert (round(slow["dip"], 2), round(slow["period"], 3), round(push["dip"], 1)) == (5.85, 0.294, 11.6)
    ms = panel(a, slow, "let go at rest")
    mp = panel(b, push, "pushed back")
    assert abs(ms + slow["dip"] / 2) < 0.1 and abs(mp + push["dip"] / 2) < 0.1
