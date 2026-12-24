"""A1, Chapter 11, fig:hub-sdss-spectrum. The SDSS spectrum of the galaxy MCG 10-16-037 (plate 950, MJD 52378, fibre
338), one of the 11 galaxies of lab:hub-sdss, from the data set sdss-galaxies (SDSS DR18, almeida2023). The
wavelengths are in vacuum. (a) The whole spectrum, 382 to 720 nm, with H-alpha and H-beta at rest (dashed) and where
they appear. (b) Close to H-alpha: the line moves from 656.46 nm to 670.93 nm, by 14.47 nm.

The program measures the centre of H-alpha with line_centre() of _a1_11 and checks the numbers of the text and of
ex:hub-lab-redshift: the centre 670.93 nm, z = 0.02204 against 0.022030 of SDSS, and a velocity of 6606 km/s.
"""

from phb.figlib import figure, style
from phb.figlib import physics as ph

from _a1_11 import C_KMS, HA_VAC, HB_VAC, lab_galaxies, lab_spectrum, line_centre

G = next(g for g in lab_galaxies() if g["name"] == "MCG10-16-037")
W, F = lab_spectrum(G)
Z0 = G["z_sdss"]
CEN = line_centre(W, F, HA_VAC * (1 + Z0))
Z = CEN / HA_VAC - 1
assert (round(W.min()), round(W.max()), round(HA_VAC, 2), round(CEN, 2)) == (382, 720, 656.46, 670.93)
assert (Z0, round(Z, 5), round(Z * C_KMS), round(CEN - HA_VAC, 2)) == (0.02203, 0.02204, 6606, 14.47)
HB_OBS = HB_VAC * (1 + Z)

ALT = ("Two graphs of the flux of a galaxy against wavelength in nanometres. (a) From 380 to 720 nanometres: a low, "
       "slightly falling continuum with narrow bright emission lines. The two tallest lines stand near 512 and "
       "671, and smaller ones near 497 and 507. Dashed lines at 486 and 656 mark where H-beta and H-alpha lie at "
       "rest, and arrows lead from each dashed line to the observed line, to the right. (b) A close view from 650 "
       "to 680 nanometres: the dashed rest line at 656.46, the tall H-alpha line at 670.93 with two small lines on "
       "each side of it, and a double arrow between them marked 14.47 nanometres.")


@figure("a1-11-sdss-spectrum", size=(4.25, 3.5), aspect="auto", alt=ALT)
def plot(c):
    top = 1400.0
    f = ph.Frame(c, (380.0, 720.0), (0.0, top), box=(0.0, 2.0, 3.7, 3.2))
    f.axes(r"\lambda", "F", "nm", "", xticks=[400, 450, 500, 550, 600, 650, 700], yticks=[0, 500, 1000],
           grid=False, over=(0.12, 0.1))
    keep = (W >= 380) & (W <= 720)
    c.path(f.pts(W[keep], F[keep]), color="series1", width=style.CTRL)
    for rest, obs, name in ((HB_VAC, HB_OBS, r"\mathrm{H}\beta"), (HA_VAC, CEN, r"\mathrm{H}\alpha")):
        c.path([f(rest, 0), f(rest, top)], color="muted", width=style.CTRL, dash="dashed")
        c.arrow(f(rest, 0.9 * top), f(obs, 0.9 * top), color="ink", width=style.CTRL)
        c.label(f(rest, top), name, pos="left", size="footnotesize")
    c.text(f(380, top) + (0.0, 0.2), "(a)", pos="right", gap=0, size="footnotesize")

    g = ph.Frame(c, (650.0, 680.0), (0.0, top), box=(0.0, 0.0, 3.7, 1.4))
    g.axes(r"\lambda", "F", "nm", "", xticks=[650, 655, 660, 665, 670, 675, 680], yticks=[0, 500, 1000],
           grid=False, over=(0.12, 0.1))
    near = (W >= 650) & (W <= 680)
    c.path(g.pts(W[near], F[near]), color="series1", width=style.CURVE)
    c.path([g(HA_VAC, 0), g(HA_VAC, top)], color="muted", width=style.CTRL, dash="dashed")
    c.path([g(CEN, 0), g(CEN, top)], color="muted", width=style.CTRL, dash="dotted")
    c.arrow(g(HA_VAC, 0.75 * top), g(CEN, 0.75 * top), color="ink", width=style.CTRL, both=True)
    c.label(g((HA_VAC + CEN) / 2, 0.75 * top), rf"{CEN - HA_VAC:.2f}\ \mathrm{{nm}}", pos="above",
            size="footnotesize")
    c.label(g(HA_VAC, 0.35 * top), rf"{HA_VAC:.2f}", pos="right", size="footnotesize")
    c.label(g(CEN, 0.35 * top), rf"{CEN:.2f}", pos="left", size="footnotesize")
    c.text(g(650, top) + (0.0, 0.2), "(b)", pos="right", gap=0, size="footnotesize")
