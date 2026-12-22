---
title: Summary
---

- X-rays and their spectrum. An X-ray is electromagnetic radiation from about $\qty{0.01}{nm}$ to $\qty{10}{nm}$, with photons of about $\qty{100}{eV}$ to $\qty{100}{keV}$. In a tube of the kind of Coolidge, electrons from a hot filament gain $eV$ and stop in a target. Less than a percent of their energy leaves as X-rays. At $\qty{30}{kV}$ they arrive with $\beta = 0.3284$. Bremsstrahlung, the radiation of the electrons slowed down by the nuclei, gives a continuum; Kramers' model gives $I_\lambda \propto Z(1/\lambda_\mathrm{min} - 1/\lambda)/\lambda^2$ (@eq:xry-kramers), with its peak at $\frac{3}{2}\lambda_\mathrm{min}$. One electron makes photons of at most $eV$, so the continuum ends at $\lambda_\mathrm{min} = hc/(eV)$ (@eq:xry-lmin). This is $\qty{1239.84}{pm}$ divided by the voltage in kV, the Duane-Hunt law (@law:xry-duane-hunt). The six points of Duane and Hunt (1915) give $h = \qty{6.522e-34}{J.s}$ with the standard error $\qty{0.014e-34}{J.s}$, 1.6 percent low, a systematic error (@xp:xry-duane-hunt). The characteristic lines come from a hole in an inner shell: $h\nu_{\mathrm{K}\alpha} = E_\mathrm{L} - E_\mathrm{K}$ (@eq:xry-line-energy). They appear only above the K edge, $\qty{20.0}{keV}$ for molybdenum. Its K-alpha 1 and K-alpha 2 are at $\qty{70.93}{pm}$ and $\qty{71.36}{pm}$, with the mean $\qty{71.07}{pm}$ (@sec:xry-xrays).
- Bragg's law. Friedrich, Knipping and Laue found in 1912 that a crystal scatters X-rays into spots, so X-rays are waves and crystals are lattices. Planes of atoms $d$ apart reflect a wavelength $\lambda$ in phase only at the glancing angles with $2d\sin\theta = n\lambda$ (@eq:xry-bragg, @thm:xry-bragg). The angle $\theta$ is measured from the planes, the beam turns through $2\theta$, and $n\lambda \leq 2d$. Many planes make the reflections sharp. Rock salt has four formula units in a cube of the side $a$, and its density gives $a = \qty{0.56388}{nm}$ and $d = \qty{0.28194}{nm}$ (@ex:xry-nacl). Molybdenum K-alpha reflects from it at $\qty{7.241}{°}$ in the first order (@ex:xry-mo-angle). The Braggs' spectrometer of 1913 found the peak B of a platinum target in three orders (@xp:xry-bragg1913). The sines 0.200, 0.401 and 0.597 are in the ratio 1 : 2 : 3, and they give $\qty{112.5}{pm}$. The spacing of the crystal sets the scale of every X-ray wavelength (@sec:xry-bragg).
- Moseley's law. Moseley measured the K and L lines of 39 elements with one crystal. With the Rydberg frequency $\nu_\mathrm{R}$, $\sqrt{\nu/(\frac{3}{4}\nu_\mathrm{R})}$ is close to $N - 1$ for K-alpha. Bohr's levels with one unit of charge screened give $h\nu_{\mathrm{K}\alpha} = \frac{3}{4}h\nu_\mathrm{R}(Z - 1)^2$, $\qty{10.204}{eV} \times (Z - 1)^2$ (@eq:xry-moseley, @law:xry-moseley): 0.34 percent low for iron and 0.51 percent for copper (@ex:xry-fe-cu). The atomic number is the charge of the nucleus in units of $e$; the lines put cobalt before nickel against their weights. A straight line through Moseley's 21 K lines has the slope $0.5042 \pm 0.0016$ in units of $\qty{1e8}{Hz^{1/2}}$. It crosses the axis at $Z_0 = 1.31 \pm 0.09$, an uncertainty that needs the covariance of the slope and the intercept (@eq:xry-z0-var). The NIST values show a curvature that the line misses, and Moseley's wavelengths are 0.39 percent long on average from aluminium to zinc (@lab:xry-moseley-fit). The gaps at 43, 61 and 75, and the hidden gap at 72, were filled by elements found from 1923 to 1945 (@sec:xry-moseley).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $V$ | voltage of an X-ray tube | @sec:xry-xrays |
| $K$ | kinetic energy of an electron | @sec:xry-xrays |
| $I_\lambda$ | intensity per unit wavelength | @sec:xry-xrays |
| $Z$ | atomic number of the target | @sec:xry-xrays |
| $\lambda_\mathrm{min}$ | shortest wavelength of a tube | @sec:xry-xrays |
| $\nu_\mathrm{max}$ | largest frequency of a tube | @sec:xry-xrays |
| $V_0$ | least voltage for a wavelength | @sec:xry-xrays |
| $\lambda_0$ | wavelength set by the crystal | @sec:xry-xrays |
| $E_\mathrm{K}$, $E_\mathrm{L}$, $E_\mathrm{M}$ | energies of an electron in the K, L and M shells | @sec:xry-xrays |
| $d$ | spacing of the planes of a crystal | @sec:xry-bragg |
| $\theta$ | glancing angle, from the planes | @sec:xry-bragg |
| $n$ | order of a reflection | @sec:xry-bragg |
| $a$ | side of the cubic cell | @sec:xry-bragg |
| $\rho$ | density | @sec:xry-bragg |
| $M$ | molar mass | @sec:xry-bragg |
| $\nu_\mathrm{R}$ | Rydberg frequency | @sec:xry-moseley |
| $Q_\mathrm{K}$ | Moseley's number $\sqrt{\nu/(\frac{3}{4}\nu_\mathrm{R})}$ | @sec:xry-moseley |
| $E_n$ | energy of the level $n$ of one electron and a nucleus | @sec:xry-moseley |
| $A$, $b$ | constants of a line in Moseley's law | @sec:xry-moseley |
| $a$, $b$ | intercept and slope of a fitted line | @sec:xry-moseley |
| $Z_0$ | crossing of the fitted line with the axis of $Z$ | @sec:xry-moseley |
| $\sigma_{Z_0}$ | standard error of $Z_0$ | @sec:xry-moseley |
