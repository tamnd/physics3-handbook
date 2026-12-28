---
title: Spectra from fringes
---

@sec:coh-temporal went from a spectrum to its fringes. Can we go back, and read the spectrum of a source from the fringes that it makes? Michelson did this in 1891 with his eye as the detector [@michelson1892]. Today every chemistry laboratory does it with an infrared spectrometer. This section shows how the fringes hold the spectrum, and how to get it out.

## The fringes as a transform

In spectroscopy the colour is often given as the wavenumber $\sigma = 1/\lambda$, the number of waves in a unit of length. The path difference $x = c\tau$ of a Michelson then plays the part of the delay. A colour of wavenumber $\sigma$ makes the fringes $1 + \cos(2\pi\sigma x)$, one fringe for each $1/\sigma$ of path. For a spectrum $s(\sigma)$ of area 1, @eq:coh-many-colours becomes
$$ I(x) = 2I_1\int_0^\infty s(\sigma)\left[1 + \cos(2\pi\sigma x)\right]\mathrm{d}\sigma . $$ {#eq:coh-interferogram}
The record of $I$ against $x$ is the interferogram. Its part that changes with $x$ is $2I_1$ times the cosine transform of the spectrum (F4).

The transform has an inverse, so the interferogram fixes the spectrum. Take away the mean $2I_1$ and call the rest $F(x)$. Then
$$ s(\sigma) = \frac{2}{I_1}\int_0^\infty F(x)\cos(2\pi\sigma x)\,\mathrm{d}x . $$ {#eq:coh-inverse}
This is **Fourier transform spectroscopy**: record the fringes against the path difference, and compute the spectrum. In the language of @sec:coh-temporal, the degree of coherence $\gamma$ and the spectrum $s$ are a pair of Fourier transforms. This result is the Wiener-Khinchin theorem.

## The beats of the sodium doublet

The yellow light of a sodium lamp is two lines, at \qty{588.995}{nm} and \qty{589.592}{nm} [@kramida2026]. Each line makes its own fringes, and the two sets slowly fall out of step. With two equal lines of wavenumbers $\sigma_1$ and $\sigma_2$, @eq:coh-interferogram gives
$$ I(x) = 2I_1\left[1 + \cos(\pi\Delta\sigma\,x)\cos(2\pi\bar\sigma x)\right] , $$ {#eq:coh-doublet}
with the mean $\bar\sigma = (\sigma_1 + \sigma_2)/2$ and the spacing $\Delta\sigma = \sigma_1 - \sigma_2$ (@exr:coh-doublet-sum). The fast cosine makes the fringes. The slow one is the envelope, so the visibility is $\mathcal{V} = \lvert\cos(\pi\Delta\sigma\,x)\rvert$. The fringes fade, vanish, and come back, as beats of two notes do in time (@fig:coh-doublet).

::: figure fig:coh-doublet {fig=e3-08-doublet width=1}
The fringes of the sodium doublet in a Michelson, computed from the two wavelengths for two equal lines. (a) The irradiance against the path difference over \qty{1.5}{mm}. The fringes are too close to draw one by one, so the shading shows their envelope $1 \pm \lvert\cos(\pi\Delta\sigma\,x)\rvert$. (b) The fringes near the first zero at \qty{0.291}{mm}, drawn one by one.
:::

::: example ex:coh-sodium-beats (The period of the sodium beats)
Find the path difference at which the fringes of the sodium doublet first vanish. Find also the move of the mirror between two zeros, and the number of fringes in one beat.

*Estimate.* The lines are \qty{0.6}{nm} apart at \qty{589}{nm}, a part in 1000, so a beat holds about 1000 fringes, some \qty{0.6}{mm} of path.

*Solution.* The wavenumbers are $\sigma_1 = 1/\qty{588.995}{nm} = \qty{16978.07}{cm^{-1}}$ and $\sigma_2 = 1/\qty{589.592}{nm} = \qty{16960.88}{cm^{-1}}$. So $\Delta\sigma = \qty{17.19}{cm^{-1}}$. The visibility $\lvert\cos(\pi\Delta\sigma\,x)\rvert$ first vanishes at $x = 1/(2\Delta\sigma) = \qty{0.0291}{cm} = \qty{0.291}{mm}$. The zeros repeat every $1/\Delta\sigma = \qty{0.582}{mm}$ of path, and the mirror moves half of this, \qty{0.291}{mm}, between two zeros. One beat holds $\bar\sigma/\Delta\sigma = 16969.5/17.19 = 987$ fringes.

*Check.* The number of fringes is $\bar\lambda/\Delta\lambda = 589.29/0.597 = 987$, as the estimate said.
:::

So a hand on the screw of a Michelson and a sodium lamp measure the spacing of the doublet to a part in a thousand. Michelson went further. He judged by eye the visibility of the fringes of many lines against the path difference. From these curves he inferred the shapes of the lines [@michelson1892]. Several lines turned out to be doublets or groups too close for any prism of the time. The red line of cadmium gave a smooth curve with no zeros, close to that of one simple line. Michelson later chose it as his standard of length.

## The infrared spectrometer

Michelson could see only the visibility, the size of the envelope. A detector and a computer record the whole interferogram, and @eq:coh-inverse then gives the spectrum. This is how a modern infrared spectrometer works, often called an FTIR, for Fourier transform infrared (@fig:coh-ftir).

::: figure fig:coh-ftir {fig=e3-08-ftir width=1}
The layout of a Fourier transform infrared spectrometer. Light from a hot source passes a Michelson interferometer with one moving mirror, then the sample, and reaches a detector. A small laser shares the interferometer, and its fringes mark the position of the mirror. A computer turns the interferogram into a spectrum.
:::

A spectrometer of this kind needs three things.

- **A long scan.** The scan stops at a largest path difference $x_\mathrm{max}$. Two lines a distance $\Delta\sigma$ apart then show their first beat only if $x_\mathrm{max}$ reaches about $1/\Delta\sigma$. So the instrument resolves lines down to $\Delta\sigma \approx 1/x_\mathrm{max}$.
- **Fine steps.** The record must have at least two samples in each fringe of the shortest wavelength. The fringes of a helium-neon laser at \qty{632.8}{nm} give a sample at each \qty{0.633}{\micro m} of path. This serves for infrared light down to a wavelength of \qty{1.27}{\micro m}.
- **A steady source.** The interferogram holds all wavelengths at once. So a change of the source during the scan puts false features into the whole spectrum.

In return the detector sees every wavelength during the whole scan, and the light passes a wide round opening, not a narrow slit. So an FTIR collects more light than a grating instrument of the same resolution, and its spectra have less noise for the same time. @fig:coh-interferogram shows the process for a simulated spectrum of two bands.

::: figure fig:coh-interferogram {fig=e3-08-interferogram width=1}
A simulated example of Fourier transform spectroscopy, not measured data. (a) An interferogram from a spectrum of two bands, with noise: a strong burst at equal paths and small wiggles on both sides. (b) The spectrum computed from it with @eq:coh-inverse, as a line, against the spectrum that made it, as a shaded area. A shorter scan gives broader bands.
:::

::: example ex:coh-ftir-scan (How far the mirror moves)
An FTIR must resolve lines \qty{0.50}{cm^{-1}} apart, from \qty{400}{cm^{-1}} to \qty{4000}{cm^{-1}}. Find the largest path difference, the move of the mirror, and the number of samples of the laser fringes.

*Estimate.* A resolution of half a wave per centimetre needs about \qty{2}{cm} of path.

*Solution.* The path difference must reach $x_\mathrm{max} = 1/\Delta\sigma = 1/\qty{0.50}{cm^{-1}} = \qty{2.0}{cm}$. The path difference is twice the move of the mirror, so the mirror moves \qty{1.0}{cm}. The shortest wavelength is $1/\qty{4000}{cm^{-1}} = \qty{2.5}{\micro m}$, and samples each \qty{0.633}{\micro m} put about four in each of its fringes. The scan holds $\qty{2.0e-2}{m}/\qty{0.633e-6}{m} = 3.2 \times 10^{4}$ samples.

*Check.* The spectrum from 0 to the largest wavenumber that the samples can hold, $1/(2 \times \qty{0.633}{\micro m}) = \qty{7900}{cm^{-1}}$, has $7900/0.50 \approx 1.6 \times 10^{4}$ points of width $\Delta\sigma$. This is half the number of samples, as a cosine transform of real samples gives.
:::

::: check chk:coh-fourier
1. A source has two equal lines \qty{0.10}{nm} apart at \qty{500}{nm}. At what path difference do its fringes first vanish?
2. The fringes of a lamp keep the same visibility out to a path difference of \qty{5}{cm}, then fade. What does this say about its spectrum?
3. An FTIR scans to a path difference of \qty{0.25}{cm}. What is the smallest spacing of lines that it resolves?
4. Why does an FTIR need samples at least twice in each fringe of the shortest wavelength?
:::
