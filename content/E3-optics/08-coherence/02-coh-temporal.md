---
title: Temporal coherence
---

A white LED gives fringes over about a micrometre of path, and a laser pointer over a millimetre. What sets these lengths? @sec:coh-wave-trains found the fade of the fringes for one model of the light. This section finds it for any light, from the spread of colours in the light. This property of light is its **temporal coherence**, the way the field keeps step with itself over time. The section defines the coherence time and length exactly, and it measures the keeping of step with a number, the degree of coherence.

## The degree of coherence

Send light into a Michelson interferometer, and let one arm delay its beam by the time $\tau$. For a source of one mean frequency $\nu_0$, the irradiance at the centre always takes the form
$$ I = I_1 + I_2 + 2\sqrt{I_1 I_2}\,\lvert\gamma(\tau)\rvert\cos(2\pi\nu_0\tau + \alpha) . $$ {#eq:coh-partial}
The angle $\alpha$ changes slowly with $\tau$, and for the light in this section it is 0. The number $\lvert\gamma(\tau)\rvert$ lies between 0 and 1. It is the **degree of coherence** of the light for the delay $\tau$. It measures how well the field keeps step with itself over that time.

When $\lvert\gamma\rvert = 1$ the light is fully coherent, and @eq:coh-partial is the two-beam sum of Chapter 7 (@eq:ifr-two-beam). When $\lvert\gamma\rvert = 0$ the irradiances add. Between the two the light is partly coherent, and the fringes are weaker. The largest and smallest irradiances give the visibility
$$ \mathcal{V} = \frac{2\sqrt{I_1 I_2}}{I_1 + I_2}\,\lvert\gamma(\tau)\rvert . $$ {#eq:coh-visibility}
A Michelson with a beam splitter of half the power has $I_1 = I_2$, so the visibility of its fringes is $\lvert\gamma(\tau)\rvert$. For the model with random jumps, @eq:coh-model-fringes gives $\lvert\gamma(\tau)\rvert = e^{-\lvert\tau\rvert/\tau_0}$.

## Fringes of many colours

Real light holds a band of frequencies. Let $s(\nu)\,\mathrm{d}\nu$ be the part of the power of the light between $\nu$ and $\nu + \mathrm{d}\nu$, so that the spectrum $s(\nu)$ has the area 1. The light of two different frequencies makes beats that change in less than a microsecond, so their mean interference term is 0. Each colour then makes its own fringes, and the irradiances of the colours add. Two equal beams of a total irradiance $2I_1$ give
$$ I(\tau) = 2I_1\int_0^\infty s(\nu)\left[1 + \cos(2\pi\nu\tau)\right]\mathrm{d}\nu . $$ {#eq:coh-many-colours}
At $\tau = 0$ every colour has a bright fringe, so $I = 4I_1$. As $\tau$ grows the fringes of different colours fall out of step, and the sum goes to the mean $2I_1$.

::: derivation der:coh-flat (The degree of coherence of a flat spectrum)
Let $s(\nu) = 1/\Delta\nu$ from $\nu_0 - \Delta\nu/2$ to $\nu_0 + \Delta\nu/2$, and 0 outside. The integral of the cosine in @eq:coh-many-colours is
$$ \frac{1}{\Delta\nu}\int_{\nu_0 - \Delta\nu/2}^{\nu_0 + \Delta\nu/2}\cos(2\pi\nu\tau)\,\mathrm{d}\nu = \frac{\sin(\pi\Delta\nu\,\tau)}{\pi\Delta\nu\,\tau}\cos(2\pi\nu_0\tau) , $$
by the rule $\sin A - \sin B = 2\cos\frac{A + B}{2}\sin\frac{A - B}{2}$. Compare this with @eq:coh-partial:
$$ \lvert\gamma(\tau)\rvert = \left\lvert\frac{\sin(\pi\Delta\nu\,\tau)}{\pi\Delta\nu\,\tau}\right\rvert . $$ {#eq:coh-flat}
The fringes vanish first at $\tau = 1/\Delta\nu$, where the colours at the two ends of the band are one full fringe apart.
:::

The same steps work for any narrow spectrum. The fringes have the mean frequency $\nu_0$, and the spread of the colours shapes the envelope $\lvert\gamma(\tau)\rvert$. @fig:coh-spectrum-visibility draws three spectra of the same width and their envelopes. A wider spectrum gives a narrower envelope, with the product of the two widths near 1. This is the rule of F4 that a short signal holds a wide band of frequencies. @sec:coh-fourier-spectroscopy shows that $\gamma(\tau)$ is the Fourier transform of $s(\nu)$.

::: figure fig:coh-spectrum-visibility {fig=e3-08-spectrum-visibility width=1 interactive=coh-spectrum}
Three spectra of the same width $\Delta\nu$ at half height, and the degree of coherence that each gives. (a) A flat spectrum, a Gaussian and a Lorentzian, against the frequency. (b) Their envelopes $\lvert\gamma(\tau)\rvert$ against the delay, in units of $1/\Delta\nu$. The flat spectrum gives zeros and small side lobes, the Gaussian a smooth fall, and the Lorentzian an exponential with a long tail.
:::

## The coherence time

The fade of the fringes needs one number. Define the **coherence time** of any light as
$$ \tau_\mathrm{c} = \int_{-\infty}^{\infty}\lvert\gamma(\tau)\rvert^{2}\,\mathrm{d}\tau , $$ {#eq:coh-tau-c}
and the **coherence length** as $\ell_\mathrm{c} = c\tau_\mathrm{c}$. For the model with random jumps the integral of $e^{-2\lvert\tau\rvert/\tau_0}$ is $\tau_0$, the mean length of a train, as @sec:coh-wave-trains said. For the flat spectrum of @eq:coh-flat the integral is exactly $1/\Delta\nu$ (@exr:coh-flat-tau). @tbl:coh-tau-c gives the result for three shapes.

::: table tbl:coh-tau-c
The coherence time for three shapes of spectrum, with the width $\Delta\nu$ at half height.

| Spectrum | $\lvert\gamma(\tau)\rvert$ | $\tau_\mathrm{c}$ |
| --- | --- | --- |
| Flat | $\lvert\sin(\pi\Delta\nu\,\tau)/(\pi\Delta\nu\,\tau)\rvert$ | $1/\Delta\nu$ |
| Gaussian | $\exp\!\left[-(\pi\Delta\nu\,\tau)^2/(4\ln 2)\right]$ | $0.664/\Delta\nu$ |
| Lorentzian | $\exp(-\pi\Delta\nu\,\lvert\tau\rvert)$ | $0.318/\Delta\nu$ |
:::

So $\tau_\mathrm{c}$ is near $1/\Delta\nu$ for any spectrum with one peak, and the shape changes only the factor. Widths are often given as wavelengths. From $\nu = c/\lambda$, a small spread $\Delta\lambda$ gives $\Delta\nu = c\,\Delta\lambda/\lambda^2$. A flat spectrum then gives exactly
$$ \ell_\mathrm{c} = \frac{c}{\Delta\nu} = \frac{\lambda^2}{\Delta\lambda} . $$ {#eq:coh-length}
This is the rule of Chapter 7 (@eq:ifr-coherence-length), now exact for a flat band and within a factor 3 for the other shapes.

::: example ex:coh-red-led (A red LED)
A red LED has its peak at \qty{630}{nm}, and its spectrum is \qty{20}{nm} wide at half height. Find its coherence time and length, and the number of fringes that a Michelson shows.

*Estimate.* The ratio $\lambda/\Delta\lambda$ is about 30, so the light keeps step for about 30 wavelengths, some \qty{20}{\micro m}.

*Solution.* @eq:coh-length gives $\ell_\mathrm{c} = (\qty{630}{nm})^2/\qty{20}{nm} = \qty{19.8}{\micro m}$. The coherence time is $\tau_\mathrm{c} = \ell_\mathrm{c}/c = \qty{19.8e-6}{m}/\qty{2.998e8}{m/s} = \qty{66}{fs}$. The fringes fill path differences from $-\ell_\mathrm{c}$ to $+\ell_\mathrm{c}$, about $2 \times 19.8/0.63 \approx 63$ fringes. The path difference is twice the move of the mirror, so the mirror moves about \qty{20}{\micro m} across them.

*Check.* The ratio $\ell_\mathrm{c}/\lambda = \lambda/\Delta\lambda = 31.5$, as the estimate said.
:::

## Lamps, LEDs, lasers and the Sun

@tbl:coh-sources and @fig:coh-lengths compare common sources. The coherence lengths run from a micrometre to hundreds of metres. A source with a narrow line is not always bright, and a bright source is not always coherent.

::: table tbl:coh-sources
The width of the spectrum and the coherence length of common sources, rounded. Most rows use $\ell_\mathrm{c} = c/\Delta\nu$. The sodium line has the shape of a Lorentzian, so its row uses $\ell_\mathrm{c} = 0.318\,c/\Delta\nu$ from @tbl:coh-tau-c, as in @ex:coh-sodium-trains. The widths are typical values, and a given lamp or laser can differ by a factor of a few.

| Source | Wavelength | Width | Coherence length |
| --- | --- | --- | --- |
| Sunlight, filament lamp | 400 to \qty{700}{nm} | \qty{300}{nm} | \qty{1}{\micro m} |
| White LED | 450 to \qty{700}{nm} | \qty{200}{nm} | \qty{2}{\micro m} |
| Red LED | \qty{630}{nm} | \qty{20}{nm} | \qty{20}{\micro m} |
| Green filter on white light | \qty{530}{nm} | \qty{10}{nm} | \qty{28}{\micro m} |
| Laser pointer | \qty{650}{nm} | \qty{0.5}{nm} | \qty{0.8}{mm} |
| Sodium lamp, one line | \qty{589}{nm} | \qty{1.6}{GHz} | \qty{6}{cm} |
| Helium-neon laser, one mode | \qty{633}{nm} | \qty{1}{MHz} | \qty{300}{m} |
:::

::: figure fig:coh-lengths {fig=e3-08-coherence-lengths width=1}
The coherence lengths of @tbl:coh-sources on a scale of powers of ten, from a micrometre to a kilometre. Each step of the scale is a factor 10. The width of the spectrum of each source in frequency is marked on a second scale above, since $\ell_\mathrm{c}$ is near $c/\Delta\nu$.
:::

A laser pointer is a diode laser, and it often runs on several frequencies at once, so its coherence length is about a millimetre. A helium-neon laser that runs on one mode keeps step for hundreds of metres. Even such a laser loses step over a long enough path, so no light is coherent at every distance.

This also answers the question of @fig:coh-predict. The green filter cuts the spread from about \qty{200}{nm} to \qty{10}{nm}. The coherence length grows to $530^2/10 \approx \qty{28}{\micro m}$, so the fringes last over a move of the mirror of about \qty{14}{\micro m} on each side of equal paths. The filter makes the light dimmer, and it makes the fringes last about fourteen times longer.

## The white-light fringe

Light with a wide spectrum gives a short envelope, and so it marks equal paths to within a fraction of a micrometre. At equal paths every colour has a bright fringe, so the centre fringe is white. On each side the colours fall out of step at different places, so a few coloured fringes follow and then a flat grey (@fig:coh-white-fringe). This **white-light fringe** shows the place of exactly equal paths. A laser cannot find this place, since its fringes all look the same.

::: figure fig:coh-white-fringe {fig=e3-08-white-fringe width=1}
The white-light fringe. (a) The fringes of three colours, blue, green and red, against the path difference: they agree only at 0. (b) The sum over the whole visible band, drawn as the colour that the eye sees: a white centre, a few coloured fringes, then grey.
:::

Michelson and Morley used the white-light fringe to set their arms equal (@sec:ifr-michelson-morley). The interferometers that measure the shape of a surface to a nanometre use it in the same way. The fringe is sharp because the light is incoherent over long paths.

::: check chk:coh-temporal
1. Light of \qty{500}{nm} has a flat spectrum \qty{5}{nm} wide. Find its coherence length and the delay at which its fringes first vanish.
2. Two equal beams have $\lvert\gamma\rvert = 0.40$. Find the visibility of their fringes. What is it if $I_2 = I_1/4$?
3. A single-mode laser has a line \qty{50}{kHz} wide. Find its coherence length.
4. Why is the centre of the white-light fringe white, and why is it a better marker of equal paths than a laser fringe?
:::
