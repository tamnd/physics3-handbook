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

## Spatial coherence

::: exercise exr:coh-sun-pinhole {level=1 kind=computation}
Sunlight passes through a round hole \qty{0.20}{mm} across in a card. Two slits stand \qty{0.50}{m} behind the card (@fig:coh-exr-pinhole). Take green light of \qty{550}{nm}. (a) Find the angle that the hole fills, seen from the slits, and the coherence width. (b) Find the spacing of the slits at which the fringes first vanish. (c) Find the visibility of the fringes for slits \qty{0.50}{mm} apart.

::: figure fig:coh-exr-pinhole {fig=e3-08-exr-pinhole width=0.75}
Young's experiment with sunlight, not to scale. A round hole of width $a$ in a card lets through a narrow cone of sunlight. Two slits a distance $d$ apart stand at the distance $L$ behind the card, and a screen shows their fringes.
:::
:::

::: exercise exr:coh-bulb-distance {level=2 kind=computation}
A frosted bulb is a round source \qty{5.0}{cm} across. You want fringes from two slits \qty{0.50}{mm} apart in its light, with a visibility of at least 0.50 at \qty{550}{nm} (@fig:coh-exr-bulb). (a) The visibility of @eq:coh-disc falls to 0.50 at $u = 2.215$. Find the smallest distance from the bulb to the slits. (b) A pinhole \qty{0.50}{mm} across, close in front of the bulb, takes the place of the bulb as the source. Find the smallest distance now. (c) Which of the two set-ups gives more light at the slits, and why?

::: figure fig:coh-exr-bulb {fig=e3-08-exr-bulb width=0.75}
A frosted bulb of width $b$ at the distance $R$ from two slits a distance $d$ apart. The bulb fills the angle $\theta_\mathrm{s} = b/R$, seen from the slits.
:::
:::

::: exercise exr:coh-binary {level=2 kind=derivation}
A double star is two point stars of equal brightness, a small angle $\alpha$ apart. Michelson's interferometer looks at it with its outer mirrors a distance $d$ apart, along the line that joins the stars (@fig:coh-exr-binary). (a) Each star gives its own fringes, and their irradiances add. Show that the visibility is $\lvert\cos(\pi d\alpha/\lambda)\rvert$. (b) Find the spacing at which the fringes first vanish, for $\alpha = 0.050''$ at \qty{550}{nm}. (c) What happens to the fringes as $d$ grows beyond this spacing? How does this tell a double star from a single disc?

::: figure fig:coh-exr-binary {fig=e3-08-exr-binary width=0.75}
The visibility of the fringes against the spacing $d$ of the outer mirrors. One curve is for a double star of two equal points a distance $\alpha$ apart. The other is for a uniform disc of angular diameter $\alpha$. The double star gives fringes that vanish and return. The disc gives fringes that stay weak after the first zero.
:::
:::

::: exercise exr:coh-chara {level=3 kind=context}
The CHARA array on Mount Wilson brings together the light of telescopes up to \qty{331}{m} apart, in the infrared near \qty{1.65}{\micro m} (@fig:coh-exr-array). (a) Find the smallest uniform disc whose fringes first vanish at this baseline. Give its angle in radians and in thousandths of a second of arc. (b) How far away could a star like the Sun be, with a diameter of \qty{1.39e9}{m}, and still fill this angle? Give the distance in parsecs. (c) The light passes a filter from \qty{1.50}{\micro m} to \qty{1.80}{\micro m}. Find the coherence length. Why must the two paths, from the star through each telescope to the meeting point, be kept equal to within a few micrometres?

::: figure fig:coh-exr-array {fig=e3-08-exr-array width=0.75}
Two telescopes a distance $B$ apart look at a star at the angle $\theta$ from overhead, not to scale. The light reaches one telescope later, by the path $B\sin\theta$. A delay line of moving mirrors adds the same path to the other beam before the two meet.
:::
:::

## Speckle and the laser

::: exercise exr:coh-speckle-pupil {level=1 kind=computation}
A green laser, \qty{532}{nm}, lights a spot \qty{5.0}{mm} wide on a wall. You look at the spot from \qty{4.0}{m}. (a) Find the size of the grains that you see on the wall in a bright room, with a pupil \qty{2.0}{mm} wide. (b) Find it in a dark room, with a pupil \qty{6.0}{mm} wide. (c) Find it through a pinhole \qty{0.50}{mm} across held at the eye. Does the size of the lit spot matter for the grains that you see?
:::

::: exercise exr:coh-speckle-stats {level=2 kind=derivation}
At one point of a screen the field is the sum of $N$ waves from the patches of a rough spot. They have the equal amplitude $a$ and independent random phases $\phi_k$ (@fig:coh-exr-phasors). (a) Show that the mean irradiance, over many points, is $N$ times that of one wave. Use the mean of the cosine from @exr:coh-mean-cos-proof. (b) For large $N$ the share of points with an irradiance above $I$ is $e^{-I/\bar I}$, as in @fig:coh-speckle. Find the share of points darker than the mean, and the share brighter than three times the mean. (c) What is the most likely irradiance at a point?

::: figure fig:coh-exr-phasors {fig=e3-08-exr-phasors width=0.75}
A simulated sum of 40 phasors of equal length with random phases, laid head to tail, not measured data. (a) Their sum at a point of a bright grain. (b) Their sum at a point of a dark grain, where they almost return to the start.
:::
:::

::: exercise exr:coh-projector {level=3 kind=context}
A laser projector shows a picture whose speckle makes the white parts grainy. Measure the grain by its contrast $C$, the spread of the irradiance over its mean. Fully developed speckle, with the law $e^{-I/\bar I}$, has $C = 1$. (a) A screen that shakes, or a moving diffuser, gives $M$ independent speckle patterns within the time of a look. Their irradiances add. Explain why the contrast falls to $C = 1/\sqrt{M}$. (b) The eye notices speckle down to a contrast of about 0.05. Find $M$. (c) A projector uses three lasers, red, green and blue, each of several lines. Why does a wider spectrum also help, and why is the screen rough on purpose?
:::

## The lab

::: exercise exr:coh-lab-fit {level=2 kind=computation}
Take the logarithm of @eq:coh-lab-gauss: $\ln(\mathcal{V}_0/\mathcal{V})$ grows as $x^2$. (a) Use the peak of @tbl:coh-lab-led as $\mathcal{V}_0 = 0.91$, and the mean of the two readings at $m = \pm\qty{4}{\micro m}$. Find $\Delta\sigma$ and $\Delta\lambda$ at \qty{630}{nm}. (b) Repeat with the readings at $m = \pm\qty{6}{\micro m}$. (c) The readings at $\pm\qty{10}{\micro m}$ are 0.03 and 0.01. Why are they of little use here?
:::

::: exercise exr:coh-lab-modes {level=3 kind=context}
The diode of a laser pointer is a cavity of length $L = \qty{0.50}{mm}$ and index $n = 3.5$. It can run on every frequency that fits a whole number of half wavelengths into the cavity (@fig:coh-exr-modes). (a) Show that these modes are $c/(2nL)$ apart in frequency. Find the spacing in gigahertz, and in nanometres at \qty{650}{nm}. (b) The lab found a width of \qty{0.35}{nm}. About how many modes run at once? (c) Each mode makes its own fringes, and their irradiances add. Show that the fringes all come back into step when the path difference reaches $2nL$. Find the move of the mirror at which the lab would see the fringes return.

::: figure fig:coh-exr-modes {fig=e3-08-exr-modes width=0.75}
A model of a laser pointer with several modes, not measured data. (a) The spectrum: lines \qty{0.12}{nm} apart under a Gaussian envelope \qty{0.35}{nm} wide. (b) The visibility against the path difference $x$: it falls as in @tbl:coh-lab-laser, and returns at $x = 2nL$.
:::
:::
