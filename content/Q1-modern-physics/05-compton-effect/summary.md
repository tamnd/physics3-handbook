---
title: Summary
---

- X-rays and their spectrum. An X-ray is electromagnetic radiation from about $\qty{0.01}{nm}$ to $\qty{10}{nm}$, with photons of about $\qty{100}{eV}$ to $\qty{100}{keV}$. In a tube of the kind of Coolidge, electrons from a hot filament gain $eV$ and stop in a target. Less than a percent of their energy leaves as X-rays. At $\qty{30}{kV}$ they arrive with $\beta = 0.3284$. Bremsstrahlung, the radiation of the electrons slowed down by the nuclei, gives a continuum; Kramers' model gives $I_\lambda \propto Z(1/\lambda_\mathrm{min} - 1/\lambda)/\lambda^2$ (@eq:xry-kramers), with its peak at $\frac{3}{2}\lambda_\mathrm{min}$. One electron makes photons of at most $eV$, so the continuum ends at $\lambda_\mathrm{min} = hc/(eV)$ (@eq:xry-lmin). This is $\qty{1239.84}{pm}$ divided by the voltage in kV, the Duane-Hunt law (@law:xry-duane-hunt). The six points of Duane and Hunt (1915) give $h = \qty{6.522e-34}{J.s}$ with the standard error $\qty{0.014e-34}{J.s}$, 1.6 percent low, a systematic error (@xp:xry-duane-hunt). The characteristic lines come from a hole in an inner shell: $h\nu_{\mathrm{K}\alpha} = E_\mathrm{L} - E_\mathrm{K}$ (@eq:xry-line-energy). They appear only above the K edge, $\qty{20.0}{keV}$ for molybdenum. Its K-alpha 1 and K-alpha 2 are at $\qty{70.93}{pm}$ and $\qty{71.36}{pm}$, with the mean $\qty{71.07}{pm}$ (@sec:xry-xrays).
- Bragg's law. Friedrich, Knipping and Laue found in 1912 that a crystal scatters X-rays into spots, so X-rays are waves and crystals are lattices. Planes of atoms $d$ apart reflect a wavelength $\lambda$ in phase only at the glancing angles with $2d\sin\theta = n\lambda$ (@eq:xry-bragg, @thm:xry-bragg). The angle $\theta$ is measured from the planes, the beam turns through $2\theta$, and $n\lambda \leq 2d$. Many planes make the reflections sharp. Rock salt has four formula units in a cube of the side $a$, and its density gives $a = \qty{0.56388}{nm}$ and $d = \qty{0.28194}{nm}$ (@ex:xry-nacl). Molybdenum K-alpha reflects from it at $\qty{7.241}{°}$ in the first order (@ex:xry-mo-angle). The Braggs' spectrometer of 1913 found the peak B of a platinum target in three orders (@xp:xry-bragg1913). The sines 0.200, 0.401 and 0.597 are in the ratio 1 : 2 : 3, and they give $\qty{112.5}{pm}$. The spacing of the crystal sets the scale of every X-ray wavelength (@sec:xry-bragg).
- Moseley's law. Moseley measured the K and L lines of 39 elements with one crystal. With the Rydberg frequency $\nu_\mathrm{R}$, $\sqrt{\nu/(\frac{3}{4}\nu_\mathrm{R})}$ is close to $N - 1$ for K-alpha. Bohr's levels with one unit of charge screened give $h\nu_{\mathrm{K}\alpha} = \frac{3}{4}h\nu_\mathrm{R}(Z - 1)^2$, $\qty{10.204}{eV} \times (Z - 1)^2$ (@eq:xry-moseley, @law:xry-moseley): 0.34 percent low for iron and 0.51 percent for copper (@ex:xry-fe-cu). The atomic number is the charge of the nucleus in units of $e$; the lines put cobalt before nickel against their weights. A straight line through Moseley's 21 K lines has the slope $0.5042 \pm 0.0016$ in units of $\qty{1e8}{Hz^{1/2}}$. It crosses the axis at $Z_0 = 1.31 \pm 0.09$, an uncertainty that needs the covariance of the slope and the intercept (@eq:xry-z0-var). The NIST values show a curvature that the line misses, and Moseley's wavelengths are 0.39 percent long on average from aluminium to zinc (@lab:xry-moseley-fit). The gaps at 43, 61 and 75, and the hidden gap at 72, were filled by elements found from 1923 to 1945 (@sec:xry-moseley).
- The Compton shift. Molybdenum K-alpha rays scattered by graphite show two peaks. One is at the first wavelength, and one is at a longer wavelength that grows with the angle. A photon of energy $hc/\lambda$ and momentum $h/\lambda$ collides with a free electron at rest. Energy and momentum conservation (@eq:xry-c-energy, @eq:xry-c-momentum, @fig:xry-momentum-triangle) give $\Delta\lambda = \lambda_\mathrm{C}(1 - \cos\theta)$ with $\lambda_\mathrm{C} = h/(m_\mathrm{e}c) = \qty{2.426}{pm}$ (@eq:xry-compton, @thm:xry-compton). The shift does not contain $\lambda$. So it is 3.4 percent of the molybdenum line at $90°$ and five parts in a million of green light. At $90°$ the electron takes $\qty{0.576}{keV}$ (@ex:xry-shift-90). The recoil energy is @eq:xry-recoil; a photon of $\qty{662}{keV}$ scattered straight back gives the electron $\qty{477.65}{keV}$, the Compton edge (@ex:xry-recoil-662). An electron held firmly makes the whole atom recoil, and for carbon the shift is only $\qty{1.1e-4}{pm}$: this is the unshifted peak (@sec:xry-compton-shift).
- Compton's data and single events. From the two tops at $45°$, $90°$ and $135°$, $\lambda' = \lambda\sin\theta_\mathrm{B}'/\sin\theta_\mathrm{B}$ (@eq:xry-ratio) gives the shifts $\qty{0.546}{pm}$, $\qty{2.409}{pm}$ and $\qty{4.154}{pm}$. A line through the origin gives $\lambda_\mathrm{C} = (2.415 \pm 0.058)\ \mathrm{pm}$, 0.2 standard errors from CODATA, and $m_\mathrm{e} = (9.15 \pm 0.22) \times 10^{-31}\ \mathrm{kg}$ (@lab:xry-compton-fit). The point at $45°$ lies low, where the two peaks overlap. Bothe and Geiger (1925) found that the recoil electron and the scattered photon leave in the same event (@sec:xry-compton-data). This ruled out the theory of Bohr, Kramers and Slater, in which energy is conserved only on average.
- Pairs and annihilation. Anderson's track of 1932 crossed a lead plate upwards with $Br = \qty{0.21}{T.m}$ and $\qty{0.075}{T.m}$, so it was positive. A proton with that curvature would have only $\qty{0.269}{MeV}$ and stop in millimetres (@xp:xry-anderson1932, @ex:xry-anderson-proton). A photon cannot make a pair in empty space, because a nucleus of mass $M$ must take the momentum. The threshold is $E_\gamma = 2m_\mathrm{e}c^2(1 + m_\mathrm{e}/M)$ (@eq:xry-pair-threshold), $\qty{1.022}{MeV}$ near lead and $\qty{2.044}{MeV}$ near an electron. A pair at rest annihilates into two photons of $\qty{511}{keV}$ that leave back to back, each with the wavelength $\lambda_\mathrm{C}$. A PET scanner finds the point from the difference of arrival times, $\Delta x = c\Delta t/2$ (@eq:xry-pet): a timing error of $\qty{0.4}{ns}$ gives $\qty{6.0}{cm}$ (@sec:xry-pair-production).
- Lab: a CD as a crystal. The tracks of a CD, $\qty{1.6}{\micro m}$ apart, and of a DVD, $\qty{0.74}{\micro m}$, are a reflection grating with $d\sin\theta_n = n\lambda$. The plastic does not change the angles. With a card at the distance $L$ and the spots of order $n$ at $D_n$ apart, $d = n\lambda\sqrt{D_n^2 + 4L^2}/D_n$ (@eq:xry-cd-spacing). The readings of $D_n$ and $L$ enter with the factor $\cos^2\theta_n$, but $\lambda$ enters in full (@eq:xry-cd-uncertainty). The simulated record gives $(1.587 \pm 0.025)\ \mathrm{\mu m}$ for the CD and $(0.734 \pm 0.012)\ \mathrm{\mu m}$ for the DVD. The two orders of the CD share $L$ and $\lambda$, so their mean is no better (@lab:xry-cd-grating). A grating sends every wavelength shorter than $d$ somewhere; a crystal reflects only at the Bragg angle, which is counted from the planes (@sec:xry-cd-lab).
- Misconceptions. The shift does not depend on the wavelength, and it does not grow with the mass of the scatterer. X-rays are light of short wavelength. The unshifted peak is physics, not a fault. The Bragg angle is counted from the planes. A photon cannot make a pair in empty space (@sec:xry-misconceptions).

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
| $\lambda'$ | wavelength of the scattered photon | @sec:xry-compton-shift |
| $\lambda_\mathrm{C}$ | Compton wavelength of the electron, $h/(m_\mathrm{e}c)$ | @sec:xry-compton-shift |
| $\theta$ | scattering angle of the photon | @sec:xry-compton-shift |
| $\varphi$ | angle of the recoil electron | @sec:xry-compton-shift |
| $\mathbf{p}$ | momentum of the photon before the collision | @sec:xry-compton-shift |
| $\mathbf{p}'$ | momentum of the photon after the collision | @sec:xry-compton-shift |
| $\mathbf{p}_\mathrm{e}$ | momentum of the recoil electron | @sec:xry-compton-shift |
| $p_\mathrm{e}$ | size of the momentum of the recoil electron | @sec:xry-compton-shift |
| $E$ | energy of the photon before the collision | @sec:xry-compton-shift |
| $E'$ | energy of the scattered photon | @sec:xry-compton-shift |
| $E_\mathrm{e}$ | total energy of the electron | @sec:xry-compton-shift |
| $m_\mathrm{e}$ | mass of the electron | @sec:xry-compton-shift |
| $\varepsilon$ | photon energy in units of $m_\mathrm{e}c^2$ | @sec:xry-compton-shift |
| $M$ | mass of an atom or a nucleus | @sec:xry-compton-shift |
| $\theta_\mathrm{B}$ | glancing angle of the unshifted peak | @sec:xry-compton-data |
| $\theta_\mathrm{B}'$ | glancing angle of the shifted peak | @sec:xry-compton-data |
| $E_\gamma$ | energy of a gamma photon | @sec:xry-pair-production |
| $B$ | magnetic field | @sec:xry-pair-production |
| $r$ | radius of a track | @sec:xry-pair-production |
| $m_\mathrm{p}$ | mass of the proton | @sec:xry-pair-production |
| $\Delta t$ | difference of the arrival times | @sec:xry-pair-production |
| $\Delta x$ | distance from the middle of the line of response | @sec:xry-pair-production |
| $d$ | spacing of the tracks of a disc | @sec:xry-cd-lab |
| $\theta_n$ | angle of the order $n$, from the normal | @sec:xry-cd-lab |
| $L$ | distance from the card to the disc | @sec:xry-cd-lab |
| $D_n$ | distance between the two spots of order $n$ | @sec:xry-cd-lab |
| $n_\mathrm{p}$ | refractive index of the plastic | @sec:xry-cd-lab |
| $u_d$ | standard uncertainty of the spacing $d$ | @sec:xry-cd-lab |
| $u_D$ | standard uncertainty of a distance $D_n$ | @sec:xry-cd-lab |
| $u_L$ | standard uncertainty of the distance $L$ | @sec:xry-cd-lab |
| $u_\lambda$ | standard uncertainty of the wavelength | @sec:xry-cd-lab |
