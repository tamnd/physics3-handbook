"""Q1, Chapter 3, fig:bbr-planck-family. The spectral radiance per unit wavelength of black bodies at 3000, 4000,
5000 and 5772 K, from 0 to 2000 nm, with the visible band and the line on which the peaks lie.

The program checks the numbers of the alt text: the peaks at 966, 724, 580 and 502 nm, the peak heights (about 1.0,
4.2, 12.8 and 26.2 in the unit of the axis), and that the peaks follow B ~ lambda^-5 on the dashed line. The moving
figure planck-temperature draws the same plot with a slider for T.
"""

from _q1_03 import B_WIEN, b_lambda

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

TS = (3000.0, 4000.0, 5000.0, 5772.0)
U = 1e12                                   # W m^-2 sr^-1 m^-1 in one MW m^-2 sr^-1 um^-1
PEAKS = [(B_WIEN / t * 1e9, b_lambda(B_WIEN / t, t) / U) for t in TS]
assert [round(p[0]) for p in PEAKS] == [966, 724, 580, 502]
assert [f"{p[1]:.1f}" for p in PEAKS] == ["1.0", "4.2", "12.8", "26.2"]


def ridge(lam_nm: float) -> float:
    """The height of the peak whose wavelength is lam_nm: B(b/T, T) with T = b/lambda."""
    t = B_WIEN / (lam_nm * 1e-9)
    return b_lambda(lam_nm * 1e-9, t) / U


assert all(abs(ridge(l) - h) < 1e-9 * h for l, h in PEAKS)
L_TOP = PEAKS[3][0] * (PEAKS[3][1] / 31.5) ** 0.2
assert abs(ridge(L_TOP) - 31.5) < 1e-6
assert all(b_lambda(l * 1e-9, 5772.0) / U < 6 for l in (1450, 1600, 2000))

ALT = ("A plot of spectral radiance per unit wavelength, in MW per square metre per steradian per micrometre, from "
       "0 to 32, against wavelength from 0 to 2000 nm. A shaded band marks the visible light from 400 to 700 nm. Four "
       "humped curves for 3000, 4000, 5000 and 5772 K, named in a key at the upper right: each higher curve lies "
       "above the lower ones at every wavelength. Their peaks, at 966, 724, 580 and 502 nm with heights of about 1, 4.2, 12.8 and 26.2, lie on a "
       "dashed line that falls steeply toward longer wavelengths.")


@figure("q1-03-planck-family", size=(FULL, 2.6), alt=ALT)
def planck_family(c):
    g = ph.Frame(c, (0, 2000), (0, 32), box=(0, 0, 9.0, 3.4))
    g.axes(r"\lambda", r"B_\lambda\;(\mathrm{MW\,m^{-2}\,sr^{-1}}\,\mu\mathrm{m^{-1}})", "nm", "",
           xticks=[0, 500, 1000, 1500, 2000], yticks=[0, 10, 20, 30])
    c.region([g(400, 0), g(700, 0), g(700, 32), g(400, 32)], color="series3", k=0.85)
    c.text(g(600, 31.8), "visible", pos="below", size="footnotesize")
    g.curve(ridge, L_TOP, 2000, color="muted", width=style.CTRL, dash="dashed")
    cols = ("series5", "series4", "series2", "series1")
    for t, col in zip(TS, cols):
        g.curve(lambda l, t=t: b_lambda(max(l, 50) * 1e-9, t) / U, 50, 2000, color=col)
    for i, (t, col) in enumerate(zip(reversed(TS), reversed(cols))):
        y = 28 - 3.4 * i
        c.segment(g(1450, y), g(1560, y), color=col, width=style.VECTOR)
        c.label(g(1580, y), rf"{t:.0f}\ \mathrm{{K}}", pos="right", size="footnotesize", color=col)
