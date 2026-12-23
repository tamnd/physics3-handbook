"""F4, Chapter 8, fig:stl-shoot (interactive stl-shoot). Shooting for the modes of the hanging chain.

(a) Shots from the lower end, X(0) = 1, stepped up the chain with the height u = x/L up the page, for Lambda = 1.2
(dashed), 1.4458 (accent) and 1.7 (dotted); the hook is the open dot at X = 0, u = 1, on the thin line X = 0. The
shots end at X(1) = 0.115, 0 and -0.100 (asserted in _f4_08b). (b) The miss as a share of the widest swing of the
shot, X(1)/max|X|, against Lambda from 0 to 12: the plain chain (accent; there the widest swing is X(0) = 1, so the
share is X(1) itself) and the chain with a bead of its own mass at the lower end (dashed). The zeros are 1.4458 and
7.6178 (plain), labelled, and 1.1160 (bead), a dot named in the caption (asserted).
"""

import numpy as np
from _f4_08b import LAM_BEAD, LAM_PLAIN, shoot

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

SHOTS = [(1.2, "ink", style.VECTOR, "dashed"), (LAM_PLAIN[0], "accent", style.CURVE, "solid"),
         (1.7, "ink", style.VECTOR, "dotted")]
LS = np.linspace(0.0, 12.0, 241)


def share(lam, m):
    xs = shoot(lam, m, 100)[1]
    return float(xs[-1] / np.max(np.abs(xs)))


SH_PLAIN = np.array([share(q, 0.0) for q in LS])
SH_BEAD = np.array([share(q, 1.0) for q in LS])
ZEROS = [(LAM_PLAIN[0], "1.4458", "above right"), (LAM_PLAIN[1], "7.6178", "above left"), (LAM_BEAD[0], "", "")]
assert [z[1] for z in ZEROS[:2]] == [f"{LAM_PLAIN[0]:.4f}", f"{LAM_PLAIN[1]:.4f}"]
assert f"{LAM_BEAD[0]:.4f}" == "1.1160"
assert all(abs(SH_PLAIN[i] - shoot(q, 0.0, 100)[1][-1]) < 1e-12 for i, q in enumerate(LS))
assert np.sum(np.signbit(SH_PLAIN[1:]) != np.signbit(SH_PLAIN[:-1])) == 2
assert np.sum(np.signbit(SH_BEAD[1:]) != np.signbit(SH_BEAD[:-1])) == 1

ALT = ("(a) Three curves up a chain from the lower end, where each is 1, toward the hook, an open dot at 0 at the "
       "top, with the height up the page: the dashed shot for Lambda = 1.2 ends to the right of the hook, the "
       "dotted one for 1.7 ends to the left, and the highlighted one for 1.4458 ends on it. (b) The miss against "
       "Lambda from 0 to 12: the highlighted curve for the plain chain falls from 1, crosses zero at 1.4458, dips "
       "to minus 0.4 and crosses back at 7.6178; the dashed curve for the chain with a bead falls faster, crosses "
       "zero at 1.1160 and stays below the axis.")


@figure("f4-08-shoot", size=(FULL, 2.0), panels=2, ratios=(1, 1.4), share=False, alt=ALT)
def shoot_fig(a, b):
    f = ph.Frame(a, (-0.3, 1.1), (0, 1.0), box=(0, 0, 1.5, 1.5))
    f.axes("X", "u", "", "", xticks=[0, 0.5, 1], yticks=[0, 0.5, 1], grid=False, over=(0.25, 0.4))
    a.path([f(0, 0), f(0, 1)], color="muted", width=style.CTRL)
    for lam, color, width, dash in SHOTS:
        u, x, _ = shoot(lam, 0.0, 100)
        f.curve((x, u), color=color, width=width, dash=dash)
    a.circle(f(0, 1), 0.05, color="ink", width=style.VECTOR)
    a.label(f(0.115, 1.0), "1.2", pos="right", size="small", gap=4)
    u17, x17, _ = shoot(1.7, 0.0, 100)
    a.label(f(float(np.interp(0.4, u17, x17)), 0.4), "1.7", pos="left", size="small", gap=4)
    a.label(f(0, 1.0), "1.4458", pos="above", size="small", gap=7)

    g = ph.Frame(b, (0, 12), (-1.05, 1.05), box=(0, 0, 2.3, 1.5))
    g.axes("\\Lambda", "X(1)/X_{\\max}", "", "", xticks=[0, 4, 8, 12], yticks=[-1, 0, 1], grid=False, xat=0)
    g.curve((LS, SH_BEAD), color="ink", width=style.VECTOR, dash="dashed")
    g.curve((LS, SH_PLAIN), color="accent", width=style.CURVE)
    for lam, text, pos in ZEROS:
        g.point(lam, 0.0, r=1.6)
        if text:
            b.label(g(lam, 0.0), text, pos=pos, size="small", gap=3)
