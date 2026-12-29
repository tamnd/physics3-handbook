"""F5, Chapter 8, fig:lin-power. The power method on a chain of 101 atoms, and the local mode of a carbon atom.

(a) As Example_localMode of eigen_test.go (chain and power of _f5_08), the error of the estimate against the step,
both on logarithmic scales. With one carbon atom in the middle (accent), the error against the local mode of the
endless chain, 4/(mu (2 - mu)) = 5.952588, falls by a factor of about (3.996/5.953)^2 = 0.45 a step, and the method
stops after 47 steps, 2.8e-14 from it. In the pure chain (black), the error against 2 + 2 cos(pi/102) falls by
0.9986 a step. The dashed black curve is the change of the estimate from one step to the next, which the method
tests: it reaches the tolerance 1e-14 times the estimate, the dotted line, after 13839 steps, when the error is
still 3.0e-11. (b) The
displacements of the local mode, u = M^(-1/2) x, from the vector the power method returns, for the 21 atoms around
the carbon, scaled to 1 at the carbon atom. They alternate in sign and shrink by mu/(2 - mu) = 0.2717 from atom to
atom; the dashed curves are plus and minus that envelope.
"""

import math

from _f5_08 import chain, power

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

N, MSI = 101, 28.0855
MU = 12 / MSI
START = [1 / (1 + i % 7) for i in range(N)]
LC, XC, KC, SEENC = power(chain(N, MU), START, 1e-14, 10000)
LP, XP, KP, SEENP = power(chain(N, 1), START, 1e-14, 100000)
EXC, EXP = 4 / (MU * (2 - MU)), 2 + 2 * math.cos(math.pi / 102)
assert (f"{LC:.12f}", KC, f"{EXC:.12f}") == ("5.952588125316", 47, "5.952588125316")
assert (f"{LP:.12f}", KP, f"{EXP:.12f}") == ("3.999051439396", 13839, "3.999051439427")
assert f"{EXP - LP:.1e}" == "3.0e-11" and f"{EXC - LC:.1e}" == "2.8e-14"
RC = (2 + 2 * math.cos(2 * math.pi / 102)) / EXC
assert f"{RC:.4f}" == "0.6713" and f"{RC ** 2:.2f}" == "0.45"
RP = (2 + 2 * math.cos(2 * math.pi / 102)) / EXP
assert f"{RP ** 2:.4f}" == "0.9986"

FLOOR = 1e-16


def lg(v):
    return math.log10(max(abs(v), FLOOR))


KS = sorted({round(10 ** (t / 100)) for t in range(0, 415)} | {KP})  # steps evenly spread on the log scale
ERRC = [(math.log10(k), lg(e - EXC)) for k, e in enumerate(SEENC, 1)]
ERRP = [(math.log10(k), lg(SEENP[k - 1] - EXP)) for k in KS if k <= KP]
STEP = [(math.log10(k), lg(SEENP[k - 1] - SEENP[k - 2])) for k in KS if 2 <= k <= KP]
TOL = math.log10(1e-14 * LP)

U = [XC[i] / (math.sqrt(MU) if i == N // 2 else 1.0) for i in range(N)]
U = [v / U[N // 2] for v in U]
Z = MU / (2 - MU)
assert f"{Z:.4f}" == "0.2717" and f"{U[N // 2 + 1]:.4f}" == f"{-Z:.4f}" == f"{U[N // 2 - 1]:.4f}"
SHOW = range(N // 2 - 10, N // 2 + 11)

ALT = ("Two plots side by side. Left, log10 of the error, from -16 to 0, against the step on a logarithmic scale "
       "from 1 to 10 to the 4. An accent curve, labelled carbon, falls steeply and ends near -13.6 at about 47 steps. "
       "A solid black curve, labelled pure chain, falls slowly and ends near -10.5 at about 14 000 steps. A dashed "
       "black curve, labelled change per step, lies below it and ends on a dotted horizontal line near -13.4, "
       "labelled tolerance. Right, u_n over u_0, from -0.4 to 1, against n from -10 to 10. An accent dot at 1 over "
       "n = 0 is labelled carbon. Black dots, labelled silicon, lie at about -0.27 at n = plus and minus 1, about "
       "0.07 at plus and minus 2, and close to 0 further out, joined by thin lines. Two dashed grey curves, plus "
       "and minus 0.27 to the power of the distance from 0, enclose them.")


@figure("f5-08-power", size=(FULL, 2.4), panels=2, share=False, alt=ALT)
def power_fig(a, b):
    g = ph.Frame(a, (0, 4.3), (-16.5, 0.5), box=(0, 0, 2.3, 1.8))
    g.axes("\\text{step}", "\\log_{10}\\text{error}", "", "", xticks=[0, 1, 2, 3, 4],
           xticklabels=["1", "10", "10^{2}", "10^{3}", "10^{4}"], yticks=[-16, -12, -8, -4, 0], grid=False,
           xat=-16.5)
    a.segment(g(0, TOL), g(4.3, TOL), color="muted", width=style.CTRL, dash="dotted")
    g.curve(([p[0] for p in STEP], [p[1] for p in STEP]), color="ink", width=style.CTRL, dash="dashed")
    g.curve(([p[0] for p in ERRP], [p[1] for p in ERRP]), color="ink", width=style.CTRL)
    g.curve(([p[0] for p in ERRC], [p[1] for p in ERRC]), color="accent", width=style.CTRL)
    a.text(g(1.75, -11.0), "carbon", pos="right", color="accent")
    a.text(g(2.1, -2.2), "pure chain", pos="right")
    a.text(g(3.25, -6.8), "change per step", pos="left")
    a.text(g(3.9, TOL), "tolerance", pos="below left", color="mutedtext")
    a.caption = "the convergence"
    h = ph.Frame(b, (-10.5, 10.5), (-0.45, 1.1), box=(0, 0, 2.3, 1.8))
    h.axes("n", "u_n / u_0", "", "", xticks=[-10, -5, 0, 5, 10], yticks=[-0.4, 0, 0.4, 0.8], grid=False,
           xat=-0.45, yat=-10.5)
    b.segment(h(-10.5, 0), h(10.5, 0), color="muted", width=style.CTRL)
    for sign in (1, -1):
        xs = [t / 10 for t in range(-105, 106)]
        h.curve((xs, [sign * Z ** abs(t) for t in xs]), color="muted", width=style.CTRL, dash="dashed")
    pts = [(i - N // 2, U[i]) for i in SHOW]
    b.polyline([h(n, u) for n, u in pts], color="ink", width=style.CTRL)
    for n, u in pts:
        h.point(n, u, color="accent" if n == 0 else "ink", r=1.9 if n == 0 else 1.6)
    b.text(h(0.6, 1.0), "carbon", pos="right", color="accent")
    b.text(h(3.0, -0.3), "silicon", pos="right")
    b.caption = "the local mode"
