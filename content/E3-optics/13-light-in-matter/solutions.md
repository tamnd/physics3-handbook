---
title: Solutions
---

## Check yourself

::: answer chk:lim-ready
1. $\tilde{x} = (F_0/m)/(\omega_0^2 - \omega^2 + \mathrm{i}\gamma\omega)$.
2. Far below the resonance the lag is zero. At the resonance it is a quarter period, $90^\circ$. Far above it the lag is half a period, $180^\circ$.
3. The full width between the half-power points is $\gamma$.
4. $P = \varepsilon_0\chi E = \qty{1.11e-7}{C/m^2}$.
5. $1/(3 + 4\mathrm{i}) = (3 - 4\mathrm{i})/25$. Its modulus is $0.2$ and its angle is $-53.13^\circ$.
6. $n = \sin(49.325^\circ)/\sin(30^\circ) = 1.517$.
:::

::: answer chk:lim-lorentz
1. Larger than 1, since \qty{500}{nm} lies below the resonance in frequency. It is larger at \qty{400}{nm}, which is closer to the resonance.
2. $N_\mathrm{e}$ doubles, so $\chi$ doubles. For a gas $n - 1 = \chi/2$, so $n - 1$ doubles too.
3. Against the push, as a free charge does. Then $\chi < 0$, and $n < 1$.
4. $\lambda^2 = \qty{2.4025}{\mu m^2}$, so $n^2 = 1 + 1.26460 \times 2.4025/(2.4025 - 0.0095) = 2.2696$, and $n = 1.5065$. SCHOTT gives $1.50065$.
:::

::: answer chk:lim-resonance
1. By @eq:lim-alpha the depth is $\lambda/(4\pi\kappa) = \qty{39.8}{\mu m}$.
2. From $\omega_0 - \gamma/2$ to $\omega_0 + \gamma/2$, the band in which the absorption is more than half its top.
3. The index comes from $\chi'$, and $\chi'$ comes from the resonances in the ultraviolet and the infrared. Far from a resonance $\chi''$ falls as $1/\Delta^2$, but $\chi'$ falls only as $1/\Delta$.
4. $n - 1$ falls to half, as $1/\Delta$, and $\kappa$ falls to a quarter, as $1/\Delta^2$.
:::

## Electrons on springs

::: answer exr:lim-hydrogen-spring
(a) $k_\mathrm{s} = \qty{1.56e3}{N/m}$, $\omega_0 = \qty{4.13e16}{rad/s}$, $\lambda_0 = \qty{45.6}{nm}$. (b) $\hbar\omega_0 = \qty{27.2}{eV}$. (c) Lyman $\alpha$ lies at a wavelength 2.67 times as long.
:::

::: solution exr:lim-hydrogen-spring
(a) By @eq:lim-thomson-spring, $k_\mathrm{s} = e^2/(4\pi\varepsilon_0a^3)$ with $a = \qty{5.29e-11}{m}$, which gives \qty{1.56e3}{N/m}. Then $\omega_0 = \sqrt{k_\mathrm{s}/m_\mathrm{e}} = \qty{4.13e16}{rad/s}$, and $\lambda_0 = 2\pi c/\omega_0 = \qty{45.6}{nm}$.

(b) $\hbar\omega_0 = \qty{4.36e-18}{J}$, which is \qty{27.2}{eV}. This is twice the energy needed to free the electron, \qty{13.6}{eV}.

(c) Lyman $\alpha$ has the photon energy $hc/\lambda = \qty{10.2}{eV}$. The model puts the resonance 2.67 times too high in frequency. Thomson's sphere is the wrong picture of hydrogen, whose electron is not inside a cloud of positive charge. Still, the model gets the order of magnitude and the far ultraviolet right.
:::

::: answer exr:lim-water-resonance
(a) $B = 0.7550$ and $\lambda_0 = \qty{99.9}{nm}$. (b) $1.33514$, which is $2.4 \times 10^{-4}$ below the measured value. (c) $\sqrt{1 + B} = 1.325$, against 8.9. (d) $N_\mathrm{e} = \qty{8.44e28}{m^{-3}}$, about 2.5 per molecule.
:::

::: solution exr:lim-water-resonance
(a) In micrometres, $1/(n^2 - 1)$ is $1.243825$ at $1/\lambda^2 = 6.10567$, and $1.293797$ at $1/\lambda^2 = 2.32164$. The slope is $-0.049972/3.78403 = -0.0132060$, in $\mu\mathrm{m}^2$. The line meets the axis at $1/B = 1.293797 + 0.0132060 \times 2.32164 = 1.324456$, so $B = 0.75503$. Then $\lambda_0^2 = 0.0132060 \times 0.75503 = \qty{0.0099709}{\mu m^2}$, and $\lambda_0 = \qty{99.9}{nm}$.

(b) At \qty{0.532}{\mu m}, $\lambda^2 = 0.283024$, and $n^2 = 1 + 0.75503 \times 0.283024/(0.283024 - 0.009971) = 1.78260$, so $n = 1.33514$. The measured value is $1.33538$. The model misses by three times as much as for N-BK7. Water has strong resonances in the infrared, near \qty{3}{\mu m}, which the model leaves out.

(c) The model has only electrons. In a slow field the water molecules turn their dipoles to follow it, and that gives the large dielectric constant. At the frequencies of light the molecules cannot turn, so only the electrons count.

(d) $\omega_0 = 2\pi c/\lambda_0 = \qty{1.886e16}{rad/s}$ and $\omega_\mathrm{p}^2 = B\omega_0^2 = \qty{2.69e32}{s^{-2}}$. So $N_\mathrm{e} = \varepsilon_0m_\mathrm{e}\omega_\mathrm{p}^2/e^2 = \qty{8.44e28}{m^{-3}}$. A cubic metre of water, \qty{998}{kg}, holds $3.34 \times 10^{28}$ molecules. The model uses about 2.5 of the 8 outer electrons of each molecule, a share close to that of N-BK7.
:::

::: answer exr:lim-air-index
(a) $\omega_\mathrm{p}^2 = \qty{2.02e29}{s^{-2}}$ and $N_\mathrm{e} = \qty{6.34e25}{m^{-3}}$. (b) About 2.4 of the 10 outer electrons. (c) $n - 1$ is proportional to $N_\mathrm{e}$, and so to the number of molecules per unit volume.
:::

::: solution exr:lim-air-index
(a) The gas is dilute, so $n - 1 = \chi/2$. Far from the resonance, $\chi = \omega_\mathrm{p}^2/(\omega_0^2 - \omega^2)$, and so $\omega_\mathrm{p}^2 = 2(n - 1)(\omega_0^2 - \omega^2)$. Here $\omega_0 = 2\pi c/\lambda_0 = \qty{1.884e16}{rad/s}$ and $\omega = \qty{3.198e15}{rad/s}$, so $\omega_0^2 - \omega^2 = \qty{3.446e32}{s^{-2}}$. Then $\omega_\mathrm{p}^2 = 2 \times 2.93 \times 10^{-4} \times \qty{3.446e32}{s^{-2}} = \qty{2.02e29}{s^{-2}}$, and $N_\mathrm{e} = \varepsilon_0m_\mathrm{e}\omega_\mathrm{p}^2/e^2 = \qty{6.34e25}{m^{-3}}$.

(b) $6.34 \times 10^{25}/2.69 \times 10^{25} = 2.36$ electrons per molecule. As for glass and water, only a part of the outer electrons appears in the fit.

(c) Each molecule adds the same small polarization, so $\chi$ is proportional to the number of molecules per unit volume. At a fixed temperature that number is proportional to the pressure, and so is $n - 1 = \chi/2$.
:::

::: answer exr:lim-x-ray
(a) $N_\mathrm{e} = \qty{7.55e29}{m^{-3}}$ and $\omega_\mathrm{p} = \qty{4.90e16}{rad/s}$. (b) $\delta = 8.0 \times 10^{-6}$. (c) $\theta_\mathrm{c} = 0.23^\circ$.
:::

::: solution exr:lim-x-ray
(a) A unit of $\mathrm{SiO_2}$ has the mass $\qty{60.08}{g/mol}$. A cubic metre of glass holds $(2510/0.06008) \times 6.022 \times 10^{23} = 2.516 \times 10^{28}$ units, and so $N_\mathrm{e} = 30 \times 2.516 \times 10^{28} = \qty{7.55e29}{m^{-3}}$. Then $\omega_\mathrm{p} = \sqrt{N_\mathrm{e}e^2/(\varepsilon_0m_\mathrm{e})} = \qty{4.90e16}{rad/s}$.

(b) Far above every resonance, $\omega_0^2$ is negligible next to $\omega^2$, and the damping too. Then $\chi = -\omega_\mathrm{p}^2/\omega^2$, and $n = \sqrt{1 - \omega_\mathrm{p}^2/\omega^2} \approx 1 - \omega_\mathrm{p}^2/(2\omega^2)$. The X-rays have $\omega = 2\pi c/\lambda = \qty{1.223e19}{rad/s}$, so $\delta = 8.0 \times 10^{-6}$.

(c) From $\cos\theta = n\cos\theta_\mathrm{t}$, the ray in the glass has $\cos\theta_\mathrm{t} = \cos\theta/n$. Since $n < 1$, this is larger than $\cos\theta$. A ray in the glass exists only if $\cos\theta_\mathrm{t} \le 1$, that is, if $\cos\theta \le n$. The limit is $\cos\theta_\mathrm{c} = n = 1 - \delta$. For a small angle $\cos\theta_\mathrm{c} \approx 1 - \theta_\mathrm{c}^2/2$, so $\theta_\mathrm{c} = \sqrt{2\delta} = \qty{4.0e-3}{rad}$, or $0.23^\circ$. Mirrors for X-rays work at such grazing angles.
:::

## Dispersion and absorption near a resonance

::: answer exr:lim-bk7-uv
(a) $\alpha_\mathrm{a} = \qty{120}{m^{-1}}$ at \qty{300}{nm} and \qty{55.5}{m^{-1}} at \qty{310}{nm}. (b) $0.30$ and $0.57$.
:::

::: solution exr:lim-bk7-uv
(a) By @eq:lim-alpha, $\alpha_\mathrm{a} = 4\pi\kappa/\lambda$. At \qty{300}{nm} this is $4\pi \times 2.86 \times 10^{-6}/(\qty{3.00e-7}{m}) = \qty{120}{m^{-1}}$. At \qty{310}{nm} it is \qty{55.5}{m^{-1}}.

(b) The irradiance falls as $\mathrm{e}^{-\alpha_\mathrm{a}z}$. Over $z = \qty{0.010}{m}$ the share is $\mathrm{e}^{-1.20} = 0.30$ at \qty{300}{nm}, and $\mathrm{e}^{-0.555} = 0.57$ at \qty{310}{nm}. These are the values of @fig:lim-opening (c). Over these \qty{10}{nm} the share almost halves, so the glass cuts the ultraviolet off sharply.
:::

::: answer exr:lim-dense-reflect
(a) $1 + \chi$ is real and negative in the band. (b) $R = 1$. (c) The band runs from $\omega_0$ to $1.166\,\omega_0$. At $1.05\,\omega_0$, $\kappa = 1.585$, and the field falls to $1/\mathrm{e}$ over $0.100\lambda$.
:::

::: solution exr:lim-dense-reflect
(a) With $\gamma = 0$, $1 + \chi = 1 + \omega_\mathrm{p}^2/(\omega_0^2 - \omega^2)$ is real. For $\omega > \omega_0$ the fraction is negative, and it is below $-1$ while $\omega^2 - \omega_0^2 < \omega_\mathrm{p}^2$. So in the band $1 + \chi$ is a negative real number. Its square roots are $\pm\mathrm{i}\sqrt{-(1 + \chi)}$. The root $-\mathrm{i}\kappa$ with $\kappa > 0$ gives a field that falls with depth, $\mathrm{e}^{-\kappa k_0z}$, so it is the one that fits a wave entering the material.

(b) With $\tilde{n} = -\mathrm{i}\kappa$, $R = |(-\mathrm{i}\kappa - 1)/(-\mathrm{i}\kappa + 1)|^2$. The top and the bottom both have the modulus squared $1 + \kappa^2$, so $R = 1$.

(c) The band runs up to $\sqrt{1 + 0.36}\,\omega_0 = 1.166\,\omega_0$. At $1.05\,\omega_0$, $1 + \chi = 1 + 0.36/(1 - 1.1025) = -2.512$, so $\kappa = 1.585$. The field falls to $1/\mathrm{e}$ over $1/(\kappa k_0) = \lambda/(2\pi\kappa) = 0.100\lambda$. The light hardly enters the material before it turns back.
:::

::: answer exr:lim-power-chi
(a) $\alpha_\mathrm{a}I = (2\kappa\omega/c)(\tfrac12n\varepsilon_0cE_0^2) = \varepsilon_0\omega n\kappa E_0^2$. (b) With $2n\kappa = \chi''$ it becomes $\tfrac12\varepsilon_0\omega\chi''E_0^2$. (c) Both steps are exact.
:::

::: solution exr:lim-power-chi
(a) The layer of unit area and thickness $\mathrm{d}z$ has the volume $\mathrm{d}z$. The power that leaves it is less than the power that enters by $\alpha_\mathrm{a}I\,\mathrm{d}z$, so the loss per unit volume is $\alpha_\mathrm{a}I$. With $\alpha_\mathrm{a} = 2\kappa\omega/c$ from @eq:lim-alpha, it is $(2\kappa\omega/c)(\tfrac12n\varepsilon_0cE_0^2) = \varepsilon_0\omega n\kappa E_0^2$.

(b) @eq:lim-n-kappa gives $n\kappa = \chi''/2$. So the loss is $\tfrac12\varepsilon_0\omega\chi''E_0^2$, which is @eq:lim-absorbed. The energy that the wave loses is the energy that the electrons take and pass on to the damping.

(c) @eq:lim-n-kappa holds for any $\chi$, small or large, and @eq:lim-absorbed uses the field $E_0$ that acts on the electrons. Neither step uses $|\chi| \ll 1$.
:::

::: answer exr:lim-line-area
(a) The area is $\kappa_\mathrm{max}\,\pi\gamma/2 = \pi\omega_\mathrm{p}^2/(4\omega_0)$. (b) $\kappa_\mathrm{max}$ halves, the width doubles, and the area stays the same. (c) The area measures $\omega_\mathrm{p}^2$, and so the number of electrons that take part in the line.
:::

::: hint exr:lim-line-area
Write $\mathrm{d}\omega = -\mathrm{d}\Delta$, and change to the variable $u = 2\Delta/\gamma$. Then use $\int_{-\infty}^{\infty}\mathrm{d}u/(1 + u^2) = \pi$.
:::
