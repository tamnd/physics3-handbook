"""F5, Chapter 9, fig:bvp-opening. An electron in a tilted quantum well of InGaN in GaN.

(a) As Example_tiltedWell of eigen_test.go (hamiltonian, eigenvalue and vector of _f5_09): the well 3 nm wide and
0.5 eV deep, effective mass 0.18 m_e, on 3999 points from -10 to 10 nm, in the field of 1.2 MV/cm, which tilts the
floor by 0.12 eV per nm, 0.36 eV across. The potential energy (black), the two bound levels -0.4063 and -0.0954 eV
(dashed, from z = -6 to 6 nm), and each wave function drawn about its own level, scaled to 0.12 eV at its largest
part (accent). (b) The two levels against the field, F = 0, 0.2, ..., 2.0 MV/cm: the lower one from -0.3896 to
-0.4334 eV, the upper one from -0.1048 to -0.0816 eV.
"""

from _f5_09 import eigenvalue, hamiltonian, vector, well_c, well_v

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

C, N, F = well_c(), 3999, 1.2
D, E, H = hamiltonian(well_v(F), C, -10, 10, N)
E0, E1 = eigenvalue(D, E, 0), eigenvalue(D, E, 1)
assert (f"{E0:.4f}", f"{E1:.4f}", f"{eigenvalue(D, E, 2):.4f}") == ("-0.4063", "-0.0954", "0.0250")
Z = [-10 + (i + 1) * H for i in range(N)]
SHOW = [i for i in range(N) if -6 <= Z[i] <= 6]
WAVES = []
for lam in (E0, E1):
    u = vector(D, E, lam)
    top = max(abs(v) for v in u)
    WAVES.append((lam, [lam + 0.12 * u[i] / top for i in SHOW]))
FS = [i / 5 for i in range(11)]
LEV = []
for f in FS:
    d, e, _ = hamiltonian(well_v(f), C, -10, 10, N)
    LEV.append((eigenvalue(d, e, 0), eigenvalue(d, e, 1)))
assert [f"{v:.3f}" for v in (LEV[0][0], LEV[-1][0], LEV[0][1], LEV[-1][1])] == ["-0.390", "-0.433", "-0.105",
                                                                               "-0.082"]
assert f"{(LEV[0][0] - LEV[6][0]) * 1000:.0f}" == "17" and f"{0.1 * F * 3:.2f}" == "0.36"
assert all(LEV[i + 1][0] < LEV[i][0] and LEV[i + 1][1] > LEV[i][1] for i in range(10))

ALT = ("Two plots side by side. Left, the energy from -0.7 to 0.1 eV against z from -6 to 6 nm. A black line runs "
       "at 0 outside the well, drops at z = -1.5 to about -0.68, rises straight across the well to about -0.32 at "
       "z = 1.5, and steps back to 0. Two dashed horizontal lines mark the levels, at about -0.41 and -0.10. On "
       "the lower one an accent bump peaks to the left of the middle. On the upper one an accent curve rises on "
       "the left, crosses its level near the middle, dips on the right, and spreads past the edges of the well. "
       "Right, the energy of the two levels, from -0.45 to -0.05 eV, against F from 0 to 2 MV/cm. The lower curve "
       "falls from about -0.39 to about -0.43, more steeply at larger F. The upper curve rises from about -0.105 "
       "to about -0.08.")


@figure("f5-09-opening", size=(FULL, 2.4), panels=2, share=False, alt=ALT)
def opening_fig(a, b):
    g = ph.Frame(a, (-6.3, 6.3), (-0.75, 0.1), box=(0, 0, 2.3, 1.8))
    g.axes("z", "E", "nm", "eV", xticks=[-6, -3, 0, 3, 6], yticks=[-0.6, -0.4, -0.2, 0], grid=False,
           xat=-0.75, yat=-6.3)
    v = well_v(F)
    a.polyline([g(-6.3, 0), g(-1.5, 0), g(-1.5, v(-1.4999)), g(1.5, v(1.4999)), g(1.5, 0), g(6.3, 0)],
               color="ink", width=style.CURVE)
    for lam, w in WAVES:
        a.segment(g(-6, lam), g(6, lam), color="muted", width=style.CTRL, dash="dashed")
        g.curve(([Z[i] for i in SHOW], w), color="accent", width=style.CTRL)
    a.label(g(2.0, E0), "-0.406\\ \\text{eV}", pos="above right")
    a.label(g(3.2, E1), "-0.095\\ \\text{eV}", pos="above right")
    a.text(g(-6.0, -0.13), "GaN", pos="below right", color="mutedtext")
    a.text(g(-0.3, -0.62), "InGaN", pos="below right", color="mutedtext")
    a.caption = "the well at 1.2 MV/cm"
    h = ph.Frame(b, (0, 2.15), (-0.46, -0.04), box=(0, 0, 2.3, 1.8))
    h.axes("F", "E", "MV/cm", "eV", xticks=[0, 0.5, 1, 1.5, 2], yticks=[-0.4, -0.3, -0.2, -0.1], grid=False,
           xat=-0.46)
    for j in (0, 1):
        h.curve((FS, [lv[j] for lv in LEV]), color="accent", width=style.CURVE)
        for f, lv in zip(FS, LEV, strict=True):
            h.point(f, lv[j], r=1.5, color="accent")
    h.point(1.2, LEV[6][0], r=2.2, hollow=True)
    h.point(1.2, LEV[6][1], r=2.2, hollow=True)
    b.text(h(0.1, LEV[0][0]), "lower level", pos="above right")
    b.text(h(0.1, LEV[0][1]), "upper level", pos="below right")
    b.caption = "the levels against the field"
