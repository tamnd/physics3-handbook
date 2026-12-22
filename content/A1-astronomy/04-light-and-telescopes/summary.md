---
title: Summary
---

- Light and flux. Light is an electromagnetic wave, and in a vacuum $c = \lambda\nu$ (@eq:tel-wave). The flux is the power on each unit of area, $F = P/A$ (@eq:tel-flux).
- The inverse square law. A source of luminosity $L$ gives the flux $F = L/(4\pi r^2)$ at the distance $r$ (@eq:tel-inverse-square), so $L = 4\pi r^2 F$ (@eq:tel-luminosity). The Sun gives $\qty{586}{W/m^2}$ at Mars and $\qty{1.505}{W/m^2}$ at Neptune (@sec:tel-flux-and-luminosity).
- Magnitudes. Pogson's scale sets $m_{X,1} - m_{X,2} = -2.5 \log_{10}(F_{X,1}/F_{X,2})$ (@eq:tel-magnitude-difference). Five magnitudes are a factor of 100 in flux, and a larger magnitude means a fainter star. Sirius is 3.48 magnitudes brighter than Polaris.
- Fluxes add, magnitudes do not. Alpha Centauri A and B, at $-0.01$ and $1.33$, give $-0.29$ together (@eq:tel-sum, @ex:tel-double-star).
- Bands and zero points. Each band $X$ has a zero point $F_{X,0}$, and $m_X = -2.5 \log_{10}(F_X/F_{X,0})$ (@eq:tel-zero-point). In the band $V$ the Sun comes out at $-26.76$, close to the value of JPL Horizons (@sec:tel-magnitudes).
- Gathering light. An aperture of diameter $D$ collects $P = F\pi D^2/4$ (@eq:tel-collected-power), so two apertures differ by $\Delta m = 5 \log_{10}(D_1/D_2)$ (@eq:tel-gain). Binoculars of $\qty{50}{mm}$ gain 4.27 magnitudes over the eye of $\qty{7}{mm}$ (@ex:tel-binoculars).
- Limits and images. In a model with no losses, a telescope of $\qty{20}{cm}$ reaches about magnitude 13.3. A star at the angle $\theta$ from the axis makes its image at $s = f\theta$ in the focal plane (@eq:tel-image-scale).
- Resolution. A round aperture spreads a star into an Airy pattern (@eq:tel-airy), and two stars are seen apart down to $\theta_\mathrm{R} = 1.22\lambda/D$ (@eq:tel-rayleigh). Hubble splits $\qty{0.052}{″}$ at $\qty{500}{nm}$, $\qty{98}{m}$ on the Moon. The disk of a planet like Jupiter at $\qty{10}{pc}$ would need an aperture of about $\qty{1.3}{km}$ (@ex:tel-jupiter).
- Seeing. The air blurs a star on the ground to $\theta_\mathrm{s} \approx \lambda/r_0$ (@eq:tel-seeing). Adaptive optics measures the wrinkles of the wavefront and undoes them with a deformable mirror. Two telescopes a baseline $B$ apart show detail down to $\theta \approx \lambda/B$ (@eq:tel-interferometer).
- Across the spectrum. The air lets light through to the ground in an optical window and a radio window (@sec:tel-across-spectrum). Above each square metre at sea level stand $\Sigma = p/g = \qty{10329}{kg/m^2}$ of air (@eq:tel-air-column).
- X-rays and long waves. X-rays fall off as $N = N_0 e^{-\kappa\Sigma}$ (@eq:tel-attenuation), and half of those of $\qty{10}{keV}$ are gone at $\qty{63.6}{km}$, so X-ray telescopes fly on rockets and satellites. Radio waves are long, so FAST sees 2000 times less detail than Hubble (@ex:tel-fast-hubble).
- The lab. A count of the stars in a box of Orion gives the limiting magnitude of your sky. The air dims a star by $kX$ magnitudes, with $X = 1/\cos z$ (@eq:tel-airmass, @eq:tel-extinction) and $k = 0.28$ at sea level. Three simulated counts give $4.50 \pm 0.25$ (@lab:tel-dark-sky).
- Misconceptions. A telescope is not there mainly to magnify. A larger magnitude means a fainter star. Twinkling comes from the air, not from the star. Telescopes go to space to get above the air, not closer to the stars. Starlight falls off with the square of the distance. Radio telescopes catch light, not sound (@sec:tel-misconceptions).

| Quantity | Symbol | Formula | Unit |
| --- | --- | --- | --- |
| flux | $F$ | $P/A$ | $\mathrm{W/m^2}$ |
| flux from a point source | $F$ | $L/(4\pi r^2)$ | $\mathrm{W/m^2}$ |
| luminosity | $L$ | $4\pi r^2 F$ | $\mathrm{W}$ |
| difference of magnitudes | $m_{X,1} - m_{X,2}$ | $-2.5 \log_{10}(F_{X,1}/F_{X,2})$ | 1 |
| apparent magnitude | $m_X$ | $-2.5 \log_{10}(F_X/F_{X,0})$ | 1 |
| collected power | $P$ | $F\pi D^2/4$ | $\mathrm{W}$ |
| gain in magnitudes | $\Delta m$ | $5 \log_{10}(D_1/D_2)$ | 1 |
| distance of an image from the axis | $s$ | $f\theta$ | $\mathrm{m}$ |
| Rayleigh limit | $\theta_\mathrm{R}$ | $1.22\lambda/D$ | $\mathrm{rad}$ |
| width of the image in seeing | $\theta_\mathrm{s}$ | $\approx \lambda/r_0$ | $\mathrm{rad}$ |
| finest detail of an interferometer | $\theta$ | $\approx \lambda/B$ | $\mathrm{rad}$ |
| mass of the air above a unit area | $\Sigma$ | $p/g$ | $\mathrm{kg/m^2}$ |
| photons left after the column $\Sigma$ | $N$ | $N_0 e^{-\kappa\Sigma}$ | 1 |
| airmass | $X$ | $1/\cos z$ | 1 |
| magnitude seen through the air | $m_V$ | $m_{V,0} + kX$ | 1 |

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\lambda$ | the wavelength | @sec:tel-flux-and-luminosity |
| $\nu$ | the frequency of light | @sec:tel-flux-and-luminosity |
| $F$ | the flux | @sec:tel-flux-and-luminosity |
| $L$ | the luminosity | @sec:tel-flux-and-luminosity |
| $r$ | the distance from a point source | @sec:tel-flux-and-luminosity |
| $m_X$ | the apparent magnitude in the band $X$ | @sec:tel-magnitudes |
| $F_{X,0}$ | the zero point of the band $X$ | @sec:tel-magnitudes |
| $D$ | the diameter of the aperture | @sec:tel-light-gathering |
| $f$ | the focal length of the objective | @sec:tel-light-gathering |
| $\theta$ | the angle of a star from the axis | @sec:tel-light-gathering |
| $\theta_\mathrm{R}$ | the Rayleigh limit | @sec:tel-resolution |
| $\theta_\mathrm{s}$ | the width of the image of a star in seeing | @sec:tel-resolution |
| $r_0$ | the Fried parameter | @sec:tel-resolution |
| $B$ | the baseline of an interferometer | @sec:tel-resolution |
| $\Sigma$ | the mass of the air above a unit area | @sec:tel-across-spectrum |
| $\kappa$ | the mass attenuation coefficient | @sec:tel-across-spectrum |
| $p$ | the pressure of the air | @sec:tel-across-spectrum |
| $X$ | the airmass | @sec:tel-dark-sky-lab |
| $z$ | the angle from the zenith | @sec:tel-dark-sky-lab |
| $k$ | the dimming by the air per airmass, in magnitudes | @sec:tel-dark-sky-lab |
| $m_{V,0}$ | the magnitude in the band $V$ above the air | @sec:tel-dark-sky-lab |
