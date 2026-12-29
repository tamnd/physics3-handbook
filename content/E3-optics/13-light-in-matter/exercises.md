---
title: Exercises
---

## Electrons on springs

::: exercise exr:lim-hydrogen-spring {level=1 kind=computation}
Put the electron of a hydrogen atom into Thomson's sphere of @est:lim-spring, with the radius of the Bohr orbit, $a = \qty{5.29e-11}{m}$. (a) Find the spring constant $k_\mathrm{s}$, the natural frequency $\omega_0$ and the wavelength $\lambda_0 = 2\pi c/\omega_0$. (b) Find the photon energy $\hbar\omega_0$ in electronvolts. (c) The strongest absorption line of hydrogen gas at room temperature, Lyman $\alpha$, lies at \qty{121.6}{nm} [@kramida2026]. How far off is the model?
:::

::: exercise exr:lim-water-resonance {level=2 kind=data}
Daimon and Masumura measured the index of pure water at \qty{20}{°C} [@daimon2007]. Their fit gives $1.34312$ at \qty{404.7}{nm} and $1.33151$ at \qty{656.3}{nm}. (a) Fit one resonance, @eq:lim-straight, through these two points, and find $B$ and $\lambda_0$. (b) Predict the index at \qty{532}{nm}, and compare it with the measured $1.33538$. (c) The model gives the index at low frequency as $\sqrt{1 + B}$. Compare it with $\sqrt{\kappa} = 8.9$ from the dielectric constant of water (@sec:lit-matter), and explain the difference. (d) Find $N_\mathrm{e}$, and compare it with the number of water molecules per cubic metre. Each molecule has 8 outer electrons.
:::

::: exercise exr:lim-air-index {level=2 kind=estimate}
Air at \qty{0}{°C} and 1 atm has the index $1.000293$ for yellow light of \qty{589}{nm} (@sec:lit-matter), and holds $2.69 \times 10^{25}$ molecules per cubic metre. Take one resonance at $\lambda_0 = \qty{100}{nm}$. (a) Use @eq:lim-dilute-index and @eq:lim-chi to find $\omega_\mathrm{p}^2$ and $N_\mathrm{e}$. (b) How many electrons per molecule take part? A molecule of nitrogen has 10 outer electrons. (c) Why does $n - 1$ of a gas grow in proportion to its pressure, at a fixed temperature?
:::

::: exercise exr:lim-x-ray {level=2 kind=computation}
X-rays of \qty{0.154}{nm}, from a tube with a copper target, fall on glass at a small grazing angle $\theta$, measured from the surface (@fig:lim-exr-xray). Their frequency lies far above all resonances of silicon and oxygen, even those of the inner electrons. Treat the glass as $\mathrm{SiO_2}$ of density \qty{2510}{kg/m^3}, with all 30 electrons of each unit free to move. (a) Find $N_\mathrm{e}$ and $\omega_\mathrm{p}$. (b) Show that $n = 1 - \delta$ with $\delta = \omega_\mathrm{p}^2/(2\omega^2)$, and find $\delta$. (c) Snell's law with angles from the surface reads $\cos\theta = n\cos\theta_\mathrm{t}$. Show that the X-rays are totally reflected below the grazing angle $\theta_\mathrm{c} \approx \sqrt{2\delta}$, and find it in degrees.

::: figure fig:lim-exr-xray {fig=e3-13-exr-xray width=0.8}
X-rays meet glass at the small grazing angle $\theta$, drawn much larger than it is. For X-rays the index of glass is a little less than 1, so the ray in the glass bends towards the surface. Below the critical angle $\theta_\mathrm{c}$ there is no ray in the glass, and the X-rays are totally reflected.
:::
:::

## Dispersion and absorption near a resonance

::: exercise exr:lim-bk7-uv {level=1 kind=data}
The data of SCHOTT for N-BK7 give the extinction index $\kappa = 2.86 \times 10^{-6}$ at \qty{300}{nm} and $1.37 \times 10^{-6}$ at \qty{310}{nm} [@schott2014nbk7]. (a) Find the absorption coefficient $\alpha_\mathrm{a}$ at each wavelength. (b) Find the share of the light that passes \qty{10}{mm} of the glass, not counting the reflections at its faces. Compare with @fig:lim-opening (c).
:::

::: exercise exr:lim-dense-reflect {level=2 kind=derivation}
Take the dense material of @sec:lim-dense with no damping. (a) Show that, between $\omega_0$ and $\sqrt{\omega_0^2 + \omega_\mathrm{p}^2}$, the complex index is $\tilde{n} = -\mathrm{i}\kappa$, with $\kappa$ real and positive. (b) Show that the reflectance at normal incidence from air, $R = |(\tilde{n} - 1)/(\tilde{n} + 1)|^2$, is then exactly 1. (c) For $\omega_\mathrm{p} = 0.6\,\omega_0$, find the band, and $\kappa$ at $\omega = 1.05\,\omega_0$. Over what depth, in vacuum wavelengths, does the field fall by the factor $\mathrm{e}$?
:::

::: exercise exr:lim-power-chi {level=2 kind=derivation}
A wave with the field amplitude $E_0$ travels in a material with the complex index $n - \mathrm{i}\kappa$. Its irradiance is $I = \tfrac12n\varepsilon_0cE_0^2$ (@eq:frs-irradiance). (a) Over a thin layer of thickness $\mathrm{d}z$ and unit area, the irradiance falls by $\alpha_\mathrm{a}I\,\mathrm{d}z$. Show that the power lost per unit volume is $\alpha_\mathrm{a}I = \varepsilon_0\omega n\kappa E_0^2$. (b) Use @eq:lim-n-kappa to show that this equals the power that the electrons absorb, @eq:lim-absorbed. (c) Why does this agreement need no assumption about a dilute material?
:::

::: exercise exr:lim-line-area {level=3 kind=derivation}
Take the dilute line of @eq:lim-line. (a) Show that the area under the curve of $\kappa$ against $\omega$ is
$$ \int_{-\infty}^{\infty}\kappa\,\mathrm{d}\omega = \frac{\pi\omega_\mathrm{p}^2}{4\omega_0} , $$
whatever the damping rate $\gamma$. (b) A second gas is let into the cell. Its collisions double $\gamma$ but leave $N_\mathrm{e}$ as it was. What happens to $\kappa_\mathrm{max}$, to the width of the line and to its area? (c) What does the area measure?
:::
