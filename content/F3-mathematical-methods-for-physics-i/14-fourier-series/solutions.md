---
title: Solutions
---

## Check yourself

::: answer chk:fsr-ready
1. $\int_0^{2\pi} (1 + \cos 2x)/2\,\mathrm{d}x = \pi$, because the cosine has the mean zero over its two periods.
2. $\cos(a - b) = \cos a\cos b + \sin a\sin b$ and $\cos(a + b) = \cos a\cos b - \sin a\sin b$. Subtract the second from the first: $\cos(a - b) - \cos(a + b) = 2\sin a\sin b$.
3. $\cos\theta = (e^{i\theta} + e^{-i\theta})/2$.
4. $T = 1/\qty{50}{Hz} = \qty{20}{ms}$ and $\omega = 2\pi \times \qty{50}{Hz} = \qty{314}{rad/s}$.
5. A geometric series with the ratio $1/4$: $1/(1 - 1/4) = 4/3$.
:::

::: answer chk:fsr-periodic
1. $f = 1/\qty{2.5}{ms} = \qty{400}{Hz}$, and the third harmonic is at \qty{1200}{Hz}.
2. Yes: both terms repeat after $2\pi/\omega$. No: the frequencies are in the ratio $\pi$, which is not a ratio of whole numbers, so the two terms never repeat together.
3. $A_1 = \sqrt{3^2 + 4^2} = 5$ and $\tan\varphi_1 = 4/3$, so $\varphi_1 = 53.1^\circ$: $5\cos(\omega t - 53.1^\circ)$.
:::

::: answer chk:fsr-coefficients
1. $a_0$ is twice the mean: $2 \times \qty{5}{V} \times 1/4 = \qty{2.5}{V}$.
2. Even, because $(-t)^2 = t^2$. All the $b_n$ are zero.
3. $c_3 = (a_3 - ib_3)/2$, so $a_3 = 0.4$ and $b_3 = 0.2$. $A_3 = \sqrt{0.16 + 0.04} = 0.447$.
:::

::: answer chk:fsr-three-waves
1. $S_3(0) = (8/\pi^2)(1 + 1/9) = 0.901$, so the error is $0.099$. This is the largest error of $S_3$, at the corner.
2. No jump, because a jump gives $1/n$. No corner either, because a corner gives $1/n^2$. The slope is smooth, but the curvature jumps.
3. Only the constant: $a_0/2$ goes from 0 to $-A$. The harmonics stay the same.
:::

::: answer chk:fsr-gibbs
1. The jump is \qty{4}{V}, so the overshoot is $0.0895 \times \qty{4}{V} = \qty{0.36}{V}$, and the peak is about \qty{2.36}{V}.
2. $t = T/(2 \times 100) = \qty{10}{ms}/200 = \qty{50}{\micro s}$.
3. No. The triangle has no jump, so the error of its partial sums gets smaller everywhere as $N$ grows. Its largest error, at the corners, goes to zero.
:::

::: answer chk:fsr-power
1. $\overline{s^2} = 3^2 + 4^2/2 = \qty{17}{V^2}$, and the mean power is $\qty{17}{V^2}/\qty{2}{\ohm} = \qty{8.5}{W}$.
2. $A_7/A_1 = 10^{-26/20} = 0.050$, about $1/20$.
3. The sum leaves out 1 percent of the power, so its rms error is $\sqrt{0.01} = 0.10$ of the rms value of the signal.
:::

::: answer chk:fsr-seasons
1. $A_1\cos(\omega t - \varphi_1)$ with $\tan\varphi_1 = 2.80/(-0.86)$ and $\cos\varphi_1 < 0$, so $\varphi_1 = 107^\circ$. The peak is at $107/360$ of a year, 3.6 months after the start of the year, in the middle of April.
2. Only the harmonic 1. For the harmonic 2, the cosine is zero at each of the 4 samples, so you can find $b_2$ but not $a_2$. Each higher harmonic gives the same samples as a lower one.
3. The rise is not periodic. Within each year it is a ramp of about \qty{2.5}{µmol/mol}, and the harmonics of one year take it as a sawtooth. It would change $b_1$ by about \qty{0.8}{µmol/mol}, and it would put a small part into each harmonic.
:::

## Signals and coefficients

::: answer exr:fsr-harmonics
(a) $T = \qty{20}{ms}$ and $f = \qty{50}{Hz}$. (b) The harmonic 1 with $A_1 = \qty{3}{V}$, $\varphi_1 = 0$, and the harmonic 3 with $A_3 = \qty{4}{V}$, $\varphi_3 = 90^\circ$. (c) $\overline{s^2} = \qty{16.5}{V^2}$ and \qty{1.65}{W}.
:::

::: solution exr:fsr-harmonics
(a) $100\pi t = \omega t$ gives $\omega = \qty{314}{rad/s}$, $f = \qty{50}{Hz}$ and $T = \qty{20}{ms}$. The term $300\pi t$ is $3\omega t$.

(b) The constant is $a_0/2 = \qty{2}{V}$. The harmonic 1 has $a_1 = 3$ and $b_1 = 0$, so $A_1 = \qty{3}{V}$ and $\varphi_1 = 0$. The harmonic 3 has $a_3 = 0$ and $b_3 = 4$, so $A_3 = \qty{4}{V}$ and $\varphi_3 = 90^\circ$: $4\sin 3\omega t = 4\cos(3\omega t - 90^\circ)$. The harmonic 2 is missing.

(c) By @eq:fsr-parseval, $\overline{s^2} = 2^2 + 3^2/2 + 4^2/2 = \qty{16.5}{V^2}$. The mean power is $\overline{s^2}/R = \qty{1.65}{W}$.
:::

::: answer exr:fsr-missing-fundamental
(a) \qty{10}{ms}. (b) The harmonics 2, 3 and 4 of \qty{100}{Hz}. (c) The period.
:::

::: solution exr:fsr-missing-fundamental
(a) The sines repeat after \qty{5}{ms}, \qty{3.33}{ms} and \qty{2.5}{ms}. The first time at which all three repeat is \qty{10}{ms}, after 2, 3 and 4 of their periods.

(b) The sum has the period \qty{10}{ms}, so its fundamental is \qty{100}{Hz}, and the three sines are its harmonics 2, 3 and 4. The harmonic 1 has the amplitude zero.

(c) The ear hears the period of the sound, \qty{10}{ms}, as the pitch \qty{100}{Hz}. The pitch is not the lowest component, here \qty{200}{Hz}, and not the highest one. A small speaker in a phone uses this: it cannot play the low fundamental of a male voice, but you still hear the voice at its pitch.
:::

::: answer exr:fsr-full-wave
(a) $T = \qty{10}{ms}$, $f = \qty{100}{Hz}$. (b) Even, so all $b_n = 0$. (c) $a_1 = -0.424\,V_0$, $a_2 = -0.085\,V_0$. (d) $8/\pi^2 = 81$ percent.
:::

::: solution exr:fsr-full-wave
(a) The arches repeat each half period of the mains: $T = \qty{10}{ms}$, so the fundamental of the output is \qty{100}{Hz}.

(b) $\lvert\sin(-x)\rvert = \lvert\sin x\rvert$, so the output is even, and all $b_n$ are zero.

(c) With $x = \omega_0 t$ and $\omega_0 = 2\pi \times \qty{50}{Hz}$, one period of the output is $0 < x < \pi$, and there $\lvert\sin x\rvert = \sin x$. The mean is $(1/\pi)\int_0^\pi V_0\sin x\,\mathrm{d}x = 2V_0/\pi = 0.637\,V_0$. The harmonic $n$ of the output is $\cos 2nx$, so
$$ a_n = \frac{2}{\pi}\int_0^\pi V_0\sin x\cos 2nx\,\mathrm{d}x = \frac{V_0}{\pi}\int_0^\pi \left[\sin(1 + 2n)x + \sin(1 - 2n)x\right]\mathrm{d}x = \frac{V_0}{\pi}\left(\frac{2}{1 + 2n} + \frac{2}{1 - 2n}\right) = -\frac{4V_0}{\pi(4n^2 - 1)} . $$
So $a_1 = -4V_0/(3\pi) = -0.424\,V_0$ at \qty{100}{Hz} and $a_2 = -4V_0/(15\pi) = -0.085\,V_0$ at \qty{200}{Hz}.

(d) $\overline{s^2} = V_0^2/2$, and the constant gives $(2V_0/\pi)^2 = 0.405\,V_0^2$. That is $8/\pi^2 = 81$ percent. The rest is the ripple, which a capacitor after the rectifier makes smaller.
:::

::: answer exr:fsr-pulse
(b) $a_1 = 0.450\,A$, $a_2 = 0.318\,A$, $a_3 = 0.150\,A$, $a_4 = 0$. The harmonics 4, 8, 12 and so on are missing. (c) They all come close to $2A\tau/T$.
:::

::: solution exr:fsr-pulse
(a) The mean is $A\tau/T$, so $a_0/2 = A\tau/T$. The signal is even, so $b_n = 0$. By @eq:fsr-coefficients,
$$ a_n = \frac{2}{T}\int_{-\tau/2}^{\tau/2} A\cos n\omega t\,\mathrm{d}t = \frac{4A}{n\omega T}\sin\frac{n\omega\tau}{2} = \frac{2A}{n\pi}\sin\frac{n\pi\tau}{T} . $$

(b) With $\tau/T = 1/4$: $a_1 = (2A/\pi)\sin 45^\circ = 0.450\,A$, $a_2 = (A/\pi)\sin 90^\circ = 0.318\,A$, $a_3 = (2A/(3\pi))\sin 135^\circ = 0.150\,A$, and $a_4 = (A/(2\pi))\sin 180^\circ = 0$. Each harmonic $n$ that is a multiple of 4 is missing.

(c) For $n\pi\tau/T$ much less than 1, $\sin(n\pi\tau/T)$ is close to $n\pi\tau/T$, so $a_n$ is close to $2A\tau/T$ for each of the first harmonics. A narrow pulse has a flat spectrum up to about the harmonic $T/\tau$. This is why a sharp click contains all the frequencies.
:::

::: answer exr:fsr-shifted-square
(b) $u(t) = (4A/\pi)(\cos\omega t - \tfrac{1}{3}\cos 3\omega t + \tfrac{1}{5}\cos 5\omega t - \dots)$. (c) The same amplitudes $4A/(n\pi)$; the phases change.
:::

::: solution exr:fsr-shifted-square
(a) $u$ is $+A$ for $-T/4 < t < T/4$ and $-A$ for $T/4 < t < 3T/4$, so it is symmetric about $t = 0$.

(b) $\sin n\omega(t + T/4) = \sin(n\omega t + n\pi/2)$. For odd $n$ this is $\cos n\omega t$ if $n = 1, 5, 9, \dots$ and $-\cos n\omega t$ if $n = 3, 7, 11, \dots$ So
$$ u(t) = \frac{4A}{\pi}\left(\cos\omega t - \frac{1}{3}\cos 3\omega t + \frac{1}{5}\cos 5\omega t - \dots\right) . $$

(c) The amplitudes are the same, $4A/(n\pi)$, so the line spectrum and the power are the same. Each phase moves by $n\pi/2$: a shift in time by $\Delta t$ moves the phase of the harmonic $n$ by $n\omega\,\Delta t$.
:::

::: answer exr:fsr-triangle-direct
$a_n = 8A/(n\pi)^2$ for odd $n$ and 0 for even $n \ge 2$, as in @eq:fsr-triangle-series.
:::

::: solution exr:fsr-triangle-direct
The wave is even, so $a_n = (4/T)\int_0^{T/2} s(t)\cos n\omega t\,\mathrm{d}t$, with $s = A(1 - 4t/T)$. By parts,
$$ \int_0^{T/2} A\left(1 - \frac{4t}{T}\right)\cos n\omega t\,\mathrm{d}t = \left[A\left(1 - \frac{4t}{T}\right)\frac{\sin n\omega t}{n\omega}\right]_0^{T/2} + \frac{4A}{T}\int_0^{T/2}\frac{\sin n\omega t}{n\omega}\,\mathrm{d}t . $$
The bracket is zero at both ends. The integral is $(1 - \cos n\pi)/(n\omega)^2$. With $\omega T = 2\pi$,
$$ a_n = \frac{4}{T} \times \frac{4A}{T} \times \frac{1 - \cos n\pi}{n^2\omega^2} = \frac{4A\,(1 - \cos n\pi)}{n^2\pi^2} . $$
For odd $n$, $1 - \cos n\pi = 2$ and $a_n = 8A/(n\pi)^2$. For even $n$ it is 0. The mean of the wave is zero, so $a_0 = 0$.
:::

::: answer exr:fsr-sawtooth
(a) $b_n = (-1)^{n+1}\,2A/(n\pi)$. (b) $\pi/4$. (c) It is the mean of $A$ and $-A$ at the jump.
:::

::: solution exr:fsr-sawtooth
(a) The wave is odd, so $b_n = (4/T)\int_0^{T/2}(2At/T)\sin n\omega t\,\mathrm{d}t$. By parts,
$$ \int_0^{T/2} t\sin n\omega t\,\mathrm{d}t = \left[-\frac{t\cos n\omega t}{n\omega}\right]_0^{T/2} + \int_0^{T/2}\frac{\cos n\omega t}{n\omega}\,\mathrm{d}t = -\frac{T\cos n\pi}{2n\omega} + 0 . $$
So $b_n = (8A/T^2)(-T\cos n\pi)/(2n\omega) = -2A\cos n\pi/(n\pi) = (-1)^{n+1}\,2A/(n\pi)$.

(b) At $t = T/4$ the wave is $A/2$, and $\sin(n\pi/2)$ is $1, 0, -1, 0, \dots$ The series gives $A/2 = (2A/\pi)(1 - 1/3 + 1/5 - \dots)$, so the sum is $\pi/4$, the same as from the square wave in @sec:fsr-three-waves.

(c) At $t = T/2$ each $\sin n\pi$ is zero. The wave jumps there from $A$ to $-A$, and the series gives the mean of the two sides.
:::

## Convergence, overshoot and power

::: answer exr:fsr-parabola
(b) $\pi^2/6 = 1.645$. (c) $\pi^4/90 = 1.0823$. (d) The corners at $t = \pm\pi$.
:::

::: solution exr:fsr-parabola
(a) The mean of $t^2$ on $-\pi < t < \pi$ is $\pi^2/3$, so $a_0/2 = \pi^2/3$. The signal is even, so $b_n = 0$, and $a_n = (2/\pi)\int_0^\pi t^2\cos nt\,\mathrm{d}t$. Integrate by parts twice:
$$ \int_0^\pi t^2\cos nt\,\mathrm{d}t = \left[\frac{t^2\sin nt}{n}\right]_0^\pi - \frac{2}{n}\int_0^\pi t\sin nt\,\mathrm{d}t = 0 - \frac{2}{n} \times \left(-\frac{\pi\cos n\pi}{n}\right) = \frac{2\pi(-1)^n}{n^2} . $$
So $a_n = 4(-1)^n/n^2$.

(b) At $t = \pi$, $\cos n\pi = (-1)^n$, so each term is $4/n^2$: $\pi^2 = \pi^2/3 + 4\sum 1/n^2$, and $\sum 1/n^2 = \pi^2/6 = 1.645$.

(c) The mean of $s^2 = t^4$ is $\pi^4/5$. By @eq:fsr-parseval, $\pi^4/5 = \pi^4/9 + \tfrac{1}{2}\sum 16/n^4$, so $\sum 1/n^4 = (\pi^4/5 - \pi^4/9)/8 = \pi^4/90 = 1.0823$.

(d) The signal has no jump, because it is $\pi^2$ on both sides of $t = \pi$. But its slope jumps there from $2\pi$ to $-2\pi$. This corner gives the rate $1/n^2$.
:::

::: hint exr:fsr-parabola
The signal is even, so only the $a_n$ remain. For $a_n$, integrate $t^2\cos nt$ by parts twice, and use $\sin n\pi = 0$ and $\cos n\pi = (-1)^n$. For (c), the mean of $t^4$ over one period is $\pi^4/5$.
:::

::: answer exr:fsr-clipped
(a) Only odd sine harmonics. (b) $-16.5$ dB. (c) Clipping adds harmonics that the input does not have.
:::

::: solution exr:fsr-clipped
(a) The output is odd, $v(-t) = -v(t)$, so it has only sines. It also has half-wave symmetry, $v(t + T/2) = -v(t)$, so it has only odd harmonics.

(b) $L_3 = 20\log_{10}(0.176/1.171) = 20\log_{10}0.150 = -16.5$ dB.

(c) The input is a pure sine and has no harmonics. The clipped output has the harmonics 3, 5, 7 and more, which a pure tone does not have. With its flat tops the output is closer to a square wave, so it buzzes. With a chord, the many harmonics of the notes clash too.
:::

::: answer exr:fsr-phase
(a) $5/9 = 0.556$ for both. (b) $2\sqrt{2}/3 = 0.943$ for $s_1$ and $4/3$ for $s_2$. (c) $s_2$, by the factor $\sqrt{2} = 1.41$. $s_1$ looks more like a square wave.
:::

::: solution exr:fsr-phase
(a) By @eq:fsr-parseval, $\overline{s^2} = 1/2 + (1/3)^2/2 = 5/9$ for both. The sign of a harmonic does not change its power.

(b) For $s_1$, the derivative is $\cos x + \cos 3x = 2\cos 2x\cos x$. It is zero at $x = \pi/4$ and $x = \pi/2$. $s_1(\pi/4) = (\sqrt{2}/2)(1 + 1/3) = 2\sqrt{2}/3 = 0.943$, and $s_1(\pi/2) = 1 - 1/3 = 2/3$, a dip between two peaks. For $s_2$ the two harmonics both have their maximum at $x = \pi/2$, so $s_2(\pi/2) = 1 + 1/3 = 4/3$.

(c) $s_2$ needs $(4/3)/(2\sqrt{2}/3) = \sqrt{2} = 1.41$ times the range of $s_1$. $s_1$ has the signs of @eq:fsr-square-series, so it is the start of the series of a square wave. Its harmonic 3 lowers the top in the middle and raises its sides, so the top gets flatter.
:::

::: answer exr:fsr-scope
(a) The harmonics 1 to 9, at 2 to \qty{18}{MHz}. (b) About \qty{5.46}{V}, \qty{25}{ns} after the jump. (c) The peak is about the same, \qty{5.45}{V}, but \qty{2.5}{ns} after the jump.
:::

::: solution exr:fsr-scope
(a) The harmonics are at $2n$ MHz, and only the odd ones are there. Below \qty{20}{MHz} are 1, 3, 5, 7 and 9.

(b) For $N = 9$ the overshoot is 0.091 of the jump, as in @sec:fsr-gibbs: $0.091 \times \qty{5}{V} = \qty{0.46}{V}$, so the screen shows about \qty{5.46}{V}. The period is \qty{0.5}{\micro s}, and the first peak is at $T/(2 \times 10) = \qty{25}{ns}$ after the jump.

(c) The harmonics up to 99 pass. The overshoot comes close to its limit, $0.0895 \times \qty{5}{V} = \qty{0.45}{V}$, so the peak is almost the same. It is at $T/200 = \qty{2.5}{ns}$, ten times closer to the jump. A real oscilloscope does not cut off sharply, so it shows less overshoot than this model.
:::

::: answer exr:fsr-rms-error
(b) $N = 41$. (c) $N = 3$.
:::

::: solution exr:fsr-rms-error
(a) The mean of $s^2$ is $A^2$, and $s - S_N$ has the harmonics above $N$ only. By @eq:fsr-parseval its mean square is the sum of $b_n^2/2 = 8A^2/(n\pi)^2$ over the odd $n > N$.

(b) An rms error of 10 percent leaves out 1 percent of the power: $4/(\pi^2 N) = 0.01$ gives $N = 40.5$, so you need the harmonics up to 41. The exact sum gives 0.098 for $N = 41$ and 0.101 for $N = 39$.

(c) The triangle has the error 0.120 for $N = 1$ and 0.048 for $N = 3$. So the harmonics 1 and 3 are enough. The corners of the triangle cost far less than the jumps of the square wave.
:::

::: answer exr:fsr-decibel-spectrum
(a) $1/9$, $1/25$ and $1/49$: a triangle wave. (b) $A_2/A_1 = 0.01$: the wave has lost its half-wave symmetry a little.
:::

::: solution exr:fsr-decibel-spectrum
(a) $A_n/A_1 = 10^{L_n/20}$: $10^{-19.1/20} = 0.111 = 1/9$, $10^{-28.0/20} = 0.040 = 1/25$ and $10^{-33.8/20} = 0.020 = 1/49$. Only odd harmonics with $1/n^2$: this is the triangle wave.

(b) $A_2/A_1 = 10^{-40/20} = 0.01$. An even harmonic means that $s(t + T/2)$ is no longer $-s(t)$. The second half of each period is not exactly the first half turned over. This happens if the wave rises a little faster than it falls.
:::

## Sampled data

::: answer exr:fsr-sampled-orthogonality
(c) With 12 samples a year, the harmonic 7 looks like the harmonic 5 with the opposite sign, so the sums cannot tell them apart.
:::

::: solution exr:fsr-sampled-orthogonality
(a) Put $z = e^{2\pi i m/12}$. Then $e^{2\pi i m t_k} = z^{k - 1/2}$, and the sum is $z^{1/2}(1 + z + \dots + z^{11}) = z^{1/2}(z^{12} - 1)/(z - 1)$. Here $z^{12} = e^{2\pi i m} = 1$, and $z$ is not 1 for $m = 1, \dots, 11$, so the sum is zero. Its real part gives $\sum_k \cos(2\pi m t_k) = 0$, and its imaginary part gives $\sum_k \sin(2\pi m t_k) = 0$.

(b) $\cos A\cos B = \tfrac{1}{2}\left[\cos(A - B) + \cos(A + B)\right]$. For $m \ne n$ the numbers $\lvert m - n\rvert$ and $m + n$ are from 1 to 9, so by (a) both sums are zero. For $m = n$ the first term is $\tfrac{1}{2}$ at each sample, 6 in all, and the second sum is zero because $2n \le 10$.

(c) $2\pi \times 7t_k = 2\pi \times 12t_k - 2\pi \times 5t_k$, and $2\pi \times 12t_k = 2\pi k - \pi$. So $\cos(2\pi \times 7t_k) = \cos(-\pi - 2\pi \times 5t_k) = -\cos(2\pi \times 5t_k)$. A record with 12 samples a year cannot tell a harmonic 7 from a harmonic 5. Any harmonic 7 in the air would show up in $a_5$. This is aliasing, which you meet in M2, Chapter 9.
:::

::: answer exr:fsr-co2-quadratic
(a) $a = \qty{412.71}{µmol/mol}$, $b = \qty{2.458}{µmol/mol}$ per year and $c = \qty{0.0036}{µmol/mol}$ per year squared. (b) $A_1 = \qty{2.93}{µmol/mol}$ and $A_2 = \qty{0.96}{µmol/mol}$, as before. (c) \qty{0.524}{µmol/mol}, against \qty{0.525}{µmol/mol} with the line. (d) No.
:::

::: solution exr:fsr-co2-quadratic
(a) With $x$ from $-4.96$ to $4.96$, the normal equations of @eq:mtx-normal, with a third row and column for $x^2$, give $a = \qty{412.71}{µmol/mol}$, $b = \qty{2.458}{µmol/mol}$ per year and $c = \qty{0.0036}{µmol/mol}$ per year squared. The slope grows from 2.42 to 2.49 per year over the ten years.

(b) The parabola differs from the line by less than \qty{0.06}{µmol/mol}, and this is not a yearly cycle. So $a_1 = -0.86$, $b_1 = 2.80$, $a_2 = 0.73$ and $b_2 = -0.63$ do not change in the first two digits: $A_1 = \qty{2.93}{µmol/mol}$ and $A_2 = \qty{0.96}{µmol/mol}$.

(c) The rms of the residuals is \qty{0.524}{µmol/mol}, against \qty{0.525}{µmol/mol} with the line. The mean residuals of the years are $-0.71$, $0.26$, $0.17$, $-0.32$, $0.17$, $0.27$, $0.01$, $-0.35$, $-0.27$ and $0.76$, in µmol/mol.

(d) No. Over thirty years the faster rise bends the record by a visible amount, but over ten years the bend is small. The residuals jump up in 2016 and in 2024, and they fall in the years between. They show that the rise is faster in some years than in others.
:::

::: hint exr:fsr-co2-quadratic
Add a third column $x_i^2$ to the matrix of the fit of @eq:mtx-normal, and solve the three normal equations. With $x$ centred on 2020, the sums of the odd powers of $x$ are zero, so $b$ is the slope of the line. Then do the steps of @ex:fsr-co2-cycle on the new residuals.
:::

## The lab

::: answer exr:fsr-lab-predict
(a) $P_3/P_1 = 3.26$, or 10.3 dB. (b) The harmonic 3, at \qty{600}{Hz}. (c) 1.8 percent above the measured ratio.
:::

::: solution exr:fsr-lab-predict
(a) The square wave has $A_3/A_1 = 1/3$, and the chain multiplies the harmonic $n$ by $H_n$. So $P_3/P_1 = (1/3)(H_3/H_1) = (1/3)(89.7/9.16) = 3.26$, and $20\log_{10} 3.26 = 10.3$ dB by @eq:fsr-decibels.

(b) The lines go as $H_n/n$: 9.16, 29.9, 21.2 and 13.8 for $n = 1$, 3, 5 and 7. The harmonic 3 is the highest, and the fundamental the lowest.

(c) The measured $3.207(5)$ is 1.8 percent lower than 3.26. The prediction uses $H_3/H_1$, which has an error of 2.0 percent from the scatter of the sines, so the two agree within one uncertainty.
:::

::: answer exr:fsr-lab-sawtooth
(a) Lines at every multiple of \qty{200}{Hz}. (b) $P_1 = 5.83$ and $P_3 = 19.0$, half of those of the square wave. (c) The ratio is $H_3/(3H_1)$ for both. The lines at 400, 800 and \qty{1200}{Hz}, and the half height, tell them apart.
:::

::: solution exr:fsr-lab-sawtooth
(a) The sawtooth has no half-wave symmetry, so it has all the harmonics, the even ones too. The lines at 400, 800 and \qty{1200}{Hz} are now as strong as $1/n$ times the chain, not 36 dB down.

(b) $P_1 = (2/\pi) \times 9.16 = 5.83$ and $P_3 = 2/(3\pi) \times 89.7 = 19.0$. The square wave gives $(4/\pi) \times 9.16 = 11.7$ and $4/(3\pi) \times 89.7 = 38.1$, twice as much, because $4A/(n\pi)$ is twice $2A/(n\pi)$.

(c) For both waves $\lvert b_3\rvert/\lvert b_1\rvert = 1/3$, so $P_3/P_1 = H_3/(3H_1) = 3.26$. With the odd lines only, you cannot tell the two waves apart. The even lines can, and so can the height of the fundamental, if the volume stays the same.
:::

::: answer exr:fsr-lab-bins
(a) \qty{85.3}{ms}, 17.07 periods. (b) 17.07, 51.2, 85.33 and 119.47 steps. (c) 0.997 and 0.867; $P_7/P_1$ reads 13 percent low. (d) The sine at each frequency falls at the same place between the points. (e) \qty{199.2}{Hz}.
:::

::: solution exr:fsr-lab-bins
(a) $4096/48000 = \qty{85.33}{ms}$, and $\qty{85.33}{ms} \times \qty{200}{Hz} = 17.07$ periods.

(b) The step is $48000/4096 = \qty{11.71875}{Hz}$. So \qty{200}{Hz} falls at $200 \times 4096/48000 = 17.07$ steps, and 600, 1000 and \qty{1400}{Hz} fall at 51.2, 85.33 and 119.47 steps.

(c) At \qty{200}{Hz}, $\delta = 0.07$ and the factor is $0.997$. At \qty{1400}{Hz}, $\delta = 0.47$ and the factor is $0.867$. So $P_7/P_1$ reads $0.867/0.997 = 0.870$ of its value, 13 percent low.

(d) The sine of \qty{1400}{Hz} falls at the same place, so $H_7$ reads 13 percent low by the same factor. In @eq:fsr-lab-ratio the factor appears in $P_7$ and in $H_7$, and it cancels. The same holds for the response of the speaker, the microphone and the room.

(e) A tone of exactly 17 steps, $17 \times 48000/4096 = \qty{199.2}{Hz}$, puts the harmonic $n$ on the point $17n$, so $\delta = 0$ for every harmonic.
:::
