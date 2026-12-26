---
title: Exercises
---

## Wave trains

::: exercise exr:coh-trains-count {level=1 kind=computation}
(a) An atom of mercury sends out green light of \qty{546.1}{nm} for \qty{10}{ns}. Find the length of its wave train and the number of swings of the field in it. (b) In a lamp at high pressure, collisions cut the trains to \qty{1.0}{ps}. Find the length of a train and the number of swings again.
:::

::: exercise exr:coh-mean-cos-proof {level=2 kind=derivation}
(a) Show that $\langle\cos(a + \phi)\rangle = 0$ for any fixed angle $a$, when $\phi$ takes every value from 0 to $2\pi$ with equal chance. (b) Two sources have the independent phases $\phi_1$ and $\phi_2$, each equally likely to take any value from 0 to $2\pi$. Show that $\langle\cos(\phi_1 - \phi_2)\rangle = 0$. (c) Suppose instead that the phase difference of two sources wanders only from $-\pi/2$ to $\pi/2$, with equal chance. Find $\langle\cos\delta\rangle$, and the visibility of the fringes of two equal beams.
:::

::: exercise exr:coh-jump-chance {level=2 kind=derivation}
In the model with random jumps, a jump falls in any short time $\mathrm{d}t$ with the chance $\mathrm{d}t/\tau_0$, independently of all other times. (a) Split the delay $\tau$ into $n$ equal steps. Show that the chance of no jump in $\tau$ goes to $e^{-\tau/\tau_0}$ as $n$ grows. (b) Find the delay at which the visibility of @eq:coh-model-fringes is 0.50. (c) Find the mean time between jumps.
:::

::: exercise exr:coh-two-lasers {level=3 kind=context}
Two helium-neon lasers each run on one mode with a line \qty{1}{MHz} wide. Their frequencies differ by \qty{10}{MHz}. Their beams cross at a small angle on the sensor of a fast camera. (a) How often do the fringes slide by one spacing? (b) The camera adds the light over the time $T$. Show that the visibility of the recorded fringes is $\lvert\sin(\pi\Delta\nu T)/(\pi\Delta\nu T)\rvert$, for two equal beams with steady phases. (c) Find the longest $T$ that gives a visibility of 0.90. Is the phase of each laser steady over this time?
:::

## Temporal coherence

::: exercise exr:coh-flat-tau {level=2 kind=derivation}
(a) Use $\int_{-\infty}^{\infty}(\sin^2 u/u^2)\,\mathrm{d}u = \pi$ to show from @eq:coh-tau-c that a flat spectrum of width $\Delta\nu$ has $\tau_\mathrm{c} = 1/\Delta\nu$. (b) Show that the model with random jumps has $\tau_\mathrm{c} = \tau_0$. (c) A Lorentzian of width $\Delta\nu$ has $\lvert\gamma\rvert = e^{-\pi\Delta\nu\lvert\tau\rvert}$. Find $\tau_\mathrm{c}$, and the width of the spectrum of the model with random jumps.
:::

::: exercise exr:coh-led-sources {level=1 kind=computation}
Use @eq:coh-length unless the line is a Lorentzian. Find the coherence length of each source. (a) A green LED at \qty{525}{nm}, \qty{35}{nm} wide. (b) A violet laser diode at \qty{405}{nm}, \qty{1.0}{nm} wide. (c) One line of a sodium lamp, a Lorentzian \qty{1.6}{GHz} wide. (d) Give the width of the line in (c) in nanometres.
:::

::: exercise exr:coh-visibility-arms {level=2 kind=computation}
(a) A beam splitter without loss reflects the part $R$ of the power and passes $T = 1 - R$. Show that the two beams of a Michelson reach the screen with the same irradiance, whatever $R$ is. (b) A dusty mirror in one arm reflects only half the light. Find the factor $2\sqrt{I_1I_2}/(I_1 + I_2)$. (c) This Michelson is lit by the red LED of @ex:coh-red-led, as a flat spectrum. Find the visibility of the fringes at a path difference of \qty{10}{\micro m}.
:::

::: exercise exr:coh-oct {level=3 kind=context}
Optical coherence tomography takes pictures of the layers of the eye. A Michelson sends one beam into the eye and the other to a moving mirror. Fringes appear only when the mirror matches the depth of a layer to within the coherence length. The source is a diode at \qty{840}{nm} with a Gaussian spectrum \qty{50}{nm} wide. (a) Show that a Gaussian spectrum gives $\lvert\gamma\rvert = 1/2$ at the path difference $(2\ln 2/\pi)\,\lambda^2/\Delta\lambda$. (b) The envelope of the fringes has its half height where the mirror has moved by half this path difference, on either side. So its full width in the mirror position equals the path difference of (a). Find this width, the depth resolution in air. (c) Find the depth resolution in the eye, with $n = 1.38$. (d) Why would a laser be of no use here?
:::

## Spectra from fringes

::: exercise exr:coh-doublet-sum {level=2 kind=derivation}
(a) Put two equal lines of wavenumbers $\sigma_1$ and $\sigma_2$ into @eq:coh-interferogram, and use $\cos A + \cos B = 2\cos\frac{A + B}{2}\cos\frac{A - B}{2}$ to derive @eq:coh-doublet. (b) The lines have the strengths $a$ and $b$, with $a + b = 1$. Show that the visibility swings between 1 and $\lvert a - b\rvert$. (c) The visibility of a doublet swings between 1 and 0.20. Find the ratio of the strengths of its lines.
:::

::: exercise exr:coh-mercury-yellow {level=1 kind=computation}
A mercury lamp has two yellow lines, at \qty{576.960}{nm} and \qty{579.066}{nm}. A yellow filter passes only these. (a) Find $\Delta\sigma$. (b) Find the path difference at which the fringes first vanish, and the move of the mirror from one zero to the next. (c) How many fringes are there in one beat?
:::

::: exercise exr:coh-ftir-co {level=2 kind=computation}
The gas carbon monoxide absorbs infrared light near \qty{2143}{cm^{-1}} in a row of lines about \qty{3.8}{cm^{-1}} apart. (a) How far must the path difference of an FTIR reach to resolve the lines, and how far does the mirror move? (b) What does a scan to a path difference of \qty{0.10}{cm} show? (c) How many samples does the scan of (a) take with the fringes of a helium-neon laser at \qty{632.8}{nm}?
:::

::: exercise exr:coh-cadmium {level=3 kind=derivation}
The visibility of the fringes of the red line of a hot cadmium lamp, at \qty{643.8}{nm}, falls smoothly with the path difference, with no zeros. It is 0.50 at a path difference of \qty{4.0}{cm}. Take the line to be a Gaussian. (a) Find the width $\Delta\sigma$ of the line, and its width $\Delta\lambda$ in nanometres. (b) Find the coherence time and length from @tbl:coh-tau-c. (c) Why did the smooth fall with no zeros tell Michelson that the line is a single line?
:::
