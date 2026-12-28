---
title: Solutions
---

## Check yourself

::: answer chk:wpk-packets
1. The wave numbers differ by $\delta k = \qty{0.5}{nm^{-1}}$. By @eq:wpk-two-waves the peaks are $2\pi/\delta k = \qty{12.6}{nm}$ apart.
2. Slower. The crests move at $v_\mathrm{p} = v/2$ and the packet at $v$. Seen from the packet, the crests drift backwards: they appear at the front and fade out at the rear.
3. By @thm:wpk-gaussian it is $1/(2\sigma) = \qty{1.0}{nm^{-1}}$.
:::

::: answer chk:wpk-widths
1. By @eq:wpk-gauss-widths, $\Delta k = 1/(2 \times \qty{2}{nm}) = \qty{0.25}{nm^{-1}}$.
2. Squeezing $\psi(x)$ by a factor 2 stretches $\phi(k)$ by the factor 2, so $\Delta k$ doubles. The product $\Delta x\,\Delta k$ does not change, because it belongs to the shape.
3. No. The product would be $0.40$, below the bound $1/2$ of @eq:wpk-width-bound.
:::

::: answer chk:wpk-heisenberg
1. By @eq:wpk-heisenberg, $\Delta v \geq \hbar/(2m_\mathrm{e}\Delta x) = \qty{5.8e4}{m/s}$, about 58 km/s, ten times less than in @ex:wpk-atom-electron.
2. No. The relation links $x$ with $p_x$ only. It sets no bound on $\Delta x\,\Delta p_y$.
3. The angle of the first dark places, $\lambda/a$, doubles, so the central peak on the wall becomes twice as wide.
:::

::: answer chk:wpk-spreading
1. $\tau = 2m_\mathrm{e}\sigma_0^2/\hbar = 2 \times \qty{9.109e-31}{kg} \times (\qty{1.0e-9}{m})^2/\qty{1.0546e-34}{J.s} = \qty{1.73e-14}{s}$, a hundred times the value for $\qty{0.1}{nm}$.
2. By @eq:wpk-doubling the time goes as $\sigma_0^2$, so it grows four times.
3. No force acts on a free particle, so the momentum of each plane wave is kept. The amplitudes $\phi(k)$ change only by a factor $e^{-i\omega(k)t}$ of size 1, so $|\phi|^2$ and $\Delta p_x$ stay the same.
:::

## Problems

::: answer exr:wpk-beats
(a) $\qty{25.5}{nm}$. (b) About 50. (c) It doubles, to $\qty{50.5}{nm}$.
:::

::: solution exr:wpk-beats
(a) The difference of the wave numbers is $\delta k = 2\pi(1/\lambda_1 - 1/\lambda_2)$, so the distance between peaks is $2\pi/\delta k = \lambda_1\lambda_2/(\lambda_2 - \lambda_1) = (0.500 \times 0.510)/0.010\ \mathrm{nm} = \qty{25.5}{nm}$. (b) The mean wave number is $\bar{k} = \pi(1/\lambda_1 + 1/\lambda_2)$, and its wavelength is $2\pi/\bar{k} = \qty{0.505}{nm}$. So $\qty{25.5}{nm}/\qty{0.505}{nm} = 50.5$ crests fit between two peaks. (c) Now $\lambda_2 - \lambda_1 = \qty{0.005}{nm}$, and the distance is $(0.500 \times 0.505)/0.005\ \mathrm{nm} = \qty{50.5}{nm}$. Halving the difference of the wave numbers about doubles the beat.
:::

::: answer exr:wpk-neutron-velocities
(a) $\qty{2.20}{km/s}$. (b) $\qty{1.10}{km/s}$, and $\qty{4.09e13}{m/s}$ with the rest energy. (c) $\qty{4.55}{ms}$, with the group velocity.
:::

::: solution exr:wpk-neutron-velocities
(a) $v = h/(m_\mathrm{n}\lambda) = \qty{6.626e-34}{J.s}/(\qty{1.6749e-27}{kg} \times \qty{1.80e-10}{m}) = \qty{2198}{m/s}$. (b) @eq:wpk-free gives $v/2 = \qty{1099}{m/s}$. With the rest energy counted, $c^2/v = (\qty{2.998e8}{m/s})^2/\qty{2198}{m/s} = \qty{4.09e13}{m/s}$, which is $136\,000\,c$. (c) The pulse is a packet, and it moves at the group velocity, which is the speed $v$. The time is $\qty{10.0}{m}/\qty{2198}{m/s} = \qty{4.55}{ms}$. Neither phase velocity enters.
:::

::: answer exr:wpk-relativistic-group
(a) $v_\mathrm{g} = c^2k/\omega = pc^2/E = v$, and $v_\mathrm{p}v_\mathrm{g} = c^2$. (b) The first two terms of the binomial series. (c) $v_\mathrm{g} = \hbar k/m$ in both, while $v_\mathrm{p}$ is $c^2/v$ against $v/2$; the constant $mc^2/\hbar$ in $\omega$ changes only the phase velocity.
:::

::: hint exr:wpk-relativistic-group
Differentiate $\omega^2 = c^2k^2 + (mc^2/\hbar)^2$ rather than $\omega$ itself. For (b), write $\omega = (mc^2/\hbar)\sqrt{1 + u}$ with $u = (\hbar k/mc)^2$, and use $\sqrt{1 + u} \approx 1 + u/2$ for small $u$.
:::

::: solution exr:wpk-relativistic-group
(a) Differentiate $\omega^2 = c^2k^2 + (mc^2/\hbar)^2$: $2\omega\,\mathrm{d}\omega = 2c^2k\,\mathrm{d}k$, so $v_\mathrm{g} = c^2k/\omega$. With $k = p/\hbar$ and $\omega = E/\hbar$ this is $pc^2/E$, the speed $v$ by @eq:fst-velocity. The phase velocity is $\omega/k$, so $v_\mathrm{p}v_\mathrm{g} = (\omega/k)(c^2k/\omega) = c^2$. (b) With $u = (\hbar k/mc)^2 \ll 1$, $\omega = (mc^2/\hbar)\sqrt{1 + u} \approx (mc^2/\hbar)(1 + u/2) = mc^2/\hbar + \hbar k^2/2m$. (c) From (b), $\mathrm{d}\omega/\mathrm{d}k = \hbar k/m$, as in @eq:wpk-free. But $\omega/k \approx mc^2/(\hbar k) + \hbar k/2m$, and the first term is $c^2/v$, far larger than $v/2$ for a slow particle. The two frequencies differ by the constant $mc^2/\hbar$. A constant does not change the slope of $\omega(k)$, so the group velocity is the same. It does change $\omega/k$. The phase of $\psi$ is never measured on its own, so both phase velocities describe the same physics.
:::

::: answer exr:wpk-gauss-check
(a) $\qty{2.0e9}{m^{-1}}$. (b) 3.9 percent of $k_0$. (c) $\qty{2.11e-25}{kg.m/s}$.
:::

::: solution exr:wpk-gauss-check
(a) By @eq:wpk-gauss-widths, $\Delta k = 1/(2 \times \qty{0.25e-9}{m}) = \qty{2.0e9}{m^{-1}}$. (b) With $k_0 = \qty{5.12e10}{m^{-1}}$, $\Delta k/k_0 = 0.039$. The packet four times narrower than in @ex:wpk-dk-1nm has a band four times wider. (c) $\hbar\,\Delta k = \qty{1.0546e-34}{J.s} \times \qty{2.0e9}{m^{-1}} = \qty{2.11e-25}{kg.m/s}$, 3.9 percent of the mean momentum $\qty{5.40e-24}{kg.m/s}$.
:::

::: answer exr:wpk-triangle
(a) $C = \sqrt{3/(2b)}$. (b) and (c) as stated. (d) $\sqrt{3/10} = 0.548$, above $1/2$.
:::

::: solution exr:wpk-triangle
(a) $\int_{-b}^{b}(1 - |x|/b)^2\,\mathrm{d}x = 2\int_0^b(1 - x/b)^2\,\mathrm{d}x = 2b/3$, so $C^2 = 3/(2b)$. (b) The mean is 0 by symmetry. Then $(\Delta x)^2 = 2C^2\int_0^b x^2(1 - x/b)^2\,\mathrm{d}x = 2C^2b^3\left(\tfrac{1}{3} - \tfrac{2}{4} + \tfrac{1}{5}\right) = 2C^2b^3/30 = b^2/10$. (c) The derivative is $\mp C/b$ on the two halves, and $\psi$ has no jumps, so $\int|\psi'|^2\,\mathrm{d}x = 2b \times C^2/b^2 = 3/b^2$. The packet is real and even, so $\langle k\rangle = 0$, and @eq:wpk-dk-derivative gives $(\Delta k)^2 = 3/b^2$. (d) $\Delta x\,\Delta k = \sqrt{b^2/10}\sqrt{3/b^2} = \sqrt{3/10} = 0.548$. This is 10 percent above the bound $1/2$, which only the Gaussian reaches.
:::

::: answer exr:wpk-exponential
(a) $b/\sqrt{2}$. (b) $1/b$. (c) $1/\sqrt{2} = 0.707$; the sharp peak at $x = 0$.
:::

::: hint exr:wpk-exponential
Normalize first: $C^2 = 1/b$. For $\Delta x$ use $\int_0^\infty x^2e^{-x/s}\,\mathrm{d}x = 2s^3$. For $\Delta k$ use @eq:wpk-dk-derivative: $\psi' = \mp\psi/b$ on the two sides, and $\psi$ has no jump at 0.
:::

::: solution exr:wpk-exponential
(a) $\int C^2e^{-2|x|/b}\,\mathrm{d}x = C^2b$, so $C^2 = 1/b$. The mean is 0. Then $(\Delta x)^2 = (2/b)\int_0^\infty x^2e^{-2x/b}\,\mathrm{d}x = (2/b) \times 2(b/2)^3 = b^2/2$, so $\Delta x = b/\sqrt{2}$. (b) The derivative is $\psi' = \mp\psi/b$, so $|\psi'|^2 = |\psi|^2/b^2$ and $\int|\psi'|^2\,\mathrm{d}x = 1/b^2$. The packet is real and even, so $\langle k\rangle = 0$, and $\Delta k = 1/b$. (c) $\Delta x\,\Delta k = 1/\sqrt{2} = 0.707$, larger than $0.548$ for the triangle. The packet has a sharp point at $x = 0$, where its slope jumps from $C/b$ to $-C/b$. A sharp point needs many waves of large $k$, and its transform $\phi \propto 1/(1 + b^2k^2)$ falls off slowly.
:::

::: answer exr:wpk-billiard
(a) $\qty{3.1e-28}{m/s}$. (b) About $\qty{1e-11}{m}$. (c) No.
:::

::: solution exr:wpk-billiard
(a) $\Delta v \geq \hbar/(2m\Delta x) = \qty{1.0546e-34}{J.s}/(2 \times \qty{0.17}{kg} \times \qty{1.0e-6}{m}) = \qty{3.1e-28}{m/s}$. (b) A billion years is $\qty{3.16e16}{s}$. At that speed the ball moves $\qty{9.8e-12}{m}$, a tenth of the size of an atom. (c) No. A table, a cue and a hand are far less sure than this. The relation holds for the ball as for an electron, but its spread is far below anything that matters.
:::

::: answer exr:wpk-electron-slit
(a) $\qty{0.123}{nm}$. (b) $\qty{1.23e-4}{rad}$. (c) $\qty{0.123}{mm}$. (d) $\qty{6.63e-28}{kg.m/s}$, $1.23 \times 10^{-4}$ of $p$.
:::

::: solution exr:wpk-electron-slit
(a) From @ex:wpk-electron-100, $\lambda = 2\pi/k_0 = \qty{0.1226}{nm}$. (b) $\sin\theta_1 = \lambda/a = \qty{0.1226e-9}{m}/\qty{1.0e-6}{m} = \qty{1.23e-4}{rad}$. (c) The two first dark places lie $2L\theta_1 = 2 \times \qty{0.50}{m} \times \qty{1.226e-4}{rad} = \qty{0.123}{mm}$ apart. (d) $p_y \approx h/a = \qty{6.63e-28}{kg.m/s}$. With $p = \qty{5.40e-24}{kg.m/s}$ the ratio is $\lambda/a = 1.23 \times 10^{-4}$. The pattern is narrow, but a fine detector resolves it.
:::

::: answer exr:wpk-gamma-microscope
(a) $\qty{124}{keV}$. (b) $\Delta x \approx \qty{10}{pm}$, $\Delta p_x \approx \qty{6.6e-23}{kg.m/s}$. (c) About $\qty{7e7}{m/s}$. (d) No.
:::

::: solution exr:wpk-gamma-microscope
(a) $E = hc/\lambda = \qty{1.986e-25}{J.m}/\qty{1.0e-11}{m} = \qty{1.99e-14}{J} = \qty{124}{keV}$. (b) With $\sin 30^\circ = 0.5$, @eq:wpk-microscope gives $\Delta x \approx \lambda/(2 \times 0.5) = \qty{10}{pm}$ and $\Delta p_x \approx 2h \times 0.5/\lambda = h/\lambda = \qty{6.6e-23}{kg.m/s}$. The product is $h$. (c) $\Delta p_x/m_\mathrm{e} = \qty{7.3e7}{m/s}$, about a quarter of the speed of light, so the formula without relativity is only a rough guide. (d) The kinetic energy of such a recoil is near $(\Delta p_x)^2/(2m_\mathrm{e}) = \qty{15}{keV}$, a thousand times the binding energy. The look that fixes the place of the electron to $\qty{10}{pm}$ knocks it out of the atom.
:::

::: answer exr:wpk-sodium
(a) $\tau = \qty{0.72}{ms}$, $t_2 = \qty{1.25}{ms}$. (b) $\qty{14}{\micro m}$.
:::

::: solution exr:wpk-sodium
(a) $m = 23.0 \times \qty{1.6605e-27}{kg} = \qty{3.82e-26}{kg}$. Then $\tau = 2m\sigma_0^2/\hbar = 2 \times \qty{3.82e-26}{kg} \times (\qty{1.0e-6}{m})^2/\qty{1.0546e-34}{J.s} = \qty{7.24e-4}{s}$, and $t_2 = \sqrt{3}\,\tau = \qty{1.25}{ms}$. (b) $t/\tau = 13.8$, so $\sigma = \qty{1.0}{\micro m} \times \sqrt{1 + 13.8^2} = \qty{13.8}{\micro m}$. Experiments with cold atoms watch such clouds grow after the trap is switched off. In practice the spread of speeds from the temperature of the cloud adds to the spread of @eq:wpk-spreading.
:::

::: answer exr:wpk-electron-beam
(a) $\qty{84.3}{ns}$ and $\qty{1.73e-14}{s}$. (b) $\qty{4.9}{mm}$. (c) $\qty{0.82}{ns}$.
:::

::: solution exr:wpk-electron-beam
(a) From @ex:wpk-electron-100, $v = \qty{5.93e6}{m/s}$, so $T = \qty{0.50}{m}/v = \qty{84.3}{ns}$. From @chk:wpk-spreading, $\tau = \qty{1.73e-14}{s}$. (b) $T/\tau = 4.88 \times 10^6$, so @eq:wpk-late applies and $\sigma(T) = \sigma_0T/\tau = \qty{1.0e-9}{m} \times 4.88 \times 10^6 = \qty{4.9}{mm}$. The packet grows five million times longer on its way. (c) $\sigma(T)/v = \qty{4.88e-3}{m}/\qty{5.93e6}{m/s} = \qty{0.82}{ns}$. That is still short compared with the time of flight.
:::

::: answer exr:wpk-best-width
(a) $\sigma_0 = \sqrt{\hbar T/(2m)}$. (b) $\qty{0.24}{\micro m}$ and $\qty{0.34}{\micro m}$. (c) $\qty{0.23}{nm}$ and $\qty{0.32}{nm}$.
:::

::: hint exr:wpk-best-width
Square @eq:wpk-spreading and write $\sigma(T)^2$ as a function of $u = \sigma_0^2$. It has the form $u + A^2/u$ with a constant $A$. Find the $u$ that makes it smallest.
:::

::: solution exr:wpk-best-width
(a) With $u = \sigma_0^2$ and $A = \hbar T/(2m)$, @eq:wpk-spreading gives $\sigma(T)^2 = u + A^2/u$. Its derivative $1 - A^2/u^2$ is zero at $u = A$, so $\sigma_0 = \sqrt{\hbar T/(2m)}$, and then $\sigma(T)^2 = 2A = 2\sigma_0^2$. A narrower start spreads too fast, and a wider one is too wide already. At the best width, $T$ equals the time $\tau$ of the packet. (b) $\sigma_0 = \sqrt{\qty{1.0546e-34}{J.s} \times \qty{1.0e-9}{s}/(2 \times \qty{9.109e-31}{kg})} = \qty{2.41e-7}{m}$, and $\sigma(T) = \qty{3.40e-7}{m}$. (c) $\sigma_0 = \sqrt{\qty{1.0546e-34}{J.s} \times \qty{1.0}{s}/(2 \times \qty{1.0e-15}{kg})} = \qty{2.30e-10}{m}$, and $\sigma(T) = \qty{3.25e-10}{m}$, about the size of an atom.
:::
