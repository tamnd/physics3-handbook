"""Q1, Chapter 9, fig:frh-ne-levels. The low levels of the neon atom from the NIST Atomic Spectra Database
(data/Q1/nist-ne-levels), converted to eV with hc = 1.239841984e-4 eV cm. (a) The ground level 2p6, the four levels
2p5 3s near 16.7 eV, the ten levels 2p5 3p near 18.7 eV and the ionization limit at 21.56 eV; the dashed arrow is the
energy that an electron gives in a collision, the red arrow a visible line from 3p to 3s, and the violet arrow the
line from a 3s level to the ground in the far ultraviolet (73.59 nm in vacuum). (b) The same 14 levels enlarged, with
three of the brightest visible lines of data/Q1/nist-flame-lines (585.25, 640.22 and 692.95 nm in air), drawn in
their colours (the yellow darker, to show on white); the labels give the wavelengths in nm. The program checks the
energies, the 3p span 18.38 to 18.97 eV and the ultraviolet wavelengths.
"""

from _q1_01 import rows, wl_rgb

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("Two panels of energy levels of neon. Panel a: a vertical energy axis from 0 to 22 eV. The ground level is at "
       "0 and labelled 2p6. A group of four close levels near 16.7 eV is labelled 2p5 3s, and a group of ten close levels near 18.7 eV "
       "is labelled 2p5 3p. A dashed line at 21.56 eV is labelled ionization. A dashed upward arrow from the ground "
       "to the 3p group is labelled collision. A short red arrow goes down from the 3p group to the 3s group, and a "
       "long violet arrow goes down from the 3s group to the ground, labelled 73.6 nm. Panel b: the two groups "
       "enlarged on an axis from 16.4 to 19.2 eV, the four 3s levels from 16.62 to 16.85 eV and the ten 3p levels "
       "from 18.38 to 18.97 eV. Three arrows go down from 3p levels to 3s levels: a yellow one labelled 585.2 and "
       "two red ones labelled 640.2 and 692.9.")

HC = 1.239841984e-4                         # eV cm
LEV = [(r["configuration"], r["term"], r["J"], float(r["level_cm-1"])) for r in rows("nist-ne-levels", "ne-levels")]
LIMIT = [k * HC for cfg, t, j, k in LEV if t == "limit"][0]
S3 = sorted(k * HC for cfg, t, j, k in LEV if cfg.endswith("3s"))
P3 = sorted(k * HC for cfg, t, j, k in LEV if cfg.endswith("3p"))
assert len(S3) == 4 and len(P3) == 10
assert f"{S3[0]:.2f}-{S3[-1]:.2f}" == "16.62-16.85" and f"{P3[0]:.2f}-{P3[-1]:.2f}" == "18.38-18.97"
assert f"{LIMIT:.2f}" == "21.56"
UV = sorted(1e7 / k for cfg, t, j, k in LEV if cfg.endswith("3s") and j == "1")     # nm in vacuum
assert [f"{v:.2f}" for v in UV] == ["73.59", "74.37"]
LINES = {float(r["obs_wl_air_nm"]): (float(r["E_upper_cm-1"]) * HC, float(r["E_lower_cm-1"]) * HC)
         for r in rows("nist-flame-lines", "ne-lines") if r["obs_wl_air_nm"] in ("585.24878", "640.2248", "692.94672")}
assert len(LINES) == 3
for lam, (eu, el) in LINES.items():       # the air wavelength is the vacuum one over n = 1.00028
    assert abs(1239.841984 / (eu - el) / 1.00028 - lam) < 0.02, lam


@figure("q1-09-ne-levels", size=(FULL, 3.3), panels=2, ratios=(1, 1.2), share=False, alt=ALT)
def ne_levels(a, b):
    g = ph.Frame(a, (0, 10), (0, 22), box=(0, 0, 3.6, 6.0))
    a.path([g(0, 0), g(0, 22) + (0, 0.35)], color="ink", width=style.AXIS, arrow="->")
    for y in range(0, 23, 4):
        a.tick(g(0, y), (1, 0))
        a.label(g(0, y), str(y), pos="left", size="footnotesize", gap=2.6, tick=True)
    a.label(g(0, 22) + (0, 0.35), r"E\ (\mathrm{eV})", pos="right", gap=4)
    a.segment(g(2.5, 0), g(10, 0), color="ink", width=style.CURVE)
    for e in S3 + P3:
        a.segment(g(2.5, e), g(10, e), color="ink", width=style.CONSTR)
    a.segment(g(2.5, LIMIT), g(10, LIMIT), color="muted", width=style.CTRL, dash="dashed")
    a.text(g(10, LIMIT), "ionization", pos="above left", size="footnotesize", gap=2)
    a.label(g(10, sum(P3) / 10), r"2p^5\,3p", pos="right", size="footnotesize", gap=3)
    a.label(g(10, sum(S3) / 4), r"2p^5\,3s", pos="right", size="footnotesize", gap=3)
    a.label(g(10, 0), r"2p^6", pos="right", size="footnotesize", gap=3)
    a.arrow(g(1.4, 0), g(1.4, P3[3]), color="ink", width=style.VECTOR, dash="dashed")
    a.text(g(1.4, 7.0), "collision", pos="right", size="footnotesize", gap=3)
    a.arrow(g(4.6, P3[3]), g(4.6, S3[0]), color=wl_rgb(640), width=style.VECTOR)
    a.arrow(g(7.6, S3[3]), g(7.6, 0), color=wl_rgb(395), width=style.VECTOR)
    a.label(g(7.6, 8.0), rf"{UV[0]:.1f}\ \mathrm{{nm}}", pos="left", size="footnotesize", gap=3, color=wl_rgb(395))
    a.caption = "levels of neon"
    h = ph.Frame(b, (0, 10), (16.4, 19.2), box=(0, 0, 4.4, 6.0))
    b.path([h(0, 16.4), h(0, 19.2) + (0, 0.35)], color="ink", width=style.AXIS, arrow="->")
    for y in (16.5, 17.0, 17.5, 18.0, 18.5, 19.0):
        b.tick(h(0, y), (1, 0))
        b.label(h(0, y), f"{y:.1f}", pos="left", size="footnotesize", gap=2.6, tick=True)
    b.label(h(0, 19.2) + (0, 0.35), r"E\ (\mathrm{eV})", pos="right", gap=4)
    for e in S3 + P3:
        b.segment(h(1.0, e), h(8.4, e), color="ink", width=style.CONSTR)
    b.label(h(8.4, sum(P3) / 10), r"3p", pos="right", size="footnotesize", gap=3)
    b.label(h(8.4, sum(S3) / 4), r"3s", pos="right", size="footnotesize", gap=3)
    for x, lam in zip((2.2, 4.4, 6.6), sorted(LINES)):
        eu, el = LINES[lam]
        b.arrow(h(x, eu), h(x, el), color="#D4A000" if lam < 590 else wl_rgb(lam), width=style.VECTOR)
        b.label(h(x, (eu + el) / 2), rf"{lam:.1f}", pos="right", size="footnotesize", gap=2)
    b.caption = "enlarged"
