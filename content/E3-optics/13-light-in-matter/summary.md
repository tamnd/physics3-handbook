---
title: Summary
---

- A prism of N-BK7 with an apex of $60^\circ$ turns blue light of \qty{486}{nm} by $39.14^\circ$ and red light of \qty{656}{nm} by $38.43^\circ$. A slab \qty{10}{mm} thick passes more than \qty{99}{\%} of the light at \qty{400}{nm}, but only \qty{30}{\%} at \qty{300}{nm}.
- The Lorentz oscillator model treats each electron that light can move as a charge $-e$ of mass $m_\mathrm{e}$ on a spring of constant $k_\mathrm{s}$, with the damping rate $\gamma$. The field of the light drives it, and $\ddot{x} + \gamma\dot{x} + \omega_0^2x = -(e/m_\mathrm{e})E$, with $\omega_0 = \sqrt{k_\mathrm{s}/m_\mathrm{e}}$.
- The steady swing is $\tilde{x} = -(e/m_\mathrm{e})\tilde{E}/(\omega_0^2 - \omega^2 + \mathrm{i}\gamma\omega)$. Far below $\omega_0$ the electron follows the push. Far above it the electron moves as a free charge, against the push.
- In Thomson's atom, a sphere of charge $+e$ and radius $a$, the spring constant is $k_\mathrm{s} = e^2/(4\pi\varepsilon_0a^3)$. For $a = \qty{0.1}{nm}$ it is \qty{230}{N/m}, and the resonance lies at about \qty{120}{nm}, in the ultraviolet.
- $N_\mathrm{e}$ electrons per unit volume give the susceptibility $\chi = \omega_\mathrm{p}^2/(\omega_0^2 - \omega^2 + \mathrm{i}\gamma\omega)$, with $\omega_\mathrm{p}^2 = N_\mathrm{e}e^2/(\varepsilon_0m_\mathrm{e})$.
- Away from the resonance $n^2 = 1 + \omega_\mathrm{p}^2/(\omega_0^2 - \omega^2)$. Below $\omega_0$ the index is above 1 and grows with the frequency, so a prism bends blue light more than red.
- Between $\omega_0$ and $\sqrt{\omega_0^2 + \omega_\mathrm{p}^2}$ no wave travels into a material without damping, and the light is reflected. Above that the index is below 1, as for X-rays in glass.
- A thin sheet of dilute material adds a wave that lags the driving wave by a quarter period. The sum is delayed, which gives $n - 1 = \chi/2$. Every field moves at $c$, and the delay comes from adding the waves.
- In wavelengths, one resonance gives $n^2 - 1 = B\lambda^2/(\lambda^2 - \lambda_0^2)$ with $B = \omega_\mathrm{p}^2/\omega_0^2$. A plot of $1/(n^2 - 1)$ against $1/\lambda^2$ is a straight line.
- The F and C lines of N-BK7 give $B = 1.2646$ and $\lambda_0 = \qty{97.5}{nm}$, a resonance at \qty{12.7}{eV}. The fit predicts $n_\mathrm{d} = 1.51672$, against the measured $1.51680$.
- The fit needs $N_\mathrm{e} = \qty{1.48e29}{m^{-3}}$, 0.37 of the outer electrons. It misses the visible indices by less than $4 \times 10^{-4}$, but at \qty{1550}{nm} it is 0.006 too high.
- One resonance fails because glass has several, one of them in the infrared near \qty{10}{\mu m}, because the local field differs from the field of the wave, and because atoms obey quantum mechanics.
- Sunlight of \qty{1000}{W/m^2} has a field of \qty{868}{V/m}, and it moves an electron in glass by only $4 \times 10^{-19}$ m. The spring stays linear.
- The susceptibility has a real and an imaginary part, $\chi = \chi' - \mathrm{i}\chi''$. The part $\chi''$ is positive, and large only near the resonance.
- The complex refractive index is $\tilde{n} = \sqrt{1 + \chi} = n - \mathrm{i}\kappa$, with $n^2 - \kappa^2 = 1 + \chi'$ and $2n\kappa = \chi''$.
- In a material with the extinction index $\kappa$ the amplitude falls as $\mathrm{e}^{-\kappa k_0z}$. The irradiance falls as $\mathrm{e}^{-\alpha_\mathrm{a}z}$, with the absorption coefficient $\alpha_\mathrm{a} = 4\pi\kappa/\lambda$.
- Near a line of a dilute gas, $\kappa$ is a Lorentzian of full width $\gamma$ and top $\kappa_\mathrm{max} = \omega_\mathrm{p}^2/(2\omega_0\gamma)$. The index has its extremes $1 \pm \kappa_\mathrm{max}/2$ at the half-height points.
- Where $n$ rises with the frequency, the dispersion is normal. Inside the full width of the line $n$ falls as the frequency rises, and the dispersion is anomalous. Anomalous dispersion happens only where the absorption is strong.
- Away from a line $n - 1$ falls as $1/\Delta$, and $\kappa$ as $1/\Delta^2$. A model gas \qty{1}{nm} from its line is clear over \qty{11}{m}, but its value of $n - 1$ is still two thousandths of its largest value.
- In a dense material, $n^2 = [\sqrt{(1 + \chi')^2 + \chi''^2} + 1 + \chi']/2$ and $\kappa^2 = [\sqrt{(1 + \chi')^2 + \chi''^2} - 1 - \chi']/2$. Above a strong resonance lies a band that reflects much of the light.
- The absorbed power per unit volume is $\tfrac12\varepsilon_0\omega\chi''E_0^2$. The relations of Kramers and Kronig tie $\chi'$ to $\chi''$, so a material that bends light must absorb somewhere. Glass bends visible light because it absorbs in the ultraviolet and the infrared.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $N_\mathrm{e}$ | the number of electrons per unit volume that the light can move | @sec:lim-lorentz |
| $k_\mathrm{s}$ | the spring constant of a bound electron | @sec:lim-lorentz |
| $\omega_0$ | the natural angular frequency of a bound electron, the resonance | @sec:lim-lorentz |
| $\gamma$ | the damping rate of a bound electron | @sec:lim-lorentz |
| $\chi$ | the electric susceptibility, a function of $\omega$ | @sec:lim-lorentz |
| $\omega_\mathrm{p}$ | the plasma frequency, $\sqrt{N_\mathrm{e}e^2/(\varepsilon_0m_\mathrm{e})}$ | @sec:lim-lorentz |
| $B$ | the strength of a resonance, $\omega_\mathrm{p}^2/\omega_0^2$ | @sec:lim-lorentz |
| $\lambda_0$ | the vacuum wavelength of a resonance | @sec:lim-lorentz |
| $\chi'$ | the real part of $\chi$ | @sec:lim-resonance |
| $\chi''$ | minus the imaginary part of $\chi$ | @sec:lim-resonance |
| $\tilde{n}$ | the complex refractive index, $n - \mathrm{i}\kappa$ | @sec:lim-resonance |
| $\kappa$ | the extinction index | @sec:lim-resonance |
| $k_0$ | the wave number in vacuum, $2\pi/\lambda$ | @sec:lim-resonance |
| $\alpha_\mathrm{a}$ | the absorption coefficient of the irradiance | @sec:lim-resonance |
| $\Delta$ | the distance in frequency from a line, $\omega_0 - \omega$ | @sec:lim-resonance |
| $\kappa_\mathrm{max}$ | the extinction index at the centre of a line | @sec:lim-resonance |
