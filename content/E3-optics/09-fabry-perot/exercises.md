---
title: Exercises
---

## Many beams

::: exercise exr:fpi-width-exact {level=1 kind=computation}
Two mirrors that absorb nothing reflect 80 percent each. (a) Find the coefficient of finesse $F$ and the least transmission. (b) Find the full width $\varepsilon$ of a peak from @eq:fpi-width. (c) The half height lies where $F\sin^2(\delta/2) = 1$. Solve this exactly for the full width, and compare.
:::

::: exercise exr:fpi-reflected-sum {level=2 kind=derivation}
Two equal mirrors without loss face each other. Light from outside meets the first mirror with the field reflection $r$ and the transmission $t$. From inside, the mirrors have the reflection $r'$ and the transmission $t'$, with $r' = -r$ and $tt' = 1 - r^2$ (@exr:frs-stokes). Write $R = r^2$. (a) The first reflected beam is $rE_0$. Show that the beams that come back out after $1, 2, 3, \ldots$ round trips are $tt'r'e^{i\delta}E_0$, $tt'r'^3e^{2i\delta}E_0$, and so on. (b) Add them, and show that the reflected field is $E_\mathrm{r} = rE_0(1 - e^{i\delta})/(1 - Re^{i\delta})$. (c) Show that the reflected part of the light is $F\sin^2(\delta/2)/[1 + F\sin^2(\delta/2)]$. (d) Show that the reflected and the transmitted parts add to 1 for every $\delta$.
:::

::: exercise exr:fpi-silver {level=2 kind=computation}
Two etalons have mirrors of silver. In the first, each mirror has $R = 0.94$, $T = 0.03$ and $A = 0.03$. In the second, a thinner film gives $R = 0.90$, $T = 0.07$ and $A = 0.03$. (a) Find the transmission at a peak for each. (b) Find the finesse of each, from @eq:fpi-finesse. (c) Which etalon would you use to measure a faint line, and which to split two close lines?
:::

::: exercise exr:fpi-inside {level=3 kind=context}
A laser beam of \qty{1.0}{mW} falls along the normal on two mirrors without loss, with $R = 0.99$, tuned to a peak. (a) The forward wave right inside the first mirror is the sum of all the beams that move forward there. Show that its field is $\sqrt{T}E_0/(1 - Re^{i\delta})$ for an air gap. (b) Find the power that this forward wave carries at the peak. (c) No light is reflected at the peak, and all of it leaves through the second mirror. Explain how the power inside can exceed the power that comes in. (d) Explain why the light inside needs a time to build up after the laser is switched on.
:::

## The Fabry-Pérot interferometer

::: exercise exr:fpi-scanning {level=1 kind=computation}
A scanning Fabry-Pérot interferometer for a laser of \qty{633}{nm} has two mirrors \qty{50.0}{mm} apart in air, and a finesse of 200. (a) Find the free spectral range. (b) Find the width of a peak in frequency. (c) One mirror sits on a piezo stack that moves it along the axis. Find how far it must move to sweep one peak to the place of the next.
:::

::: exercise exr:fpi-sodium-gap {level=2 kind=computation}
An etalon in air with mirrors of $R = 0.90$ is to show the two yellow lines of sodium, at 589.0 and \qty{589.6}{nm}, which are \qty{0.597}{nm} apart. (a) Find the largest gap for which the two lines lie within one free spectral range. (b) Take a gap of \qty{0.20}{mm}. Find the free spectral range in wavelength and the smallest $\delta\lambda$ that the etalon resolves. (c) Find the resolving power $m\mathcal{F}$ at this gap, and compare it with the resolving power that the doublet needs.
:::

::: exercise exr:fpi-rings-fit {level=2 kind=computation}
Light of a helium-neon laser at \qty{632.8}{nm}, spread by a diffuser, crosses an etalon in air. A lens of focal length \qty{150}{mm} forms rings on a screen. The first four rings have the radii 1.38, 2.58, 3.37 and \qty{4.02}{mm}. (a) Find $r_p^2$ for each ring, and the mean step from one ring to the next. (b) Use @eq:fpi-rings to find the gap $d$. (c) Find the excess $q$ of the order at the centre. (d) The gap grows by a quarter of a wavelength. Explain what happens to the rings.
:::

::: exercise exr:fpi-thermal {level=3 kind=context}
A solid etalon of fused silica, \qty{1.00}{mm} thick with $n = 1.45$, filters light near \qty{1550}{nm}. When it warms, its index grows by $\qty{1.0e-5}{}$ per kelvin, and its thickness by $0.55 \times 10^{-6}$ of itself per kelvin. (a) Find the free spectral range. (b) Find the fractional change of the optical thickness $nd$ for each kelvin. (c) Find the shift of a peak in frequency for each kelvin, and its direction. (d) Find the change of temperature that moves the peaks by one free spectral range. Explain why such etalons are held at a fixed temperature, and how a heater can also tune them.
:::

## Filters and mirrors

::: exercise exr:fpi-pairs-needed {level=1 kind=computation}
A laser mirror must reflect at least 99.9 percent at \qty{1064}{nm}. It is a quarter-wave stack of titanium dioxide and silica on glass, with the indices of @ex:fpi-ten-pairs. (a) Use $1 - R \approx 4/Y_N$ to find the least number of pairs. (b) Check your answer with @eq:fpi-stack for that number and for one pair less. (c) Find the thickness of each film for this wavelength.
:::

::: exercise exr:fpi-quarter-rule {level=2 kind=derivation}
Use the rule $y_\text{front} = n^2/y_\text{back}$ of @eq:fpi-quarter-rule. (a) Show that one quarter-wave film of index $n_\mathrm{c}$ on glass of index $n_\mathrm{g}$ reflects as @eq:ifr-coating-r says. (b) Show that a film half a wave thick, two quarter-waves of one index, leaves $y$ unchanged. Explain why such a film has no effect at $\lambda_0$. (c) Find the reflectance of one quarter-wave film of titanium dioxide, $n = 2.35$, on glass with $n = 1.52$. Such a film makes a simple beam splitter.
:::

::: exercise exr:fpi-filter-tilt {level=2 kind=computation}
The interference filter of @fig:fpi-filter passes \qty{532}{nm} along the normal, with a peak \qty{0.74}{nm} wide. Inside the filter the light behaves as in one material with the index $n_\mathrm{eff} = 1.67$. (a) The condition for a peak is $2n_\mathrm{eff}d\cos\theta' = m\lambda$, with the angle $\theta'$ inside. Use Snell's law to show that the peak lies at $\lambda(\theta) = \lambda_0\sqrt{1 - \sin^2\theta/n_\mathrm{eff}^2}$ for the angle $\theta$ in air. (b) Find the peak at $10^\circ$. (c) Find the tilt that moves the peak by one width. (d) A lens brings the light onto the filter in a cone of half angle $8^\circ$. Explain why the filter then passes a wider band.
:::

::: exercise exr:fpi-beetle-angle {level=3 kind=context}
Take the model beetle of @fig:fpi-beetle: ten pairs of layers with the indices 1.7 and 1.5 on 1.56, made for \qty{530}{nm}. (a) Find the thickness of each layer and of the whole stack. (b) Check the peak reflectance 0.81 with @eq:fpi-stack, and find it for twenty pairs. (c) Treat the stack as one material with the mean index 1.6, and use the formula of @exr:fpi-filter-tilt (a). Find the peak at $45^\circ$ and at $70^\circ$. (d) The same beetle seen in the sunlight looks green from above and blue from the side. Explain why a painted model of the beetle would not do this.
:::
