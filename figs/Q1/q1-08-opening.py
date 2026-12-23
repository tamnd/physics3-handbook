"""Q1, Chapter 8, fig:bhr-opening. The Balmer lines of hydrogen from the NIST ASD (data/Q1/nist-h-lines), wavelengths
in air, as bright lines on a dark strip from 360 nm to 680 nm, with the limit of the series in air.

The limit is 4/R_H in vacuum with R_H = 36/(5 x 656.460 nm) from H-alpha in vacuum, as in Section 1: 364.700 nm,
divided by the refractive index of air 1.000285 near 365 nm: 364.596 nm. Lines below 400 nm are drawn darker and thinner
as n grows. The program checks the lines and the limit that the alt text names.
"""

from _q1_01 import rows, wl_rgb

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("A dark horizontal strip with a wavelength axis below it from 360 nm to 680 nm. Four bright lines stand in the"
       " strip: a red line at 656.3 nm labelled H alpha, a blue-green line at 486.1 nm labelled H beta, a blue line at"
       " 434.0 nm labelled H gamma and a violet line at 410.2 nm labelled H delta. To the left of H delta more and "
       "more lines crowd together, fainter and closer, up to a dashed line at 364.6 nm labelled series limit.")

LINES = [(int(r["n_upper"]), float(r["obs_wl_nm"])) for r in rows("nist-h-lines", "h-lines")
         if r["series"] == "Balmer"]
NAMED = {3: r"\mathrm{H}\alpha", 4: r"\mathrm{H}\beta", 5: r"\mathrm{H}\gamma", 6: r"\mathrm{H}\delta"}
W = dict(LINES)
assert [f"{W[n]:.1f}" for n in NAMED] == ["656.3", "486.1", "434.0", "410.2"]
R_H = 36 / (5 * 656.460e-9)               # 1/m, from H-alpha in vacuum (Section 1)
LIMIT = 4 / R_H * 1e9 / 1.000285           # nm in air
assert f"{4 / R_H * 1e9:.3f}" == "364.700" and f"{LIMIT:.3f}" == "364.596"
assert min(W.values()) > LIMIT and len(LINES) == 35


def colour(lam: float, n: int) -> str:
    """The colour of the line: that of its wavelength above 400 nm; below, the violet of 400 nm, darker as n grows."""
    if lam >= 400:
        return wl_rgb(lam)
    f = max(0.35, 1 - 0.03 * (n - 7))
    base = wl_rgb(400)
    return "#" + "".join(f"{round(int(base[i:i + 2], 16) * f):02X}" for i in (1, 3, 5))


@figure("q1-08-opening", size=(FULL, 1.55), alt=ALT)
def opening(c):
    g = ph.Frame(c, (360, 680), (0, 1), box=(0, 0, 12.0, 1.6))
    c.region([g(360, 0), g(680, 0), g(680, 1), g(360, 1)], color="ink", k=0.0)
    for n, lam in LINES:
        width = 1.6 if n <= 6 else max(0.35, 1.2 - 0.06 * (n - 7))
        c.segment(g(lam, 0.06), g(lam, 0.94), color=colour(lam, n), width=width)
    for n, lab in NAMED.items():
        c.label(g(W[n], 1), lab, pos="above", size="footnotesize", gap=2.5)
    c.segment(g(LIMIT, -0.12), g(LIMIT, 1.12), color="muted", width=style.CTRL, dash="dashed")
    c.text(g(LIMIT, 1.12), "series limit", pos="above", size="footnotesize")
    c.path([g(360, -0.12), g(680, -0.12) + (0.3, 0)], color="ink", width=style.AXIS, arrow="->")
    for w in range(360, 681, 40):
        c.tick(g(w, -0.12), (0, 1))
        c.label(g(w, -0.12), str(w), pos="below", size="footnotesize", gap=2.6, tick=True)
    c.label(g(680, -0.12) + (0.3, 0), r"\lambda\ (\mathrm{nm})", pos="right", gap=3)
