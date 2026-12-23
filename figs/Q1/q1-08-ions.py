"""Q1, Chapter 8, fig:bhr-ions. The levels n = 1 to 5 of hydrogen, He+ and Li2+ from eq:bhr-ions,
E_n = -Z^2 (mu/m_e) hcR_inf/n^2, with hcR_inf = 13.605693122990 eV and the masses of the nuclei m_p/m_e =
1836.152673426, m_alpha/m_e = 7294.29954171 (CODATA 2022) and, for lithium 7, the AME2020 atomic mass less three
electron masses (data/Q1/ame2020). The dashed line is the ground level of hydrogen.
"""

from _q1_01 import rows

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("Three ladders of horizontal lines side by side, labelled H, He plus and Li 2 plus, on one energy axis from "
       "minus 130 to 0 eV. The H ladder has its lowest line at minus 13.6 eV. The He plus ladder starts at minus "
       "54.4 eV, and the Li 2 plus ladder at minus 122.4 eV. Each ladder has lines for n equals 1 to 5, closer "
       "together towards 0. A dashed horizontal line at minus 13.6 eV passes through the lowest line of H, the line"
       " n equals 2 of He plus and the line n equals 3 of Li 2 plus.")

RY = 13.605693122990
ME_U = 5.485799090441e-4
LI7 = next(float(r["atomic_mass_micro_u"]) * 1e-6 for r in rows("ame2020", "ame2020")
           if r["Z"] == "3" and r["A"] == "7")
ION = [("H", 1, 1836.152673426), ("He^+", 2, 7294.29954171), ("Li^{2+}", 3, (LI7 - 3 * ME_U) / ME_U)]
LEVEL = {z: [-z * z * RY / (1 + 1 / m) / n ** 2 for n in range(1, 6)] for _, z, m in ION}
assert round(ION[2][2]) == 12786
assert [f"{LEVEL[z][0]:.1f}" for z in (1, 2, 3)] == ["-13.6", "-54.4", "-122.4"]
assert all(abs(LEVEL[z][z - 1] - LEVEL[1][0]) < 0.01 for z in (2, 3))


@figure("q1-08-ions", size=(FULL, 3.2), alt=ALT)
def ions(c):
    g = ph.Frame(c, (0, 10), (-130, 0), box=(0, 0, 10.0, 6.0))
    c.path([g(0, -130), g(0, 0) + (0, 0.4)], color="ink", width=style.AXIS, arrow="->")
    for y in range(-120, 1, 20):
        c.tick(g(0, y), (1, 0))
        c.label(g(0, y), str(y), pos="left", size="footnotesize", gap=2.6, tick=True)
    c.label(g(0, 0) + (0, 0.4), r"E\ (\mathrm{eV})", pos="right", gap=4)
    c.segment(g(0, LEVEL[1][0]), g(10, LEVEL[1][0]), color="muted", width=style.CTRL, dash="dashed")
    for k, (name, z, _) in enumerate(ION):
        x0, x1 = 1.0 + 3.0 * k, 3.0 + 3.0 * k
        for n, e in enumerate(LEVEL[z], start=1):
            c.segment(g(x0, e), g(x1, e), color="ink", width=style.CURVE if n <= z else style.CONSTR)
        c.label(g((x0 + x1) / 2, LEVEL[z][0]), rf"\mathrm{{{name}}}", pos="below", gap=4)
        c.label(g(x1, LEVEL[z][0]), "n = 1", pos="above right" if z == 1 else "right", size="footnotesize", gap=3)
        if z > 1:
            c.label(g(x1, LEVEL[z][z - 1]), rf"n = {z}", pos="above right", size="footnotesize", gap=2)
        c.label(g(x0, LEVEL[z][0]), f"{LEVEL[z][0]:.1f}", pos="above left" if z == 1 else "left", size="footnotesize", gap=3)
