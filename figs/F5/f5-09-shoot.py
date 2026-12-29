"""F5, Chapter 9, fig:bvp-shoot. Shooting on the energy of the harmonic well psi'' = (x^2 - eps) psi.

(a) As Example_harmonicShoot of shoot_test.go (shoot of _f5_09), the shots from x = -6 with psi = 0 and the slope
1e-6, in 1200 RK4 steps, for eps = 0.9 (dashed), 1.0 (accent) and 1.1 (dotted). At x = 0 they have reached 6.36,
5.55 and 4.83; the first leaves the top of the plot (psi = 8) and the third the bottom (psi = -3) between x = 2
and x = 3; the shot for eps = 1 ends at 5.7e-3. (b) log10 |psi(6)| against eps from 0.5 to 7.5, on a grid of 0.01 with
points added at 10^-k on both sides of the four levels that Levels returns (1.000000000, 3.000000002, 5.000000007,
7.000000018), solid where psi(6) > 0 and dashed where it is negative. Halfway between the levels the miss is
3.7e6 at eps = 2 and 3.2e3 at eps = 6.
"""

import math

from _f5_09 import levels, shoot, shoot_path

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph


def rhs(eps):
    return lambda x, y, yp: (x * x - eps) * y


def end(eps):
    return shoot(rhs(eps), -6, 6, 0, 1e-6, 1200)[0]


LEVELS = levels(end, 0.1, 8, 0.05, 1e-13)
assert [f"{v:.9f}" for v in LEVELS] == ["1.000000000", "3.000000002", "5.000000007", "7.000000018"]
YTOP, YBOT = 8.0, -3.0
SHOTS = {}
for eps in (0.9, 1.0, 1.1):
    xs, ys, _ = shoot_path(rhs(eps), -6, 6, 0, 1e-6, 1200)
    keep = next((i for i in range(601, 1201) if not YBOT < ys[i] < YTOP), 1201)
    SHOTS[eps] = (xs[:keep], ys[:keep], ys[600], ys[-1])
assert [f"{SHOTS[e][2]:.1f}" for e in (0.9, 1.0, 1.1)] == ["6.4", "5.6", "4.8"]
assert max(SHOTS[1.0][1]) == SHOTS[1.0][2]  # the peak of the shot at the level is at x = 0
assert f"{SHOTS[1.0][3]:.1e}" == "5.7e-03" and len(SHOTS[1.0][0]) == 1201
assert 2 < SHOTS[0.9][0][-1] < 3 and 2 < SHOTS[1.1][0][-1] < 3
assert (f"{end(0.9):+.1e}", f"{end(1.1):+.1e}") == ("+6.9e+06", "-4.3e+06")
assert (f"{end(2):.0e}", f"{end(6):.0e}") == ("-4e+06", "-3e+03")

EPS = sorted({round(0.5 + i * 0.01, 2) for i in range(701)}
             | {v + s * 10.0 ** -k for v in LEVELS for s in (1, -1) for k in range(3, 11)} | set(LEVELS))
MISS = [end(e) for e in EPS]
LOG = [math.log10(abs(m)) for m in MISS]
DIPS = [LOG[EPS.index(v)] for v in LEVELS]
assert all(-11 < d < -5 for d in DIPS) and max(LOG) < 8.5


def runs():
    """The pieces of the curve with one sign of psi(6), each with the points of the sign changes at both ends."""
    out, cur = [], [(EPS[0], LOG[0])]
    for i in range(1, len(EPS)):
        cur.append((EPS[i], LOG[i]))
        if (MISS[i] > 0) != (MISS[i - 1] > 0):
            out.append((MISS[i - 1] > 0, cur[:-1]))
            cur = [(EPS[i - 1], LOG[i - 1]), (EPS[i], LOG[i])]
    out.append((MISS[-1] > 0, cur))
    return out


ALT = ("Two plots side by side. Left, psi from -3 to 8 against x from -6 to 6. Three curves stay at 0 up to about "
       "x = -3 and rise together to between 5 and 6.5 at x = 0. A dashed curve, labelled 0.9, then rises out of "
       "the top near x = 2.6. A dotted curve, labelled 1.1, crosses 0 and leaves the bottom near x = 2.4. An accent "
       "curve, labelled 1.0, falls back to 0 and stays there to x = 6. Right, log10 of the absolute value of psi at "
       "6, from -11 to 9, against epsilon from 0.5 to 7.5. A curve falls from about 8 at the left to about 2.5 at "
       "the right, with four sharp dips down to between -6 and -11, at epsilon = 1, 3, 5 and 7. The curve is solid "
       "where psi at 6 is positive and dashed where it is negative, and it changes between the two at each dip.")


@figure("f5-09-shoot", size=(FULL, 2.4), panels=2, share=False, alt=ALT)
def shoot_fig(a, b):
    g = ph.Frame(a, (-6.3, 6.3), (YBOT, YTOP), box=(0, 0, 2.3, 1.8))
    g.axes("x", "\\psi", "", "", xticks=[-6, -4, -2, 0, 2, 4, 6], yticks=[-2, 0, 2, 4, 6, 8], grid=False,
           xat=YBOT, yat=-6.3)
    a.segment(g(-6.3, 0), g(6.3, 0), color="muted", width=style.CTRL)
    for eps, dash in ((0.9, "dashed"), (1.1, "dotted")):
        g.curve((SHOTS[eps][0], SHOTS[eps][1]), color="ink", width=style.CTRL, dash=dash)
    g.curve((SHOTS[1.0][0], SHOTS[1.0][1]), color="accent", width=style.CURVE)
    a.label(g(2.2, 7.2), "0.9", pos="left")
    a.label(g(2.6, -2.2), "1.1", pos="left")
    a.label(g(3.2, 0.6), "1.0", pos="right", color="accent")
    a.label(g(-5.8, 7.2), "\\varepsilon:", pos="right")
    a.caption = "the shots"
    h = ph.Frame(b, (0.3, 7.7), (-11.5, 9.5), box=(0, 0, 2.3, 1.8))
    h.axes("\\varepsilon", "\\log_{10}\\lvert\\psi(6)\\rvert", "", "", xticks=[1, 2, 3, 4, 5, 6, 7],
           yticks=[-10, -5, 0, 5], grid=False, xat=-11.5, yat=0.3)
    for positive, pts in runs():
        h.curve(([p[0] for p in pts], [p[1] for p in pts]), color="accent", width=style.CTRL,
                dash="solid" if positive else "dashed")
    b.caption = "the miss"
