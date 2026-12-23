---
title: The rules
---

Must each new pulse be integrated from the start? No: a short table of transforms goes a long way once a handful of rules is known. Each rule says what happens to the spectrum when the pulse is moved, stretched, differentiated or smeared. Each follows from @eq:ftr-transform in a line or two. Together they turn many new transforms into old ones, and they turn a linear equation in the time into algebra in the frequency.

## Linearity, shift and modulation

The first rule comes from the integral itself. The transform is linear: the transform of $af + bg$ is $a\tilde{f} + b\tilde{g}$ for any constants $a$ and $b$, because the integral is.

What does a delay do to the spectrum? A pulse delayed by $t_0$ is $f(t - t_0)$. With $u = t - t_0$,
$$ \int f(t - t_0)\,e^{-i\omega t}\,\mathrm{d}t = e^{-i\omega t_0}\int f(u)\,e^{-i\omega u}\,\mathrm{d}u = e^{-i\omega t_0}\,\tilde{f}(\omega) . $$ {#eq:ftr-shift}
A delay leaves the size of the spectrum as it was. It turns the phase of each frequency by $-\omega t_0$, an angle that grows in proportion to the frequency (@fig:ftr-shift). The size $|\tilde{f}|$ tells what frequencies a pulse holds; the phase tells, among other things, when the pulse happens.

::: figure fig:ftr-shift {fig=f4-03-shift width=1}
A delay changes only the phase. (a) The Gaussian pulse $e^{-t^2/2\sigma^2}$ (dashed) and the same pulse delayed by $t_0 = 3\sigma$ (ink), against $t/\sigma$. (b) The transform of the delayed pulse, divided by $\sigma\sqrt{2\pi}$, against $\sigma\omega$: its real part (accent) swings inside the size $e^{-\sigma^2\omega^2/2}$ and its negative (dashed); the size is the size of the transform of the pulse without the delay. The real part is $e^{-\sigma^2\omega^2/2}\cos 3\sigma\omega$, zero at $\sigma\omega = \pi/6$, $\pi/2$, $5\pi/6$ and so on.
:::

The same step in the frequency gives the modulation rule. A pulse multiplied by $e^{i\omega_0 t}$ has the transform $\tilde{f}(\omega - \omega_0)$: the whole spectrum moves to $\omega_0$. A real carrier, $f(t)\cos\omega_0 t$, is half of $e^{i\omega_0 t}$ plus half of $e^{-i\omega_0 t}$, so
$$ f(t)\cos\omega_0 t \quad\longrightarrow\quad \tfrac{1}{2}\tilde{f}(\omega - \omega_0) + \tfrac{1}{2}\tilde{f}(\omega + \omega_0) . $$ {#eq:ftr-modulation}
A tone switched on for the time $\tau$ is a rectangle times a cosine. Its spectrum is the sinc of the rectangle, moved to $\pm\omega_0$. This is a band round the tone, with its first zeros at $\pm 1/\tau$ from it in the frequency.

## Scaling

Play a recording twice as fast, and each note comes out an octave higher. The pulse $f(at)$, with $a > 0$, is $f$ squeezed in time by the factor $a$. With $u = at$,
$$ \int f(at)\,e^{-i\omega t}\,\mathrm{d}t = \frac{1}{a}\int f(u)\,e^{-i(\omega/a)u}\,\mathrm{d}u = \frac{1}{a}\,\tilde{f}\Bigl(\frac{\omega}{a}\Bigr) . $$ {#eq:ftr-scaling}
For $a < 0$ the limits swap and the factor becomes $1/|a|$. A pulse squeezed in time by a factor $a$ has a spectrum stretched by the same factor $a$ and lowered by it (@fig:ftr-scaling). This is the trade of @sec:ftr-pulses in its general form: no shape escapes it.

::: figure fig:ftr-scaling {fig=f4-03-scaling width=1}
A pulse played twice as fast. (a) The Gaussian pulse $f(t) = e^{-t^2/2\sigma^2}$ (ink) and $f(2t)$ (accent), against $t/\sigma$. (b) Their transforms, divided by $\sigma\sqrt{2\pi}$, against $\sigma\omega$: the transform of $f(2t)$ is $\tfrac{1}{2}e^{-\sigma^2\omega^2/8}$, half as tall and twice as wide. The dots mark where each has fallen to $e^{-1/2} = 0.607$ of its peak, at $\sigma\omega = 1$ and $2$.
:::

## Derivatives

Why does the transform make differential equations easy? Differentiate the inverse @eq:ftr-inverse under the integral sign. Each part $e^{i\omega t}$ gives $i\omega\,e^{i\omega t}$, so
$$ f'(t) \quad\longrightarrow\quad i\omega\,\tilde{f}(\omega) , \qquad f^{(n)}(t) \quad\longrightarrow\quad (i\omega)^n\,\tilde{f}(\omega) . $$ {#eq:ftr-derivative}
In the frequency, a derivative is a product. The rule holds when $f$ goes to zero at $\pm\infty$ and $f'$ has a transform. So a linear equation with constant coefficients becomes an equation of algebra: the oscillator $m(\ddot{x} + 2\gamma\dot{x} + \omega_0^2 x) = F(t)$ of @sec:ctr-response becomes $m(-\omega^2 + 2i\gamma\omega + \omega_0^2)\tilde{x} = \tilde{F}$, so $\tilde{x} = \chi(\omega)\tilde{F}$, with the response @eq:ctr-oscillator-response. The rule runs the other way too: $t f(t)$ has the transform $i\,\mathrm{d}\tilde{f}/\mathrm{d}\omega$ (@exr:ftr-gauss-ode).

The derivative rule also explains the tails of a spectrum. If $f$ and its first $n - 1$ derivatives are continuous, and the $n$th derivative jumps, $\tilde{f}$ falls as $1/\omega^{n + 1}$. The rectangle jumps, and its spectrum falls as $1/\omega$. The triangle of the next part has corners, so its spectrum falls as $1/\omega^2$. The Gaussian has no corner in any derivative, and its spectrum falls faster than any power (@fig:ftr-tails).

::: figure fig:ftr-tails {fig=f4-03-tails width=0.8}
The tails of three spectra, on logarithmic axes, against $\nu\tau = \omega\tau/2\pi$ from $0.1$ to $20$. The rectangle of the length $\tau$, $|\operatorname{sinc}(\pi\nu\tau)|$ (ink), falls as $1/\nu$; the triangle of the base $2\tau$, $\operatorname{sinc}^2(\pi\nu\tau)$ (accent), falls as $1/\nu^2$; the Gaussian with $\sigma = \tau/2$, $e^{-(\pi\nu\tau)^2/2}$ (dashed), drops below $10^{-6}$ before $\nu\tau = 1.7$. Each is divided by its value at $\nu = 0$, and the dips go down to the zeros of the sinc.
:::

## Convolution

A blurred photograph, a smoothed record and the answer of a circuit to a long push are all made in the same way. The convolution of two functions is
$$ (f * g)(t) = \int_{-\infty}^{\infty} f(t')\,g(t - t')\,\mathrm{d}t' . $$ {#eq:ftr-convolution}
Each value of $f$ at $t'$ puts a copy of $g$, shifted to $t'$ and weighted by $f(t')$, and the copies add up. The answer of a linear system to a push has this form (@eq:ctr-superposition). It is the push $F$ smeared by the answer $G$ to a single kick. The transform turns this smearing into a product. Insert $g(t - t') = (1/2\pi)\int\tilde{g}(\omega)e^{i\omega(t - t')}\,\mathrm{d}\omega$ and do the integral over $t'$ first, which gives $\tilde{f}(\omega)$:
$$ \widetilde{f * g}(\omega) = \tilde{f}(\omega)\,\tilde{g}(\omega) . $$ {#eq:ftr-convolution-rule}
For the oscillator this is $\tilde{x} = \chi\tilde{F}$ again, since $\chi$ is the transform of $G$ (@eq:ctr-chi-from-g).

Two rectangles of the length $\tau$ and the height $1$ show the rule at work. Slide one across the other. The overlap grows from zero to $\tau$ as the shift goes from $-\tau$ to $0$, and falls back to zero at $\tau$. The convolution is a triangle of the base $2\tau$ and the height $\tau$, and its transform is the square of @eq:ftr-rect,
$$ \tau^2\operatorname{sinc}^2\frac{\omega\tau}{2} , $$
positive everywhere, with the same zeros as the sinc and with tails that fall as $1/\omega^2$ (@fig:ftr-convolution).

::: figure fig:ftr-convolution {fig=f4-03-convolution width=1 interactive=convolution-slide}
Two rectangles convolved. (a) A rectangle of the length $\tau$ (ink) and a copy shifted by $t = 0.4\tau$ (accent); their overlap (shaded) has the area $0.6\tau$. (b) The convolution, the overlap against the shift $t/\tau$: a triangle from $-1$ to $1$ with the peak $\tau$, and the point for $t = 0.4\tau$ (dot). (c) The transforms against $\omega\tau/2\pi$, divided by $\tau$ and by $\tau^2$: the sinc of the rectangle (ink), which changes sign, and the sinc squared of the triangle (accent), which does not. In the moving figure, the slider sets the shift $t$, and the dot traces the triangle as the overlap grows and shrinks. It leaves out panel (c), which does not depend on the shift.
:::

::: example ex:ftr-running-mean (Smoothing by a running mean)
A data logger replaces each reading by the mean of the signal over the last $\tau = \qty{1.0}{ms}$. By what factor does this change a hum at \qty{50}{Hz}, a tone at \qty{1.0}{kHz} and a tone at \qty{1.5}{kHz}?

*Estimate.* A mean over \qty{1}{ms} hardly touches a hum whose period is \qty{20}{ms}. It wipes out a tone whose period is \qty{1}{ms}, since a whole period averages to zero.

*Solution.* The running mean is the convolution of the signal with $g(t) = 1/\tau$ for $0 \le t \le \tau$, zero elsewhere. The integral $\int g(t')s(t - t')\,\mathrm{d}t'$ is the mean of $s$ over the last $\tau$. By @eq:ftr-rect and the shift @eq:ftr-shift by $\tau/2$, $\tilde{g}(\omega) = e^{-i\omega\tau/2}\operatorname{sinc}(\omega\tau/2)$. By @eq:ftr-convolution-rule each frequency of the signal is multiplied by $\tilde{g}$. Its size is multiplied by $|\operatorname{sinc}(\omega\tau/2)|$, and its phase is delayed by $\tau/2$, the middle of the window. With $\omega\tau/2 = \pi\nu\tau$ for a frequency $\nu$:
$$ \operatorname{sinc}(0.05\pi) = 0.995893 , \qquad \operatorname{sinc}(\pi) = 0 , \qquad \operatorname{sinc}(1.5\pi) = -0.212207 . $$
The hum keeps $99.6\,\%$ of its size, and the tone at \qty{1.0}{kHz} is removed. The tone at \qty{1.5}{kHz} keeps $21.2\,\%$ of its size, with its sign turned over.

*Check.* At $\nu = \qty{1.5}{kHz}$ the window holds one and a half periods. The whole period averages to zero. The half period that is left has the mean $2/\pi$ of the peak, spread over three half periods: $(2/\pi)/3 = 0.212207$.
:::

## Parseval's identity and the energy spectrum

Does a pulse carry the same energy when we count it frequency by frequency? It does. The energy of a signal, in the sense of $\int|f|^2\,\mathrm{d}t$, can be computed in the time or in the frequency. Write $|f|^2 = f\bar{f}$, put the inverse @eq:ftr-inverse for $f$, and do the integral over $t$ first; it gives $\overline{\tilde{f}(\omega)}$, and
$$ \int_{-\infty}^{\infty}|f(t)|^2\,\mathrm{d}t = \frac{1}{2\pi}\int_{-\infty}^{\infty}|\tilde{f}(\omega)|^2\,\mathrm{d}\omega . $$ {#eq:ftr-parseval}
This is Parseval's identity, also called Plancherel's theorem (math3:N8). The function $|\tilde{f}(\omega)|^2/2\pi$ is the energy spectrum: the energy that the pulse carries in each unit band of $\omega$. For a voltage across a resistor $R$, $\int|f|^2\,\mathrm{d}t/R$ is the energy in joules, and the energy spectrum says how it splits between the frequencies.

::: example ex:ftr-parseval (The energy of a decay in a band)
A wave $e^{-\gamma t}e^{i\omega_0 t}$, for $t \ge 0$, passes a filter that keeps only the frequencies with $|\omega - \omega_0| < \gamma$. What fraction of the energy gets through? What fraction gets through a filter three times as wide?

*Estimate.* The Lorentzian @eq:ftr-lorentzian is at half its peak at the edges of the first band, and its tails fall slowly. About half of the energy should get through.

*Solution.* In the time, $\int_0^\infty e^{-2\gamma t}\,\mathrm{d}t = 1/(2\gamma)$. In the frequency, with $u = \omega - \omega_0$ and $\int\mathrm{d}u/(\gamma^2 + u^2) = (1/\gamma)\arctan(u/\gamma)$,
$$ \frac{1}{2\pi}\int_{-\infty}^{\infty}\frac{\mathrm{d}u}{\gamma^2 + u^2} = \frac{1}{2\pi}\,\frac{\pi}{\gamma} = \frac{1}{2\gamma} , $$
the same, as @eq:ftr-parseval demands. The band $|u| < \gamma$ holds $(1/2\pi)(2/\gamma)\arctan 1 = 1/(4\gamma)$, which is half of the energy, $0.5$. The band $|u| < 3\gamma$ holds the fraction $(2/\pi)\arctan 3 = 0.795167$.

*Check.* As the band grows, $(2/\pi)\arctan(u/\gamma)$ goes to $1$, but slowly. Even a band of $\pm 10\gamma$ lets only $0.937$ of the energy through, because the tails of a Lorentzian fall only as $1/u^2$.
:::

::: figure fig:ftr-parseval {fig=f4-03-parseval width=1}
Parseval's identity for the decay of @ex:ftr-parseval. (a) $|f|^2 = e^{-2\gamma t}$ against $\gamma t$; the shaded area is $1/(2\gamma)$. (b) The energy spectrum $|\tilde{f}|^2/2\pi$ against $(\omega - \omega_0)/\gamma$, in units of $1/\gamma^2$; the total area is again $1/(2\gamma)$, and the band $|\omega - \omega_0| < \gamma$ (shaded) holds half of it.
:::

::: check chk:ftr-rules
1. A pulse has the transform $\tilde{f}$. What is the transform of the same pulse delayed by \qty{2}{ms}? Of the pulse played twice as fast?
2. Find the transform of $f''$ in terms of $\tilde{f}$.
3. A rectangle of the length \qty{1}{ms} is convolved with itself. What is the base of the triangle, and where is its transform first zero?
4. A pulse has $\int|f|^2\,\mathrm{d}t = \qty{2.0e-3}{V^2 s}$. What is $\int|\tilde{f}|^2\,\mathrm{d}\omega$?
:::
