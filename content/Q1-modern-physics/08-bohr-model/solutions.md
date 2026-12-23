---
title: Solutions
---

## Check yourself

::: answer chk:bhr-hydrogen-lines
1. In vacuum the wavelength is $1.000279 \times \qty{500.000}{nm} = \qty{500.1395}{nm}$. The wave number is $1/\lambda_\mathrm{vac} = \qty{19994.42}{cm^{-1}}$.
2. The longest Lyman line is the jump from $n = 2$, at $4/(3R_\mathrm{H}) = \qty{121.567}{nm}$. Every other Lyman line lies between it and the limit at $\qty{91.18}{nm}$. So no Lyman line can have a wavelength as long as $\qty{150}{nm}$.
3. The difference $T_3 - T_4$ belongs to the jump from $n = 4$ to $n = 3$. This is Paschen-alpha, the first line of the Paschen series, near $\qty{1875}{nm}$.
:::

::: answer chk:bhr-bohr-model
1. By @eq:bhr-radius the radius grows by $3^2 = 9$. By @eq:bhr-speed the speed falls to one third. By @eq:bhr-energy the energy becomes one ninth as large and keeps its sign: it goes from $\qty{-13.606}{eV}$ to $\qty{-1.512}{eV}$.
2. Each pair of levels gives one line. Four levels give $4 \times 3/2 = 6$ pairs, so six lines. Three end on $n = 1$ and belong to the Lyman series, from $n = 2$, 3 and 4. Two end on $n = 2$ and belong to the Balmer series, from $n = 3$ and 4. One, from $n = 4$ to $n = 3$, belongs to the Paschen series.
3. The light of a jump does not come from the motion on one orbit. Its frequency follows from the energy difference of two orbits, whose orbit frequencies differ widely when $n$ is small. For $n = 2$ the orbit frequency of $n = 1$ is eight times that of $n = 2$, and the light lies between them. Only for large $n$ do two neighbouring orbits have nearly the same frequency.
:::

::: answer chk:bhr-rydberg-constant
1. The numerator has the unit $\mathrm{kg\,C^4}$. The denominator has $(\mathrm{C^2\,N^{-1}\,m^{-2}})^2 \times (\mathrm{J\,s})^3 \times \mathrm{m\,s^{-1}} = \mathrm{C^4\,N^{-2}\,m^{-3}\,J^3\,s^2}$. With $\mathrm{J} = \mathrm{N\,m}$ the quotient is $\mathrm{kg\,N^{-1}\,s^{-2}}$. Since $\mathrm{N} = \mathrm{kg\,m\,s^{-2}}$, this is $\mathrm{m^{-1}}$.
2. The wavelength is $hc/E = \qty{91.125}{nm}$. This is close to the limit of the Lyman series, $\qty{91.18}{nm}$. The Rydberg energy is the energy that an electron at rest far away gives off when it falls to the ground state.
3. The measured frequency holds more than $R_\infty$. It also holds the shifts from quantum electrodynamics and from the size of the proton, and the last one depends on $r_\mathrm{p}$. One line gives one equation, and it cannot fix two unknowns. A second line with a different share of the two is needed.
:::

## Problems

::: answer exr:bhr-hgamma
$\qty{434.1692}{nm}$, $\qty{23032.50}{cm^{-1}}$, $\qty{6.90497e14}{Hz}$ and $\qty{2.85567}{eV}$.
:::

::: solution exr:bhr-hgamma
In vacuum the wavelength is $n_\mathrm{air}\lambda_\mathrm{air} = 1.000281 \times \qty{434.0472}{nm} = \qty{434.1692}{nm}$. By @eq:bhr-wave-number the wave number is $1/(\qty{434.1692e-7}{cm}) = \qty{23032.50}{cm^{-1}}$. The frequency is $c/\lambda_\mathrm{vac} = \qty{6.90497e14}{Hz}$. The energy of a photon is $h\nu = \qty{4.57528e-19}{J}$, and division by $e$ gives $\qty{2.85567}{eV}$. Use the wavelength in vacuum for all three: the frequency does not change in air, but the wavelength does.
:::

::: answer exr:bhr-balmer-constant
(b) $R_\mathrm{H} = \qty{1.096900e7}{m^{-1}}$. (c) It is larger by 1 part in $10^4$, because the wavelengths of 1885 were too short by about that much.
:::

::: solution exr:bhr-balmer-constant
(a) Balmer's formula gives $1/\lambda = (n^2 - 4)/(Bn^2) = (4/B)(1/4 - 1/n^2)$. This is @eq:bhr-rydberg with $m = 2$ and $R_\mathrm{H} = 4/B$. (b) In vacuum $B = 1.000285 \times \qty{364.56}{nm} = \qty{364.664}{nm}$, so $R_\mathrm{H} = 4/B = \qty{1.096900e7}{m^{-1}}$. Without the conversion you would get $\qty{1.097213e7}{m^{-1}}$, larger by another 3 parts in $10^4$. (c) The value is larger than the one from H-alpha by $9.9 \times 10^{-5}$. Balmer took his wavelengths from Ångström, who gave H-alpha as $\qty{656.210}{nm}$ [@balmer1885]. That is $1.05 \times 10^{-4}$ below the value of today. Wavelengths that are too short give a constant that is too large, by the same share.
:::

::: answer exr:bhr-lyman-beta
$\qty{102.5720}{nm}$, $\qty{0.0008}{nm}$ or 8 parts in a million below the measured line. This is 2.8 standard uncertainties.
:::

::: solution exr:bhr-lyman-beta
With $m = 1$ and $n = 3$, @eq:bhr-rydberg gives $1/\lambda = R_\mathrm{H}(1 - 1/9) = \frac{8}{9}R_\mathrm{H}$. So $\lambda = 9/(8R_\mathrm{H}) = \qty{102.5720}{nm}$, a wavelength in vacuum like the measured one. The difference is $\qty{-0.0008}{nm}$, or $-8.2$ parts in a million. It is $0.00084/0.0003 = 2.8$ times the uncertainty of the measured line. So one constant from H-alpha fits Lyman-beta to 8 parts in a million, but not to the full accuracy of the measurement. Sections 4 and 5 find the two small effects that the simple formula leaves out.
:::

::: answer exr:bhr-ritz-halpha
(a) H-alpha. (b) $\qty{15232.57(32)}{cm^{-1}}$, so $\qty{656.488(14)}{nm}$. (c) The difference from H-alpha is $\qty{0.64}{cm^{-1}}$, 2.0 standard uncertainties.
:::

::: solution exr:bhr-ritz-halpha
(a) Lyman-alpha is $T_1 - T_2$ and Lyman-beta is $T_1 - T_3$, so their difference is $T_2 - T_3$, the line H-alpha. (b) The wave numbers are $1/\lambda = \qty{82259.16}{cm^{-1}}$ and $\qty{97491.73}{cm^{-1}}$. An uncertainty $u(\lambda)$ gives $u(\tilde{\nu}) = \tilde{\nu}\,u(\lambda)/\lambda$, so $\qty{0.142}{cm^{-1}}$ and $\qty{0.285}{cm^{-1}}$. The two lines were measured apart, so we treat their errors as independent. Then the uncertainties add in quadrature, and the difference is $\qty{15232.57(32)}{cm^{-1}}$. Its wavelength in vacuum is $\qty{656.488(14)}{nm}$. (c) H-alpha in vacuum has $\qty{15233.21}{cm^{-1}}$. The difference, $\qty{0.64}{cm^{-1}}$, is 2.0 times the uncertainty, or 4 parts in $10^5$ of the line. The combination principle holds within the accuracy of the two Lyman lines.
:::

::: answer exr:bhr-overlap
(b) The condition is $(m + 1)^2 < 2m^2$. (c) Paschen and Brackett overlap, and so do Brackett and Pfund.
:::

::: solution exr:bhr-overlap
(a) The series $m$ reaches from its first line, its longest wavelength, down to its limit. The series $m + 1$ lies at longer wavelengths. They overlap when the longest line of the series $m$ lies beyond the shortest wavelength of the series $m + 1$, which is its limit. (b) The first line has $1/\lambda = R_\mathrm{H}[1/m^2 - 1/(m + 1)^2]$, and the next limit has $1/\lambda = R_\mathrm{H}/(m + 1)^2$. A longer wavelength means a smaller wave number:
$$
\frac{1}{m^2} - \frac{1}{(m + 1)^2} < \frac{1}{(m + 1)^2}, \qquad (m + 1)^2 < 2m^2, \qquad m + 1 < \sqrt{2}\,m.
$$
So $m > 1/(\sqrt{2} - 1) = 1 + \sqrt{2} = 2.414$. (c) The Lyman series ends at $\qty{121.6}{nm}$ and the Balmer series begins at $\qty{364.7}{nm}$, so they are apart. The Balmer series ends at $\qty{656.5}{nm}$ and the Paschen series begins at $\qty{820.6}{nm}$. From $m = 3$ on they overlap: Paschen reaches to $\qty{1875.6}{nm}$, past the Brackett limit at $\qty{1458.8}{nm}$. Brackett reaches to $\qty{4052}{nm}$, past the Pfund limit at $\qty{2279}{nm}$. All these wavelengths are in vacuum.
:::

::: answer exr:bhr-n3-orbit
$r_3 = \qty{4.763e-10}{m}$, $v_3 = \qty{7.292e5}{m/s}$, $E_3 = \qty{-1.5117}{eV}$, and the period is $\qty{4.104e-15}{s}$.
:::

::: solution exr:bhr-n3-orbit
By @eq:bhr-radius, $r_3 = 9a_0 = \qty{4.763e-10}{m}$. By @eq:bhr-speed, $v_3 = v_1/3 = \qty{2.1877e6}{m/s}/3 = \qty{7.292e5}{m/s}$. By @eq:bhr-energy, $E_3 = \qty{-13.6057}{eV}/9 = \qty{-1.5117}{eV}$. The period is $2\pi r_3/v_3 = \qty{4.104e-15}{s}$, 27 times the period of the orbit $n = 1$, because the period grows as $n^3$. The angular momentum is $m_\mathrm{e}v_3r_3 = \qty{3.1637e-34}{J s}$. Divided by $\hbar$ this is 3.000, as @eq:bhr-quant requires.
:::

::: answer exr:bhr-ionize-from-2
(a) $\qty{3.4014}{eV}$. (b) $\qty{364.507}{nm}$. (c) It is shorter by 5.3 parts in $10^4$, about $m_\mathrm{e}/m_\mathrm{p}$; the nucleus is not at rest.
:::

::: solution exr:bhr-ionize-from-2
(a) The electron must go from $E_2 = \qty{-13.6057}{eV}/4$ to 0, so it needs $\qty{3.4014}{eV}$. (b) The longest wavelength belongs to the smallest energy, so $\lambda = hc/|E_2| = 4/R_\infty = \qty{364.507}{nm}$, in vacuum. (c) The limit of the Balmer series lies at $\qty{364.700}{nm}$, longer by 5.3 parts in $10^4$. This is close to $m_\mathrm{e}/m_\mathrm{p} = 5.4 \times 10^{-4}$. The model holds the nucleus at rest. Section 4 shows that the motion of the proton lowers every energy of hydrogen by about this share. In the real atom the threshold for ionization from $n = 2$ lies at the Balmer limit, and every shorter wavelength ionizes too.
:::

::: answer exr:bhr-virial
(a) See the solution. (b) Faster: the speed doubles, and the kinetic energy grows by $\qty{10.20}{eV}$. The potential energy falls by $\qty{20.41}{eV}$, and the photon takes the other half.
:::

::: solution exr:bhr-virial
(a) @eq:bhr-force gives $m_\mathrm{e}v^2 = e^2/(4\pi\varepsilon_0 r)$. So $K = \frac{1}{2}m_\mathrm{e}v^2 = e^2/(8\pi\varepsilon_0 r)$, while $U = -e^2/(4\pi\varepsilon_0 r) = -2K$. Then $E = K + U = -K$, so $K_n = -E_n$ and $U_n = 2E_n$. (b) By @eq:bhr-speed the speed doubles from $n = 2$ to $n = 1$. The kinetic energy goes from $\qty{3.4014}{eV}$ to $\qty{13.6057}{eV}$, up by $\qty{10.2043}{eV}$. The potential energy goes from $\qty{-6.8028}{eV}$ to $\qty{-27.2114}{eV}$, down by $\qty{20.4085}{eV}$. Half of the fall goes into the motion, and the other half, $\qty{10.2043}{eV}$, leaves as the photon. (c) For an attractive force $C/r^2$ the potential energy is $U = -C/r$. A circular orbit needs $m v^2/r = C/r^2$, so $K = \frac{1}{2}mv^2 = C/(2r) = -U/2$. The same holds for a planet on a circular orbit around the Sun.
:::

::: answer exr:bhr-big-atom
(a) $n = 138$, with $r = \qty{1.008}{\micro m}$. (b) $\qty{2.5311}{GHz}$ and $\qty{11.84}{cm}$. (c) $f_{138} = \qty{2.5036}{GHz}$; the light is 1.1 percent higher.
:::

::: solution exr:bhr-big-atom
(a) By @eq:bhr-radius, $n^2 = \qty{1e-6}{m}/a_0 = 18897$, so $n = 137.47$. The smallest whole number above it is $n = 138$, with $r = 138^2a_0 = \qty{1.0078}{\micro m}$. (b) @eq:bhr-lines with $n_i = 138$ and $n_f = 137$ gives $\nu = R_\infty c\,(1/137^2 - 1/138^2) = \qty{2.5311e9}{Hz}$. Its wavelength is $c/\nu = \qty{11.84}{cm}$, in the radio band. (c) By @eq:bhr-orbit-frequency, $f_{138} = 2R_\infty c/138^3 = \qty{2.5036e9}{Hz}$. The light is higher by a factor 1.011, close to 1 as @fig:bhr-correspondence shows for large $n$. An atom of this size is 19 000 times larger than the atom in its ground state.
:::

::: answer exr:bhr-circular
(a) See the solution. (b) Such a computation only returns the $R_\infty$ of CODATA, so it tests nothing.
:::

::: solution exr:bhr-circular
(a) With $\varepsilon_0 = e^2/(2\alpha hc)$ we have $\varepsilon_0^2 = e^4/(4\alpha^2h^2c^2)$. Then
$$
\frac{m_\mathrm{e}e^4}{8\varepsilon_0^2h^3c} = \frac{2hR_\infty}{\alpha^2c} \cdot \frac{4\alpha^2h^2c^2}{8h^3c} = R_\infty.
$$
The constant $\alpha$ cancels, so the result is $R_\infty$ whatever the value of $\alpha$. (b) The CODATA values of $m_\mathrm{e}$ and $\varepsilon_0$ were computed from $R_\infty$ and $\alpha$. The computation of @ex:bhr-rinf-value therefore returns the $R_\infty$ that went in. It does not test Bohr's formula. It also means that the errors of $m_\mathrm{e}$ and $\varepsilon_0$ are correlated, and that their uncertainties must not be combined as if they were independent.
:::

::: answer exr:bhr-bohr-1913
(a) $\qty{3.104e15}{Hz}$, 5.6 percent below the value from the lines. (b) The changes are $-0.109$ from $e$, $-0.007$ from $e/m$ and $+0.058$ from $h$. Most of the error came from $e$, and $h$ made up half of it.
:::

::: solution exr:bhr-bohr-1913
(a) The mass is $m = e/(e/m) = 4.7 \times 10^{-10}/(5.31 \times 10^{17}) = 8.851 \times 10^{-28}$ g. Then $R_\infty c = 2\pi^2me^4/h^3 = \qty{3.104e15}{Hz}$, which is 0.944 times the $\qty{3.290e15}{Hz}$ of the lines. (b) Write $R_\infty c = 2\pi^2e^5/[(e/m)h^3]$. Then $\ln(R_\infty c)$ changes by $5\ln(4.7/4.8032) = -0.109$ from $e$. It changes by $-\ln(5.31/5.2728) = -0.007$ from $e/m$ and by $-3\ln(6.5/6.6261) = +0.058$ from $h$. The sum, $-0.058$, gives the factor $e^{-0.058} = 0.944$ of part (a). The fifth power made the small error of $e$, 2 percent, into 11 percent. The error of $h$ happened to cancel half of it.
:::

::: answer exr:bhr-1s2s
(a) $\qty{121.5673}{nm}$, and $\qty{243.1346}{nm}$ for each of the two photons. (b) $R_\mathrm{H} = \qty{1.0967861e7}{m^{-1}}$, 9.3 parts in a million above the value from Section 4.
:::

::: solution exr:bhr-1s2s
(a) One photon would have $\lambda = c/\nu = \qty{121.5673}{nm}$, near Lyman-alpha, which joins the same two levels $n = 1$ and $n = 2$. Each of the two photons carries half the energy, so its wavelength is twice as long, $\qty{243.1346}{nm}$. (b) $R_\mathrm{H} = 4\nu/(3c) = \qty{1.0967861e7}{m^{-1}}$. This is $9.3 \times 10^{-6}$ above the value with the moving proton. The Bohr model with the moving proton is right to 9 parts in a million. The rest belongs to relativity and quantum electrodynamics, as @sec:bhr-rydberg-constant says.
:::

::: answer exr:bhr-proton-shift
(a) About $\qty{4.6e-9}{eV}$, or $\qty{1.1}{MHz}$. (b) The 1S shift falls by $\qty{95}{kHz}$, and $R_\infty$ must fall by about $3.4 \times 10^{-11}$, close to the $3.2 \times 10^{-11}$ of 2018.
:::

::: hint exr:bhr-proton-shift
Inside a uniform ball of charge the potential energy of the electron is $-\frac{e^2}{8\pi\varepsilon_0R}(3 - r^2/R^2)$. Integrate its difference from the energy of a point charge over the ball, weighted with the probability density.
:::

::: solution exr:bhr-proton-shift
(a) The difference from the point charge is $\Delta U(r) = \frac{e^2}{4\pi\varepsilon_0}\left[\frac{1}{r} - \frac{3 - r^2/R^2}{2R}\right]$ for $r < R$ and zero outside. Its integral over the ball is
$$
\int_0^R \Delta U(r)\,4\pi r^2\,\mathrm{d}r = \frac{e^2}{4\pi\varepsilon_0} \cdot \frac{2\pi R^2}{5}.
$$
The ball is $10^5$ times smaller than $a_0$, so the density is nearly constant over it. The shift is the integral times $1/(\pi a_0^3)$:
$$
\Delta E = \frac{2}{5} \cdot \frac{e^2}{4\pi\varepsilon_0} \cdot \frac{R^2}{a_0^3} = \frac{2}{3} \cdot \frac{e^2}{4\pi\varepsilon_0a_0}\left(\frac{r_\mathrm{p}}{a_0}\right)^2.
$$
The first factor is $\qty{27.211}{eV}$, and $r_\mathrm{p}/a_0 = 1.590 \times 10^{-5}$. So $\Delta E = \qty{4.586e-9}{eV}$, and $\Delta E/h = \qty{1.109}{MHz}$. This is 3.4 parts in $10^{10}$ of the energy of the ground state. (b) With $r_\mathrm{p} = \qty{0.8768}{fm}$ the shift is $\qty{1.204}{MHz}$, so the new radius lowers it by $\qty{95}{kHz}$. Write the 1S-2S frequency as $\frac{3}{4}R_\infty c$ minus $\frac{7}{8}$ of the 1S shift, because the 2S level rises by one eighth as much. A smaller shift raises the computed frequency by $\frac{7}{8} \times \qty{95}{kHz} = \qty{83}{kHz}$. To keep the measured frequency, $\frac{3}{4}R_\infty c$ must fall by the same amount. That is a relative change of $\qty{83}{kHz}/\qty{2.467e15}{Hz} = 3.4 \times 10^{-11}$. CODATA moved $R_\infty$ by $3.2 \times 10^{-11}$, @ex:bhr-rinf-shift. The estimate leaves out the other lines of the adjustment, but it shows where most of the shift came from.
:::
