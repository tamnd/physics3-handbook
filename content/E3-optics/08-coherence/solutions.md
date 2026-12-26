---
title: Solutions
---

## Check yourself

::: answer chk:coh-ready
1. $I_\mathrm{max} = (\sqrt{I_1} + \sqrt{I_1/9})^2 = 1.78I_1$ and $I_\mathrm{min} = (\sqrt{I_1} - \sqrt{I_1/9})^2 = 0.444I_1$. The visibility is $\mathcal{V} = 2 \times \tfrac13/(1 + \tfrac19) = 0.60$.
2. $N = 2x/\lambda = 2 \times 1000/500 = 4$ fringes.
3. $\ell_\mathrm{c} \approx 600^2/30\ \mathrm{nm} = \qty{12}{\micro m}$.
4. The mean is 0, since the cosine is positive and negative over equal parts of a turn.
5. About $1/T$: a signal that lasts the time $T$ holds a band of frequencies about $1/T$ wide.
:::

::: answer chk:coh-wave-trains
1. The train is $\qty{2.998e8}{m/s} \times \qty{1.0e-12}{s} = \qty{0.30}{mm}$ long, and holds $\qty{0.30e-3}{m}/\qty{650e-9}{m} = 461$ wavelengths.
2. $\mathcal{V} = e^{-2} = 0.135$.
3. Over all values of the random phase, the cosine is positive and negative in equal parts, whatever the fixed part. So the mean is 0.
4. The fringes slide by one spacing each $1/\Delta\nu = \qty{1.0}{\micro s}$. They stay in one place only for a small part of a microsecond.
:::

::: answer chk:coh-temporal
1. $\ell_\mathrm{c} = 500^2/5\ \mathrm{nm} = \qty{50}{\micro m}$. The fringes first vanish at $\tau = 1/\Delta\nu = \ell_\mathrm{c}/c = \qty{0.17}{ps}$, a path difference of \qty{50}{\micro m}.
2. For equal beams $\mathcal{V} = \lvert\gamma\rvert = 0.40$. With $I_2 = I_1/4$ the factor is $2 \times 0.5/1.25 = 0.80$, so $\mathcal{V} = 0.32$.
3. $\ell_\mathrm{c} = c/\Delta\nu = \qty{2.998e8}{m/s}/\qty{5.0e4}{Hz} = \qty{6.0}{km}$, or \qty{1.9}{km} if the line is a Lorentzian.
4. At equal paths every colour has a bright fringe, so all colours add to white. Away from equal paths the colours fall out of step, so the white fringe marks one place. The fringes of a laser all look the same.
:::

::: answer chk:coh-fourier
1. $\Delta\sigma = \Delta\lambda/\lambda^2$, so the first zero is at $x = 1/(2\Delta\sigma) = \lambda^2/(2\Delta\lambda) = (500\ \mathrm{nm})^2/(0.20\ \mathrm{nm}) = \qty{1.25}{mm}$.
2. The spectrum is narrower than about $1/\qty{5}{cm} = \qty{0.2}{cm^{-1}}$, and it has no second line within that distance.
3. $\Delta\sigma \approx 1/\qty{0.25}{cm} = \qty{4}{cm^{-1}}$.
4. With fewer samples a fast cosine gives the same samples as a slower one, so a short wavelength would look like a longer one.
:::

::: answer chk:coh-spatial
1. $u = \pi \times \qty{0.20e-3}{m} \times \qty{1.0e-3}{}/\qty{600e-9}{m} = 1.05$, so $\mathcal{V} = \sin u/u = 0.83$.
2. The lamp fills $\qty{0.01}{m}/\qty{3}{m} = \qty{3.3e-3}{rad}$, so $d_\mathrm{c} = \qty{500e-9}{m}/\qty{3.3e-3}{} = \qty{0.15}{mm}$.
3. No. The spread of colours sets the coherence length. The coherence width is set by the angle that the source fills, and by the mean wavelength.
4. The fringes vanish at a spacing of \qty{3.07}{m}, wider than the mirror of the telescope, which is \qty{2.54}{m} across. Holes in a mask could be no farther apart than the mirror. The outer mirrors on the beam reach beyond it.
:::

::: answer chk:coh-speckle
1. $w = \qty{532e-9}{m} \times \qty{3}{m}/\qty{2e-3}{m} = \qty{0.8}{mm}$.
2. Each patch of the wall gets light from many points of the torch with unrelated phases. Their grains fall at different places and wash out. And the phase of the light changes in femtoseconds, so the grains change far faster than the eye can follow.
3. They grow in proportion to the distance of the screen.
:::

## Wave trains

::: answer exr:coh-trains-count
(a) \qty{3.00}{m} and $5.49 \times 10^{6}$ swings. (b) \qty{0.300}{mm} and 549 swings.
:::

::: solution exr:coh-trains-count
(a) The train is $c$ times its time, $\qty{2.998e8}{m/s} \times \qty{10e-9}{s} = \qty{3.00}{m}$. It holds $\qty{3.00}{m}/\qty{546.1e-9}{m} = 5.49 \times 10^{6}$ wavelengths, one for each swing of the field.

(b) Now $\qty{2.998e8}{m/s} \times \qty{1.0e-12}{s} = \qty{0.300}{mm}$, which holds 549 wavelengths. Such light makes fringes only where the paths agree to a fraction of a millimetre.
:::

::: answer exr:coh-mean-cos-proof
(a) and (b) 0. (c) $\langle\cos\delta\rangle = 2/\pi = 0.64$, and the visibility is 0.64.
:::

::: solution exr:coh-mean-cos-proof
(a) The mean over a uniform phase is $\frac{1}{2\pi}\int_0^{2\pi}\cos(a + \phi)\,\mathrm{d}\phi = \frac{1}{2\pi}\left[\sin(a + \phi)\right]_0^{2\pi} = 0$, since the sine has the same value at both ends.

(b) Hold $\phi_2$ fixed and take the mean over $\phi_1$. By (a) with $a = -\phi_2$, it is 0 for every $\phi_2$. So the mean over both phases is 0.

(c) Now $\langle\cos\delta\rangle = \frac{1}{\pi}\int_{-\pi/2}^{\pi/2}\cos\delta\,\mathrm{d}\delta = \frac{2}{\pi} = 0.64$. Two equal beams give $I = 2I_1(1 + \cos\delta)$, so the mean is $2I_1(1 + 0.64)$ where the fixed part of $\delta$ is 0 and $2I_1(1 - 0.64)$ where it is $\pi$. The visibility is 0.64. A phase that wanders over only half a turn weakens the fringes but does not wipe them out.
:::

::: answer exr:coh-jump-chance
(b) $\tau = \tau_0\ln 2 = 0.693\tau_0$. (c) $\tau_0$.
:::

::: solution exr:coh-jump-chance
(a) In each of the $n$ steps of length $\tau/n$ the chance of a jump is $\tau/(n\tau_0)$. The steps are independent, so the chance of no jump in any of them is $\left(1 - \frac{\tau/\tau_0}{n}\right)^n$. As $n$ grows this goes to $e^{-\tau/\tau_0}$, by the limit that defines the exponential.

(b) The visibility is $e^{-\tau/\tau_0} = 0.50$ at $\tau = \tau_0\ln 2 = 0.693\tau_0$.

(c) The chance that the next jump comes later than $t$ is $e^{-t/\tau_0}$. So the time to the next jump has the density $e^{-t/\tau_0}/\tau_0$, and its mean is $\int_0^\infty t\,e^{-t/\tau_0}\,\mathrm{d}t/\tau_0 = \tau_0$.
:::

::: answer exr:coh-two-lasers
(a) $10^{7}$ times a second, once each \qty{0.10}{\micro s}. (c) $T = \qty{25}{ns}$. Yes: each laser keeps its phase for about \qty{0.3}{\micro s}.
:::

::: solution exr:coh-two-lasers
(a) The phase difference turns once in $1/\Delta\nu = \qty{0.10}{\micro s}$, and each turn moves the fringes by one spacing. So they slide by $10^{7}$ spacings each second.

(b) At a point on the sensor the two beams give $I = 2I_1[1 + \cos(2\pi\Delta\nu\,t + a)]$, with $a$ fixed by the place. The mean over the time $T$ is
$$ \frac{1}{T}\int_0^T\cos(2\pi\Delta\nu\,t + a)\,\mathrm{d}t = \frac{\sin(\pi\Delta\nu T)}{\pi\Delta\nu T}\cos(\pi\Delta\nu T + a) , $$
by the rule for the difference of two sines. Across the sensor $a$ takes every value, so the recorded fringes have the visibility $\lvert\sin(\pi\Delta\nu T)/(\pi\Delta\nu T)\rvert$.

(c) The function $\sin u/u$ falls to 0.90 at $u = 0.787$. So $T = 0.787/(\pi \times \qty{1.0e7}{Hz}) = \qty{25}{ns}$. A Lorentzian line \qty{1}{MHz} wide has $\tau_\mathrm{c} = 0.318/\qty{1}{MHz} = \qty{0.32}{\micro s}$ (@tbl:coh-tau-c), more than ten times $T$. So the phases are steady over the exposure, and the camera records fringes, as Magyar and Mandel did with two ruby lasers.
:::

::: hint exr:coh-two-lasers
In (b), add the light at one point of the sensor over the time $T$, as in @der:coh-flat.
:::

## Temporal coherence

::: answer exr:coh-flat-tau
(a) $1/\Delta\nu$. (b) $\tau_0$. (c) $\tau_\mathrm{c} = 1/(\pi\Delta\nu) = 0.318/\Delta\nu$, and the model has $\Delta\nu = 1/(\pi\tau_0)$.
:::

::: solution exr:coh-flat-tau
(a) With $u = \pi\Delta\nu\,\tau$ and $\mathrm{d}\tau = \mathrm{d}u/(\pi\Delta\nu)$, @eq:coh-flat gives
$$ \tau_\mathrm{c} = \frac{1}{\pi\Delta\nu}\int_{-\infty}^{\infty}\frac{\sin^2 u}{u^2}\,\mathrm{d}u = \frac{\pi}{\pi\Delta\nu} = \frac{1}{\Delta\nu} . $$

(b) $\tau_\mathrm{c} = \int_{-\infty}^{\infty}e^{-2\lvert\tau\rvert/\tau_0}\,\mathrm{d}\tau = 2 \times \frac{\tau_0}{2} = \tau_0$.

(c) In the same way $\tau_\mathrm{c} = 2\int_0^\infty e^{-2\pi\Delta\nu\,\tau}\,\mathrm{d}\tau = 1/(\pi\Delta\nu) = 0.318/\Delta\nu$. The model has $\lvert\gamma\rvert = e^{-\lvert\tau\rvert/\tau_0}$, which is this Lorentzian form with $\pi\Delta\nu = 1/\tau_0$. So its spectrum is a Lorentzian of width $\Delta\nu = 1/(\pi\tau_0)$.
:::

::: answer exr:coh-led-sources
(a) \qty{7.9}{\micro m}. (b) \qty{0.16}{mm}. (c) \qty{6.0}{cm}. (d) \qty{0.0019}{nm}.
:::

::: solution exr:coh-led-sources
(a) $\ell_\mathrm{c} = 525^2/35\ \mathrm{nm} = \qty{7.9}{\micro m}$.

(b) $\ell_\mathrm{c} = 405^2/1.0\ \mathrm{nm} = \qty{164}{\micro m} = \qty{0.16}{mm}$.

(c) A Lorentzian has $\tau_\mathrm{c} = 0.318/\Delta\nu$ (@tbl:coh-tau-c), so $\ell_\mathrm{c} = 0.318 \times \qty{2.998e8}{m/s}/\qty{1.6e9}{Hz} = \qty{6.0}{cm}$.

(d) $\Delta\lambda = \lambda^2\Delta\nu/c = (\qty{589e-9}{m})^2 \times \qty{1.6e9}{Hz}/\qty{2.998e8}{m/s} = \qty{1.9e-12}{m} = \qty{0.0019}{nm}$. This line is ten thousand times narrower than the red LED.
:::

::: answer exr:coh-visibility-arms
(a) Both beams carry $RTI_0$. (b) 0.943. (c) $\mathcal{V} = 0.59$.
:::

::: solution exr:coh-visibility-arms
(a) One beam is reflected at the beam splitter and then passes it, so it keeps $RT$ of the power $I_0$. The other passes first and is then reflected, so it keeps $TR$. The two are equal for any $R$, and only the total $2RTI_0$ depends on $R$.

(b) With $I_2 = I_1/2$, the factor is $2\sqrt{0.5}/1.5 = 0.943$.

(c) The red LED has $\ell_\mathrm{c} = \qty{19.8}{\micro m}$, so @eq:coh-flat with $\pi\Delta\nu\,\tau = \pi\Delta/\ell_\mathrm{c} = \pi \times 10/19.8 = 1.587$ gives $\lvert\gamma\rvert = \sin(1.587)/1.587 = 0.630$. By @eq:coh-visibility, $\mathcal{V} = 0.943 \times 0.630 = 0.59$.
:::

::: answer exr:coh-oct
(b) \qty{6.2}{\micro m}. (c) \qty{4.5}{\micro m}.
:::

::: solution exr:coh-oct
(a) From @tbl:coh-tau-c, $\lvert\gamma\rvert = \exp[-(\pi\Delta\nu\,\tau)^2/(4\ln 2)] = 1/2$ when $(\pi\Delta\nu\,\tau)^2 = 4(\ln 2)^2$, so at $\tau = 2\ln 2/(\pi\Delta\nu)$. The path difference is $c\tau = (2\ln 2/\pi)\,c/\Delta\nu = (2\ln 2/\pi)\,\lambda^2/\Delta\lambda$.

(b) The width is $0.441 \times 840^2/50\ \mathrm{nm} = 0.441 \times \qty{14.1}{\micro m} = \qty{6.2}{\micro m}$.

(c) The light crosses a layer of depth $z$ twice, so it adds the optical path $2nz$. A mirror move $d$ adds $2d$. So a depth $z$ in the eye matches a move $nz$, and the resolution in the eye is $\qty{6.2}{\micro m}/1.38 = \qty{4.5}{\micro m}$.

(d) A laser keeps step over millimetres or metres. It would make fringes for every layer at once, and so tell nothing about the depth.
:::

::: hint exr:coh-oct
Use the Gaussian row of @tbl:coh-tau-c, and $c/\Delta\nu = \lambda^2/\Delta\lambda$.
:::

## Spectra from fringes

::: answer exr:coh-doublet-sum
(c) The ratio is 1.5, with strengths 0.60 and 0.40.
:::

::: solution exr:coh-doublet-sum
(a) Two equal lines have $s(\sigma) = \tfrac12[\delta(\sigma - \sigma_1) + \delta(\sigma - \sigma_2)]$. @eq:coh-interferogram gives
$$ I = 2I_1\left[1 + \tfrac12\cos(2\pi\sigma_1 x) + \tfrac12\cos(2\pi\sigma_2 x)\right] = 2I_1\left[1 + \cos(\pi\Delta\sigma\,x)\cos(2\pi\bar\sigma x)\right] , $$
with $A = 2\pi\sigma_1x$ and $B = 2\pi\sigma_2x$, so that $(A + B)/2 = 2\pi\bar\sigma x$ and $(A - B)/2 = \pi\Delta\sigma\,x$.

(b) Now $I = 2I_1[1 + a\cos(2\pi\sigma_1 x) + b\cos(2\pi\sigma_2 x)]$. Near any $x$ the two cosines are fringes of nearly the same spacing, out of step by the angle $2\pi\Delta\sigma\,x$. They add like two phasors of lengths $a$ and $b$. The sum has the length $a + b = 1$ when they are in step, and $\lvert a - b\rvert$ when they are half a turn apart. So the visibility swings between 1 and $\lvert a - b\rvert$.

(c) $\lvert a - b\rvert = 0.20$ and $a + b = 1$ give $a = 0.60$ and $b = 0.40$, a ratio of 1.5.
:::

::: answer exr:coh-mercury-yellow
(a) \qty{63.04}{cm^{-1}}. (b) \qty{79.3}{\micro m}, and \qty{79.3}{\micro m}. (c) 275 fringes.
:::

::: solution exr:coh-mercury-yellow
(a) $\sigma_1 = 1/\qty{576.960}{nm} = \qty{17332.22}{cm^{-1}}$ and $\sigma_2 = 1/\qty{579.066}{nm} = \qty{17269.19}{cm^{-1}}$, so $\Delta\sigma = \qty{63.04}{cm^{-1}}$.

(b) The first zero is at $x = 1/(2\Delta\sigma) = \qty{7.93e-3}{cm} = \qty{79.3}{\micro m}$. The zeros are $1/\Delta\sigma = \qty{159}{\micro m}$ of path apart, so the mirror moves \qty{79.3}{\micro m} from one zero to the next.

(c) One beat holds $\bar\sigma/\Delta\sigma = 17300.7/63.04 = 274.5$, about 275 fringes.
:::

::: answer exr:coh-ftir-co
(a) \qty{0.26}{cm}, and the mirror moves \qty{1.3}{mm}. (b) One smooth band, with no lines. (c) $4.2 \times 10^{3}$ samples.
:::

::: solution exr:coh-ftir-co
(a) The lines are resolved when $x_\mathrm{max} \approx 1/\Delta\sigma = 1/\qty{3.8}{cm^{-1}} = \qty{0.26}{cm}$. The mirror moves half of this, \qty{1.3}{mm}.

(b) A scan to \qty{0.10}{cm} resolves only about \qty{10}{cm^{-1}}. Each line is smeared over more than two spacings, so the row of lines merges into one smooth band.

(c) $\qty{0.26e-2}{m}/\qty{0.6328e-6}{m} = 4.2 \times 10^{3}$ samples.
:::

::: answer exr:coh-cadmium
(a) $\Delta\sigma = \qty{0.110}{cm^{-1}}$ and $\Delta\lambda = \qty{0.0046}{nm}$. (b) $\tau_\mathrm{c} = \qty{0.20}{ns}$ and $\ell_\mathrm{c} = \qty{6.0}{cm}$.
:::

::: solution exr:coh-cadmium
(a) By @exr:coh-oct (a), a Gaussian line gives $\lvert\gamma\rvert = 1/2$ at the path difference $(2\ln 2/\pi)/\Delta\sigma$, since $c/\Delta\nu = 1/\Delta\sigma$. So $\Delta\sigma = 0.441/\qty{4.0}{cm} = \qty{0.110}{cm^{-1}}$. In wavelength, $\Delta\lambda = \lambda^2\Delta\sigma = (\qty{643.8e-7}{cm})^2 \times \qty{0.110}{cm^{-1}} = \qty{4.6e-10}{cm} = \qty{0.0046}{nm}$.

(b) $\Delta\nu = c\Delta\sigma = \qty{2.998e10}{cm/s} \times \qty{0.110}{cm^{-1}} = \qty{3.3}{GHz}$. The Gaussian row of @tbl:coh-tau-c gives $\tau_\mathrm{c} = 0.664/\Delta\nu = \qty{0.20}{ns}$, and $\ell_\mathrm{c} = c\tau_\mathrm{c} = \qty{6.0}{cm}$.

(c) Two lines would make beats, so the visibility would fall and rise again, with zeros for equal lines (@exr:coh-doublet-sum). A smooth fall with no rise means one line with no close neighbour, at least within the reach of the scan.
:::

::: hint exr:coh-cadmium
Reuse the half height of the Gaussian from @exr:coh-oct (a), with the path difference $x = c\tau$.
:::

## Spatial coherence

::: answer exr:coh-sun-pinhole
(a) \qty{4.0e-4}{rad} and \qty{1.4}{mm}. (b) \qty{1.7}{mm}. (c) $\mathcal{V} = 0.85$.
:::

::: solution exr:coh-sun-pinhole
(a) The hole fills $\theta_\mathrm{s} = \qty{0.20e-3}{m}/\qty{0.50}{m} = \qty{4.0e-4}{rad}$. By @eq:coh-width the coherence width is $d_\mathrm{c} = \qty{550e-9}{m}/\qty{4.0e-4}{} = \qty{1.4}{mm}$.

(b) The hole is round, so by @eq:coh-disc the fringes first vanish at $d = 1.22\lambda/\theta_\mathrm{s} = 1.22 \times \qty{1.375}{mm} = \qty{1.7}{mm}$.

(c) $u = \pi \times \qty{0.50e-3}{m} \times \qty{4.0e-4}{}/\qty{550e-9}{m} = 1.14$. The series of @ex:coh-sun-width gives $2J_1(u)/u = 1 - 0.163 + 0.009 = 0.85$.
:::

::: answer exr:coh-bulb-distance
(a) \qty{64}{m}. (b) \qty{0.64}{m}. (c) About the same.
:::

::: solution exr:coh-bulb-distance
(a) The visibility is 0.50 at $u = \pi d\theta_\mathrm{s}/\lambda = 2.215$, so
$$ \theta_\mathrm{s} = \frac{2.215 \times \qty{550e-9}{m}}{\pi \times \qty{0.50e-3}{m}} = \qty{7.76e-4}{rad} . $$
A larger angle gives a lower visibility, so the bulb must fill at most this angle. The distance is at least $R = b/\theta_\mathrm{s} = \qty{0.050}{m}/\qty{7.76e-4}{} = \qty{64}{m}$.

(b) The pinhole must fill the same angle: $R = \qty{0.50e-3}{m}/\qty{7.76e-4}{} = \qty{0.64}{m}$.

(c) The irradiance at the slits depends on the brightness of the source and on the angle that it fills. The pinhole shows the same bright glass as the bulb, and it fills the same angle. So both give about the same light, but the pinhole fits on a table.
:::

::: answer exr:coh-binary
(b) \qty{1.13}{m}. (c) The fringes come back in full at \qty{2.27}{m}, and vanish again at \qty{3.40}{m}.
:::

::: solution exr:coh-binary
(a) The second star shifts its fringes by the fraction $d\alpha/\lambda$ of a fringe, as in @sec:coh-spatial. With the phase $\varphi$ of the first set at a point of the focus, the sum is
$$ I \propto 2 + \cos\varphi + \cos\left(\varphi + \frac{2\pi d\alpha}{\lambda}\right) = 2 + 2\cos\frac{\pi d\alpha}{\lambda}\,\cos\left(\varphi + \frac{\pi d\alpha}{\lambda}\right) . $$
The fringes swing between $2 \pm 2\lvert\cos(\pi d\alpha/\lambda)\rvert$, so $\mathcal{V} = \lvert\cos(\pi d\alpha/\lambda)\rvert$.

(b) $\alpha = 0.050/206265 = \qty{2.42e-7}{rad}$. The cosine first vanishes at $\pi d\alpha/\lambda = \pi/2$, so $d = \lambda/(2\alpha) = \qty{550e-9}{m}/\qty{4.85e-7}{} = \qty{1.13}{m}$.

(c) The visibility rises again and reaches 1 at $d = \lambda/\alpha = \qty{2.27}{m}$, where the two sets of fringes fall in step. It vanishes again at $3\lambda/(2\alpha) = \qty{3.40}{m}$, and so on. A uniform disc gives fringes that stay below a visibility of 0.13 after its first zero (@fig:coh-exr-binary). Fringes that return in full mark a double star, and the spacing of the zeros gives $\alpha$. This is the same beat as that of two spectral lines (@exr:coh-doublet-sum).
:::

::: answer exr:coh-chara
(a) \qty{6.1e-9}{rad}, or 1.25 thousandths of a second. (b) About 7 parsecs. (c) \qty{9}{\micro m}.
:::

::: solution exr:coh-chara
(a) By @eq:coh-disc, $\theta_\mathrm{s} = 1.22\lambda/B = 1.22 \times \qty{1.65e-6}{m}/\qty{331}{m} = \qty{6.08e-9}{rad}$. One second of arc is $1/206265$ rad, so this is $1.25 \times 10^{-3}$ seconds.

(b) $\qty{1.39e9}{m}/\qty{6.08e-9}{} = \qty{2.29e17}{m}$, which is $7.4$ parsecs. Only the nearest stars like the Sun can be measured this way. Giant stars are far larger, and many of them can.

(c) The band is $\Delta\lambda = \qty{0.30}{\micro m}$ wide, so $\ell_\mathrm{c} \approx \lambda^2/\Delta\lambda = (\qty{1.65}{\micro m})^2/\qty{0.30}{\micro m} = \qty{9}{\micro m}$. The two beams make fringes only when their paths agree to within the coherence length (@sec:coh-temporal). The extra path $B\sin\theta$ can reach hundreds of metres, and it changes as the Earth turns, by up to $B\omega = \qty{331}{m} \times \qty{7.3e-5}{s^{-1}} = \qty{2.4}{cm/s}$. So the delay line must follow it smoothly and stay correct to a few micrometres.
:::

::: hint exr:coh-chara
For (c), the flat band of @eq:coh-flat is a fair model of a filter.
:::

## Speckle and the laser

::: answer exr:coh-speckle-pupil
(a) \qty{1.1}{mm}. (b) \qty{0.35}{mm}. (c) \qty{4.3}{mm}. No, the size of the spot does not set them.
:::

::: solution exr:coh-speckle-pupil
In the eye the pupil is the opening, so $w = \lambda z/D$ with $D$ the pupil, as in @ex:coh-speckle-size.

(a) $w = \qty{532e-9}{m} \times \qty{4.0}{m}/\qty{2.0e-3}{m} = \qty{1.1}{mm}$.

(b) $w = \qty{532e-9}{m} \times \qty{4.0}{m}/\qty{6.0e-3}{m} = \qty{0.35}{mm}$.

(c) $w = \qty{532e-9}{m} \times \qty{4.0}{m}/\qty{0.50e-3}{m} = \qty{4.3}{mm}$.

The size of the lit spot sets the grains on a screen, but not the grains that you see. It sets only how many grains fit across the spot: about five in (a), and about one through the pinhole.
:::

::: answer exr:coh-speckle-stats
(a) $\bar I = Na^2$ in units of one wave. (b) 63 percent, and 5.0 percent. (c) Zero.
:::

::: solution exr:coh-speckle-stats
(a) The field is $a\sum_k e^{i\phi_k}$, so the irradiance is proportional to
$$ \left\lvert a \sum_k e^{i\phi_k} \right\rvert^2 = Na^2 + a^2 \sum_{j \ne k} \cos(\phi_j - \phi_k) . $$
Each cross term has the mean 0 by @exr:coh-mean-cos-proof (b). So $\bar I = Na^2$, $N$ times the irradiance $a^2$ of one wave. At one point the sum can be far from $Na^2$, but the mean over many points is not.

(b) The share above $\bar I$ is $e^{-1} = 0.37$, so the share below the mean is $1 - e^{-1} = 0.63$. The share above $3\bar I$ is $e^{-3} = 0.050$.

(c) The share of points per unit of irradiance is the slope $e^{-I/\bar I}/\bar I$, largest at $I = 0$. So dark points are the commonest, as in @fig:coh-speckle (b).
:::

::: answer exr:coh-projector
(b) $M = 400$.
:::

::: solution exr:coh-projector
(a) Each pattern has the mean $\bar I$ and the spread $\bar I$. For $M$ independent patterns the means add to $M\bar I$. The squares of the spreads add too, so the spread of the sum is $\sqrt{M}\,\bar I$. The contrast is $\sqrt{M}\,\bar I/(M\bar I) = 1/\sqrt{M}$.

(b) $M = 1/C^2 = 1/0.05^2 = 400$.

(c) A patch of the screen at the height $h$ adds the phase $4\pi h/\lambda$. Two colours far enough apart give unrelated phases from the same patch, and so independent patterns that add in irradiance. This works when the depth of the roughness is larger than the coherence length, $\lambda^2/\Delta\lambda$. The roughness itself spreads the light to every seat, where a smooth screen would act as a mirror.
:::

::: hint exr:coh-projector
For (a), use the rule that the squares of the spreads of independent quantities add.
:::

## The lab

::: answer exr:coh-lab-fit
(a) $\Delta\sigma = \qty{5.04e4}{m^{-1}}$ and $\Delta\lambda = \qty{20.0}{nm}$. (b) $\Delta\lambda = \qty{20.1}{nm}$.
:::

::: solution exr:coh-lab-fit
(a) The mean at $m = \pm\qty{4}{\micro m}$ is 0.51, at $x = \qty{8.0}{\micro m}$. From @eq:coh-lab-gauss,
$$ \pi\,\Delta\sigma\,x = \sqrt{4\ln 2 \times \ln\frac{0.91}{0.51}} = 1.267 . $$
So $\Delta\sigma = 1.267/(\pi \times \qty{8.0e-6}{m}) = \qty{5.04e4}{m^{-1}}$, and $\Delta\lambda = \Delta\sigma\lambda^2 = \qty{5.04e4}{m^{-1}} \times (\qty{630e-9}{m})^2 = \qty{20.0}{nm}$.

(b) The mean at $\pm\qty{6}{\micro m}$ is 0.245, at $x = \qty{12}{\micro m}$. The same steps give $\pi\Delta\sigma x = 1.907$, $\Delta\sigma = \qty{5.06e4}{m^{-1}}$ and $\Delta\lambda = \qty{20.1}{nm}$.

(c) The readings are no larger than their error of 0.02. A mean of 0.02 gives \qty{20.6}{nm}, a mean of 0.04 gives \qty{18.6}{nm}, and a mean near 0 gives any width at all. The logarithm makes small readings the least certain. The far wings of a real spectrum also matter most there.
:::

::: answer exr:coh-lab-modes
(a) \qty{86}{GHz}, or \qty{0.12}{nm}. (b) About three. (c) The fringes return when the mirror has moved \qty{1.75}{mm}.
:::

::: solution exr:coh-lab-modes
(a) A mode fits $q$ half wavelengths of the light in the diode, $L = q\lambda/(2n)$ with $\lambda = c/\nu$. So $\nu_q = qc/(2nL)$, and the modes are $c/(2nL)$ apart:
$$ \Delta\nu = \frac{\qty{3.00e8}{m/s}}{2 \times 3.5 \times \qty{0.50e-3}{m}} = \qty{86}{GHz} . $$
In wavelength, $\Delta\lambda = \lambda^2\Delta\nu/c = (\qty{650e-9}{m})^2 \times \qty{8.6e10}{Hz}/\qty{3.00e8}{m/s} = \qty{0.12}{nm}$.

(b) $\qty{0.35}{nm}/\qty{0.12}{nm} \approx 3$ modes.

(c) Mode $q$ has the wavenumber $\sigma_q = q/(2nL)$. At the path difference $x$ its fringes have the phase $2\pi\sigma_q x$. At $x = 2nL$ this is $2\pi q$, a whole number of turns for every mode. So all the modes are bright together, as at $x = 0$, and the visibility returns. The mirror moves half of this, $nL = \qty{1.75}{mm}$. Each mode has a small width of its own, so the fringes return a little weaker.
:::

::: hint exr:coh-lab-modes
The modes are equally spaced in wavenumber, like the teeth of a comb.
:::
