---
title: Solutions
---

## Check yourself

::: answer chk:trw-ready
1. $\partial y/\partial t = -\omega A\sin(\omega t - kx)$ and $\partial y/\partial x = kA\sin(\omega t - kx)$. So $\partial y/\partial t = -(\omega/k)\,\partial y/\partial x = -v\,\partial y/\partial x$.
2. $v = \sqrt{(\qty{40}{N})/(\qty{0.20}{kg/m})} = \qty{14.1}{m/s}$.
3. $P = Fv = (\qty{2.0}{N})(\qty{3.0}{m/s}) = \qty{6.0}{W}$.
4. Half of the energy, $\tfrac14 kA^2$.
5. The force is $bv = (\qty{0.50}{kg/s})(\qty{0.20}{m/s}) = \qty{0.10}{N}$, against the motion, and the power is $bv^2 = \qty{0.020}{W}$.
:::

::: answer chk:trw-energy
1. $\omega = 2\pi(\qty{3.0}{Hz}) = \qty{18.8}{rad/s}$, so $\langle u \rangle = \tfrac12(\qty{0.10}{kg/m})(\qty{18.8}{rad/s})^2(\qty{0.020}{m})^2 = \qty{7.07e-3}{J/m}$.
2. It grows by the factor 4 in both cases, because $\langle u \rangle$ is proportional to $\omega^2A^2$.
3. The two pieces on the sides where the string is steepest. At the top the slope is zero, so $u_U = 0$, and the piece turns from up to down, so $u_K = 0$.
4. It is all kinetic. The string is straight, so $u_U = 0$, but the pieces in the overlap move fast, because the velocities of the two pulses add there.
:::

::: answer chk:trw-power
1. For $y = g(x + vt)$, $\partial y/\partial t = vg'$ and $\partial y/\partial x = g'$, so $P = -F_\mathrm{T}vg'^2 < 0$. The energy flows toward $-x$, with the wave.
2. The factor 4 from the amplitude and the factor $\tfrac14$ from the frequency cancel. The power is \qty{0.139}{W} again.
3. Zero. The slope and the velocity are both zero at the top.
4. $\omega = 2\pi(\qty{1.0e3}{Hz}) = \qty{6283}{rad/s}$, and $\langle I \rangle = \tfrac12(\qty{7.85e3}{kg/m^3})(\qty{5.05e3}{m/s})(\qty{6283}{rad/s})^2(\qty{1.0e-9}{m})^2 = \qty{7.8e-4}{W/m^2}$.
:::

::: answer chk:trw-impedance
1. $\sqrt{(\qty{40}{N})(\qty{0.20}{kg/m})} = \qty{2.83}{kg/s}$, and $\mu v = (\qty{0.20}{kg/m})(\qty{14.1}{m/s}) = \qty{2.82}{kg/s}$. They differ only by the rounding of $v$.
2. The heavy string has half the wave speed and twice the impedance.
3. $\sqrt{\mathrm{N}\cdot\mathrm{kg/m}} = \sqrt{(\mathrm{kg\,m\,s^{-2}})(\mathrm{kg\,m^{-1}})} = \sqrt{\mathrm{kg^2\,s^{-2}}} = \mathrm{kg/s}$.
4. $F = Zw = \qty{0.15}{N}$ and $P = Zw^2 = \qty{0.045}{W}$.
:::

::: answer chk:trw-reflection
1. $Z_2/Z_1 = \tfrac12$, so $\mathcal{R} = \tfrac13$ and $\mathcal{T} = \tfrac43$. The energy fractions are $\tfrac19$ and $\tfrac12 \times \tfrac{16}{9} = \tfrac89$.
2. $(-1)^2 + (Z_2/Z_1) \times 0 = 1$. They also satisfy $1 + \mathcal{R} = \mathcal{T}$. But the second condition, $Z_1(1 - \mathcal{R}) = Z_2\mathcal{T}$, gives $2Z_1 = 0$, which fails for any real string. The energy condition by itself does not fix the coefficients.
3. $\mathcal{R} = (Z - 2Z)/(Z + 2Z) = -\tfrac13$, and the dashpot takes $1 - \tfrac19 = \tfrac89$ of the energy.
4. At the knot each pulse lasts the same time. The transmitted pulse moves at half the speed, so it covers half the length in that time. The reflected pulse moves at the speed of the incident pulse.
:::

::: answer chk:trw-matching
1. $4(1.48 \times 10^{6})(3.96 \times 10^{7})/(1.48 \times 10^{6} + 3.96 \times 10^{7})^2 = 0.139$.
2. $\sqrt{(\qty{0.20}{kg/s})(\qty{0.80}{kg/s})} = \qty{0.40}{kg/s}$.
3. The wavelength in the layer is now \qty{33.3}{mm}, so the layer is half a wavelength thick. It reflects 0.8, as with no layer.
4. The echoes of a gradual change cancel for each wavelength shorter than the change. A quarter-wave layer needs a trip across and back of half a period, which holds for one frequency.
:::

## Exercises

::: answer exr:trw-wire
(a) $v = \qty{126}{m/s}$, $\langle u \rangle = \qty{0.0158}{J/m}$, $\langle P \rangle = \qty{1.99}{W}$. (b) $Z = \qty{0.632}{kg/s}$, and $\tfrac12 Z\omega^2A^2 = \qty{2.00}{W}$.
:::

::: solution exr:trw-wire
(a) $v = \sqrt{(\qty{80}{N})/(\qty{5.0e-3}{kg/m})} = \qty{126}{m/s}$ and $\omega = 2\pi(\qty{200}{Hz}) = \qty{1257}{rad/s}$. By @eq:trw-energy-harmonic, $\langle u \rangle = \tfrac12(\qty{5.0e-3}{kg/m})(\qty{1257}{rad/s})^2(\qty{2.0e-3}{m})^2 = \qty{0.0158}{J/m}$. By @eq:trw-power-u, $\langle P \rangle = (\qty{126}{m/s})(\qty{0.0158}{J/m}) = \qty{1.99}{W}$. (b) $Z = \sqrt{(\qty{80}{N})(\qty{5.0e-3}{kg/m})} = \qty{0.632}{kg/s}$, and $\tfrac12(\qty{0.632}{kg/s})(\qty{1257}{rad/s})^2(\qty{2.0e-3}{m})^2 = \qty{2.00}{W}$. The two results differ only by the rounding.
:::

::: answer exr:trw-triangle
(b) \qty{0.10}{J}, of which \qty{0.050}{J} is kinetic. (c) Twice as much.
:::

::: solution exr:trw-triangle
(a) Each side of the triangle has the slope $\pm h/\ell$. The pulse moves in one direction, so by @eq:trw-energy-equal the energy per length on each side is $F_\mathrm{T}(h/\ell)^2$. The two sides have the total length $2\ell$, so $E = 2\ell\,F_\mathrm{T}h^2/\ell^2 = 2F_\mathrm{T}h^2/\ell$. (b) $E = 2(\qty{50}{N})(\qty{0.010}{m})^2/(\qty{0.10}{m}) = \qty{0.10}{J}$. The kinetic and the potential energy are equal, so \qty{0.050}{J} is kinetic. (c) With half the width the slopes double, so the energy per length grows by 4, while the length of the pulse halves. The energy doubles, to \qty{0.20}{J}. A narrow pulse of the same height is steeper, and the energy is in the slopes.
:::

::: answer exr:trw-find-mu
(a) $Z_2/Z_1 = 1.5$ and $\mu_2 = \qty{4.5}{g/m}$. (b) 0.80 of the height.
:::

::: solution exr:trw-find-mu
(a) $\mathcal{R} = -0.20$. From @eq:trw-coefficients, $Z_2/Z_1 = (1 - \mathcal{R})/(1 + \mathcal{R}) = 1.20/0.80 = 1.5$. At the same tension $Z$ is proportional to $\sqrt{\mu}$, so $\mu_2 = 1.5^2 \times \qty{2.0}{g/m} = \qty{4.5}{g/m}$. (b) $\mathcal{T} = 1 + \mathcal{R} = 0.80$. The energy fractions are $0.20^2 = 0.04$ and $1.5 \times 0.80^2 = 0.96$, and they add up to 1.
:::

::: answer exr:trw-slinky
(a) $v_2/v_1 = \tfrac14$ and $Z_2/Z_1 = 4$. (b) $\mathcal{R} = -0.6$ and $\mathcal{T} = 0.4$. (c) 0.36 and 0.64. (d) A quarter of the length.
:::

::: solution exr:trw-slinky
(a) At the same tension $v$ is proportional to $1/\sqrt{\mu}$ and $Z$ to $\sqrt{\mu}$. With $\mu_2 = 16\mu_1$, $v_2/v_1 = \tfrac14$ and $Z_2/Z_1 = 4$. (b) $\mathcal{R} = (1 - 4)/(1 + 4) = -0.6$ and $\mathcal{T} = 2/(1 + 4) = 0.4$. In the last frames of @fig:trw-opening the pulse on the rope is upside down. Its depth is 0.6 of the height of the incident pulse, and the pulse on the slinky is 0.4 as high. (c) $\mathcal{R}^2 = 0.36$ goes back, and $4 \times 0.4^2 = 0.64$ goes on. (d) The pulse on the slinky moves at a quarter of the speed, so it is a quarter as long.
:::

::: answer exr:trw-bead
(c) Low frequencies pass and high frequencies reflect. (d) $\omega = \qty{200}{rad/s}$, $f = \qty{31.8}{Hz}$.
:::

::: hint exr:trw-bead
The bead moves with the string at its place, with the velocity $w_\mathrm{t}$, and the first condition $w_\mathrm{i} + w_\mathrm{r} = w_\mathrm{t}$ still holds. For a harmonic motion $\mathrm{d}/\mathrm{d}t$ becomes a factor $i\omega$.
:::

::: solution exr:trw-bead
(a) The net force along $y$ on the bead is $F_\mathrm{T}$ times the slope on the right minus the slope on the left. As in @der:trw-join the slopes are $-w_\mathrm{t}/v$ on the right and $-(w_\mathrm{i} - w_\mathrm{r})/v$ on the left, so the force is $Z(w_\mathrm{i} - w_\mathrm{r}) - Zw_\mathrm{t}$. It equals $m\,\mathrm{d}w_\mathrm{t}/\mathrm{d}t$. (b) Put $w_\mathrm{r} = w_\mathrm{t} - w_\mathrm{i}$ and $\mathrm{d}w_\mathrm{t}/\mathrm{d}t = i\omega w_\mathrm{t}$: $Z(2w_\mathrm{i} - w_\mathrm{t}) - Zw_\mathrm{t} = i\omega m\,w_\mathrm{t}$, so $w_\mathrm{t} = 2Z w_\mathrm{i}/(2Z + i\omega m)$. Then $\mathcal{R} = \mathcal{T} - 1 = -i\omega m/(2Z + i\omega m)$. (c) $|\mathcal{R}|^2 = \omega^2m^2/(4Z^2 + \omega^2m^2)$. When $\omega m \ll 2Z$ almost nothing reflects, and when $\omega m \gg 2Z$ almost all reflects: the bead passes low frequencies and reflects high ones. (d) $|\mathcal{R}|^2 = \tfrac12$ when $\omega m = 2Z$, so $\omega = 2(\qty{0.10}{kg/s})/(\qty{1.0e-3}{kg}) = \qty{200}{rad/s}$ and $f = \omega/2\pi = \qty{31.8}{Hz}$.
:::

::: answer exr:trw-probe
(a) 0.175. (b) \qty{7.44e6}{kg/(m^2 s)}. (c) \qty{0.125}{mm}. (d) \qty{4.49e6}{kg/(m^2 s)}.
:::

::: solution exr:trw-probe
(a) $4(3.4 \times 10^{7})(1.63 \times 10^{6})/(3.4 \times 10^{7} + 1.63 \times 10^{6})^2 = 0.175$. (b) $\sqrt{(3.4 \times 10^{7})(1.63 \times 10^{6})}\ \mathrm{kg/(m^2\,s)} = \qty{7.44e6}{kg/(m^2 s)}$. (c) $\lambda = (\qty{2500}{m/s})/(\qty{5.0e6}{Hz}) = \qty{0.50}{mm}$, and the layer is $\lambda/4 = \qty{0.125}{mm}$ thick. (d) $((3.4 \times 10^{7})(1.63 \times 10^{6})^2)^{1/3}\ \mathrm{kg/(m^2\,s)} = \qty{4.49e6}{kg/(m^2 s)}$. A quarter-wave layer cancels the echo at one frequency only. A short pulse is a sum of harmonic waves over a band of frequencies (Chapter 9). So the probe needs a layer that passes the whole band well, even if it does not cancel the echo at any one frequency.
:::

::: answer exr:trw-local-energy
(b) The energy between $a$ and $b$ changes at the rate $P(a) - P(b)$. (c) $P = 0$ at both ends.
:::

::: hint exr:trw-local-energy
Differentiate $u$ by the chain rule, and use $\partial^2 y/\partial x\,\partial t = \partial^2 y/\partial t\,\partial x$.
:::

::: solution exr:trw-local-energy
(a) $\partial u/\partial t = \mu\,y_t\,y_{tt} + F_\mathrm{T}\,y_x\,y_{xt}$, where the subscripts are partial derivatives. $\partial P/\partial x = -F_\mathrm{T}(y_{xx}\,y_t + y_x\,y_{tx})$. The sum is $y_t(\mu y_{tt} - F_\mathrm{T}y_{xx})$, which is zero by @eq:weq-string. (b) $\dfrac{\mathrm{d}}{\mathrm{d}t}\displaystyle\int_a^b u\,\mathrm{d}x = -\int_a^b \frac{\partial P}{\partial x}\,\mathrm{d}x = P(a) - P(b)$. The energy between $a$ and $b$ changes only by the power that flows in at $a$ minus the power that flows out at $b$. No energy appears or vanishes inside. (c) At a fixed end $y_t = 0$, so $P = 0$. Take $a$ and $b$ at the two ends: the total energy does not change.
:::

::: answer exr:trw-underwater
(a) $1.11 \times 10^{-3}$. (b) About 30 decibels weaker.
:::

::: solution exr:trw-underwater
(a) $4(412)(1.48 \times 10^{6})/(1.48 \times 10^{6} + 412)^2 = 1.11 \times 10^{-3}$. (b) $10\log_{10}(1.11 \times 10^{-3}) = -29.5$, so the sound in the water is about 30 decibels weaker. The rest of the power reflects back into the air, and almost all the sound stays above the surface.
:::
