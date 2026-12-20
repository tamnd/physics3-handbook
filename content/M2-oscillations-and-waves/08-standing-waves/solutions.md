---
title: Solutions
---

## Check yourself

::: answer chk:stw-ready
1. The speed is $v = \omega/k = \qty{24}{m/s}$ and the wavelength is $\lambda = 2\pi/k = \qty{2.51}{m}$. The phase $\omega t - kx$ stays the same when $x$ grows with $t$, so the wave moves toward larger $x$.
2. $v = \sqrt{F_\mathrm{T}/\mu} = \qty{63.2}{m/s}$.
3. The reflected pulse has the same shape and size, upside down, and it moves back along the string. Its front is the part that reached the wall first.
4. $\sin a\,\sin b = \tfrac12\left[\cos(a - b) - \cos(a + b)\right]$ and $\sin a + \sin b = 2\sin\tfrac{a + b}{2}\cos\tfrac{a - b}{2}$.
5. $\int_0^{\pi}\sin^2 x\,\mathrm{d}x = \pi/2$, from $\sin^2 x = \tfrac12(1 - \cos 2x)$. By parts, $\int_0^{\pi} x\sin x\,\mathrm{d}x = \left[-x\cos x\right]_0^{\pi} + \int_0^{\pi}\cos x\,\mathrm{d}x = \pi$.
:::

::: answer chk:stw-standing
1. The waves add to a standing wave with the nodes half a wavelength apart, \qty{20}{cm}, and the amplitude $2A = \qty{1.0}{cm}$ at the antinodes.
2. The string is straight when $\cos\omega t = 0$, at $t = T/4$ and $t = 3T/4$ of each period. Then all the energy is kinetic, and most of it is near the antinodes, where the string moves fastest.
3. A node is at $kx = \pi/2$. An eighth of a wavelength further on, $kx = 3\pi/4$, and $\lvert\cos(3\pi/4)\rvert = 0.707$ of the amplitude at an antinode.
:::

::: answer chk:stw-string-modes
1. $v = 2Lf_1 = \qty{176}{m/s}$. The mode 3 has $\lambda_3 = 2L/3$, so its nodes are at $0$, $\qty{0.267}{m}$, $\qty{0.533}{m}$ and $\qty{0.800}{m}$.
2. The frequency goes as $\sqrt{F_\mathrm{T}}$, so it changes by the factor $\sqrt{1.21} = 1.10$.
3. For 99 beads, $n\pi a/(2L) = 10\pi/200 = 0.157$, and $\sin(0.157)/0.157 = 0.9959$: the mode is 0.41 percent below the string formula. For nine beads the mode 9 is 30 percent below. The chain is close to a string when $n \ll N$.
:::

::: answer chk:stw-air-columns
1. Open at both ends: $v/(2L) = \qty{343}{Hz}$. Closed at one end: $v/(4L) = \qty{171.5}{Hz}$, an octave lower.
2. $1 : 3 : 5$. A tube closed at one end has only the odd harmonics.
3. The frequencies of a tube go as the speed of sound. At \qty{0}{°C} the speed is $\qty{331.3}{m/s}$ against $\qty{343.2}{m/s}$, a ratio of $0.965$, so the flute is 3.5 percent flat, more than half a semitone.
:::

::: answer chk:stw-fourier-series
1. The function is already a sum of mode shapes, so $b_3 = \qty{2.0}{mm}$, $b_7 = \qty{0.5}{mm}$, and all the other coefficients are zero. The integral of @eq:stw-coefficients gives the same, by orthogonality.
2. At $x = 0$ every term is zero, so the series gives $0$, the mean of $-h$ and $h$ on the two sides of the jump. At $x = L/2$, $\sin(n\pi/2)$ is $1, -1, 1, \dots$ for $n = 1, 3, 5, \dots$, so the series gives $(4h/\pi)(1 - 1/3 + 1/5 - \dots) = h$.
3. With a corner the coefficients fall like $1/n^2$, so $b_{30}$ is about $3^2 = 9$ times smaller than $b_{10}$. (A factor such as $\sin(n\pi d/L)$ can change this for single modes.)
:::

::: answer chk:stw-timbre
1. The modes with a node at $L/3$: the modes 3, 6, 9 and every multiple of 3.
2. With $\theta = \pi/4$, $E_1/E = 2\sin^2(\pi/4)/((\pi/4)(3\pi/4)) = 16/(3\pi^2) = 0.540$.
3. By @eq:stw-pluck-energy the energy goes as $1/(d(L - d))$. At the middle $d(L - d) = 0.25L^2$, and at a tenth it is $0.09L^2$. So the pluck at a tenth stores $0.25/0.09 = 2.78$ times more energy: its slopes are steeper.
:::

## Problems

::: answer exr:stw-snapshot
(a) The mode 4. (b) $\lambda = \qty{0.50}{m}$ and $v = \qty{30}{m/s}$. (c) $f_1 = \qty{15}{Hz}$.
:::

::: solution exr:stw-snapshot
(a) The string has four loops between its ends, with three nodes inside, so it vibrates in the mode 4. (b) Each loop is half a wavelength, $\qty{25}{cm}$, so $\lambda = \qty{0.50}{m}$. Then $v = f\lambda = (\qty{60}{Hz})(\qty{0.50}{m}) = \qty{30}{m/s}$. (c) $f_1 = f_4/4 = \qty{15}{Hz}$, or $v/(2L) = \qty{15}{Hz}$.
:::

::: answer exr:stw-violin
(a) $v = \qty{286}{m/s}$ and $F_\mathrm{T} = \qty{49.1}{N}$. (b) $\qty{35.5}{mm}$ from the nut.
:::

::: solution exr:stw-violin
(a) By @eq:stw-string-frequencies, $v = 2Lf_1 = 2(\qty{0.325}{m})(\qty{440}{Hz}) = \qty{286}{m/s}$, and $F_\mathrm{T} = \mu v^2 = (\qty{6.0e-4}{kg/m})(\qty{286}{m/s})^2 = \qty{49.1}{N}$. (b) The frequency goes as $1/L$, so the length that vibrates must be $L/2^{2/12} = 0.8909L = \qty{0.2895}{m}$. The finger goes $\qty{0.325}{m} - \qty{0.2895}{m} = \qty{35.5}{mm}$ from the nut.
:::

::: answer exr:stw-unequal-waves
(a) See the solution. (b) $A_1 + A_2$ where $kx$ is a multiple of $\pi$, and $A_1 - A_2$ a quarter of a wavelength away. (c) $A_1 = \qty{4.0}{mm}$ and $A_2 = \qty{2.0}{mm}$.
:::

::: solution exr:stw-unequal-waves
(a) Split the first wave: $A_1\cos(\omega t - kx) = (A_1 - A_2)\cos(\omega t - kx) + A_2\cos(\omega t - kx)$. The part with the amplitude $A_2$ adds to the second wave to give the standing wave $2A_2\cos(kx)\cos(\omega t)$ of @eq:stw-standing. What is left, $(A_1 - A_2)\cos(\omega t - kx)$, is a travelling wave. (b) At the place $x$ the two waves are two oscillations of the frequency $\omega$ with the phase difference $2kx$. They add in step when $2kx$ is a multiple of $2\pi$, giving $A_1 + A_2$, and against each other when $2kx$ is an odd multiple of $\pi$, giving $A_1 - A_2$. These points are a quarter of a wavelength apart. (c) $A_1 + A_2 = \qty{6.0}{mm}$ and $A_1 - A_2 = \qty{2.0}{mm}$ give $A_1 = \qty{4.0}{mm}$ and $A_2 = \qty{2.0}{mm}$. The reflected wave has half the amplitude of the incoming wave, and a quarter of its energy.
:::

::: answer exr:stw-mode-energy
(a) $E = \qty{1.06}{mJ}$. (b) $\qty{4.04}{m/s}$. (c) 9 times.
:::

::: solution exr:stw-mode-energy
(a) The fundamental is $f_1 = \qty{321.8}{Hz}$ (@ex:stw-guitar), so $\omega_1 = 2\pi f_1 = \qty{2022}{rad/s}$. By @eq:stw-mode-energy, $E = \tfrac14\mu L\omega_1^2 b_1^2 = \tfrac14(\qty{4.0e-4}{kg/m})(\qty{0.65}{m})(\qty{2022}{rad/s})^2(\qty{2.0e-3}{m})^2 = \qty{1.06}{mJ}$. (b) The middle moves as $b_1\cos\omega_1 t$, so its largest speed is $\omega_1 b_1 = \qty{4.04}{m/s}$. (c) The energy goes as $\omega_n^2 b_n^2$. With the same amplitude and $\omega_3 = 3\omega_1$, it is 9 times larger.
:::

::: answer exr:stw-four-beads
(a) $1.902f_1$, $2.618f_1$ and $3.078f_1$. (b) 4.9 percent and 23.1 percent. (c) No; see the solution.
:::

::: solution exr:stw-four-beads
(a) With $N = 4$, the chain formula of @sec:stw-chain-limit gives $\omega_n \propto \sin(n\pi/10)$. The ratios to the lowest mode are $\sin(n\pi/10)/\sin(\pi/10) = 1.902$, $2.618$ and $3.078$ for $n = 2, 3, 4$. (b) $1.902/2 = 0.951$, so the mode 2 is 4.9 percent below $2f_1$. $3.078/4 = 0.769$, so the mode 4 is 23.1 percent below $4f_1$. (c) The frequencies are not whole multiples of $f_1$, so a motion in several modes never repeats, and the ear does not hear one clear pitch. The sound is closer to that of a bell or a drum than to that of a string.
:::

::: answer exr:stw-tube-mode
(a) Closed at one end, the end where the displacement is zero. (b) $\lambda = \qty{0.68}{m}$ and $f = \qty{504}{Hz}$. (c) $f_1 = \qty{101}{Hz}$; the mode is the fifth harmonic.
:::

::: solution exr:stw-tube-mode
(a) The displacement is zero at the left end and largest at the right end, so the left end is closed and the right end is open. (b) The curve has five quarter wavelengths in the tube, so $5\lambda/4 = L$ and $\lambda = 4(\qty{0.85}{m})/5 = \qty{0.68}{m}$. Then $f = v/\lambda = (\qty{343}{m/s})/(\qty{0.68}{m}) = \qty{504}{Hz}$. (c) By @eq:stw-closed-tube, $f_1 = v/(4L) = \qty{101}{Hz}$, and the mode of the figure is $f_5 = 5f_1$, the fifth harmonic. The second and the fourth harmonics do not exist in this tube.
:::

::: answer exr:stw-pan-flute
(a) $\qty{19.1}{cm}$. (b) About $\qty{428}{Hz}$.
:::

::: solution exr:stw-pan-flute
(a) The pipe sounds as a closed tube of the length $L_\mathrm{eff} = v/(4f) = (\qty{343}{m/s})/(4 \times \qty{440}{Hz}) = \qty{0.1949}{m}$. By @eq:stw-end-correction the pipe is shorter by $0.6r = \qty{0.36}{cm}$, so $L = \qty{19.1}{cm}$. (b) At $\qty{5}{°C}$ the speed is about $\qty{343}{m/s} - 15 \times \qty{0.6}{m/s} = \qty{334}{m/s}$. The frequency goes as the speed, so it falls to $(\qty{334}{m/s})/(4 \times \qty{0.1949}{m}) = \qty{428}{Hz}$, about half a semitone flat.
:::

::: answer exr:stw-organ-pipes
(a) $\qty{1.31}{m}$ open and $\qty{0.655}{m}$ closed. (b) Open: 131, 262, 393 and 524 Hz. Closed: 131, 393, 655 and 917 Hz. (c) See the solution.
:::

::: solution exr:stw-organ-pipes
(a) Open at both ends, $L = v/(2f_1) = \qty{1.31}{m}$. Closed at one end, $L = v/(4f_1) = \qty{0.655}{m}$. (b) The open pipe has all the harmonics $nf_1$; the closed pipe has only the odd ones (@eq:stw-closed-tube). (c) The pitch is set by $f_1$, which is the same. The timbre is set by the shares of the harmonics, and the closed pipe has no even harmonics, so it sounds softer and more hollow. The closed pipe is half as long, which saves space and metal; the price is the missing even harmonics.
:::

::: answer exr:stw-sawtooth
(a) See the solution. (b) $0$. (c) $\pi^2/6$.
:::

::: solution exr:stw-sawtooth
(a) By @eq:stw-coefficients and integration by parts,
$$ b_n = \frac{2h}{L^2}\int_0^L x\sin\frac{n\pi x}{L}\,\mathrm{d}x = \frac{2h}{L^2}\left[-\frac{Lx}{n\pi}\cos\frac{n\pi x}{L}\right]_0^L + \frac{2h}{L^2}\int_0^L \frac{L}{n\pi}\cos\frac{n\pi x}{L}\,\mathrm{d}x = -\frac{2h}{n\pi}\cos n\pi . $$
The last integral is zero, and $-\cos n\pi = (-1)^{n+1}$. (b) Every term is zero at $x = L$. The repeated shape jumps there from $h$ to $-h$, and the series gives the mean, $0$. The coefficients fall like $1/n$ because of this jump. (c) The left side of @eq:stw-parseval is $(2/L)\int_0^L h^2x^2/L^2\,\mathrm{d}x = 2h^2/3$, and the right side is $(4h^2/\pi^2)\sum 1/n^2$. So $\sum 1/n^2 = \pi^2/6$, the sum that Euler found in 1734.
:::

::: answer exr:stw-modes-sum
(a) $b_1 = \qty{3.0}{mm}$ and $b_3 = \qty{1.0}{mm}$. (b) $\qty{-2.5}{mm}$ at $T_1/3$ and $\qty{-2.0}{mm}$ at $T_1/2$. (c) Yes here; for any shape, see the solution.
:::

::: solution exr:stw-modes-sum
(a) At $x = L/2$, $\sin(\pi/2) = 1$ and $\sin(3\pi/2) = -1$, so $b_1 - b_3 = \qty{2.0}{mm}$. At $x = L/6$, $\sin(\pi/6) = 0.5$ and $\sin(\pi/2) = 1$, so $0.5b_1 + b_3 = \qty{2.5}{mm}$. Adding, $1.5b_1 = \qty{4.5}{mm}$, so $b_1 = \qty{3.0}{mm}$ and $b_3 = \qty{1.0}{mm}$. (b) By @eq:stw-motion-sum the middle moves as $y = b_1\cos\omega_1 t - b_3\cos 3\omega_1 t$. At $t = T_1/3$, $\omega_1 t = 2\pi/3$, and $y = (\qty{3.0}{mm})(-0.5) - (\qty{1.0}{mm})(1) = \qty{-2.5}{mm}$. At $t = T_1/2$, $y = (\qty{3.0}{mm})(-1) - (\qty{1.0}{mm})(-1) = \qty{-2.0}{mm}$. (c) At $T_1/2$ each mode is multiplied by $\cos n\pi = (-1)^n$. Here both modes are odd, so the whole shape is turned upside down. For any shape the even modes keep their sign, and since $\sin(n\pi(L - x)/L) = (-1)^{n+1}\sin(n\pi x/L)$, the shape at $T_1/2$ is $-f(L - x)$: the starting shape turned upside down and reversed from left to right. This is the triangle of @fig:stw-pluck-motion after half a period.
:::

::: answer exr:stw-gibbs-peak
(a) $S_9(L/10) = 1.182h$. (b) 0.3 percent higher than the limit. (c) Near $x = L/100$, about $1.179h$ high.
:::

::: solution exr:stw-gibbs-peak
(a) $S_9(L/10) = (4h/\pi)\left[\sin 18^\circ + \tfrac13\sin 54^\circ + \tfrac15\sin 90^\circ + \tfrac17\sin 126^\circ + \tfrac19\sin 162^\circ\right] = (4h/\pi)(0.3090 + 0.2697 + 0.2000 + 0.1156 + 0.0343) = 1.182h$. (b) It is already close to the limit $1.179h$; the peak gets narrower as $N$ grows, but hardly lower. (c) The first peak sits near $x = L/(N + 1)$, so near $L/100$ for $N = 99$. Its height is close to $1.179h$, 9 percent of the jump above $h$.
:::

::: answer exr:stw-bridge-pluck
(a) $0.811$ at the twelfth fret and $0.104$ near the bridge. (b) See the solution.
:::

::: solution exr:stw-bridge-pluck
(a) At the middle $\theta = \pi/2$ and $E_1/E = 8/\pi^2 = 0.811$. Near the bridge $\theta = \pi/20$, and @eq:stw-energy-share gives $E_1/E = 2\sin^2(\pi/20)/((\pi/20)(19\pi/20)) = 0.104$. (b) Near the bridge nearly 90 percent of the energy is in the harmonics, so the sound is bright and sharp. At the twelfth fret most of it is in the fundamental and there are no even harmonics, so the sound is round and soft. The pitch is the same because both motions repeat with the period $2L/v$ of the fundamental.
:::

::: answer exr:stw-two-corners
(a) $b_n = (6h/(n^2\pi^2))\left[\sin(n\pi/3) + \sin(2n\pi/3)\right]$. (b) $b_1 = 1.053h$ and $b_5 = -0.0421h$. (c) $9/\pi^2 = 0.912$, against $0.811$ for a pluck at the middle.
:::

::: hint exr:stw-two-corners
(a) Integrate by parts twice, as in @der:stw-pluck-coefficients. Each corner where the slope drops by $s$ adds $(2s/(Lk_n^2))\sin(k_n c)$ to $b_n$, where $c$ is the place of the corner; check this rule on the single pluck. Here both corners have $s = 3h/L$. Then write the sum of the two sines as a product: it is $2\sin(n\pi/2)\cos(n\pi/6)$. (c) The energy at the release is $\tfrac12F_\mathrm{T}$ times the integral of the slope squared, $E = 3F_\mathrm{T}h^2/L$. Use @eq:stw-mode-energy with $\mu\omega_1^2 = F_\mathrm{T}\pi^2/L^2$.
:::
