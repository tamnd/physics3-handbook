---
title: Summary
---

- An atom sends out light as a wave train, a sine wave of one phase that lasts for a time. The yellow light of one sodium atom lasts about \qty{16}{ns} and makes a train about \qty{5}{m} long. Collisions in a lamp cut the trains shorter.
- The light of a lamp is a sum of many trains. Its phase stays steady for a while and then jumps at random. In the simplest model the jumps come on average once in the time $\tau_0$.
- The mean of $\cos(a + \phi)$ over a uniform random phase $\phi$ is 0. So two independent sources make fringes that move about once in a coherence time, and the eye sees only the sum $I_1 + I_2$. Two lasers make fringes that slide at their difference frequency, and only a fast camera records them.
- In a Michelson, the delay $\tau$ between the beams sets the fringes. The model with random jumps gives $I = 2I_1[1 + e^{-\lvert\tau\rvert/\tau_0}\cos(2\pi\nu_0\tau)]$, with the visibility $e^{-\lvert\tau\rvert/\tau_0}$.
- The degree of coherence $\lvert\gamma(\tau)\rvert$, from 0 to 1, measures how well the light keeps step with itself over the delay $\tau$. The visibility is $\mathcal{V} = 2\sqrt{I_1I_2}\,\lvert\gamma\rvert/(I_1 + I_2)$, and $\mathcal{V} = \lvert\gamma\rvert$ for equal beams.
- Each colour of a spectrum makes its own fringes, and their irradiances add. A flat spectrum of width $\Delta\nu$ gives $\lvert\gamma\rvert = \lvert\sin(\pi\Delta\nu\,\tau)/(\pi\Delta\nu\,\tau)\rvert$, with the first zero at $\tau = 1/\Delta\nu$.
- The coherence time is $\tau_\mathrm{c} = \int\lvert\gamma\rvert^2\,\mathrm{d}\tau$, and the coherence length is $\ell_\mathrm{c} = c\tau_\mathrm{c}$. A flat spectrum has $\tau_\mathrm{c} = 1/\Delta\nu$ and $\ell_\mathrm{c} = \lambda^2/\Delta\lambda$ exactly. A Gaussian has $0.664/\Delta\nu$ and a Lorentzian $0.318/\Delta\nu$.
- Sunlight has a coherence length of about \qty{1}{\micro m}, and a red LED about \qty{20}{\micro m}. A laser pointer has about \qty{1}{mm}, and a single-mode laser hundreds of metres. A green filter \qty{10}{nm} wide makes white light coherent over \qty{28}{\micro m}.
- At equal paths every colour has a bright fringe, so white light gives a white centre fringe with a few coloured fringes beside it. This white-light fringe marks equal paths to a fraction of a micrometre.
- The interferogram $I(x)$ against the path difference $x$ holds the spectrum $s(\sigma)$, in the wavenumber $\sigma = 1/\lambda$. Its changing part is the cosine transform of $s$. A Fourier transform gives the spectrum back. The degree of coherence and the spectrum are a transform pair, by the Wiener-Khinchin theorem.
- Two equal lines give fringes with the visibility $\lvert\cos(\pi\Delta\sigma\,x)\rvert$. The sodium doublet has $\Delta\sigma = \qty{17.19}{cm^{-1}}$, so its fringes first vanish at a path difference of \qty{0.291}{mm}, and each beat holds 987 fringes.
- Michelson read the shapes of spectral lines from the visibility of their fringes. A Fourier transform infrared spectrometer records the whole interferogram. A scan to $x_\mathrm{max}$ resolves lines down to $\Delta\sigma \approx 1/x_\mathrm{max}$, and the samples must come at least twice in each fringe of the shortest wavelength.
- Each point of a wide source makes its own fringes behind two pinholes, shifted by its own angle, and their irradiances add. A strip that fills the angle $\theta_\mathrm{s}$ gives $\mathcal{V} = \lvert\sin u/u\rvert$ with $u = \pi d\theta_\mathrm{s}/\lambda$. A uniform disc gives $\lvert 2J_1(u)/u\rvert$, with the first zero at $d = 1.22\lambda/\theta_\mathrm{s}$.
- Two points across a beam keep step when they are closer than the coherence width $d_\mathrm{c} = \lambda/\theta_\mathrm{s}$. This spatial coherence is set by the angle of the source, not by its colours. Light becomes coherent over a wider patch as it travels away from its source.
- Direct sunlight has a coherence width of about \qty{0.07}{mm}. A small hole before two slits narrows the angle of the source and brings the fringes back, as Young found.
- Michelson's stellar interferometer measures the angle of a star from the spacing of two outer mirrors at which the fringes vanish. In 1920 the fringes of Betelgeuse vanished at \qty{3.07}{m}, which gives \qty{2.29e-7}{rad} for a uniform disc.
- Laser light scattered by a rough surface makes speckle, a random pattern of bright and dark grains. The grains have a size of about $w = \lambda z/D$ for a spot of width $D$ seen from the distance $z$. Dark points are the commonest, and the share of points brighter than $I$ is $e^{-I/\bar I}$.
- A laser grows its light as one wave, by stimulated emission between two mirrors. A laser with one transverse mode is coherent across its whole beam. Its coherence length depends on how many frequencies it runs on.
- The visibility of the fringes of an LED in a Michelson falls as a Gaussian of the path difference. Its half width $x_{1/2}$ gives $\ell_\mathrm{c} = 1.51\,x_{1/2}$ and $\Delta\lambda = 0.441\lambda^2/x_{1/2}$. A red LED gives about \qty{20}{nm}, and a laser pointer about \qty{0.35}{nm}. The lab finds \qty{13.3}{\micro m} for the red LED, not \qty{20}{\micro m}: the flat formula $\lambda^2/\Delta\lambda$ gives \qty{19.8}{\micro m}, and the Gaussian factor 0.664 makes it \qty{13.2}{\micro m}.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\tau_0$ | the mean time between the phase jumps of the model | @sec:coh-wave-trains |
| $\nu_0$ | the mean frequency of the light | @sec:coh-wave-trains |
| $\phi$ | the phase of the light of a source | @sec:coh-wave-trains |
| $\tau$ | the delay of one beam behind the other | @sec:coh-wave-trains |
| $\Delta$ | the path difference of the two arms | @sec:coh-wave-trains |
| $\delta$ | the phase difference of two beams | @sec:coh-wave-trains |
| $\mathcal{V}$ | the fringe visibility | @sec:coh-wave-trains |
| $\tau_\mathrm{c}$ | the coherence time | @sec:coh-wave-trains |
| $\gamma$ | the degree of coherence, as $\lvert\gamma(\tau)\rvert$ | @sec:coh-temporal |
| $s$ | the spectrum, the part of the power per unit of frequency or wavenumber, of area 1 | @sec:coh-temporal |
| $\Delta\nu$ | the width of a spectrum at half height, in frequency | @sec:coh-temporal |
| $\ell_\mathrm{c}$ | the coherence length | @sec:coh-temporal |
| $\Delta\lambda$ | the width of a spectrum in wavelength | @sec:coh-temporal |
| $\sigma$ | the wavenumber $1/\lambda$ | @sec:coh-fourier-spectroscopy |
| $x$ | the path difference in a Michelson, $c\tau$ | @sec:coh-fourier-spectroscopy |
| $F$ | the part of the interferogram that changes with $x$ | @sec:coh-fourier-spectroscopy |
| $\bar\sigma$ | the mean wavenumber of two lines | @sec:coh-fourier-spectroscopy |
| $\Delta\sigma$ | the spacing of two lines in wavenumber; the resolution of a spectrometer | @sec:coh-fourier-spectroscopy |
| $x_\mathrm{max}$ | the largest path difference of a scan | @sec:coh-fourier-spectroscopy |
| $\theta_\mathrm{s}$ | the angle that a source fills, seen from the pinholes | @sec:coh-spatial |
| $d$ | the spacing of two pinholes, or of the outer mirrors of the stellar interferometer | @sec:coh-spatial |
| $\alpha$ | the angle of one point of a source from the axis | @sec:coh-spatial |
| $u$ | the variable $\pi d\theta_\mathrm{s}/\lambda$ of the visibility of a wide source | @sec:coh-spatial |
| $J_1$ | the Bessel function of order one | @sec:coh-spatial |
| $d_\mathrm{c}$ | the coherence width | @sec:coh-spatial |
| $w$ | the size of a speckle grain | @sec:coh-speckle |
| $D$ | the width of the lit spot, or of the pupil | @sec:coh-speckle |
| $z$ | the distance from the spot to the screen or the eye | @sec:coh-speckle |
| $\bar I$ | the mean irradiance of a speckle pattern | @sec:coh-speckle |
| $m$ | the move of the mirror from equal paths | @sec:coh-led-lab |
| $\mathcal{V}_0$ | the visibility at equal paths | @sec:coh-led-lab |
| $x_{1/2}$ | the path difference at which the visibility falls to half its peak | @sec:coh-led-lab |
