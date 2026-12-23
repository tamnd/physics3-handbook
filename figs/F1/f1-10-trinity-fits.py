"""F1, Chapter 10, fig:ssm-trinity-fits. The radius of the Trinity fireball divided by t^(2/5), against the time on a
log axis, from Table 1 of Taylor (1950) (data/F1/taylor-trinity). The first point is hollow and is not in the fits. The
level line in the accent is the fit of log10 R = A + (2/5) log10 t (_f1_10.A_FIX); the grey line is the fit with the
exponent free (_f1_04.fit), drawn as 10^a t^(b - 2/5).
"""

from phb.figlib import FULL, figure

from _f1_01 import Frame
from _f1_04 import fit
from _f1_10 import A_FIX, FIT_PTS, TRINITY, lg

XR, YR = (0.05, 100), (400, 700)
B, _, A, _ = fit([lg(t) for t, _ in FIT_PTS], [lg(r) for _, r in FIT_PTS])
assert abs(B - 0.390) < 5e-4


def comp(t_s, r):
    return r / t_s ** 0.4


ALT = ("A graph of R over t to the power 2/5, in metres per second to the power 2/5, from 400 to 700 up, against "
       "the time t in milliseconds on a log axis, from 0.05 to 100 across. A hollow dot at 0.1 ms lies near 440. "
       "The other dots lie between about 560 and 620: they are highest between 0.4 and 2 ms and fall slowly to "
       "about 560 at 60 ms. A level line in the accent near 584 is marked exponent 2/5. A grey line falls slowly "
       "from about 610 at 0.2 ms to about 560 at 70 ms, and is marked exponent free, 0.390.")


@figure("f1-10-trinity-fits", size=(FULL, 2.7), alt=ALT)
def trinity_fits(c):
    f = Frame(c, XR, YR, (0, 0, 4.3, 2.2), logx=True)
    f.axes(xlabel=r"$t$ (ms)", ylabel=r"$R/t^{2/5}$ ($\mathrm{m/s^{2/5}}$)", xticks=[0.1, 1, 10, 100],
           yticks=[400, 500, 600, 700], xticklabels=["0.1", "1", "10", "100"],
           yticklabels=["400", "500", "600", "700"])
    level = 10 ** A_FIX
    c.path([f(0.2, level), f(70, level)], color="accent", width=1.0)
    ts = [0.2e-3 * (350 ** (i / 100)) for i in range(101)]
    c.path(f.pts([t * 1e3 for t in ts], [10 ** A * t ** (B - 0.4) for t in ts]), color="muted", width=1.0)
    for i, (t, r) in enumerate(TRINITY):
        f.mark(t * 1e3, comp(t, r), color="ink", hollow=(i == 0), r=2.0)
    c.text(f(0.2, level), "exponent 2/5", pos="below right", gap=12, color="accent")
    c.text(f(70, 10 ** A * 0.07 ** (B - 0.4)), f"exponent free, {B:.3f}", pos="below left", gap=6,
           color="mutedtext")
