"""Q1, Chapter 8, fig:bhr-ritz. The Ritz combination principle with H-alpha, H-beta and Paschen-alpha: the wave
numbers in vacuum of H-alpha and H-beta, from the NIST air wavelengths 656.279 nm and 486.135 nm (data/Q1/nist-h-lines)
with the refractive index of air of Peck and Reeder (1972), as in ex:bhr-ritz-paschen, and their difference T_3 - T_4,
the first Paschen line. The program checks the three wave numbers that the alt text names.
"""

from _q1_01 import rows

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("A horizontal axis of the wave number from 0 to 21000 per centimetre. Two arrows start at zero. The upper one, "
       "labelled H beta, ends at 20565. The lower one, labelled H alpha, ends at 15233. A third arrow, labelled "
       "Paschen alpha, continues the lower row from the tip of H alpha to 20565, and its length is marked 5331 per "
       "centimetre. A dotted vertical line joins the tips of the H beta and Paschen alpha arrows.")


def n_air(lam_nm: float) -> float:
    """The refractive index of dry air at 15 C and 101.325 kPa (Peck and Reeder 1972), lam_nm in vacuum."""
    s2 = (1e3 / lam_nm) ** 2
    return 1 + 1e-8 * (8060.51 + 2480990 / (132.274 - s2) + 17455.7 / (39.32957 - s2))


def vacuum(air_nm: float) -> float:
    v = air_nm
    for _ in range(8):
        v = air_nm * n_air(v)
    return v


AIR = {int(r["n_upper"]): float(r["obs_wl_nm"]) for r in rows("nist-h-lines", "h-lines") if r["series"] == "Balmer"}
NU_A, NU_B = 1e7 / vacuum(AIR[3]), 1e7 / vacuum(AIR[4])        # 1/cm
assert f"{NU_A:.2f}" == "15233.21" and f"{NU_B:.2f}" == "20564.67"
assert [f"{x:.0f}" for x in (NU_B, NU_A, NU_B - NU_A)] == ["20565", "15233", "5331"]
assert f"{NU_B - NU_A:.2f}" == "5331.46"


@figure("q1-08-ritz", size=(FULL, 1.45), alt=ALT)
def ritz(c):
    g = ph.Frame(c, (0, 21000), (0, 2), box=(0, 0, 11.0, 2.0))
    c.arrow(g(0, 1.45), g(NU_B, 1.45), color="series1", width=style.CURVE)
    c.label(g(NU_B / 2, 1.45), r"\mathrm{H}\beta", pos="above", color="series1", size="footnotesize")
    c.arrow(g(0, 0.7), g(NU_A, 0.7), color="series2", width=style.CURVE)
    c.label(g(NU_A / 2, 0.7), r"\mathrm{H}\alpha", pos="above", color="series2", size="footnotesize")
    c.arrow(g(NU_A, 0.7), g(NU_B, 0.7), color="series3", width=style.CURVE)
    c.label(g((NU_A + NU_B) / 2, 0.7), r"\mathrm{Pa}\alpha", pos="above", color="series3", size="footnotesize")
    c.label(g((NU_A + NU_B) / 2, 0.7), r"5331\ \mathrm{cm^{-1}}", pos="below", color="series3", size="footnotesize")
    c.segment(g(NU_B, 0.7), g(NU_B, 1.45), color="muted", width=style.CTRL, dash="dotted")
    c.path([g(0, 0), g(21000, 0) + (0.3, 0)], color="ink", width=style.AXIS, arrow="->")
    for w in range(0, 21000, 5000):
        c.tick(g(w, 0), (0, 1))
        c.label(g(w, 0), str(w), pos="below", size="footnotesize", gap=2.6, tick=True)
    c.label(g(21000, 0) + (0.3, 0), r"\tilde{\nu}\ (\mathrm{cm^{-1}})", pos="right", gap=3)
