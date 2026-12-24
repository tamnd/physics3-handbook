"""Q1, Chapter 9, fig:frh-sticker-spectra. The excitation and emission spectra of the phosphor SrAl2O4:Eu2+,Dy3+ of
glow-in-the-dark stickers, from Matsuzawa et al. (1996) as reproduced by Van den Eeckhout, Smet and Poelman (2010)
(data/Q1/matsuzawa1996). The excitation curve gives the green glow against the wavelength of the light that charges
the phosphor; it ends at 450 nm in the paper. The vertical lines are the four LEDs of lab:frh-sticker-threshold at
405, 450, 525 and 630 nm. The scale at the top gives the photon energy hc/lambda (hc = 1239.84 eV nm). The program
checks the peaks near 365 and 525 nm and the four photon energies.
"""

from _q1_01 import rows, wl_rgb

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("A graph with a vertical scale from 0 to 100 against wavelength from 250 to 700 nm, with a second scale "
       "along the top for the photon energy from 2.0 to 4.5 eV. A blue curve labelled "
       "excitation starts near 82 at 250 nm, rises to 100 near 365 nm and falls to 40 at 450 nm, where it ends. A "
       "green curve labelled emission rises from near zero at 450 nm to 100 at 525 nm and falls to 16 at 630 nm. Four "
       "vertical coloured lines mark the LEDs: violet at 405 nm, blue at 450 nm, green at 525 nm and red at 630 nm.")

HC = 1239.841984                    # eV nm
EX = [(float(r["wavelength_nm"]), float(r["relative_intensity"])) for r in rows("matsuzawa1996", "excitation")]
EM = [(float(r["wavelength_nm"]), float(r["relative_intensity"])) for r in rows("matsuzawa1996", "emission")]
assert max(EX, key=lambda p: p[1])[0] == 365 and max(EM, key=lambda p: p[1])[0] == 525
LEDS = (405, 450, 525, 630)
EV = {lam: HC / lam for lam in LEDS}
assert [f"{EV[lam]:.2f}" for lam in LEDS] == ["3.06", "2.76", "2.36", "1.97"]


@figure("q1-09-sticker-spectra", size=(FULL, 2.9), alt=ALT)
def sticker_spectra(c):
    g = ph.Frame(c, (250, 700), (0, 120), box=(0, 0, 8.4, 3.4))
    g.axes("\\lambda", "", "nm", "", xticks=range(300, 701, 100), yticks=[0, 50, 100], grid=False)
    c.segment(g(250, 120), g(700, 120), color="ink", width=style.AXIS)
    for e in (2.0, 2.5, 3.0, 3.5, 4.0, 4.5):
        c.tick(g(HC / e, 120), (0, -1))
        c.label(g(HC / e, 120), f"{e:.1f}", pos="above", size="footnotesize", gap=2.6, tick=True)
    c.label(g(700, 120), r"E_\mathrm{ph}\ (\mathrm{eV})", pos="right", gap=4)
    for lam in LEDS:
        c.segment(g(lam, 0), g(lam, 104), color=wl_rgb(lam), width=style.VECTOR)
        c.label(g(lam, 104), rf"{lam}", pos="above", size="footnotesize", gap=2)
    c.path([g(x, y) for x, y in EX], color="series1", width=style.CURVE)
    c.path([g(x, y) for x, y in EM], color="series3", width=style.CURVE)
    c.text(g(300, 88), "excitation", pos="above", size="footnotesize", color="series1", gap=4)
    c.text(g(638, 45), "emission", pos="right", size="footnotesize", color="series3", gap=3)
