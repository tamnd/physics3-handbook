---
title: Summary
---

- Black bodies and cavities. A surface absorbs the part $\alpha_\nu$ of the light of the frequency $\nu$, and a black body absorbs all of it. By Kirchhoff's law, a body whose matter is in thermal equilibrium at $T$ sends out $e_\nu = \alpha_\nu B_\nu(T)$ at each frequency, direction and polarization (@eq:bbr-kirchhoff). So its emissivity equals its absorptance, and no body at $T$ sends out more than a black body (@sec:bbr-black-body). A small hole in a cavity is nearly black. With walls of $\alpha = 0.5$ and a hole of 1 percent of the surface, it absorbs 0.990 (@eq:bbr-hole). The spectral radiance $B_\nu$ is the power per unit area seen along the direction, per unit solid angle and per unit frequency (@eq:bbr-radiance). A black surface sends out $\pi B_\nu$, and the radiation of a cavity has $B_\nu = cu_\nu/(4\pi)$ (@eq:bbr-b-u). Per unit wavelength, $B_\lambda = (c/\lambda^2)B_\nu$ (@eq:bbr-jacobian).
- The laws of Stefan and Wien. A black body sends out $M = \sigma T^4$ per unit area with $\sigma = \const{sigma}$ (@eq:bbr-stefan). Stefan found the fourth power in 1879 from Tyndall's ratio 11.7, and Boltzmann derived it in 1884 from the pressure $u/3$ of radiation (@sec:bbr-stefan-wien). A person at $\qty{307}{K}$ sends out about $\qty{889}{W}$ and loses net about $\qty{151}{W}$ to walls at $\qty{293}{K}$. The solar constant $\qty{1361}{W/m^2}$ gives the Sun the effective temperature $\qty{5772}{K}$. Wien's displacement law puts the peak of $B_\lambda$ at $\lambda_\mathrm{max} = b/T$, which is $\qty{502}{nm}$ for the Sun. But the peak of $B_\nu$ is at $\qty{5.879e10}{Hz/K} \times T$, light of $\qty{883}{nm}$ for the Sun, so the peak depends on the variable. The Sun is near a black body in the red and the infrared and below it in the ultraviolet. So its peak gives $\qty{6139}{K}$ to $\qty{6286}{K}$ by Wien's law.
- Counting modes again. The classical law per unit wavelength is $B_\lambda = 2ck_\mathrm{B}T/\lambda^4$ (@eq:bbr-rj-lambda), which grows as $T$ and has no finite total. Wien's law of 1896, $B_\lambda = c_1\lambda^{-5}\mathrm{e}^{-c_2/(\lambda T)}$ (@eq:bbr-wien-law), has a peak and a finite total but stops growing with $T$ at long wavelengths (@sec:bbr-modes). Rubens and Kurlbaum measured the residual rays of rock salt at $\qty{51.2}{\micro m}$ from $\qty{85}{K}$ to $\qty{1773}{K}$. Above room temperature the readings follow the Rayleigh-Jeans line within 1.3 percent, and at $\qty{1773}{K}$ they pass the ceiling 194.5 of Wien's law. At $\qty{85}{K}$ the reading $-20.6$ is a quarter smaller in size than the $-28.0$ of Rayleigh-Jeans. Rayleigh-Jeans holds for small $x = c_2/(\lambda T)$ and Wien for large $x$. Planck found a law for all $x$ in October 1900, a few days after he saw these readings.
- Planck's quanta. If an oscillator of the frequency $\nu$ can have only the energies $E_n = nh\nu$ (@eq:bbr-levels), its mean energy at $T$ is $\bar{\varepsilon} = h\nu/(e^{h\nu/(k_\mathrm{B}T)} - 1)$ (@eq:bbr-mean-energy). It is near $k_\mathrm{B}T$ when $h\nu$ is small against $k_\mathrm{B}T$, and near 0 when $h\nu$ is large. With this mean energy in place of $k_\mathrm{B}T$, the modes of Chapter 1 give Planck's law $B_\nu = (2h\nu^3/c^2)/(e^{h\nu/(k_\mathrm{B}T)} - 1)$ (@eq:bbr-planck-nu). It becomes the Rayleigh-Jeans law at small $x$ and Wien's law at large $x$, with $c_2 = hc/k_\mathrm{B}$ (@sec:bbr-planck). It passes near all nine readings of rock salt, where Wien's law missed by 49 at $\qty{1773}{K}$. From $\lambda_\mathrm{max}T$ and the constant $a$, Planck found $h = \qty{6.55e-34}{J s}$ and $k_\mathrm{B} = \qty{1.346e-23}{J/K}$ in 1901. From $k_\mathrm{B}$ he also got the Avogadro constant and the charge of the electron.
- Stefan's constant from Planck's law. The integral of $x^3/(e^{x} - 1)$ from 0 to infinity is $6\zeta(4) = \pi^4/15$ (@der:bbr-zeta-four), so $\sigma = 2\pi^5k_\mathrm{B}^4/(15h^3c^2)$ (@eq:bbr-sigma), exact since 2019. The peaks of $B_\lambda$ and $B_\nu$ are at the roots 4.965 and 2.821 of $x = 5(1 - e^{-x})$ and $x = 3(1 - e^{-x})$, which give $b$ and $\nu_\mathrm{max}$ (@sec:bbr-integrals). A cavity holds $16\pi\zeta(3)(k_\mathrm{B}T/(hc))^3$ photons per unit volume (@eq:bbr-photon-number), 411 in each cubic centimetre of the background radiation.
- The cosmic microwave background. Penzias and Wilson found an excess noise of $\qty{3.5}{K}$ at $\qty{4.08}{GHz}$ in 1965. Later FIRAS on COBE measured the spectrum at 43 frequencies against a black body on board (@sec:bbr-cmb). A least-squares fit of Planck's law gives $T = \qty{2.725015}{K}$ with the statistical uncertainty $\qty{7.6}{\micro K}$ and $\chi^2 = 45.1$ for 42 degrees of freedom (@lab:bbr-firas-fit). The shift of $\qty{15}{\micro K}$ from the $\qty{2.725}{K}$ of the file comes from the constants of 1986 with which the file was made. The value of $\chi^2$ does not show this shift. The absolute temperature $\qty{2.72548}{K}$ has the uncertainty $\qty{0.57}{mK}$, set by the calibration of the thermometers, a systematic error. The spectrum is a black body because matter and light were in equilibrium in the early universe. The expansion of the universe keeps the shape of Planck's law (@ex:bbr-redshift-shape).
- Quanta in solids. Einstein took a solid as $3N_\mathrm{A}$ oscillators per mole, all of one frequency $\nu_\mathrm{E}$ with the steps $h\nu_\mathrm{E}$. He got $C_V = 3R\,y^2e^{y}/(e^{y} - 1)^2$ with $y = \Theta_\mathrm{E}/T$ and $\Theta_\mathrm{E} = h\nu_\mathrm{E}/k_\mathrm{B}$ (@eq:bbr-einstein). It goes to $3R$ at high temperature, the law of Dulong and Petit, and to zero as $y^2e^{-y}$ at low temperature (@sec:bbr-solids). One point of Weber's diamond gives $\Theta_\mathrm{E} = \qty{1317}{K}$, and a fit to all twelve gives $\qty{1296}{K}$ with a root-mean-square residual of $\qty{0.50}{J/(mol.K)}$. But the residuals have a pattern. Diamond, copper ($\qty{235.7}{K}$) and lead ($\qty{50.2}{K}$) lie near one curve of $T/\Theta_\mathrm{E}$. At low temperature the measured heat capacity falls as $T^3$, slower than the model. The reason is that the atoms move together in waves with a range of frequencies, as Debye showed in 1912.
- Lab: the temperature of a torch filament. The ratio $R_\mathrm{f}/R_{295}$ of a tungsten filament gives its temperature from the table of Forsythe and Worthing (@eq:bbr-filament-ratio). A simulated sample record gives $\qty{1496}{K}$ to $\qty{2232}{K}$ at six settings, and a slope of $4.784 \pm 0.019$ for $\ln P$ against $\ln T$ (@lab:bbr-filament). The radiation goes as $T^5$, not $T^4$, because the emissivity of tungsten grows with $T$. The conduction to the leads makes the slope smaller. The ratio of two spectra from the phone at five wavelengths gives the difference of $1/T$ of two settings (@eq:bbr-filament-spectra). It gives $T_4 = \qty{1963}{K}$ against $\qty{1972.3}{K}$ from the resistance. An error in $R_{295}$ moves all the temperatures together, so it does not change the slope. For 1 percent, it changes the difference of the two values of $T_4$ by only $\qty{2.1}{K}$.
- Misconceptions. A black body looks black only when it is cool; the Sun is near one. The peak of a spectrum depends on the variable of the plot. Planck gave the steps $h\nu$ to the oscillators of the walls, not to the light, and the photon is Einstein's. No measurement showed an ultraviolet catastrophe; the long waves of Rubens and Kurlbaum made Planck change his law. A hot body sends out only 13 percent of its power within 10 percent of the peak wavelength. The background radiation is one black body at $\qty{2.725}{K}$, not the light of stars (@sec:bbr-misconceptions).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\alpha_\nu$ | absorptance at the frequency $\nu$ | @sec:bbr-black-body |
| $e_\nu$ | radiance that a body sends out at the frequency $\nu$ | @sec:bbr-black-body |
| $\varepsilon_\nu$ | emissivity at the frequency $\nu$ | @sec:bbr-black-body |
| $\varepsilon$ | emissivity, the same at all frequencies | @sec:bbr-black-body |
| $B_\nu$ | spectral radiance: the power per unit area, unit frequency and unit solid angle | @sec:bbr-black-body |
| $B_\lambda$ | spectral radiance: the power per unit area, unit wavelength and unit solid angle | @sec:bbr-black-body |
| $u_\nu$ | energy per unit volume and per unit frequency in a cavity | @sec:bbr-black-body |
| $M_\nu$ | exitance per unit frequency | @sec:bbr-black-body |
| $M$ | exitance summed over all frequencies | @sec:bbr-black-body |
| $f$ | part of the inside surface of a cavity that the hole takes up | @sec:bbr-black-body |
| $P_\mathrm{out}$ | probability that light which enters a hole comes out again | @sec:bbr-black-body |
| $\sigma$ | Stefan-Boltzmann constant | @sec:bbr-stefan-wien |
| $a$ | radiation constant $4\sigma/c$ | @sec:bbr-stefan-wien |
| $S$ | irradiance of sunlight above the air at $\qty{1}{au}$ | @sec:bbr-stefan-wien |
| $\lambda_\mathrm{max}$ | wavelength of the peak of $B_\lambda$ | @sec:bbr-stefan-wien |
| $\nu_\mathrm{max}$ | frequency of the peak of $B_\nu$ | @sec:bbr-stefan-wien |
| $b$ | Wien displacement constant | @sec:bbr-stefan-wien |
| $c_1$ | first constant of Wien's law | @sec:bbr-modes |
| $c_2$ | second constant of Wien's law, $hc/k_\mathrm{B}$ | @sec:bbr-modes |
| $E$ | reading of Rubens and Kurlbaum on the scale of their paper | @sec:bbr-modes |
| $\theta$ | the temperature $c_2/\lambda$ | @sec:bbr-modes |
| $x$ | the number $c_2/(\lambda T)$ | @sec:bbr-modes |
| $E_n$ | energy of the level $n$ of an oscillator | @sec:bbr-planck |
| $h$ | Planck constant | @sec:bbr-planck |
| $y$ | the number $h\nu/(k_\mathrm{B}T)$ | @sec:bbr-planck |
| $Z$ | sum of the Boltzmann weights of the levels of an oscillator | @sec:bbr-planck |
| $\bar{\varepsilon}$ | mean energy of an oscillator or a mode at the temperature $T$ | @sec:bbr-planck |
| $N_\mathrm{A}$ | Avogadro constant | @sec:bbr-planck |
| $\zeta$ | Riemann zeta function | @sec:bbr-integrals |
| $n$ | number of photons per unit volume | @sec:bbr-integrals |
| $\chi^2$ | weighted sum of the squared residuals of a fit | @sec:bbr-cmb |
| $\sigma_T$ | standard uncertainty of a fitted temperature | @sec:bbr-cmb |
| $s$ | factor by which every wavelength is stretched | @sec:bbr-cmb |
| $\Theta_\mathrm{E}$ | Einstein temperature of a solid, $h\nu_\mathrm{E}/k_\mathrm{B}$ | @sec:bbr-solids |
| $\nu_\mathrm{E}$ | frequency of the oscillators of Einstein's solid | @sec:bbr-solids |
| $C_V$ | molar heat capacity at constant volume | @sec:bbr-solids |
| $R$ | molar gas constant | @sec:bbr-solids |
| $R_\mathrm{f}$ | resistance of the filament | @sec:bbr-filament-lab |
| $R_{295}$ | resistance of the filament at $\qty{295}{K}$ | @sec:bbr-filament-lab |
| $R_\mathrm{s}$ | resistor in series with the bulb | @sec:bbr-filament-lab |
| $V_\mathrm{b}$ | voltage across the bulb | @sec:bbr-filament-lab |
| $V_\mathrm{s}$ | voltage across the series resistor | @sec:bbr-filament-lab |
| $N$ | reading of the camera at one wavelength, in counts | @sec:bbr-filament-lab |
