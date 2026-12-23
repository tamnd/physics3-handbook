"""Q1, Chapter 8, fig:bhr-pickering. The Balmer lines of hydrogen (n_i = 3 to 6 down to 2) and the Pickering lines
of He+ (n_i = 6 to 12 down to 4) in air, from 400 nm to 700 nm. The vacuum wave numbers are Z^2 R_M (1/n_f^2 -
1/n_i^2) with R_M = R_inf/(1 + m_e/M) (eq:bhr-rm), R_inf = 10973731.568157 /m, m_p/m_e = 1836.152673426 and
m_alpha/m_e = 7294.29954171 (CODATA 2022). The air wavelengths follow from Edlen's formula of 1966 for standard air
(eq:bhr-edlen). The program checks the wavelengths that the alt text names and the line n_i = 5 at 1012.4 nm.
"""

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("Two rows of vertical lines on one wavelength axis from 400 nm to 700 nm in air. The upper row, labelled "
       "hydrogen, has lines at 656.3, 486.1, 434.1 and 410.2 nm. The lower row, labelled ionized helium, has lines "
       "at 656.0, 541.2, 485.9, 454.2, 433.9, 420.0 and 410.0 nm. Every second line of the lower row sits just left"
       " of a line of the upper row, and the others fall between them.")

R_INF = 10973731.568157
MP, MA = 1836.152673426, 7294.29954171


def edlen(lam_vac_nm):
    s2 = (1000 / lam_vac_nm) ** 2
    return 1 + 1e-8 * (8342.13 + 2406030 / (130 - s2) + 15997 / (38.9 - s2))


def air(z, m, nf, ni):
    lv = 1e9 / (z * z * R_INF / (1 + 1 / m) * (1 / nf ** 2 - 1 / ni ** 2))
    return lv / edlen(lv)


H = {ni: air(1, MP, 2, ni) for ni in (3, 4, 5, 6)}
HE = {ni: air(2, MA, 4, ni) for ni in range(6, 13)}
assert [f"{v:.1f}" for v in H.values()] == ["656.3", "486.1", "434.1", "410.2"]
assert [f"{v:.1f}" for v in HE.values()] == ["656.0", "541.2", "485.9", "454.2", "433.9", "420.0", "410.0"]
assert f"{air(2, MA, 4, 5):.1f}" == "1012.4"
assert all(0 < H[ni // 2] - HE[ni] < 0.3 for ni in (6, 8, 10, 12))


@figure("q1-08-pickering", size=(FULL, 1.9), alt=ALT)
def pickering(c):
    g = ph.Frame(c, (400, 700), (0, 3), box=(0, 0, 10.0, 3.0))
    g.axes("", "", xticks=[400, 450, 500, 550, 600, 650, 700], yticks=[], grid=False, over=(0.3, 0))
    c.label(g(700, 0) + (0.3, 0), r"\lambda_\mathrm{air}\ (\mathrm{nm})", pos="right", gap=3)
    for ni, lam in H.items():
        c.segment(g(lam, 1.95), g(lam, 2.85), color="ink", width=style.CURVE)
    for ni, lam in HE.items():
        c.segment(g(lam, 0.75), g(lam, 1.65), color="accent", width=style.CURVE)
        c.label(g(lam, 0.75), str(ni), pos={12: "below left"}.get(ni, "below"), size="footnotesize", gap=2)
    c.text(g(400, 2.4) + (-0.15, 0), "hydrogen", pos="left", size="footnotesize")
    c.text(g(400, 1.2) + (-0.15, 0), "ionized helium", pos="left", size="footnotesize", color="accent")
