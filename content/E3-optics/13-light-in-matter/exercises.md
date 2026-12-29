---
title: Exercises
---

## Electrons on springs

::: exercise exr:lim-hydrogen-spring {level=1 kind=computation}
Put the electron of a hydrogen atom into Thomson's sphere of @est:lim-spring, with the radius of the Bohr orbit, $a = \qty{5.29e-11}{m}$. (a) Find the spring constant $k_\mathrm{s}$, the natural frequency $\omega_0$ and the wavelength $\lambda_0 = 2\pi c/\omega_0$. (b) Find the photon energy $\hbar\omega_0$ in electronvolts. (c) The strongest absorption line of hydrogen atoms in their ground state, Lyman $\alpha$, lies at \qty{121.6}{nm} [@kramida2026]. How far off is the model?
:::

::: exercise exr:lim-water-resonance {level=2 kind=data}
Daimon and Masumura measured the index of pure water at \qty{20}{°C} [@daimon2007]. Their fit gives $1.34312$ at \qty{404.7}{nm} and $1.33151$ at \qty{656.3}{nm}. (a) Fit one resonance, @eq:lim-straight, through these two points, and find $B$ and $\lambda_0$. (b) Predict the index at \qty{532}{nm}, and compare it with the measured $1.33538$. (c) The model gives the index at low frequency as $\sqrt{1 + B}$. Compare it with 8.9, the square root of the dielectric constant of water (@sec:lit-matter), and explain the difference. (d) Find $N_\mathrm{e}$, and compare it with the number of water molecules per cubic metre. Each molecule has 8 outer electrons.
:::

::: exercise exr:lim-air-index {level=2 kind=estimation}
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
Take the dense material of @sec:lim-dense with no damping. (a) Show that, between $\omega_0$ and $\sqrt{\omega_0^2 + \omega_\mathrm{p}^2}$, the complex index is $\tilde{n} = -\mathrm{i}\kappa$, with $\kappa$ real and positive. (b) Show that the reflectance at normal incidence from air, $R = |(\tilde{n} - 1)/(\tilde{n} + 1)|^2$, is then exactly 1. (c) For $\omega_\mathrm{p} = 0.6\,\omega_0$, find the band, and $\kappa$ at $\omega = 1.05\,\omega_0$. Over what depth, in vacuum wavelengths, does the field fall to $1/\mathrm{e}$?
:::

::: exercise exr:lim-power-chi {level=2 kind=derivation}
A wave with the field amplitude $E_0$ travels in a material with the complex index $n - \mathrm{i}\kappa$. Its irradiance is $I = \tfrac12n\varepsilon_0cE_0^2$ (@eq:frs-irradiance). (a) Over a thin layer of thickness $\mathrm{d}z$ and unit area, the irradiance falls by $\alpha_\mathrm{a}I\,\mathrm{d}z$. Show that the power lost per unit volume is $\alpha_\mathrm{a}I = \varepsilon_0\omega n\kappa E_0^2$. (b) Use @eq:lim-n-kappa to show that this equals the power that the electrons absorb, @eq:lim-absorbed. (c) Why does this agreement need no assumption about a dilute material?
:::

::: exercise exr:lim-line-area {level=3 kind=derivation}
Take the dilute line of @eq:lim-line. (a) Show that the area under the curve of $\kappa$ against $\omega$ is
$$ \int_{-\infty}^{\infty}\kappa\,\mathrm{d}\omega = \frac{\pi\omega_\mathrm{p}^2}{4\omega_0} , $$
whatever the damping rate $\gamma$. (b) A second gas is let into the cell. Its collisions double $\gamma$ but leave $N_\mathrm{e}$ as it was. What happens to $\kappa_\mathrm{max}$, to the width of the line and to its area? (c) What does the area measure?
:::

## Dispersion of glass and water

::: exercise exr:lim-cauchy-silica {level=1 kind=data}
Fused silica has the index $1.46313$ at \qty{486.1}{nm} and $1.45637$ at \qty{656.3}{nm} [@malitson1965]. (a) Fit @eq:lim-cauchy through these two points, and find $A$ and $B_\mathrm{c}$. (b) Predict the index at \qty{404.7}{nm}, at \qty{1064}{nm} and at \qty{1550}{nm}, and compare with the values of the data set, $1.46961$, $1.44963$ and $1.44402$. (c) Where does the fit fail, and which term of @eq:lim-sellmeier does it lack?
:::

::: exercise exr:lim-sellmeier-terms {level=2 kind=computation}
The Sellmeier formula of N-BK7 has $B_1 = 1.03961$, $C_1 = 0.0060007\ \mu\mathrm{m}^2$, $B_2 = 0.231792$, $C_2 = 0.0200179\ \mu\mathrm{m}^2$, $B_3 = 1.01047$ and $C_3 = 103.5607\ \mu\mathrm{m}^2$ [@schott2014nbk7]. (a) Find the three terms of @eq:lim-sellmeier at \qty{587.56}{nm}, and from them $n_\mathrm{d}$. (b) Leave out the infrared term. By how much does the index change at \qty{587.56}{nm} and at \qty{1550}{nm}? (c) Why does the infrared term matter so much more at the longer wavelength?
:::

::: exercise exr:lim-prism-pair {level=2 kind=computation}
Two thin prisms are put together with their apexes on opposite sides (@fig:lim-exr-prism-pair). The first is of N-BK7, with $A_1 = 10.0^\circ$, $n_\mathrm{F} = 1.52238$, $n_\mathrm{d} = 1.51680$ and $n_\mathrm{C} = 1.51432$. The second is of N-SF11, with $n_\mathrm{F} = 1.80651$, $n_\mathrm{d} = 1.78472$ and $n_\mathrm{C} = 1.77596$ [@schott2017catalogue]. Use $\delta = (n - 1)A$ for each prism. (a) Find the apex angle $A_2$ for which the F and C rays leave parallel. By how much does the pair then turn yellow light? (b) Find instead the $A_2$ for which the pair does not turn yellow light at all. How far apart are the F and C rays then? (c) Which pair suits a spectroscope that looks straight through, and which one a prism that turns a beam without colours?

::: figure fig:lim-exr-prism-pair {fig=e3-13-exr-prism-pair width=0.8}
Two thin prisms of different glasses with their apexes on opposite sides, the angles drawn larger than they are. The first prism turns the light one way, and the second turns it back. With the right angles, the pair cancels either the spread of the colours or the deviation of yellow light, but not both.
:::
:::

## Absorption

::: exercise exr:lim-dye-cross-section {level=2 kind=computation}
A strong dye has the molar absorption coefficient $\varepsilon_\mathrm{m} = 1.0 \times 10^5\ \mathrm{L\,mol^{-1}\,cm^{-1}}$ at the top of its band. (a) Show that $\sigma = \varepsilon_\mathrm{m}\ln 10/N_\mathrm{A}$, and find the absorption cross-section of one molecule in square metres. (b) What concentration gives the absorbance 1 in a cell \qty{10}{mm} long? How many molecules of dye are there per cubic metre, and what share is that of the molecules of the water? (c) Compare $\sigma$ with the cross-section of a molecule of water for red light, $\qty{1.9e-29}{m^2}$ (@sec:lim-absorption), and with the size of the dye molecule, about $1\ \mathrm{nm^2}$.
:::

::: exercise exr:lim-diver {level=2 kind=data}
Pope and Fry give the absorption coefficient of pure water as \qty{0.0092}{m^{-1}} at \qty{450}{nm}, \qty{0.0565}{m^{-1}} at \qty{550}{nm} and \qty{0.340}{m^{-1}} at \qty{650}{nm} [@pope1997]. Sunlight falls straight down into clear water. (a) What share of each colour reaches a diver \qty{10}{m} down? Leave out scattering and the reflection at the surface. (b) A red fish swims beside the diver. Why does it look dark grey? (c) The diver holds a white lamp \qty{1}{m} from the fish. What share of the red light of the lamp comes back to the diver's eyes, beside the lamp?
:::

## Group index

::: exercise exr:lim-group-cauchy {level=1 kind=computation}
(a) Show that @eq:lim-cauchy gives the group index $n_\mathrm{g} = A + 3B_\mathrm{c}/\lambda^2$. (b) The fit through the F and C lines of N-BK7 has $A = 1.50453$ and $B_\mathrm{c} = 0.00422\ \mu\mathrm{m}^2$ (@sec:lim-dispersion). Find $n$ and $n_\mathrm{g}$ at \qty{550}{nm}, and compare with the values of the Sellmeier formula, $1.51852$ and $1.54620$. (c) How much longer than a crest does a pulse need to cross a block of N-BK7 \qty{100}{mm} long?
:::

::: exercise exr:lim-plasma-group {level=2 kind=derivation}
Take a plasma with no damping, $n^2 = 1 - \omega_\mathrm{p}^2/\omega^2$, above its plasma frequency. (a) Use $n_\mathrm{g} = n + \omega\,\mathrm{d}n/\mathrm{d}\omega$ from @der:lim-group-index to show that $n_\mathrm{g} = 1/n$. (b) Show that the phase velocity and the group velocity obey $v_\mathrm{p}v_\mathrm{g} = c^2$. Which one is faster than light, and which one slower? (c) Find $n$, $n_\mathrm{g}$, $v_\mathrm{p}$ and $v_\mathrm{g}$ for $\omega = 2\omega_\mathrm{p}$.
:::

::: exercise exr:lim-short-pulse {level=3 kind=derivation}
A pulse of the duration $\Delta t$ cannot have a narrow band. For a pulse with a Gaussian shape and no chirp, the band is $\Delta\nu = 0.441/\Delta t$, both measured as full widths at half height. (a) Show that the band in wavelength is $\Delta\lambda = 0.441\lambda^2/(c\,\Delta t)$, and find it for $\Delta t = \qty{1}{ps}$, \qty{10}{ps} and \qty{100}{ps} at \qty{1550}{nm}. (b) After the length $L$ of a fibre with the dispersion parameter $D$, the duration is about $\sqrt{\Delta t^2 + (DL\,\Delta\lambda)^2}$. Show that it is least for $\Delta t^2 = 0.441\,DL\lambda^2/c$, and that the pulse then comes out $\sqrt{2}$ times as long. (c) Find this best $\Delta t$ for $D = \qty{17}{ps/(nm.km)}$ and $L = \qty{100}{km}$. Why does a shorter pulse come out longer?
:::

## Metals and plasmas

::: exercise exr:lim-silver-film {level=1 kind=computation}
Silver has one free electron per atom, $N_\mathrm{e} = \qty{5.86e28}{m^{-3}}$ [@ashcroft1976]. A film of silver on glass makes a mirror that lets a little light through (@fig:lim-exr-film). (a) Find $\omega_\mathrm{p}$, $\hbar\omega_\mathrm{p}$ and $\lambda_\mathrm{p}$ in the free model. (b) Find $\kappa$ at \qty{550}{nm}, and the depth in which the irradiance falls to $1/\mathrm{e}$. (c) How thick must the film be for it to pass \qty{1}{\%} of the light that enters it? Real silver becomes clear near \qty{320}{nm}. Why does the free model put the edge too far into the ultraviolet?

::: figure fig:lim-exr-film {fig=e3-13-exr-film width=0.7}
A thin film of silver on a plate of glass. Most of the light that falls on the film is reflected. The light that enters the film dies within a few tens of nanometres, and a thin film lets a little of it through.
:::
:::

::: exercise exr:lim-slant-radio {level=2 kind=derivation}
A radio wave leaves the ground at the angle $\theta_0$ from the vertical and climbs into a flat layer of the ionosphere (@fig:lim-exr-slant). Below the layer $n = 1$. In the layer $n$ falls with the height, as @eq:lim-free gives. (a) Snell's law holds at each height, $\sin\theta_0 = n\sin\theta$. Show that the wave turns back where $n = \sin\theta_0$. (b) Show that the layer returns waves up to the frequency $f = f_\mathrm{p,max}/\cos\theta_0$, where $f_\mathrm{p,max}$ is the largest plasma frequency of the layer. (c) For $f_\mathrm{p,max} = \qty{9.0}{MHz}$, find this frequency for $\theta_0 = 60^\circ$ and $75^\circ$. Treat the layer as a mirror at the height \qty{300}{km} over a flat ground, and find how far away the waves come down.

::: figure fig:lim-exr-slant {fig=e3-13-exr-slant width=0.8}
A radio wave sent at a slant into a layer of the ionosphere, not to scale. The index falls with the height inside the layer, so the ray bends away from the vertical, turns at its highest point and comes back down far from the sender.
:::
:::

::: exercise exr:lim-gps-tec {level=2 kind=data}
A receiver hears a satellite of navigation at \qty{1575.42}{MHz} and at \qty{1227.60}{MHz} (@fig:lim-exr-gps). The signal of the lower frequency seems to come from \qty{3.0}{m} further away than the signal of the higher one. Use @eq:lim-tec. (a) Find the TEC along the path. (b) Find the extra path of each signal. (c) A combination of the two measured paths removes the ionosphere. Find the factors $a$ and $b$, with $a + b = 1$, for which $aL_1 + bL_2$ does not depend on the TEC.

::: figure fig:lim-exr-gps {fig=e3-13-exr-gps width=0.8}
A satellite of navigation sends two signals to a receiver on the ground, not to scale. Both cross the ionosphere along the same path. The group delay grows as $1/f^2$, so the signal of the lower frequency arrives later.
:::
:::

::: exercise exr:lim-ito {level=3 kind=context}
Many windows and touch screens carry a thin film of indium tin oxide, a conductor that is clear (@fig:lim-exr-low-e). Take a film with $N_\mathrm{e} = 1.0 \times 10^{27}$ free electrons per cubic metre. In this material each electron moves as if it had the mass $0.35\,m_\mathrm{e}$, and the bound electrons give a background $\varepsilon_\infty = 3.8$, so that $n^2 = \varepsilon_\infty - \omega_\mathrm{p}^2/\omega^2$, with $m_\mathrm{e}$ replaced by $0.35\,m_\mathrm{e}$ in $\omega_\mathrm{p}$. Leave out the damping. (a) Find the vacuum wavelength above which the film reflects all the light. (b) Find $n$ and the reflectance at normal incidence at \qty{550}{nm}. (c) Why does such a film keep a room warm in winter? A warm room radiates mostly near \qty{10}{\mu m}.

::: figure fig:lim-exr-low-e {fig=e3-13-exr-low-e width=0.8}
A window with a thin film of a clear conductor on its inner face, not to scale. Visible light passes the film. The infrared radiation of the warm room is reflected back into it.
:::
:::

## Scattering

::: exercise exr:lim-sunset-light {level=1 kind=computation}
Take the optical depth of clean air straight up as $\tau = 0.097\,(\qty{550}{nm}/\lambda)^4$ (@sec:lim-scattering). (a) Find $\tau$ at \qty{450}{nm} and at \qty{700}{nm}. (b) What share of the sunlight of each colour reaches the ground with the Sun overhead, $m = 1$, and with the Sun on the horizon, $m = 38$? (c) By what factor does the ratio of blue to red in the direct sunlight change from noon to sunset?
:::

::: exercise exr:lim-fibre-rayleigh {level=1 kind=estimation}
The best fibres of fused silica lose 0.14 dB per kilometre at \qty{1550}{nm} [@tamura2018]. Suppose that all of this loss comes from scattering by the frozen variations of density in the glass. (a) What loss does the $1/\lambda^4$ law then give at \qty{1310}{nm} and at \qty{850}{nm}? (b) Over what length does the power fall to \qty{1}{\%} at each of the three wavelengths? (c) Why do long links not use still longer wavelengths?
:::

::: exercise exr:lim-resonance-cross-section {level=3 kind=derivation}
An electron that swings radiates, so it loses energy even without collisions. (a) Show from the Larmor formula that a free swing of the frequency $\omega_0$ loses its energy at the rate $\gamma_\mathrm{rad} = 2r_\mathrm{e}\omega_0^2/(3c)$. (b) Put $\gamma = \gamma_\mathrm{rad}$ into @eq:lim-scatter and show that at the resonance $\sigma_\mathrm{s} = 3\lambda_0^2/(2\pi)$, which does not depend on the charge or the mass of the electron. (c) Find $\gamma_\mathrm{rad}$ and $\sigma_\mathrm{s}$ for the yellow line of sodium at \qty{589}{nm}. The measured rate of decay of its upper level is $6.16 \times 10^7\ \mathrm{s^{-1}}$ [@kramida2026]. Compare $\sigma_\mathrm{s}$ with $\sigma_\mathrm{T}$ and with the size of the atom.
:::

## The prism lab

::: exercise exr:lim-lab-apex {level=2 kind=data}
In the sample record of @tbl:lim-lab-record, the true apex angle of the prism was $60.20^\circ$, but the photo from above gave $60.3^\circ$. (a) Find the indices of the violet and the green lines again from their $\delta_\mathrm{m}$, with $A = 60.20^\circ$. (b) Correct the references for the temperature of \qty{22}{°C}, and compare. (c) By how much does the change of $A$ move the index and the difference $n(404.66) - n(578.0)$? Which one does the apex angle limit?
:::
