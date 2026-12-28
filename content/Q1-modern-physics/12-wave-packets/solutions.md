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

::: answer chk:wpk-estimates
1. The relation is a bound, and the steps $\Delta x \approx r$ and $p \approx \hbar/r$ are guesses. They fix the only length that $\hbar$, $m_\mathrm{e}$ and $e^2/(4\pi\varepsilon_0)$ can make, $a_0$, but not the number in front: Kennard's bound with the same steps gives $a_0/4$.
2. $\omega = \sqrt{k_\mathrm{s}/m}$ grows by $\sqrt{2}$, and so does $\frac{1}{2}\hbar\omega$: a factor of 1.41.
3. By @eq:wpk-linewidth, $\Delta f = 1/(2\pi \times \qty{1}{ns}) = \qty{159}{MHz}$, about $\qty{160}{MHz}$.
4. No. $\Delta t$ is the time over which the state changes, here the lifetime. No measurement on the particle gives the time as its result.
:::

::: answer chk:wpk-neutron-slit
1. The spread goes as $1/a$, so it grew by $21/4.1 = 5.1$.
2. The crystal selects directions, so it reads the spread of $p_y$ directly to a few seconds of arc. A screen would have to stand far away, $L \gg a^2/\lambda = \qty{1.0}{m}$ for the slit of $\qty{21}{\micro m}$, and it would need a beam whose own directions were as sharp as that.
3. The widths of the test are full widths at half height. The standard deviation of the pattern of a slit is infinite, so the bound $\hbar/2$ on standard deviations says nothing about it. The test confirms $a\,\Delta p_y = 0.886\,h$ for every slit.
:::

::: answer chk:wpk-tone-bursts
1. By @eq:wpk-burst-width, $\Delta f = 0.886/\qty{0.025}{s} = \qty{35.4}{Hz}$.
2. The products of the longest bursts rest on readings to $\qty{1}{Hz}$ in widths of a few hertz. A plain average would give them the same weight as the wide spectra, which are read with a much smaller relative error. The fit through zero weights each point by $(1/T)^2$, so the wide spectra count most.
3. $D_3$ goes as $1/a$, so twice the width gives half the distance: $\qty{10}{mm}$.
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

::: answer exr:wpk-muonic
(a) $\qty{256}{fm}$ and $\qty{-2.81}{keV}$. (b) About 300 times the radius of the proton.
:::

::: solution exr:wpk-muonic
(a) The radius goes as $1/m$, so $a_\mu = (\hbar c)^2/(m_\mu c^2 \times e^2/(4\pi\varepsilon_0)) = (\qty{197.327}{eV.nm})^2/(\qty{105.66e6}{eV} \times \qty{1.43996}{eV.nm}) = \qty{2.559e-4}{nm} = \qty{256}{fm}$. The energy is $-e^2/(8\pi\varepsilon_0 a_\mu) = \qty{-2813}{eV}$, 207 times that of hydrogen. (b) $\qty{256}{fm}/\qty{0.84}{fm} = 305$. The muon stays far outside the proton, but it comes 207 times closer than an electron. That is why muonic hydrogen measures the size of the proton better than ordinary hydrogen does.
:::

::: answer exr:wpk-lyman-width
(a) $\qty{1.60}{ns}$. (b) $\qty{99.7}{MHz}$ and $\qty{4.12e-7}{eV}$. (c) $\qty{4.9e-6}{nm}$. (d) $\qty{1.50e-3}{nm}$, about 300 times the natural width.
:::

::: solution exr:wpk-lyman-width
(a) $\tau = 1/A = \qty{1.596}{ns}$. (b) By @eq:wpk-linewidth, $\Delta f = 1/(2\pi \times \qty{1.596e-9}{s}) = \qty{99.7}{MHz}$ and $\Gamma = \hbar/\tau = \qty{6.582e-16}{eV.s}/\qty{1.596e-9}{s} = \qty{4.12e-7}{eV}$. (c) $f_0 = c/\lambda = \qty{2.466e15}{Hz}$, so $\Delta\lambda = \lambda\,\Delta f/f_0 = \qty{121.567}{nm} \times 4.04 \times 10^{-8} = \qty{4.9e-6}{nm}$. (d) $v = c\sqrt{2k_\mathrm{B}T/(m_\mathrm{a}c^2)} = \qty{2.998e8}{m/s} \times \sqrt{2 \times \qty{0.02585}{eV}/\qty{938.8e6}{eV}} = \qty{2225}{m/s}$. Then $\Delta\lambda_\mathrm{D} = 2\sqrt{\ln 2}\,(v/c)\,\lambda = \qty{1.50e-3}{nm}$, or $\qty{30.5}{GHz}$ in frequency, 306 times the natural width. The lifetime of 2p is ten times shorter than that of the sodium level, so its natural width is ten times larger, but the light atoms move fast.
:::

::: answer exr:wpk-bouncing
(a) $z = (\hbar^2/(m^2g))^{1/3} = \qty{7.4}{\micro m}$ and $E = \qty{1.14}{peV}$. (b) The estimate is 0.81 of the exact value. (c) $\qty{13.7}{\micro m}$.
:::

::: hint exr:wpk-bouncing
Write $E(z) = \hbar^2/(2mz^2) + mgz$ and set $\mathrm{d}E/\mathrm{d}z = 0$, as for hydrogen in @eq:wpk-h-radius. At the least value the kinetic part is half the potential part.
:::

::: solution exr:wpk-bouncing
(a) $\mathrm{d}E/\mathrm{d}z = -\hbar^2/(mz^3) + mg = 0$ gives $z^3 = \hbar^2/(m^2g)$. With $m = \qty{1.675e-27}{kg}$ and $g = \qty{9.81}{m/s^2}$, $z^3 = (\qty{1.0546e-34}{J.s})^2/((\qty{1.675e-27}{kg})^2 \times \qty{9.81}{m/s^2}) = \qty{4.04e-16}{m^3}$, so $z = \qty{7.39e-6}{m}$. Then $\hbar^2/(2mz^2) = \frac{1}{2}mgz$, and $E = \frac{3}{2}mgz = \qty{1.82e-31}{J} = \qty{1.14}{peV}$. (b) $1.14/1.41 = 0.81$. The estimate gives the scale of a few micrometres and a few peV, and it misses the factor in front, as for hydrogen. (c) $z_1 = E_1/(mg) = \qty{1.41}{peV} \times \qty{1.602e-31}{J/peV}/(\qty{1.675e-27}{kg} \times \qty{9.81}{m/s^2}) = \qty{13.7}{\micro m}$. A neutron in the lowest state is mostly found less than $\qty{20}{\micro m}$ above the mirror, a fraction of the width of a hair.
:::

::: answer exr:wpk-cold-slit
(a) $\qty{2.0e-5}{rad}$, or $4.1''$. (b) $\qty{0.20}{mm}$. (c) $\qty{89}{\micro m}$.
:::

::: solution exr:wpk-cold-slit
(a) $\theta_1 = \lambda/a = \qty{2.0e-9}{m}/\qty{1.0e-4}{m} = \qty{2.0e-5}{rad}$, and $\qty{2.0e-5}{rad}/\qty{4.848e-6}{rad} = 4.1''$. (b) $2\theta_1L = 2 \times \qty{2.0e-5}{rad} \times \qty{5.0}{m} = \qty{0.20}{mm}$. (c) $\Delta\theta\,L = 0.886 \times \qty{2.0e-5}{rad} \times \qty{5.0}{m} = \qty{89}{\micro m}$. The far field needs $L \gg a^2/\lambda = \qty{5}{m}$, so at $\qty{5}{m}$ the pattern is only near its far shape. A full calculation of the near pattern is needed there, as Zeilinger and his co-workers did.
:::

::: answer exr:wpk-shull-momentum
(a) $\qty{1.50e-24}{kg.m/s}$ and $\qty{893}{m/s}$. (b) $\qty{9.57e-5}{rad}$, or $19.7''$. (c) $\qty{0.085}{m/s}$. (d) 0.886. (e) $\qty{0.19}{mm}$.
:::

::: solution exr:wpk-shull-momentum
(a) $p = h/\lambda = \qty{6.626e-34}{J.s}/\qty{4.43e-10}{m} = \qty{1.50e-24}{kg.m/s}$, and $v = p/m_\mathrm{n} = \qty{893}{m/s}$. (b) By @eq:wpk-slit-width, $\Delta\theta = 0.886 \times \qty{4.43e-10}{m}/\qty{4.1e-6}{m} = \qty{9.57e-5}{rad}$, which is $19.7''$. (c) $v\,\Delta\theta = \qty{893}{m/s} \times \qty{9.57e-5}{rad} = \qty{0.085}{m/s}$. (d) $\Delta p_y = p\,\Delta\theta = \qty{1.43e-28}{kg.m/s}$, so $a\,\Delta p_y/h = \qty{4.1e-6}{m} \times \qty{1.43e-28}{kg.m/s}/\qty{6.626e-34}{J.s} = 0.886$, the same for every slit. (e) $\Delta\theta \times \qty{2.0}{m} = \qty{0.19}{mm}$.
:::

::: answer exr:wpk-half-width
(a) The intensity is half its peak where $(\sin u/u)^2 = 1/2$. (b) $u = 1.392$. (c) $\Delta\theta = 2u\lambda/(\pi a) = 0.886\,\lambda/a$. (d) 0.443.
:::

::: hint exr:wpk-half-width
Newton's method for $g(u) = \sin u/u - 1/\sqrt{2}$ uses $u_{n+1} = u_n - g(u_n)/g'(u_n)$, with $g'(u) = (u\cos u - \sin u)/u^2$. Start at $u_0 = 1.4$.
:::

::: solution exr:wpk-half-width
(a) $I = I_0/2$ where $(\sin u/u)^2 = 1/2$. In the central peak $\sin u/u$ is positive, so $\sin u/u = 1/\sqrt{2}$. (b) From $u_0 = 1.4$, $g(1.4) = -0.003214$ and $g'(1.4) = -0.3814$, so $u_1 = 1.39157$. One more step gives $u_2 = 1.39156$, so $u = 1.392$ to four digits. (c) The half heights lie at $\theta = \pm u\lambda/(\pi a)$, so $\Delta\theta = 2u\lambda/(\pi a) = 2 \times 1.3916/\pi \times \lambda/a = 0.886\,\lambda/a$. (d) The first zeros are $2\lambda/a$ apart, so the width is $0.886/2 = 0.443$ of that distance.
:::

::: answer exr:wpk-burst-40
(a) 40. (b) $\qty{975}{Hz}$ and $\qty{1025}{Hz}$. (c) $\qty{22.1}{Hz}$.
:::

::: solution exr:wpk-burst-40
(a) $\qty{1000}{Hz} \times \qty{0.040}{s} = 40$ cycles. (b) The first zeros lie at $f_0 \pm 1/T = \qty{1000}{Hz} \pm \qty{25}{Hz}$. (c) By @eq:wpk-burst-width, $\Delta f = 0.886/\qty{0.040}{s} = \qty{22.1}{Hz}$.
:::

::: answer exr:wpk-lab-lambda
(a) $\qty{625}{nm}$. (b) $\pm\qty{33}{nm}$, 5.2 percent. (c) They agree. (d) The width of the slit.
:::

::: solution exr:wpk-lab-lambda
(a) $\lambda = aD_3/(6L) = \qty{1.00e-4}{m} \times \qty{0.075}{m}/(6 \times \qty{2.00}{m}) = \qty{6.25e-7}{m}$. (b) The relative errors are 5 percent from $a$, 1.3 percent from $D_3$ and 0.5 percent from $L$. The three come from separate measurements, so they are independent and add in quadrature: $\sqrt{5^2 + 1.33^2 + 0.5^2} = 5.2$ percent, or $\qty{33}{nm}$. (c) The difference from the label is $\qty{25}{nm}$, and the two errors together give $\sqrt{33^2 + 10^2} = \qty{34}{nm}$. The two values agree. (d) The width of the slit gives almost all the error. Measuring the two strips that were used, with a feeler gauge or by a stack of ten such strips, would make it smaller. The other slits of the table help too, as the fit in the lab shows.
:::

::: answer exr:wpk-gauss-burst
(a) $(2\sqrt{2\ln 2})^2\sigma_t\sigma_f = 8\ln 2/(4\pi) = 0.441$. (b) The rectangle gives 0.886, twice as much. (c) Its power goes on in soft tails beyond its width at half height, so the burst is longer than that width says, and it has no sharp edges to put side peaks in the spectrum.
:::

::: hint exr:wpk-gauss-burst
A Gaussian with the standard deviation $\sigma$ falls to half its peak at $\pm\sigma\sqrt{2\ln 2}$, so its full width at half height is $2\sqrt{2\ln 2}\,\sigma = 2.355\,\sigma$.
:::

::: solution exr:wpk-gauss-burst
(a) The full widths are $2.355\,\sigma_t$ in time and $2.355\,\sigma_f$ in frequency. Their product is $8\ln 2\,\sigma_t\sigma_f = 8\ln 2/(4\pi) = 2\ln 2/\pi = 0.441$. (b) A rectangular burst of length $T$ has its power $T$ wide in time, and by @eq:wpk-burst-width its spectrum is $0.886/T$ wide. The product is 0.886, twice that of the Gaussian. (c) The Gaussian reaches the bound $\sigma_t\sigma_f = 1/(4\pi)$ of @sec:fou-bound. Its power goes on in soft tails outside its full width at half height. The wave lasts longer than that width says, and a longer wave has a narrower spectrum. The rectangle stops dead at its two edges, so it has no such tails in time. Its sharp edges put the tails into the spectrum instead, as side peaks that fall off slowly.
:::
