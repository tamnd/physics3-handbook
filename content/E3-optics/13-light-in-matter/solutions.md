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

::: answer chk:lim-dispersion
1. $n = 1.5000 + 0.0040/0.16 = 1.5250$ at \qty{400}{nm}, and $1.5000 + 0.0040/0.49 = 1.5082$ at \qty{700}{nm}.
2. Its resonance lies near \qty{10}{\mu m}, at a lower frequency than visible light. Above a resonance in frequency the electrons, or here the atoms, move against the push, so the term is negative.
3. Glass Q. The rule gives $\lambda_0 = \sqrt{0.62/60}\ \mu\mathrm{m} = \qty{102}{nm}$ for P and $\sqrt{0.62/36}\ \mu\mathrm{m} = \qty{131}{nm}$ for Q.
4. By @eq:lim-thin-spread, $4.0^\circ/40 = 0.10^\circ$.
:::

::: answer chk:lim-absorption
1. Four layers of \qty{5}{mm} pass $0.80^4 = 0.41$.
2. The absorbance grows with $c\ell$, which stays the same, so it is still 0.30.
3. $z_{1/2} = \ln 2/\qty{0.34}{m^{-1}} = \qty{2.0}{m}$.
4. Light scattered out of the beam is lost from it too, so the beam falls faster than the absorption by itself gives. The law then needs an extinction coefficient for absorption and scattering together.
:::

::: answer chk:lim-group
1. $n_\mathrm{g} = 1.600 + 500 \times 1.0 \times 10^{-4} = 1.650$, and $v_\mathrm{g} = c/1.650 = \qty{1.82e8}{m/s}$.
2. Where $\mathrm{d}n/\mathrm{d}\lambda > 0$, in the anomalous dispersion inside an absorption line.
3. $\Delta\tau = 17 \times 0.2 \times 80\ \mathrm{ps} = \qty{272}{ps}$.
4. $D$ is zero at one wavelength only, and the band of a pulse reaches to both sides of it, where $D$ is not zero. The guide also adds a dispersion of its own.
:::

::: answer chk:lim-metals
1. $\omega_\mathrm{p} = \qty{2.40e16}{rad/s}$, so $\lambda_\mathrm{p} = \qty{78.5}{nm}$.
2. There $n^2 < 0$, so $\tilde{n} = -\mathrm{i}\kappa$, and $|(\tilde{n} - 1)/(\tilde{n} + 1)|^2 = (1 + \kappa^2)/(1 + \kappa^2) = 1$.
3. By @eq:lim-fp, $N_\mathrm{e} = (\qty{6.0e6}{Hz}/\qty{8.98}{Hz})^2 = \qty{4.5e11}{m^{-3}}$.
4. It falls to a quarter, since it goes as $1/f^2$.
:::

::: answer chk:lim-scattering
1. With $x = \lambda_0/\lambda$, @eq:lim-scatter far from the line gives $\sigma_\mathrm{s} = \sigma_\mathrm{T}x^4/(1 - x^2)^2$. The ratio is 10.2, against $(700/400)^4 = 9.38$ for the bare law.
2. $\tau = 2.15 \times 10^{29} \times 1.59 \times 10^{-30} = 0.34$.
3. In the crystal each small volume to the side has a partner whose wave arrives half a period later, so the waves cancel. In a gas the number of molecules in a volume varies at random, and the waves of these excesses add in power.
4. The sky scatters sunlight with the weight $1/\lambda^4$, so its light is blue. The direct light of a low Sun crosses a long path of air, which has scattered most of its blue light away.
:::

::: answer chk:lim-prism-lab
1. The indices of all colours differ by less than 0.01, so @eq:rfr-min-deviation changes each of them by almost the same amount, $-0.0072$ for each degree of $A$.
2. It falls by $3 \times 1.0 \times 10^{-4} = 3 \times 10^{-4}$.
3. Water disperses weakly. The two lines, \qty{2.1}{nm} apart, are turned only $0.006^\circ$ apart, 0.3 pixels, while the slit has an image 0.9 pixels wide. The grating of the DVD turned them much further apart than its slit image.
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
(a) In micrometres, $1/(n^2 - 1)$ is $1.243825$ at $1/\lambda^2 = 6.10567$, and $1.293797$ at $1/\lambda^2 = 2.32164$. The slope is $-0.049972/3.78403 = -0.0132060$, in $\mu\mathrm{m}^2$. The line meets the axis at $1/B = 1.293797 + 0.0132060 \times 2.32164 = 1.324457$, so $B = 0.75503$. Then $\lambda_0^2 = 0.0132060 \times 0.75503 = \qty{0.0099709}{\mu m^2}$, and $\lambda_0 = \qty{99.9}{nm}$.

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

## Dispersion of glass and water

::: answer exr:lim-cauchy-silica
(a) $A = 1.44815$ and $B_\mathrm{c} = 0.00354\ \mu\mathrm{m}^2$. (b) $1.46976$, $1.45128$ and $1.44963$, too high by $0.00015$, $0.00165$ and $0.00561$. (c) It fails in the infrared, because it lacks the infrared term.
:::

::: solution exr:lim-cauchy-silica
(a) Subtract the two equations: $B_\mathrm{c}(1/0.4861^2 - 1/0.6563^2) = 1.46313 - 1.45637$. The bracket is $1.9104\ \mu\mathrm{m}^{-2}$, so $B_\mathrm{c} = 0.00676/1.9104 = 0.00354\ \mu\mathrm{m}^2$. Then $A = 1.46313 - 0.00354/0.2363 = 1.44815$.

(b) At \qty{404.7}{nm}, $n = 1.44815 + 0.00354/0.16378 = 1.46976$, which is $0.00015$ above the data. At \qty{1064}{nm}, $n = 1.45128$, which is $0.00165$ too high, and at \qty{1550}{nm}, $n = 1.44963$, which is $0.00561$ too high.

(c) Near the two lines the fit is good, and a little outside them it is still within $2 \times 10^{-4}$. In the infrared it misses more and more, as Cauchy's fit of N-BK7 did. Its index only falls towards $A$, while the infrared term of @eq:lim-sellmeier pulls the real index down below $A$.
:::

::: answer exr:lim-sellmeier-terms
(a) $1.05800$, $0.24606$ and $-0.00338$, so $n_\mathrm{d} = 1.51680$. (b) The index rises by $0.00111$ at \qty{587.56}{nm} and by $0.00797$ at \qty{1550}{nm}. (c) The term grows as $\lambda^2$ while $\lambda^2 \ll C_3$.
:::

::: solution exr:lim-sellmeier-terms
(a) At \qty{587.56}{nm}, $\lambda^2 = 0.345227\ \mu\mathrm{m}^2$. The first term is $1.03961 \times 0.345227/(0.345227 - 0.0060007) = 1.05800$. In the same way the second is $0.24606$, and the third is $1.01047 \times 0.345227/(0.345227 - 103.5607) = -0.00338$. So $n^2 = 2.30068$ and $n_\mathrm{d} = 1.51680$, as on the data sheet.

(b) Without the third term, $n^2 = 2.30406$ and $n = 1.51791$, which is $0.00111$ higher. At \qty{1550}{nm} the terms are $1.04222$, $0.23374$ and $-0.02400$. The full formula gives $1.50065$, and without the third term $1.50863$, which is $0.00797$ higher.

(c) For $\lambda^2 \ll C_3$ the third term is about $-B_3\lambda^2/C_3$, so it grows as $\lambda^2$. From \qty{587.56}{nm} to \qty{1550}{nm}, $\lambda^2$ grows seven times, and so does the term. The ultraviolet terms change little there, since they are already near their values at long wavelengths. So the infrared term sets the fall of the index in the near infrared.
:::

::: answer exr:lim-prism-pair
(a) $A_2 = 2.64^\circ$, and the pair turns yellow light by $3.10^\circ$. (b) $A_2 = 6.59^\circ$, and the F and C rays leave $0.121^\circ$ apart. (c) The pair of (b) suits a spectroscope that looks straight through, and the pair of (a) a prism that turns a beam without colours.
:::

::: solution exr:lim-prism-pair
(a) The first prism spreads F from C by $(n_\mathrm{F} - n_\mathrm{C})_1A_1 = 0.00806 \times 10.0^\circ = 0.0806^\circ$. The second, turned the other way, spreads them back by $0.03055\,A_2$. The two cancel for $A_2 = 0.0806^\circ/0.03055 = 2.64^\circ$. The first prism turns yellow light by $0.51680 \times 10.0^\circ = 5.17^\circ$, and the second turns it back by $0.78472 \times 2.64^\circ = 2.07^\circ$. The pair turns it by $3.10^\circ$.

(b) Now the deviations cancel: $0.78472\,A_2 = 5.168^\circ$, so $A_2 = 6.59^\circ$. The second prism then spreads the colours by $0.03055 \times 6.59^\circ = 0.201^\circ$, and the first by $0.081^\circ$ the other way. The F and C rays leave $0.121^\circ$ apart.

(c) A spectroscope that looks straight through needs no deviation but a spread, the pair of (b). A prism that turns a beam without colours needs a deviation but no spread, the pair of (a). The pair of (a) works as the achromatic doublet of Chapter 3 works for lenses. The flint glass has the larger spread for its deviation, so a weaker prism of it cancels the spread of the crown.
:::

## Absorption

::: answer exr:lim-dye-cross-section
(a) $\sigma = \qty{3.8e-20}{m^2}$. (b) $1.0 \times 10^{-5}\ \mathrm{mol/L}$, or $6.0 \times 10^{21}$ molecules per cubic metre, $1.8 \times 10^{-7}$ of the molecules of water. (c) $\sigma$ is $2 \times 10^9$ times that of water, and about \qty{4}{\%} of the size of the molecule.
:::

::: solution exr:lim-dye-cross-section
(a) By @eq:lim-beer, $A_{10} = \alpha_\mathrm{a}\ell/\ln 10 = N\sigma\ell/\ln 10$. With the concentration $c$ in moles per unit volume, $N = N_\mathrm{A}c$. Compare with $A_{10} = \varepsilon_\mathrm{m}c\ell$: $\varepsilon_\mathrm{m} = N_\mathrm{A}\sigma/\ln 10$, so $\sigma = \varepsilon_\mathrm{m}\ln 10/N_\mathrm{A}$. In SI units, $1\ \mathrm{L\,mol^{-1}\,cm^{-1}} = 10^{-3}\ \mathrm{m^3}/(\mathrm{mol} \times 10^{-2}\ \mathrm{m}) = 0.1\ \mathrm{m^2/mol}$. So $\varepsilon_\mathrm{m} = 1.0 \times 10^4\ \mathrm{m^2/mol}$ and $\sigma = 2.303 \times 10^4/(6.022 \times 10^{23})\ \mathrm{m^2} = \qty{3.8e-20}{m^2}$.

(b) $c = A_{10}/(\varepsilon_\mathrm{m}\ell) = 1/(1.0 \times 10^5 \times 1)\ \mathrm{mol/L} = 1.0 \times 10^{-5}\ \mathrm{mol/L}$. That is $\qty{1.0e-2}{mol/m^3}$, or $N = 6.0 \times 10^{21}\ \mathrm{m^{-3}}$. Water has $3.34 \times 10^{28}$ molecules per cubic metre, so the dye is $1.8 \times 10^{-7}$ of them.

(c) $\sigma/\qty{1.9e-29}{m^2} = 2 \times 10^9$. The molecule has an area of about $10^{-18}\ \mathrm{m^2}$, so at the top of its band it catches the light that falls on about \qty{4}{\%} of it. At a strong band of the electrons the cross-section is a few per cent of the area of the molecule; at an overtone of a vibration of the molecule it is only about a two-billionth of that.
:::

::: answer exr:lim-diver
(a) $0.91$ at \qty{450}{nm}, $0.57$ at \qty{550}{nm} and $0.033$ at \qty{650}{nm}. (b) Almost no red light reaches it, so it has nothing red to send back. (c) $0.51$.
:::

::: solution exr:lim-diver
(a) By @eq:lim-beer the share is $\mathrm{e}^{-\alpha_\mathrm{a}z}$ with $z = \qty{10}{m}$: $\mathrm{e}^{-0.092} = 0.91$, $\mathrm{e}^{-0.565} = 0.57$ and $\mathrm{e}^{-3.40} = 0.033$.

(b) The fish looks red because it sends back red light and absorbs blue and green light. At \qty{10}{m} only \qty{3}{\%} of the red light of the Sun is left, and the red light that the fish sends back is cut further on its way to the eye. The fish sends back little of any colour, so it looks dark grey.

(c) The light of the lamp goes \qty{1}{m} to the fish and \qty{1}{m} back, \qty{2}{m} in all. At \qty{650}{nm}, $\mathrm{e}^{-0.340 \times 2} = 0.51$ of it comes back. Divers carry lamps to see the true colours of the reef.
:::

## Group index

::: answer exr:lim-group-cauchy
(b) $n = 1.51848$ and $n_\mathrm{g} = 1.54638$, against $1.51852$ and $1.54620$. (c) \qty{9.2}{ps}.
:::

::: solution exr:lim-group-cauchy
(a) $\mathrm{d}n/\mathrm{d}\lambda = -2B_\mathrm{c}/\lambda^3$, so by @eq:lim-group-index $n_\mathrm{g} = A + B_\mathrm{c}/\lambda^2 + 2B_\mathrm{c}/\lambda^2 = A + 3B_\mathrm{c}/\lambda^2$.

(b) At $\lambda = \qty{0.55}{\mu m}$, $B_\mathrm{c}/\lambda^2 = 0.01395$. So $n = 1.51848$ and $n_\mathrm{g} = 1.50453 + 0.04185 = 1.54638$. The index misses by $4 \times 10^{-5}$ and the group index by $1.8 \times 10^{-4}$. The group index needs the slope of the curve, which a fit of two terms gives less well than the curve itself.

(c) The pulse needs $n_\mathrm{g}L/c$ and a crest $nL/c$. The difference is $(1.54620 - 1.51852) \times \qty{0.1}{m}/c = \qty{9.2}{ps}$.
:::

::: answer exr:lim-plasma-group
(b) $v_\mathrm{p} = c/n$ is faster than light and $v_\mathrm{g} = cn$ slower. (c) $n = 0.866$, $n_\mathrm{g} = 1.155$, $v_\mathrm{p} = 1.155c = \qty{3.46e8}{m/s}$ and $v_\mathrm{g} = 0.866c = \qty{2.60e8}{m/s}$.
:::

::: solution exr:lim-plasma-group
(a) Differentiate $n^2 = 1 - \omega_\mathrm{p}^2/\omega^2$: $2n\,\mathrm{d}n/\mathrm{d}\omega = 2\omega_\mathrm{p}^2/\omega^3$. So $\omega\,\mathrm{d}n/\mathrm{d}\omega = \omega_\mathrm{p}^2/(n\omega^2) = (1 - n^2)/n$, and $n_\mathrm{g} = n + (1 - n^2)/n = 1/n$.

(b) $v_\mathrm{p} = c/n$ and $v_\mathrm{g} = c/n_\mathrm{g} = cn$, so $v_\mathrm{p}v_\mathrm{g} = c^2$. Above $\omega_\mathrm{p}$, $n < 1$. The crests move faster than light, and the groups, which carry the energy, move slower.

(c) $n = \sqrt{1 - 1/4} = 0.866$ and $n_\mathrm{g} = 1/0.866 = 1.155$. Then $v_\mathrm{p} = c/0.866 = \qty{3.46e8}{m/s}$ and $v_\mathrm{g} = 0.866c = \qty{2.60e8}{m/s}$.
:::

::: answer exr:lim-short-pulse
(a) \qty{3.53}{nm}, \qty{0.353}{nm} and \qty{0.0353}{nm}. (c) $\Delta t = \qty{78}{ps}$, which comes out \qty{110}{ps} long. A shorter pulse has a wider band, and the colours of the band spread it further.
:::

::: hint exr:lim-short-pulse
For (a), differentiate $\lambda = c/\nu$. For (b), write the duration squared as $\Delta t^2 + K^2/\Delta t^2$ with $K = 0.441\,DL\lambda^2/c$, and find where its derivative with respect to $\Delta t^2$ is zero.
:::

## Metals and plasmas

::: answer exr:lim-silver-film
(a) $\omega_\mathrm{p} = \qty{1.37e16}{rad/s}$, $\hbar\omega_\mathrm{p} = \qty{9.0}{eV}$ and $\lambda_\mathrm{p} = \qty{138}{nm}$. (b) $\kappa = 3.86$, and the depth is \qty{11.3}{nm}. (c) \qty{52}{nm}. The bound electrons add to the susceptibility and move the edge to lower frequencies.
:::

::: solution exr:lim-silver-film
(a) By @eq:lim-free, $\omega_\mathrm{p} = \sqrt{N_\mathrm{e}e^2/(\varepsilon_0m_\mathrm{e})} = \qty{1.37e16}{rad/s}$. Then $\hbar\omega_\mathrm{p} = \qty{1.44e-18}{J} = \qty{9.0}{eV}$, and $\lambda_\mathrm{p} = 2\pi c/\omega_\mathrm{p} = \qty{138}{nm}$.

(b) $\omega_\mathrm{p}/\omega = 550/137.9 = 3.99$, so $n^2 = 1 - 15.9 = -14.9$ and $\kappa = 3.86$. By @eq:lim-alpha the irradiance falls to $1/\mathrm{e}$ in $\lambda/(4\pi\kappa) = \qty{11.3}{nm}$.

(c) The film passes \qty{1}{\%} when its thickness is $\ln 100 = 4.6$ such depths, \qty{52}{nm}. The bound electrons of the silver ions also respond to the light. As for potassium in @tbl:lim-alkali, they add to the susceptibility, so $n^2$ crosses zero at a lower frequency than the free electrons by themselves give, near \qty{320}{nm} instead of \qty{138}{nm}.
:::

::: answer exr:lim-slant-radio
(b) $f = f_\mathrm{p,max}/\cos\theta_0$. (c) \qty{18.0}{MHz} at $60^\circ$, coming down \qty{1040}{km} away, and \qty{34.8}{MHz} at $75^\circ$, coming down \qty{2240}{km} away.
:::

::: solution exr:lim-slant-radio
(a) As the wave climbs, $n$ falls, so $\sin\theta = \sin\theta_0/n$ grows. The ray bends away from the vertical. It turns where it runs flat, $\theta = 90^\circ$, which is where $n = \sin\theta_0$. If $n$ never falls that low, the wave goes through.

(b) The wave turns where $n^2 = 1 - f_\mathrm{p}^2/f^2 = \sin^2\theta_0$, that is where $f_\mathrm{p} = f\cos\theta_0$. The layer can supply this only if $f\cos\theta_0 \le f_\mathrm{p,max}$. So waves up to $f = f_\mathrm{p,max}/\cos\theta_0$ come back. For $\theta_0 = 0$ this is the rule for waves sent straight up.

(c) For $60^\circ$, $f = \qty{9.0}{MHz}/0.5 = \qty{18.0}{MHz}$. For $75^\circ$, $f = \qty{9.0}{MHz}/\cos 75^\circ = \qty{34.8}{MHz}$. A mirror at the height $h$ sends the wave down at the distance $2h\tan\theta_0$: \qty{1040}{km} for $60^\circ$ and \qty{2240}{km} for $75^\circ$. A slanting wave of several times the frequency still comes back, which is why short waves reach far.
:::

::: answer exr:lim-gps-tec
(a) $\mathrm{TEC} = \qty{2.86e17}{m^{-2}}$. (b) \qty{4.64}{m} at \qty{1575.42}{MHz} and \qty{7.64}{m} at \qty{1227.60}{MHz}. (c) $a = f_1^2/(f_1^2 - f_2^2) = 2.546$ and $b = -f_2^2/(f_1^2 - f_2^2) = -1.546$.
:::

::: solution exr:lim-gps-tec
(a) By @eq:lim-tec the difference of the two extra paths is $40.3\,\mathrm{TEC}\,(1/f_2^2 - 1/f_1^2)$. The bracket is $6.636 \times 10^{-19} - 4.029 \times 10^{-19} = 2.606 \times 10^{-19}\ \mathrm{s^2}$. So $\mathrm{TEC} = \qty{3.0}{m}/(40.3 \times 2.606 \times 10^{-19}\ \mathrm{m^3}) = \qty{2.86e17}{m^{-2}}$, within the range that the ITU gives.

(b) $\Delta L_1 = 40.3 \times 2.86 \times 10^{17}/(1.57542 \times 10^9)^2\ \mathrm{m} = \qty{4.64}{m}$, and $\Delta L_2 = \qty{7.64}{m}$. Their difference is the measured \qty{3.0}{m}.

(c) The measured paths are $L_1 = L + K/f_1^2$ and $L_2 = L + K/f_2^2$, with the true path $L$ and $K = 40.3\,\mathrm{TEC}$. Then $aL_1 + bL_2 = L + K(a/f_1^2 + b/f_2^2)$ with $a + b = 1$. The bracket is zero for $a f_2^2 = -b f_1^2$, which gives $a = f_1^2/(f_1^2 - f_2^2) = 2.546$ and $b = -1.546$. The combination removes the ionosphere, but it multiplies the noise of each path by about 3.
:::

::: answer exr:lim-ito
(a) Above \qty{1.22}{\mu m}. (b) $n = 1.74$ and $R = 0.073$. (c) At \qty{10}{\mu m}, $n^2 \approx -250$, so the film sends the heat radiation of the room back into it.
:::

::: hint exr:lim-ito
The film reflects all the light where $n^2 < 0$, that is where $\omega < \omega_\mathrm{p}/\sqrt{\varepsilon_\infty}$. With $0.35\,m_\mathrm{e}$, $\omega_\mathrm{p} = \qty{3.02e15}{rad/s}$, which belongs to the wavelength \qty{0.62}{\mu m}.
:::

## Scattering

::: answer exr:lim-sunset-light
(a) $\tau = 0.216$ at \qty{450}{nm} and $0.0370$ at \qty{700}{nm}. (b) For $m = 1$, 0.805 and 0.964. For $m = 38$, $2.7 \times 10^{-4}$ and 0.245. (c) The ratio falls from 0.84 to 0.0011, by a factor of about 760.
:::

::: solution exr:lim-sunset-light
(a) $\tau(450) = 0.097 \times (550/450)^4 = 0.097 \times 2.231 = 0.216$, and $\tau(700) = 0.097 \times 0.381 = 0.0370$.

(b) The direct light falls as $\mathrm{e}^{-m\tau}$. With the Sun overhead, $\mathrm{e}^{-0.2164} = 0.805$ of the blue light and $\mathrm{e}^{-0.037} = 0.964$ of the red light reach the ground. With the Sun on the horizon, $\mathrm{e}^{-8.23} = 2.7 \times 10^{-4}$ of the blue light and $\mathrm{e}^{-1.405} = 0.245$ of the red light.

(c) The ratio of blue to red is $0.805/0.964 = 0.84$ at noon and $2.7 \times 10^{-4}/0.245 = 0.0011$ at sunset. The setting Sun has lost almost all its blue light, and still a quarter of its red light, so it looks red.
:::

::: answer exr:lim-fibre-rayleigh
(a) 0.27 dB/km at \qty{1310}{nm} and 1.55 dB/km at \qty{850}{nm}. (b) \qty{143}{km}, \qty{73}{km} and \qty{13}{km}. (c) Above about \qty{1.6}{\mu m} the glass begins to absorb.
:::

::: solution exr:lim-fibre-rayleigh
(a) The loss in decibels is proportional to the scattering coefficient, so it goes as $1/\lambda^4$. At \qty{1310}{nm} it is $0.14 \times (1550/1310)^4 = 0.27$ dB/km, and at \qty{850}{nm} it is $0.14 \times (1550/850)^4 = 1.55$ dB/km.

(b) A fall to \qty{1}{\%} is 20 dB. That takes $20/0.14 = \qty{143}{km}$ at \qty{1550}{nm}, \qty{73}{km} at \qty{1310}{nm} and \qty{13}{km} at \qty{850}{nm}.

(c) Scattering falls further at longer wavelengths, but the infrared resonance of silica near \qty{10}{\mu m} (@tbl:lim-resonances) makes the glass absorb above about \qty{1.6}{\mu m}. The loss is least between the two, near \qty{1550}{nm}.
:::

::: answer exr:lim-resonance-cross-section
(c) $\gamma_\mathrm{rad} = \qty{6.4e7}{s^{-1}}$, \qty{4}{\%} above the measured rate, and $\sigma_\mathrm{s} = \qty{1.66e-13}{m^2}$. That is $2.5 \times 10^{15}$ times $\sigma_\mathrm{T}$, and about a million times the area of the atom.
:::

::: hint exr:lim-resonance-cross-section
The energy of the swing is $\tfrac12m_\mathrm{e}\omega_0^2x_0^2$, and by @der:lim-scatter it radiates the mean power $e^2\omega_0^4x_0^2/(12\pi\varepsilon_0c^3)$. Divide the power by the energy, and write the result with $r_\mathrm{e}$. At the resonance @eq:lim-scatter gives $\sigma_\mathrm{s} = \sigma_\mathrm{T}\omega_0^2/\gamma^2$.
:::

## The prism lab

::: answer exr:lim-lab-apex
(a) $1.34246$ at \qty{404.66}{nm} and $1.33424$ at \qty{546.07}{nm}. (b) The references at \qty{22}{°C} are $1.34255$ and $1.33426$; the misses are $-0.00009$ and $-0.00002$. (c) Each index rises by $0.0007$, while the difference changes by only $0.00002$. The apex angle limits the index.
:::

::: solution exr:lim-lab-apex
(a) By @eq:rfr-min-deviation with $A = 60.20^\circ$, the violet line gives $n = \sin(42.319^\circ)/\sin(30.10^\circ) = 1.34246$, and the green line $\sin(42.0005^\circ)/\sin(30.10^\circ) = 1.33424$.

(b) The water was \qty{2}{K} above \qty{20}{°C}, so each reference falls by $0.0002$: $1.34275 - 0.0002 = 1.34255$ and $1.33446 - 0.0002 = 1.33426$. The misses, $-0.00009$ and $-0.00002$, are within the pixel noise. With the true apex angle, the offset of $-0.001$ in @tbl:lim-lab-record is gone.

(c) With $A = 60.3^\circ$ the indices were $1.34173$ and $1.33353$; each rises by $0.0007$ for the smaller angle. The difference from violet to yellow is $0.00930$ with $60.3^\circ$ and $0.00932$ with $60.20^\circ$. So the apex angle limits the level of the index, and hardly its change with the colour.
:::
