---
title: Solutions
---

## Check yourself

::: answer chk:dlt-ready
1. The momentum goes from $\qty{0.057}{kg}\times\qty{20}{m/s}$ one way to the same the other way, so the impulse is $2\times 0.057\times 20 = \qty{2.28}{N s}$, against the first direction of the ball.
2. The flux is $q/\varepsilon_0$, and it does not depend on $R$: the field falls as $1/R^2$ while the area grows as $R^2$.
3. $\sigma\sqrt{2\pi}$, so the Gaussian of the area $1$ has the height $1/(\sigma\sqrt{2\pi})$.
4. The amplitude falls by $e$ in $2Q/\omega_0 = 100/(2\pi\times\qty{880}{Hz}) = \qty{18.1}{ms}$.
5. $\operatorname{sinc}(\omega\tau/2)$, which tends to $1$ at every $\omega$ as $\tau$ shrinks.
:::

::: answer chk:dlt-impulse
1. Neither. Both have the impulse \qty{2.0}{N s}, so both leave the body with the momentum \qty{2.0}{kg.m/s}.
2. $2^2 + 3 = 7$, and $0$, since the delta sits at $x = -1$, outside the range from $0$ to $5$.
3. In coulombs per metre. It is the charge per unit length of a point charge at $x = a$ on the line.
:::

::: answer chk:dlt-rules
1. $\delta(3x - 6) = \delta(x - 2)/3$, so the integral is $2^2/3 = 4/3$.
2. The only zero inside the range is $x = \pi$, where $|\cos\pi| = 1$, so $\delta(\sin x) = \delta(x - \pi)$.
3. $f' = \Theta(x)$, since the term $x\,\delta(x)$ is zero, and $f'' = \delta(x)$.
:::

::: answer chk:dlt-point-sources
1. $\rho(\mathbf{r}) = q\,\delta^3(\mathbf{r} - a\hat{\mathbf{z}}) - q\,\delta^3(\mathbf{r} + a\hat{\mathbf{z}})$.
2. The wire runs \qty{10}{cm} inside the cube, so the charge is $\qty{2.0}{nC/m}\times\qty{0.10}{m} = \qty{0.20}{nC}$.
3. $-4\pi$ over a ball that holds $\mathbf{r}_0$, and $0$ over one that does not.
:::

::: answer chk:dlt-fourier
1. $e^{-i\omega\times\qty{2}{ms}}$, of size $1$ at every frequency, \qty{1}{kHz} included.
2. $\sin\omega_0 t = (e^{i\omega_0 t} - e^{-i\omega_0 t})/2i$ gives $-i\pi\,\delta(\omega - \omega_0) + i\pi\,\delta(\omega + \omega_0)$.
3. $1/\qty{0.50}{ms} = \qty{2.0}{kHz}$.
:::

## Exercises

::: answer exr:dlt-predict-check
(a) Both pushes have the impulse \qty{2.0}{N s}. (b) Each gives the speed \qty{0.080}{m/s} and the amplitude \qty{3.8}{cm}. (c) The two swings are the same, because the impulse decides it.
:::

::: solution exr:dlt-predict-check
(a) The rectangle has the area $\qty{40}{N}\times\qty{0.05}{s} = \qty{2.0}{N s}$. The triangle has half its base times its height, $\tfrac{1}{2}\times\qty{0.20}{s}\times\qty{20}{N} = \qty{2.0}{N s}$.

(b) Both pushes are short next to the period of \qty{3.0}{s}, so each acts as a kick $J\,\delta(t)$. The swing leaves its place at rest with the speed $J/m = \qty{2.0}{N s}/\qty{25}{kg} = \qty{0.080}{m/s}$. The swing then moves as $x = (v/\omega_0)\sin\omega_0 t$, with $\omega_0 = 2\pi/\qty{3.0}{s} = \qty{2.094}{rad/s}$. Its amplitude is $v/\omega_0 = \qty{0.0382}{m}$, about \qty{3.8}{cm}.

(c) The two amplitudes agree, since the swing feels only the area of each push and not its shape. The tall short push does not win, and neither does the long gentle one. The single number that decides is the impulse.
:::

::: answer exr:dlt-sift-practice
(a) $1/2$. (b) $0$. (c) $0$. (d) $e^{-1/2}/2 = 0.303265$.
:::

::: solution exr:dlt-sift-practice
(a) The sifting rule @eq:dlt-sift gives $\sin(\pi/6) = 1/2$.

(b) The delta sits at $x = 2$, outside the range from $-1$ to $1$. The integrand is zero all over the range, so the integral is $0$.

(c) The rule gives $(-1)^3 + 1 = 0$. The delta lies inside the range, but the function happens to vanish at it.

(d) By @eq:dlt-scale, $\delta(2x - 1) = \delta(2(x - 1/2)) = \delta(x - 1/2)/2$, so the integral is $e^{-1/2}/2 = 0.303265$.
:::

::: answer exr:dlt-units
(a) \unit{s^{-1}}, \unit{m^{-1}}, \unit{m^{-3}} and \unit{s/rad}. (b) $F(t) = \qty{3.0}{N s}\times\delta(t - \qty{2.0}{s})$. (c) $\qty{2.0}{g}\times\delta(x - \qty{0.30}{m})$, in grams per metre.
:::

::: solution exr:dlt-units
(a) The integral $\int\delta(u)\,\mathrm{d}u = 1$ has no units, so $\delta(u)$ has the units of $1/u$. This gives \unit{s^{-1}} for $\delta(t)$, \unit{m^{-1}} for $\delta(x)$, and \unit{m^{-3}} for $\delta^3(\mathbf{r})$, a product of three deltas in metres. For $\delta(\omega)$ it is \unit{s/rad}, or seconds when the radian is left out.

(b) The force is $F(t) = \qty{3.0}{N s}\times\delta(t - \qty{2.0}{s})$. The left side is in newtons, and the right side is in newton seconds times \unit{s^{-1}}, which is newtons too.

(c) The mass per unit length is $\mu(x) = \qty{2.0}{g}\times\delta(x - \qty{0.30}{m})$, in grams per metre. Its integral along the rod is the mass \qty{2.0}{g} of the bead.
:::

::: answer exr:dlt-rect-average
(b) $f(0) + f''(0)\,\varepsilon^2/24$. (c) $f(0) + f''(0)\,\varepsilon^2/2$, so the factor is $1/2$. (d) For $\cos x$ and $\varepsilon = 0.3$ the estimates are $0.996250$ and $0.955$, against $0.996254$ and $0.955997$. (e) The Lorentzian has no finite second moment, and its error is of the first order in $\varepsilon$.
:::

::: solution exr:dlt-rect-average
(a) The rectangle is $1/\varepsilon$ on $|x| < \varepsilon/2$ and zero outside, so $\int f\,\delta_\varepsilon\,\mathrm{d}x = (1/\varepsilon)\int_{-\varepsilon/2}^{\varepsilon/2}f\,\mathrm{d}x$. This is the integral of $f$ over a range of length $\varepsilon$ divided by that length, the mean of $f$ there.

(b) Put $f(x) = f(0) + f'(0)\,x + \tfrac{1}{2}f''(0)\,x^2 + \cdots$ into the mean. The pulse is even, so the odd powers average to zero. The mean of $x^2$ over the range is $(1/\varepsilon)\int_{-\varepsilon/2}^{\varepsilon/2}x^2\,\mathrm{d}x = \varepsilon^2/12$, and the mean of $f$ is
$$ f(0) + \tfrac{1}{2}f''(0)\,\frac{\varepsilon^2}{12} = f(0) + f''(0)\,\frac{\varepsilon^2}{24} . $$

(c) The Gaussian pulse has the mean of $x^2$ equal to $\varepsilon^2$, its variance, so the result is $f(0) + f''(0)\,\varepsilon^2/2$. The factor is $1/2$, twelve times larger than for the rectangle of the same $\varepsilon$, because the Gaussian spreads its area farther.

(d) For $\cos x$, $f(0) = 1$ and $f''(0) = -1$. With $\varepsilon = 0.3$ the rectangle gives $1 - 0.09/24 = 0.996250$, against the exact $0.996254$ of @ex:dlt-sift-three. The Gaussian gives $1 - 0.045 = 0.955$, against $0.955997$. The rest is of the fourth order in $\varepsilon$.

(e) The Lorentzian falls as $1/x^2$, so the mean of $x^2$ under it diverges and (b) has no finite second term. Its error is of the first order instead: for $\cos x$ the exact result is $e^{-\varepsilon} = 1 - \varepsilon + \cdots$, which is why $0.740818$ lies so far from $1$.
:::

::: answer exr:dlt-scale-proof
(a) The swap of the limits turns $1/a$ into $1/|a|$. (b) $e^2/2 = 3.694528$. (c) The function $ax$ has one zero, at $x = 0$, with $|g'| = |a|$.
:::

::: solution exr:dlt-scale-proof
(a) Put $u = ax$ with $a < 0$, so $\mathrm{d}x = \mathrm{d}u/a$. As $x$ runs from $-\infty$ to $\infty$, $u$ runs from $\infty$ to $-\infty$:
$$ \int_{-\infty}^{\infty}f(x)\,\delta(ax)\,\mathrm{d}x = \frac{1}{a}\int_{\infty}^{-\infty}f(u/a)\,\delta(u)\,\mathrm{d}u = -\frac{1}{a}\int_{-\infty}^{\infty}f(u/a)\,\delta(u)\,\mathrm{d}u = \frac{f(0)}{|a|} . $$
The sign of $a$ goes into the order of the limits, and turning them back gives the minus sign that makes $-1/a = 1/|a|$.

(b) $\delta(4 - 2x) = \delta(-2(x - 2)) = \delta(x - 2)/2$, so the integral is $e^2/2 = 3.694528$.

(c) The function $g(x) = ax$ has the single simple zero $x = 0$, where $g' = a$. The sum of @eq:dlt-composite has one term, $\delta(x)/|a|$, which is @eq:dlt-scale.
:::

::: answer exr:dlt-energy-shell
(b) $2m/p_0 = 2/v$. (c) The electron has $v = \qty{5.931e5}{m/s}$, and the integral is \qty{3.372e-6}{s/m}.
:::

::: solution exr:dlt-energy-shell
(a) As a function of $p$, $g(p) = E - p^2/2m$ has the zeros $p = \pm p_0$ with $p_0 = \sqrt{2mE}$. Its slope there is $g'(\pm p_0) = \mp p_0/m$, of size $p_0/m$. By @eq:dlt-composite,
$$ \delta(E - p^2/2m) = \frac{m}{p_0}\bigl[\delta(p - p_0) + \delta(p + p_0)\bigr] , $$
and the sifting rule gives $m[f(p_0) + f(-p_0)]/p_0$.

(b) With $f = 1$ the result is $2m/p_0$. Since $p_0 = mv$, this is $2/v$. The formula counts the momenta in a small step $\mathrm{d}E$ of energy. Since $\mathrm{d}E = v\,\mathrm{d}p$, the step covers $\mathrm{d}p = \mathrm{d}E/v$ on each of the two sides. A slow particle therefore has a wider range of momentum in the same step of energy.

(c) For an electron of \qty{1.0}{eV}, $v = \sqrt{2E/m_\mathrm{e}} = \sqrt{2\times\qty{1.602e-19}{J}/\const[4]{m_e}} = \qty{5.931e5}{m/s}$, and $2/v = \qty{3.372e-6}{s/m}$. The units check: $\delta(E)$ is in \unit{J^{-1}} and $\mathrm{d}p$ in \unit{kg.m/s}, and \unit{kg.m/s} divided by \unit{J} is \unit{s/m}.
:::

::: answer exr:dlt-kinks
(a) $|x| = x[2\Theta(x) - 1]$, with $|x|' = 2\Theta(x) - 1$ and $|x|'' = 2\delta(x)$. (b) $f' = \delta(x) - \Theta(x)\,e^{-x}$. (c) $1 - 1 = 0$, which is $f(\infty) - f(-\infty)$.
:::

::: solution exr:dlt-kinks
(a) $|x|$ is $-x$ for $x < 0$ and $x$ for $x > 0$, so $|x| = x[2\Theta(x) - 1]$. The product rule gives $|x|' = 2\Theta(x) - 1 + 2x\,\delta(x)$, and $x\,\delta(x) = 0$, since the sifting rule gives it the value $0$ at $x = 0$. The derivative is the sign of $x$, a step of height $2$. Its derivative is $|x|'' = 2\delta(x)$, a delta whose weight is the height of the jump.

(b) The product rule gives $f' = \delta(x)\,e^{-x} - \Theta(x)\,e^{-x}$. The factor $e^{-x}$ next to the delta may be replaced by its value $1$ at $x = 0$, so $f' = \delta(x) - \Theta(x)\,e^{-x}$. The delta records the jump from $0$ to $1$ at the origin, and the second term the fall after it.

(c) $\int_{-\infty}^{\infty}f'\,\mathrm{d}x = 1 - \int_0^{\infty}e^{-x}\,\mathrm{d}x = 1 - 1 = 0$, and $f(\infty) - f(-\infty) = 0 - 0 = 0$. Without the delta the integral would be $-1$, and the rule $\int f' = f(\infty) - f(-\infty)$ would fail.
:::

::: answer exr:dlt-shell-charge
(a) $\sigma = Q/4\pi R^2$. (b) $\sigma = \qty{3.183e-8}{C/m^2}$, which is \qty{31.8}{nC/m^2}. (c) The jump is \qty{3595}{V/m}, the whole field outside, since the field inside is zero. (d) $\rho = \sigma\,\delta(z)$.
:::

::: solution exr:dlt-shell-charge
(a) The charge is the volume integral of the density in spherical coordinates, $\int_0^{\infty}\sigma\,\delta(r - R)\,4\pi r^2\,\mathrm{d}r = 4\pi R^2\sigma$. Setting this to $Q$ gives $\sigma = Q/4\pi R^2$, the charge per unit area of the shell. The delta $\delta(r - R)$ is in \unit{m^{-1}}, so $\sigma$ is in \unit{C/m^2}, as it should be.

(b) $\sigma = \qty{1.0e-9}{C}/(4\pi\times(\qty{0.050}{m})^2) = \qty{3.183e-8}{C/m^2}$.

(c) $\sigma/\varepsilon_0 = \qty{3.183e-8}{C/m^2}/\const[4]{epsilon_0} = \qty{3595}{V/m}$. The field at the outer face is $Q/4\pi\varepsilon_0 R^2 = \qty{1.0e-9}{C}/(4\pi\times\const[4]{epsilon_0}\times(\qty{0.050}{m})^2) = \qty{3595}{V/m}$ too. The two agree because the field inside the shell is zero, so the whole field outside is the jump.

(d) The sheet holds the charge $\sigma$ on each unit of area of the plane $z = 0$, so $\rho = \sigma\,\delta(z)$. Its integral over $z$ through the sheet gives back $\sigma$.
:::

::: hint exr:dlt-yukawa
In (a), $r f = e^{-r/\lambda}$, whose second derivative is easy. In (b), the flux is $4\pi R^2$ times the radial derivative of $e^{-r/\lambda}/r$ at $R$. In (c), compare the volume integral over a small ball of the smooth part found in (a) with the flux of (b).
:::

::: answer exr:dlt-yukawa
(a) $e^{-r/\lambda}/(\lambda^2 r)$ for $r > 0$. (b) $-4\pi(1 + R/\lambda)\,e^{-R/\lambda}$, which tends to $-4\pi$. (d) For $\lambda = 1$ and $R = 1$ both sides give $-8\pi/e = -9.2458$.
:::

::: solution exr:dlt-yukawa
(a) With $f = e^{-r/\lambda}/r$, $rf = e^{-r/\lambda}$ and $\mathrm{d}^2(rf)/\mathrm{d}r^2 = e^{-r/\lambda}/\lambda^2$. Dividing by $r$ gives $\nabla^2 f = e^{-r/\lambda}/(\lambda^2 r)$ for $r > 0$. It is positive, while $\nabla^2(1/r)$ is zero there.

(b) The radial derivative is $\mathrm{d}f/\mathrm{d}r = -e^{-r/\lambda}(1/r^2 + 1/\lambda r)$. Multiplied by the area $4\pi R^2$, the flux out of the sphere is
$$ \Phi(R) = -4\pi\Bigl(1 + \frac{R}{\lambda}\Bigr)e^{-R/\lambda} , $$
and as $R$ shrinks it tends to $-4\pi$, the same as for $1/r$. Near the origin the screening has not yet acted.

(c) The smooth part of (a) has the integral $\int_0^R e^{-r/\lambda}/(\lambda^2 r)\,4\pi r^2\,\mathrm{d}r = 4\pi[1 - (1 + R/\lambda)e^{-R/\lambda}]$ over a ball of radius $R$. This tends to zero as $R$ shrinks, while by the divergence theorem the whole integral of $\nabla^2 f$ is the flux, which tends to $-4\pi$. Something of the weight $-4\pi$ must sit at the origin, as for $1/r$ in @eq:dlt-laplacian, so $\nabla^2 f = e^{-r/\lambda}/(\lambda^2 r) - 4\pi\,\delta^3(\mathbf{r})$.

(d) For $\lambda = 1$ the right side of (c) has the volume integral $4\pi[1 - (1 + R)e^{-R}] - 4\pi = -4\pi(1 + R)\,e^{-R}$, which is the flux of (b). For $R = 1$ both are $-8\pi/e = -9.2458$, and @fig:dlt-exr-yukawa shows the flux for every $R$.
:::

::: answer exr:dlt-rect-tap
(a) $|\sin(\omega\tau/2)/(\omega\tau/2)|$. (b) To \qty{78.1}{Hz}, against \qty{103.6}{Hz} for the half sine. (c) $0.133$ for the rectangle and $0.443$ for the half sine, so the half sine starts the note more strongly.
:::

::: solution exr:dlt-rect-tap
(a) The rectangle of height $J/\tau$ and length $\tau$ has the transform $J\operatorname{sinc}(\omega\tau/2)$ times a phase (Chapter 3), so $|\tilde{F}|/J = |\sin(\omega\tau/2)/(\omega\tau/2)|$.

(b) The sinc is $0.99$ where $x = \omega\tau/2 = 0.2453$, so $\omega\tau = 0.4906$ and $\nu = 0.4906/(2\pi\times\qty{1.0}{ms}) = \qty{78.1}{Hz}$. The half sine stays flat to $\omega\tau = 0.6510$, which is \qty{103.6}{Hz}. The rectangle keeps more of its force near its ends, so its rms width is $\tau/\sqrt{12} = \qty{0.289}{ms}$, against \qty{0.218}{ms} for the half sine. A wider pulse has a narrower spectrum.

(c) At \qty{880}{Hz}, $\omega\tau/2 = \pi\times 0.88 = 2.765$, and the rectangle gives $\sin(2.765)/2.765 = 0.133$. The half sine gives $0.443$ (@ex:dlt-click). The rectangle has its first zero at \qty{1.0}{kHz}, close to the note. So it pushes the note of the glass about three times less than the half sine.
:::

::: answer exr:dlt-cos-squared
(a) $\pi\,\delta(\omega) + \tfrac{\pi}{2}\delta(\omega - 2\omega_0) + \tfrac{\pi}{2}\delta(\omega + 2\omega_0)$. (b) At $0$ with the weight $\pi$, and at $\pm 2\omega_0$ with the weight $\pi/2$ each. (c) At \qty{100}{Hz}.
:::

::: solution exr:dlt-cos-squared
(a) $\cos^2\omega_0 t = \tfrac{1}{2} + \tfrac{1}{2}\cos 2\omega_0 t$. The constant $1/2$ has the transform $\tfrac{1}{2}\times 2\pi\,\delta(\omega) = \pi\,\delta(\omega)$. By @eq:dlt-cosine with $2\omega_0$, the second term gives $\tfrac{\pi}{2}\delta(\omega - 2\omega_0) + \tfrac{\pi}{2}\delta(\omega + 2\omega_0)$.

(b) There are three lines: one at zero frequency of the weight $\pi$, the mean brightness, and two at $\pm 2\omega_0$ of the weight $\pi/2$ each.

(c) The brightness has no line at $\omega_0$ itself. It flickers at $2\omega_0$, which is \qty{100}{Hz}, because the current is as strong on its negative half cycles as on its positive ones.
:::

::: hint exr:dlt-poisson
In (a), $\int f(t)\,e^{i\omega t}\,\mathrm{d}t = \tilde{f}(-\omega)$, and the sum over $m$ runs over positive and negative $m$ alike. In (c), only the terms $m = \pm 1$ matter.
:::

::: answer exr:dlt-poisson
(c) For $\sigma = 1$ the sum is $2.506628288$, larger than $\sqrt{2\pi} = 2.506628275$ by $1.3\times 10^{-8}$. For $\sigma = 0.5$ the sum is $1.271342$, larger than $1.253314$ by $1.44\,\%$. (d) A sum of samples once per unit gives the area of a Gaussian well when $\sigma$ is about $1$ or more.
:::

::: solution exr:dlt-poisson
(a) Multiply @eq:dlt-comb, with $T_\mathrm{s} = 1$ and $\omega_\mathrm{s} = 2\pi$, by $f(t)$ and integrate. On the left the sifting rule gives $\sum_n f(n)$. On the right each term gives $\int f(t)\,e^{2\pi imt}\,\mathrm{d}t = \tilde{f}(-2\pi m)$. Since $m$ runs over all whole numbers, $\sum_m\tilde{f}(-2\pi m) = \sum_m\tilde{f}(2\pi m)$, and
$$ \sum_n f(n) = \sum_m\tilde{f}(2\pi m) . $$

(b) The Gaussian has $\tilde{f}(\omega) = \sigma\sqrt{2\pi}\,e^{-\sigma^2\omega^2/2}$ (Chapter 3). At $\omega = 2\pi m$ this is $\sigma\sqrt{2\pi}\,e^{-2\pi^2\sigma^2 m^2}$, which gives the stated sum.

(c) The term $m = 0$ is $\sigma\sqrt{2\pi}$, the area of the Gaussian, and the terms $m = \pm 1$ add $2\sigma\sqrt{2\pi}\,e^{-2\pi^2\sigma^2}$. For $\sigma = 1$ they add $2\times 2.5066\times e^{-19.74} = 1.3\times 10^{-8}$, so the sum $2.506628288$ is larger than $\sqrt{2\pi} = 2.506628275$ by that much. For $\sigma = 0.5$ they add $2\times 1.2533\times e^{-4.935} = 0.018027$, so the sum is $1.271342$, larger than $1.253314$ by $1.44\,\%$.

(d) The sum of the samples is an estimate of the area, and the copies of the spectrum at $2\pi m$ are its error. This is @eq:ftr-copies of Chapter 3 at $\omega = 0$. Sampling once per unit is good when the transform is small at $2\pi$, so for a Gaussian of $\sigma$ near $1$ the error is tiny. For $\sigma = 0.5$ the samples are too sparse, and @fig:dlt-exr-poisson shows the copies that overlap.
:::
