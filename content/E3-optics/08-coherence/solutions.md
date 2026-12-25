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
