"""Q1, Chapter 8, fig:bhr-urey. The shifts of the lines of mass 2 from the Balmer lines, as printed by Urey,
Brickwedde and Murphy (1932) (data/Q1/urey1932), each divided by the air wavelength of the hydrogen line from NIST
(data/Q1/nist-h-lines). The reading error of 0.002 nm is drawn as a bar. The line is eq:bhr-isotope-shift,
1 - R_H/R_D = 2.720e-4, with the CODATA 2022 masses m_p/m_e = 1836.152673426 and m_d/m_e = 3670.482967655.
"""

from _q1_01 import rows

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("A plot of the shift of the line of mass 2 relative to the hydrogen line, in units of ten to the minus 4, "
       "from 2.4 to 3.2, against the four lines H alpha, H beta, H gamma and H delta. A horizontal line at 2.720 is "
       "labelled reduced mass. Short bars near 2.73 mark the values that Urey calculated. Circles for ordinary "
       "hydrogen lie at 2.77 to 2.79. Squares for the first sample lie at 2.74, 2.58 and 2.69. Triangles for the "
       "second sample lie at 2.77, 2.71 and 2.71. Each measured mark has a short vertical bar.")

MP, MD = 1836.152673426, 3670.482967655
SHARE = 1 - (1 + 1 / MD) / (1 + 1 / MP)
assert f"{SHARE * 1e4:.3f}" == "2.720"
LAM = {int(r["n_upper"]): float(r["obs_wl_nm"]) for r in rows("nist-h-lines", "h-lines") if r["series"] == "Balmer"}
DATA = {}
for r in rows("urey1932", "shifts"):
    if r["shift_angstrom"]:
        n = int(r["n_upper"])
        DATA.setdefault(r["sample"], []).append((n, float(r["shift_angstrom"]) / 10 / LAM[n] * 1e4))
ERR = {n: 0.002 / LAM[n] * 1e4 for n in (3, 4, 5, 6)}
SAMPLES = [("calculated", "calculated by Urey", 0.0, "ink"),
           ("ordinary hydrogen", "ordinary hydrogen", -0.18, "series1"), ("first sample", "first sample", 0.0, "series2"), ("second sample", "second sample", 0.18, "series3")]
assert sorted(DATA) == sorted(s for s, _, _, _ in SAMPLES)
V = {s: [f"{v:.2f}" for _, v in DATA[s]] for s in DATA}
assert all(abs(v - 2.73) < 0.003 for _, v in DATA["calculated"]) and V["ordinary hydrogen"] == ["2.77", "2.78", "2.79"]
assert V["first sample"] == ["2.74", "2.58", "2.69"] and V["second sample"] == ["2.77", "2.71", "2.71"]
NAMES = {3: r"\mathrm{H}\alpha", 4: r"\mathrm{H}\beta", 5: r"\mathrm{H}\gamma", 6: r"\mathrm{H}\delta"}


def marker(c, p, kind, color):
    if kind == "first sample":
        c.polygon([p + (-0.07, -0.07), p + (0.07, -0.07), p + (0.07, 0.07), p + (-0.07, 0.07)], fill="white",
                  color=color, width=style.VECTOR)
    elif kind == "second sample":
        c.polygon([p + (-0.08, -0.06), p + (0.08, -0.06), p + (0, 0.08)], fill="white", color=color,
                  width=style.VECTOR)
    else:
        c.point(p, color=color, hollow=True, r=2.4)


@figure("q1-08-urey", size=(FULL, 2.9), alt=ALT)
def urey(c):
    g = ph.Frame(c, (2.4, 6.6), (2.4, 3.2), box=(0, 0, 6.6, 4.4))
    g.axes("", r"\Delta\lambda/\lambda_\mathrm{H}\ (10^{-4})", xticks=[3, 4, 5, 6],
           xticklabels=[NAMES[n] for n in (3, 4, 5, 6)], yticks=[2.4, 2.6, 2.8, 3.0, 3.2],
           yticklabels=["2.4", "2.6", "2.8", "3.0", "3.2"], grid=False)
    c.segment(g(2.4, SHARE * 1e4), g(6.6, SHARE * 1e4), color="muted", width=style.CURVE)
    c.text(g(6.6, SHARE * 1e4), "reduced mass", pos="right", size="footnotesize", gap=3)
    for key, name, dx, col in SAMPLES:
        for n, v in DATA[key]:
            x = n + dx
            if key == "calculated":
                c.segment(g(x - 0.12, v), g(x + 0.12, v), color=col, width=style.CURVE)
                continue
            c.segment(g(x, v - ERR[n]), g(x, v + ERR[n]), color=col, width=style.CTRL)
            marker(c, g(x, v), key, col)
    for i, (key, name, _, col) in enumerate(SAMPLES):
        p = g(6.75, 3.12 - 0.09 * i) + (0.15, 0)
        if key == "calculated":
            c.segment(p + (-0.12, 0), p + (0.12, 0), color=col, width=style.CURVE)
        else:
            marker(c, p, key, col)
        c.text(p + (0.15, 0), name, pos="right", size="footnotesize", color=col)
