---
title: Summary
---

- At a boundary the plane of incidence holds the incident wave vector and the normal. Light with $\mathbf{E}$ at a right angle to this plane has s-polarization, and light with $\mathbf{E}$ in it has p-polarization. An s wave makes only s waves, and a p wave only p waves.
- Where no free charge or current lies on the surface, the parts of $\mathbf{E}$ and $\mathbf{H}$ along the surface are the same on the two sides. A thin loop with Faraday's law and with the Ampère-Maxwell law in matter gives these conditions.
- A plane wave in a material of index $n$ has $H_0 = nE_0/(\mu_0c)$, with $\mu_0c = \qty{376.73}{\ohm}$, and $\mathbf{H}$ along $\hat{\mathbf{k}}\times\mathbf{E}$.
- The conditions hold at every point and every instant, so the three waves share $\omega$ and $k_x$. This gives the law of reflection and Snell's law for any wave. The crests of all three waves meet the surface with one spacing, the trace $\Lambda = \lambda_1/\sin\theta_1 = \lambda_2/\sin\theta_2$.
- The Fresnel equations give the coefficients of the field. For s light $r_\mathrm{s} = (n_1\cos\theta_1 - n_2\cos\theta_2)/(n_1\cos\theta_1 + n_2\cos\theta_2)$ and $t_\mathrm{s} = 2n_1\cos\theta_1/(n_1\cos\theta_1 + n_2\cos\theta_2)$. For p light $r_\mathrm{p} = (n_1\cos\theta_2 - n_2\cos\theta_1)/(n_1\cos\theta_2 + n_2\cos\theta_1)$ and $t_\mathrm{p} = 2n_1\cos\theta_1/(n_1\cos\theta_2 + n_2\cos\theta_1)$.
- With Snell's law they become Fresnel's sine and tangent laws, $r_\mathrm{s} = -\sin(\theta_1 - \theta_2)/\sin(\theta_1 + \theta_2)$ and $r_\mathrm{p} = -\tan(\theta_1 - \theta_2)/\tan(\theta_1 + \theta_2)$. The coefficient $r_\mathrm{p}$ vanishes when $\theta_1 + \theta_2 = 90^\circ$.
- At normal incidence $r = (n_1 - n_2)/(n_1 + n_2)$ and $t = 2n_1/(n_1 + n_2)$ for both polarizations. From air into glass, $r = -0.205$: the reflected field changes its phase by $180^\circ$. From glass into air, $r = +0.205$ and $t' = 1.205$.
- From air into glass, $r_\mathrm{s}$ falls to $-1$ and $r_\mathrm{p}$ rises through zero to $+1$ at grazing incidence. From glass into air, all of the field comes back at the critical angle, $41.2^\circ$ for $n = 1.5168$.
- The irradiance in a material is $I = \tfrac12 n\varepsilon_0 cE_0^2$. The reflectance is $R = r^2$ and the transmittance is $T = (n_2\cos\theta_2/n_1\cos\theta_1)\,t^2$, with $R + T = 1$ for each polarization.
- At normal incidence $R = [(n_1 - n_2)/(n_1 + n_2)]^2$, the same from either side: 0.042 for glass, 0.020 for water and 0.172 for diamond.
- $R_\mathrm{s}$ grows with the angle, while $R_\mathrm{p}$ falls to zero and then rises. Both reach 1 at grazing. Unpolarized light has the mean reflectance $\tfrac12(R_\mathrm{s} + R_\mathrm{p})$. Water at $60^\circ$ reflects $R_\mathrm{s} = 0.115$ and $R_\mathrm{p} = 0.004$, so its glare has $P = 0.93$, with $\mathbf{E}$ horizontal.
- A sheet of glass with both faces and all the bounces passes $(1 - R)/(1 + R) = 0.919$ and reflects 0.081. A window is a mirror at night because the light from the dark street no longer hides this reflection, not because the reflection grows.
- Losses at many surfaces multiply. A lens of eight uncoated surfaces passes $(1 - R)^8 = 0.708$, and with coatings of 0.5 percent it passes 0.961.
- Brewster's angle has $\tan\theta_\mathrm{B} = n_2/n_1$, and there $r_\mathrm{p} = 0$: $53.1^\circ$ for water and $56.6^\circ$ for glass. The reflected and the refracted rays are at a right angle, and the light reflected at $\theta_\mathrm{B}$ is wholly s light, with $r_\mathrm{s} = \cos 2\theta_\mathrm{B}$.
- The swinging electrons in the glass send out the reflected wave. For p light they swing in the plane of incidence, and at $\theta_\mathrm{B}$ the reflected ray would point along their swing, where they send no light.
- Glare from a level surface is polarized with $\mathbf{E}$ horizontal, so polarized sunglasses pass the vertical field. Brewster windows let a laser keep the p light without loss, so its beam is polarized. A pile of $N$ plates at $\theta_\mathrm{B}$ passes $(1 - R_\mathrm{s})/(1 + (2N - 1)R_\mathrm{s})$ of the s light, a slow polarizer.
- Beyond the critical angle $\lvert r_\mathrm{s} \rvert = \lvert r_\mathrm{p} \rvert = 1$, but the reflected wave leads by the phases $\delta_\mathrm{s}$ and $\delta_\mathrm{p}$ of @eq:frs-tir-phase. Their difference $\Delta$ reaches $46.4^\circ$ for glass with $n = 1.5168$, and two reflections at $55.2^\circ$ in a Fresnel rhomb make circular light at every colour.
- The transmitted field beyond the critical angle is an evanescent wave. It runs along the surface and dies away as $e^{-\kappa z}$, with $\kappa = (2\pi/\lambda_0)\sqrt{n_1^2\sin^2\theta_1 - n_2^2}$: $1/\kappa = \qty{171}{nm}$ for red light in glass at $50^\circ$. It carries no power across the surface on the average.
- A second surface within the reach of the evanescent field takes part of the light: frustrated total internal reflection. For a wide gap $T \approx T_0e^{-2\kappa d}$.
- The reflection of a screen in a glass sheet, seen through a polarizer with its axis vertical, is darkest at $\theta_\mathrm{B}$, so $n = x/h$ from two lengths.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $n_1$, $n_2$ | the indices of the first and the second material | @sec:frs-boundary |
| $\theta_1$, $\theta_2$ | the angles of incidence and of refraction | @sec:frs-boundary |
| $\mathbf{H}$ | the magnetic field $\mathbf{B}/\mu_0$ in a material that is not magnetic | @sec:frs-boundary |
| $E_\parallel$, $H_\parallel$ | the parts of the fields along the surface | @sec:frs-boundary |
| $\Lambda$ | the trace, the spacing of the crests along the surface | @sec:frs-boundary |
| $E_\mathrm{I}$, $E_\mathrm{R}$, $E_\mathrm{T}$ | the amplitudes of the incident, the reflected and the transmitted fields | @sec:frs-coefficients |
| $r_\mathrm{s}$, $r_\mathrm{p}$ | the reflection coefficients of the field for s and p light | @sec:frs-coefficients |
| $t_\mathrm{s}$, $t_\mathrm{p}$ | the transmission coefficients of the field for s and p light | @sec:frs-coefficients |
| $r'$, $t'$ | the coefficients for light that goes the other way | @sec:frs-coefficients |
| $R$, $R_\mathrm{s}$, $R_\mathrm{p}$ | the reflectance, and its values for s and p light | @sec:frs-energy |
| $T$, $T_\mathrm{s}$, $T_\mathrm{p}$ | the transmittance, and its values for s and p light | @sec:frs-energy |
| $\theta_\mathrm{B}$, $\theta'_\mathrm{B}$ | Brewster's angle from the first and from the second material | @sec:frs-brewster |
| $T_{\mathrm{s},N}$ | the fraction of the s light that a pile of $N$ plates passes | @sec:frs-brewster |
| $\delta_\mathrm{s}$, $\delta_\mathrm{p}$ | the phase shifts of total internal reflection for s and p light | @sec:frs-tir |
| $\Delta$ | the difference $\delta_\mathrm{p} - \delta_\mathrm{s}$ | @sec:frs-tir |
| $\kappa$ | the decay constant of the evanescent wave | @sec:frs-tir |
| $\lambda_0$, $k_0$ | the wavelength in vacuum and $2\pi/\lambda_0$ | @sec:frs-tir |
| $d$ | the width of the gap in frustrated total internal reflection | @sec:frs-tir |
| $x$, $h$ | the distance along the table and the height of the eye in the lab | @sec:frs-brewster-lab |
