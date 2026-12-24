"""A1, Chapter 12, fig:bbg-abundances. The light elements made in the first minutes against the baryon density.

The "Schramm plot": three panels against eta10 = 1e10 n_b / n_gamma, from 4 to 8, with the baryon density
Omega_b h^2 = eta10 / 273.754 on the top axis (fields2020, eq. A24, for Y = 0.245 and T = 2.7255 K).
- The curves are the simple fits of Steigman (steigman2012, eqs. 16 to 18), in the form that Kneller & Steigman
  fitted to a BBN code over 4 < eta10 < 8 (kneller2004), the range drawn:
  Y_p = 0.2471 + 0.0016 (eta10 - 6), 1e5 D/H = 2.60 (6 / eta10)^1.6, 1e10 Li/H = 4.82 (eta10 / 6)^2.
  The fit of steigman2012 gives Y_p = 0.2477 at eta10 = 6 for a neutron mean life of 881.5 s; Y_p moves by
  2e-4 per second of mean life (steigman2007, after eq. 9), so the 878.4 s of this chapter (navas2024) gives 0.2471.
- Observed (grey bands, 1 sigma): Y_p = 0.2453 +- 0.0034 (aver2021); D/H = (2.527 +- 0.030) x 1e-5 (cooke2018);
  Li/H = (1.6 +- 0.3) x 1e-10 in the oldest stars of the halo (sbordone2010, as quoted by fields2020, eq. 6).
- The CMB (accent band): Omega_b h^2 = 0.02237 +- 0.00015 (planck2020, TT,TE,EE+lowE+lensing), eta10 = 6.124 +- 0.041.
At the CMB value the fits give Y_p = 0.2473, D/H = 2.52e-5 and Li/H = 5.0e-10; helium and deuterium fall in their
bands and lithium lies 3.1 times above its band (the lithium problem). The full code of fields2020 (eqs. 16 to 19)
gives 0.2470, 2.56e-5 and 4.69e-10 at the same eta10.
"""

import math

from phb.figlib import BACK, FULL, figure, style

ETA_PER_OMEGA = 273.754                     # fields2020, eq. A24
TAU_N, TAU_FIT = 878.4, 881.5               # navas2024; the mean life behind steigman2012, eq. 17
Y6 = 0.2477 + 2e-4 * (TAU_N - TAU_FIT)      # steigman2007, after eq. 9
ETA0, ETA1 = 4.0, 8.0                       # the range of the fits (kneller2004)
OMEGA_CMB, OMEGA_ERR = 0.02237, 0.00015     # planck2020
ETA_CMB, ETA_ERR = ETA_PER_OMEGA * OMEGA_CMB, ETA_PER_OMEGA * OMEGA_ERR
Y_OBS, D_OBS, LI_OBS = (0.2453, 0.0034), (2.527, 0.030), (1.6, 0.3)


def helium(eta: float) -> float:
    return Y6 + 0.0016 * (eta - 6.0)


def deuterium(eta: float) -> float:
    """1e5 D/H."""
    return 2.60 * (6.0 / eta) ** 1.6


def lithium(eta: float) -> float:
    """1e10 Li/H."""
    return 4.82 * (eta / 6.0) ** 2


def fields(eta: float) -> tuple[float, float, float]:
    """The power laws of fields2020, eqs. 16, 17 and 19, around eta10 = 6.129 (mean life 879.4 s)."""
    r = eta / 6.129
    return 0.24696 * r ** 0.039, 2.559 * r ** -1.597, 4.702 * r ** 2.094


def inside(v: float, band: tuple[float, float]) -> bool:
    return abs(v - band[0]) <= band[1]


assert abs(Y6 - 0.24708) < 1e-5
assert abs(ETA_CMB - 6.124) < 0.001 and abs(ETA_ERR - 0.041) < 0.001
assert abs(helium(6.13) - 0.24729) < 1e-5 and abs(deuterium(6.13) - 2.512) < 0.001
assert abs(lithium(6.13) - 5.031) < 0.001
assert abs(helium(ETA_CMB) - 0.2473) < 5e-5 and abs(deuterium(ETA_CMB) - 2.516) < 0.001
assert abs(lithium(ETA_CMB) - 5.02) < 0.01 and abs(lithium(ETA_CMB) / LI_OBS[0] - 3.1) < 0.05
assert inside(helium(ETA_CMB), Y_OBS) and inside(deuterium(ETA_CMB), D_OBS) and not inside(lithium(ETA_CMB), LI_OBS)
YF, DF, LF = fields(6.13)
assert abs(YF - 0.24696) < 1e-5 and abs(DF - 2.5584) < 5e-4 and abs(LF - 4.7035) < 5e-4
assert abs(helium(6.13) - YF) < 0.0006 and abs(deuterium(6.13) / DF - 1) < 0.03 and abs(lithium(6.13) / LF - 1) < 0.1
# the fits stay close to the power laws of the full code across the panel
for e in (4.0, 5.0, 7.0, 8.0):
    assert abs(helium(e) - fields(e)[0]) < 0.0012 and abs(deuterium(e) / fields(e)[1] - 1) < 0.03
    assert abs(lithium(e) / fields(e)[2] - 1) < 0.12

W, H, GAP = 6.0, 1.15, 0.18                 # the size of a panel and the gap between panels (units of the drawing)
PANELS = [  # (name, y range, ticks, tick labels, function, observed band, log scale)
    ("Y_\\mathrm{p}", (0.238, 0.2545), [0.24, 0.245, 0.25], ["0.240", "0.245", "0.250"], helium, Y_OBS, False),
    ("10^5\\,\\mathrm{D/H}", (math.log10(1.4), math.log10(6.0)), [math.log10(v) for v in (2, 3, 4, 5)],
     ["2", "3", "4", "5"], deuterium, D_OBS, True),
    ("10^{10}\\,{}^7\\mathrm{Li/H}", (math.log10(1.0), math.log10(10.0)), [math.log10(v) for v in (1, 2, 5, 10)],
     ["1", "2", "5", "10"], lithium, LI_OBS, True),
]
ALT = ("Three panels, one above another, of the amounts of the light elements made in the first minutes against "
       "the number of nucleons for each ten billion photons, from 4 to 8, with the density of nucleons on the top "
       "axis. The top panel is the fraction of the mass in helium 4, which rises slowly from 0.244 to 0.250. The "
       "middle panel is deuterium for each hydrogen atom, which falls from 5 to 1.6 hundred-thousandths. The bottom "
       "panel is lithium 7 for each hydrogen atom, which rises from 2 to 9 ten-billionths. A grey band in each "
       "panel marks the measured amount. A vertical band at 6.1 marks the density of nucleons found from the cosmic "
       "microwave background. It meets the helium and the deuterium curves inside their grey bands, but the "
       "lithium curve lies about three times above the measured lithium.")


def x_of(eta: float) -> float:
    return (eta - ETA0) / (ETA1 - ETA0) * W


@figure("a1-12-abundances", size=(FULL, 3.5), aspect="auto", alt=ALT)
def abundances(c):
    etas = [ETA0 + k * (ETA1 - ETA0) / 200 for k in range(201)]
    xt = [4, 5, 6, 7, 8]
    for i, (name, (y0, y1), yt, ytl, fn, band, log) in enumerate(PANELS):
        b0 = (2 - i) * (H + GAP)
        def Y(v, y0=y0, y1=y1, b0=b0, log=log):
            return b0 + ((math.log10(v) if log else v) - y0) / (y1 - y0) * H
        for x in xt:
            c.path([(x_of(x), b0), (x_of(x), b0 + H)], color="light", width=style.GRID, layer=BACK)
        for t in yt:
            yy = b0 + (t - y0) / (y1 - y0) * H
            c.path([(0, yy), (W, yy)], color="light", width=style.GRID, layer=BACK)
            c.tick((0, yy), (1, 0))
        for t, lab in zip(yt, ytl, strict=True):
            c.label((0, b0 + (t - y0) / (y1 - y0) * H), lab, pos="left", size="footnotesize", gap=2.6, tick=True)
        lo, hi = Y(band[0] - band[1]), Y(band[0] + band[1])
        # the deuterium band is thin (1.2 percent): edged, so that it shows
        c.region([(0, lo), (W, lo), (W, hi), (0, hi)], color="muted", edge="muted" if i == 1 else None,
                 width=style.CONSTR)
        xa, xb = x_of(ETA_CMB - ETA_ERR), x_of(ETA_CMB + ETA_ERR)
        c.region([(xa, b0), (xb, b0), (xb, b0 + H), (xa, b0 + H)], color="accent")
        c.curve([(x_of(e), Y(fn(e))) for e in etas], color="accent", width=style.CURVE)
        c.path([(0, b0), (W, b0), (W, b0 + H), (0, b0 + H)], color="ink", width=style.AXIS, closed=True)
        for x in xt:
            c.tick((x_of(x), b0), (0, 1))
        if i == 1:                              # deuterium falls from the top left: its name and word go right
            c.label((W - 0.08, b0 + H - 0.08), name, pos="below left", gap=1)
            c.text((W - 0.08, lo), "observed", pos="below left", gap=2, color="muted")
        else:
            c.label((0.08, b0 + H - 0.08), name, pos="below right", gap=1)
            c.text((W - 0.08, (lo + hi) / 2), "observed", pos="left", gap=1.5, color="muted")
    for x in xt:
        c.label((x_of(x), 0), str(x), pos="below", size="footnotesize", gap=2.6, tick=True)
    c.label((W, 0), "10^{10}\\,\\eta", pos="below left", gap=13)
    top = 3 * H + 2 * GAP
    for om in (0.015, 0.02, 0.025):
        p = (x_of(ETA_PER_OMEGA * om), top)
        c.tick(p, (0, -1))
        c.label(p, f"{om:.3f}", pos="above", size="footnotesize", gap=2.6, tick=True)
    c.label((0, top), "\\Omega_\\mathrm{b} h^2", pos="above left", gap=2.6)
    c.text((x_of(ETA_CMB + ETA_ERR), top - 0.1), "CMB", pos="below right", gap=2, color="accent")
