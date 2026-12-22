---
title: Summary
---

- Prisms and gratings. Newton's prism spreads white light into a band of colours, and bends violet most. A grating of line spacing $d$ sends the wavelength $\lambda$ of the order $m$ to the angle $\theta$ with $d \sin\theta = m\lambda$ (@eq:spc-grating). A grating of 600 lines per millimetre sends H$\alpha$ to $\qty{23.19}{°}$ and $\qty{51.96}{°}$ (@ex:spc-grating-h-alpha).
- Resolving power. A grating with $N$ lit lines separates two lines $\Delta\lambda$ apart when $R = \lambda/\Delta\lambda = mN$ (@eq:spc-resolving-power). The spectrograph of a telescope puts a slit, a collimator, a grating and a camera in a row (@fig:spc-spectrograph).
- Black bodies. A hot dense body gives a continuous spectrum. For a black body Planck's law gives the spectral radiance $B_\lambda(T)$ (@eq:spc-planck). A hotter body is brighter at every wavelength, and its peak lies at a shorter wavelength.
- Wien and Stefan. The peak lies where $\lambda_\mathrm{max} T = b$ (@eq:spc-wien). Betelgeuse peaks near $\qty{0.80}{\mu m}$ and has about $\qty{3.6e3}{K}$, Rigel near $\qty{0.24}{\mu m}$ with about $\qty{1.2e4}{K}$ (@ex:spc-betelgeuse-rigel). Each square metre sends out $M = \sigma T^4$ (@eq:spc-stefan).
- The Sun as a black body. At $\qty{5772}{K}$ each square metre of the Sun sends out $\qty{6.294e7}{W}$, and the whole surface gives the luminosity $\qty{3.828e26}{W}$ (@ex:spc-sun-power). The measured peak at $\qty{0.4505}{\mu m}$ would give $\qty{6432}{K}$, since the lines and the layers of the Sun change the shape of its spectrum.
- Three kinds of spectra. A hot dense body gives a continuous spectrum, and a hot thin gas an emission spectrum of bright lines. A cooler thin gas in front of a hot dense body gives an absorption spectrum, with dark lines at the wavelengths of its bright lines (@fig:spc-kirchhoff-cases).
- Hydrogen. Balmer's formula $\lambda = B\,n^2/(n^2 - 4)$ for $n = 3, 4, 5, \ldots$, with $B = \qty{364.56}{nm}$, gives the visible lines (@eq:spc-balmer). In Bohr's model the levels are $E_n = -\qty{13.6}{eV}/n^2$ (@eq:spc-levels).
- Photons. An atom that falls from one level to a lower one sends out a photon with the energy $E = hc/\lambda$ (@eq:spc-photon-energy). The fall from $n = 3$ to $n = 2$ gives H$\alpha$ at $\qty{656}{nm}$ (@ex:spc-h-alpha).
- The lines of the Sun. Fraunhofer mapped more than 500 dark lines from 1814 and named the strongest A to H. C and F are H$\alpha$ and H$\beta$, and D is sodium. Helium was found in 1868 from a yellow line of the Sun.
- What the Sun is made of. The outer layers of the Sun hold $X = 0.7438$ of hydrogen, $Y = 0.2423$ of helium and $Z = 0.0139$ of heavier elements, by mass (@fig:spc-sun-makeup).
- The Doppler shift. A source with the radial velocity $v_\mathrm{r}$, small against $c$, shifts its lines by $\Delta\lambda$ with $v_\mathrm{r} = c\,\Delta\lambda/\lambda_0$ (@eq:spc-radial-velocity). The redshift $z = \Delta\lambda/\lambda_0$ is the same for every line of the source (@eq:spc-redshift).
- The turn of the Sun. At H$\alpha$ the two edges of the Sun are shifted by $\pm\qty{0.0044}{nm}$. The edge moves at $\qty{2.0}{km/s}$, and the Sun turns once in about 25 days (@ex:spc-sun-edge).
- The lab. A DVD at the angle $\alpha$ to the light of a slit obeys $d\,(\sin\alpha + \sin\theta) = m\lambda$ (@eq:spc-lab-oblique). A phone turns each angle into a pixel, and five lines of mercury fit the straight line of @eq:spc-lab-line. The simulated record puts a sodium street lamp at $\qty{588.88}{nm} \pm \qty{0.37}{nm}$, against D2 at $\qty{588.995}{nm}$ (@lab:spc-dvd-spectroscope).
- Misconceptions. Red stars are cool and blue stars hot. A dark line still holds some light. The colour of a star gives its temperature, not its make-up. A star that moves away does not look redder; its lines shift. A hot gas gives a continuous spectrum only when it is dense, and a hot black body glows (@sec:spc-misconceptions).

| Quantity | Symbol | Formula | Unit |
| --- | --- | --- | --- |
| sine of the angle of the order $m$ of a grating | $\sin\theta$ | $m\lambda/d$ | 1 |
| resolving power of a grating | $R$ | $mN$ | 1 |
| wavelength of the peak of a black body | $\lambda_\mathrm{max}$ | $b/T$ | $\mathrm{m}$ |
| power from each square metre of a black body | $M$ | $\sigma T^4$ | $\mathrm{W/m^2}$ |
| wavelength of a Balmer line | $\lambda$ | $B\,n^2/(n^2 - 4)$ | $\mathrm{m}$ |
| energy of the level $n$ of hydrogen | $E_n$ | $-\qty{13.6}{eV}/n^2$ | $\mathrm{eV}$ |
| energy of a photon | $E$ | $hc/\lambda$ | $\mathrm{J}$ |
| radial velocity | $v_\mathrm{r}$ | $c\,\Delta\lambda/\lambda_0$ | $\mathrm{km/s}$ |
| redshift | $z$ | $\Delta\lambda/\lambda_0$ | 1 |
| sine of the angle of a beam from a grating at a slant | $\sin\theta$ | $m\lambda/d - \sin\alpha$ | 1 |
| pixel of a beam on the camera | $x$ | $x_0 + f\tan\theta$ | 1 |
| wavelength from a pixel | $\lambda$ | $\bar{\lambda} + k\,(x - \bar{x})$ | $\mathrm{nm}$ |

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\lambda$ | the wavelength | @sec:spc-prism-grating |
| $d$ | the spacing of the lines of a grating; in @sec:spc-doppler, the distance from the Earth to the Sun | @sec:spc-prism-grating |
| $m$ | the order of a grating spectrum | @sec:spc-prism-grating |
| $\theta$ | the angle of a diffracted beam from the straight beam | @sec:spc-prism-grating |
| $\phi$ | the difference of phase between the waves from neighbouring lines of a grating | @sec:spc-prism-grating |
| $N$ | the number of lit lines of a grating | @sec:spc-prism-grating |
| $R$ | the resolving power of a grating | @sec:spc-prism-grating |
| $\Delta\lambda$ | the smallest difference of wavelength that a grating separates; in @sec:spc-doppler, the shift of a line from its wavelength at rest | @sec:spc-prism-grating |
| $f$ | the focal length of the camera of a spectrograph; in the lab, the focal length of a camera in pixels | @sec:spc-prism-grating |
| $T$ | the temperature | @sec:spc-blackbody |
| $B_\lambda$ | the spectral radiance, the power per unit area, unit wavelength and unit solid angle | @sec:spc-blackbody |
| $h$ | the Planck constant | @sec:spc-blackbody |
| $x$ | the number $hc/(\lambda k_\mathrm{B} T)$; in the lab, the pixel of a line along a row of the photo | @sec:spc-blackbody |
| $g$ | the function $x^5/(e^x - 1)$ of the derivation of Wien's law | @sec:spc-blackbody |
| $\lambda_\mathrm{max}$ | the wavelength of the peak of a black body | @sec:spc-blackbody |
| $b$ | the Wien displacement constant | @sec:spc-blackbody |
| $M$ | the power that each square metre of a black body sends out | @sec:spc-blackbody |
| $\sigma$ | the Stefan-Boltzmann constant | @sec:spc-blackbody |
| $R_\odot$ | the radius of the Sun | @sec:spc-blackbody |
| $L$ | the luminosity | @sec:spc-blackbody |
| $F$ | the flux | @sec:spc-blackbody |
| $\alpha$ | the angle that the Sun spans; in the lab, the angle between the light from the slit and the normal of the grating | @sec:spc-blackbody |
| $B$ | Balmer's constant | @sec:spc-lines |
| $n$ | the number of a level of hydrogen | @sec:spc-lines |
| $E_n$ | the energy of the level $n$ of hydrogen | @sec:spc-lines |
| $E$ | the energy of a photon, or the difference of energy between two levels of an atom | @sec:spc-lines |
| $X$ | the mass fraction of hydrogen in the Sun | @sec:spc-sun-lines |
| $Y$ | the mass fraction of helium in the Sun | @sec:spc-sun-lines |
| $Z$ | the mass fraction of the elements heavier than helium in the Sun | @sec:spc-sun-lines |
| $v_\mathrm{r}$ | the radial velocity of a star, along the line of sight | @sec:spc-doppler |
| $\lambda_0$ | the wavelength of a line at rest | @sec:spc-doppler |
| $z$ | the redshift of a line | @sec:spc-doppler |
| $T_0$ | the period of the light that a star sends out, in the frame of the star | @sec:spc-doppler |
| $v$ | the speed of the edge of the Sun | @sec:spc-doppler |
| $P$ | the period of the turn of the Sun, or of the orbit of a double star | @sec:spc-doppler |
| $x_0$ | the pixel of the axis of a camera, along a row of the photo | @sec:spc-dvd-lab |
| $k$ | the wavelength for each pixel of a calibration, the slope of the fit | @sec:spc-dvd-lab |
| $s$ | the standard deviation of the residuals of a fit | @sec:spc-dvd-lab |
