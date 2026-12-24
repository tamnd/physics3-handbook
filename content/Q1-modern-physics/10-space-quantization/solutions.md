---
title: Solutions
---

## Check yourself

::: answer chk:stg-atomic-magnets
1. The angular momentum $m_\mathrm{e}vr$ stays the same, so the speed halves. One turn is twice as long at half the speed, so it takes four times as long, and the current falls to a quarter. The area grows four times, so the moment $IA$ stays the same, as @eq:stg-orbital-moment says.
2. $B = k_\mathrm{B}T/\mu_\mathrm{B} = \qty{0.02585}{eV}/\qty{5.788e-5}{eV/T} = \qty{447}{T}$, about ten times the strongest steady field in a laboratory.
3. By @eq:stg-larmor, $\omega_\mathrm{L} = \qty{8.794e10}{C/kg} \times \qty{0.5}{T} = \qty{4.397e10}{rad/s}$. One turn takes $2\pi/\omega_\mathrm{L} = \qty{1.43e-10}{s}$, or $\qty{0.143}{ns}$.
:::

::: answer chk:stg-gradient
1. It only turns it. The forces on the two poles are equal and opposite, so the net force is zero, @eq:stg-force.
2. The force doubles, and so do the acceleration and the deflection, since the time in the magnet stays the same.
3. $\mu_z > \mu/2$ means $\cos\theta > \tfrac12$. By @eq:stg-uniform-cos, $\cos\theta$ is spread evenly over a range of length 2, and this part of it has the length $\tfrac12$. So one quarter of the moments qualify.
:::

::: answer chk:stg-experiment
1. In a gas the atoms collide all the time, which turns their moments and their paths. A sideways push from the field would be lost among the collisions. In a beam in a vacuum each atom flies straight, and its deflection shows its own $\mu_z$.
2. By @eq:stg-splitting with $K = 2k_\mathrm{B}T$, the splitting goes as $1/T$. It grows to $\qty{0.281}{mm} \times 1323/1000 = \qty{0.372}{mm}$. A cooler oven also gives fewer atoms, so the plate needs a longer exposure.
3. The knife edge is above the middle of the slit. The atoms at the ends of the slit fly further from the edge, where the gradient is weaker, so they are deflected less.
:::

::: answer chk:stg-spin
1. Seven beams, one for each $m_l$ from $-3$ to $3$.
2. The electron of hydrogen has a spin with $m_s = \pm\tfrac12$ and a moment of about one Bohr magneton, @eq:stg-spin-moment. The two values of $\mu_z$ give two beams, though the orbit has no moment.
3. Two bands as before, but with $\mu_z = \pm\tfrac12\mu_\mathrm{B}$. So they would lie half as far apart, about $\qty{0.10}{mm}$ at the middle of the trace.
:::

## Problems

::: answer exr:stg-coil
(a) $\qty{3.14e-3}{A.m^2}$. (b) $3.39 \times 10^{20}$ Bohr magnetons.
:::

::: solution exr:stg-coil
(a) Each turn has the area $\pi r^2 = \qty{3.142e-4}{m^2}$, so the moment is $NI\pi r^2 = 100 \times \qty{0.10}{A} \times \qty{3.142e-4}{m^2} = \qty{3.14e-3}{A.m^2}$. (b) Dividing by $\mu_\mathrm{B} = \qty{9.274e-24}{A.m^2}$ gives $3.39 \times 10^{20}$. A coil you can hold has the moment of about $6 \times 10^{-4}$ mol of atomic magnets, all lined up.
:::

::: answer exr:stg-orbit-n
(a) The current falls as $1/n^3$, and the area grows as $n^4$. (b) The moment grows as $n$, so it is $n\mu_\mathrm{B}$.
:::

::: solution exr:stg-orbit-n
(a) One turn has the length $2\pi n^2a_0$ and the speed is $v_1/n$, so it takes $n^3$ times as long as in the first orbit. The current, $e$ divided by the period, falls as $1/n^3$. The area $\pi n^4a_0^2$ grows as $n^4$. (b) The moment $IA$ grows as $n^4/n^3 = n$. In the first orbit it is $\mu_\mathrm{B}$ (@ex:stg-bohr-orbit), so in the orbit $n$ it is $n\mu_\mathrm{B}$. (c) The angular momentum is $m_\mathrm{e}(v_1/n)(n^2a_0) = n\,m_\mathrm{e}v_1a_0 = n\hbar$. Then @eq:stg-orbital-moment gives $(e/2m_\mathrm{e})n\hbar = n\mu_\mathrm{B}$.
:::

::: answer exr:stg-earth-larmor
(a) $\qty{0.700}{MHz}$. (b) $\qty{1.43}{\micro s}$. (c) In the medium-wave band of AM radio.
:::

::: solution exr:stg-earth-larmor
(a) By @eq:stg-larmor, $\omega_\mathrm{L} = \qty{8.794e10}{C/kg} \times \qty{5.0e-5}{T} = \qty{4.397e6}{rad/s}$, so $\omega_\mathrm{L}/(2\pi) = \qty{0.700}{MHz}$. (b) One turn takes $1/\qty{0.700}{MHz} = \qty{1.43}{\micro s}$. (c) Medium-wave radio stations send between about 0.53 and $\qty{1.7}{MHz}$, so the frequency lies in that band.
:::

::: answer exr:stg-force-edge
$F_z = \qty{2.18e-20}{N}$ and $a = \qty{1.22e5}{m/s^2}$.
:::

::: solution exr:stg-force-edge
By @eq:stg-force-z, $F_z = \qty{9.274e-24}{J/T} \times \qty{2350}{T/m} = \qty{2.18e-20}{N}$. The acceleration is $F_z/m_\mathrm{Ag} = \qty{2.18e-20}{N}/\qty{1.791e-25}{kg} = \qty{1.22e5}{m/s^2}$, more than ten thousand times the acceleration of free fall.
:::

::: answer exr:stg-bar-magnet
(a) 72 times weaker. (b) About $\qty{0.004}{mm}$ apart. (c) That is 15 to 25 times less than the width of the trace, so the splitting would not show.
:::

::: solution exr:stg-bar-magnet
(a) $\qty{1810}{T/m}/\qty{25}{T/m} = 72.4$. (b) The splitting is proportional to the gradient, @eq:stg-splitting. So it falls from $\qty{0.281}{mm}$ to $\qty{0.281}{mm}/72.4 = \qty{0.0039}{mm}$. (c) The trace without a field is 0.06 to $\qty{0.10}{mm}$ wide. A shift of $\qty{0.004}{mm}$ is 15 to 25 times smaller and hides inside the line. Stern needed the knife edge.
:::

::: answer exr:stg-classical-middle
The number of atoms per unit length is $n(z) \propto \int_0^{c/|z|} K^2 e^{-K/(k_\mathrm{B}T)}\,\mathrm{d}K$ with $c = \mu GD^2/4$. It falls as $|z|$ grows, so it is largest at $z = 0$.
:::

::: hint exr:stg-classical-middle
First take atoms of one kinetic energy $K$. Where do they land, and how are they spread? Then add up the kinetic energies with their weights.
:::

::: solution exr:stg-classical-middle
An atom with the kinetic energy $K$ and the component $\mu_z$ lands at $z = \mu_zGD^2/(4K)$. For one $K$ the values of $\mu_z$ are spread evenly between $-\mu$ and $\mu$ (@der:stg-classical-band). So the atoms land evenly between $-c/K$ and $c/K$, with $c = \mu GD^2/4$. Their number per unit length there is $K/(2c)$ times their number. Now add the kinetic energies with the weight $K e^{-K/(k_\mathrm{B}T)}$. Atoms with $K$ reach the point $z$ only if $c/K > |z|$, so
$$
n(z) \propto \int_0^{c/|z|} \frac{K}{2c}\,K e^{-K/(k_\mathrm{B}T)}\,\mathrm{d}K.
$$
The integrand is positive, and the upper limit shrinks as $|z|$ grows. So $n(z)$ falls steadily from the centre outwards. At $z = 0$ the limit is infinite and the integral is $(k_\mathrm{B}T)^3/c$, which is finite. The band is densest at its centre and has no gap.
:::

::: answer exr:stg-fast-atom
(a) $\qty{3.89e-5}{s}$. (b) $\qty{0.106}{mm}$ apart.
:::

::: solution exr:stg-fast-atom
(a) $t = \qty{0.035}{m}/\qty{900}{m/s} = \qty{3.89e-5}{s}$. (b) The acceleration is $\mu_\mathrm{B}G/m_\mathrm{Ag} = \qty{9.274e-24}{J/T} \times \qty{1360}{T/m}/\qty{1.791e-25}{kg} = \qty{7.04e4}{m/s^2}$. In the time $t$ each beam moves $\qty{0.0532}{mm}$ sideways, so the two land $\qty{0.106}{mm}$ apart.
:::

::: answer exr:stg-moment-data
(a) 0.82, 1.07, 1.42 and $1.72\,\mu_\mathrm{B}$. (b) $\qty{1.93}{T/mm}$. (c) Between 0.150 and $\qty{0.201}{mm}$, at about $\qty{0.190}{mm}$.
:::

::: solution exr:stg-moment-data
(a) By @ex:stg-moment-1922, $\mu = 6k_\mathrm{B}Tb/(GD^2)$. With $6k_\mathrm{B}Tb = \qty{2.192e-23}{J}$ and $D^2 = \qty{1.225e-3}{m^2}$ this is $\mu = \qty{1.789e-20}{J.T^{-1}.m^{-1}}/G$. The four gradients 2350, 1810, 1360 and $\qty{1120}{T/m}$ give 0.82, 1.07, 1.42 and $1.72\,\mu_\mathrm{B}$. (b) Setting $\mu = \mu_\mathrm{B}$ gives $G = \qty{1.789e-20}{J.T^{-1}.m^{-1}}/\mu_\mathrm{B} = \qty{1929}{T/m}$. (c) It lies between $\qty{2.35}{T/mm}$ at $\qty{0.150}{mm}$ and $\qty{1.81}{T/mm}$ at $\qty{0.201}{mm}$. A straight line between them reaches $\qty{1.93}{T/mm}$ at $\qty{0.190}{mm}$.
:::

::: answer exr:stg-peak
(a) $\langle K \rangle = 2k_\mathrm{B}T$. (b) $n(z) \propto z^{-3}e^{-c/(k_\mathrm{B}Tz)}$. (c) The maximum lies at $z = c/(3k_\mathrm{B}T)$, the landing point of the atoms with $K = 3k_\mathrm{B}T$.
:::

::: hint exr:stg-peak
In (b) change the variable from $K$ to $z$. The atoms between $K$ and $K + \mathrm{d}K$ land between $z$ and $z + \mathrm{d}z$, so $n(z)\,|\mathrm{d}z| = n(K)\,|\mathrm{d}K|$.
:::

::: solution exr:stg-peak
(a) With $\int_0^\infty K^n e^{-K/(k_\mathrm{B}T)}\,\mathrm{d}K = n!\,(k_\mathrm{B}T)^{n+1}$ the mean is $\langle K \rangle = 2(k_\mathrm{B}T)^3/(k_\mathrm{B}T)^2 = 2k_\mathrm{B}T$. (b) With $K = c/z$ we have $|\mathrm{d}K/\mathrm{d}z| = c/z^2$. So
$$
n(z) \propto \frac{c}{z}\,e^{-c/(k_\mathrm{B}Tz)}\,\frac{c}{z^2} \propto z^{-3}e^{-c/(k_\mathrm{B}Tz)}.
$$
(c) The logarithm $-3\ln z - c/(k_\mathrm{B}Tz)$ has the derivative $-3/z + c/(k_\mathrm{B}Tz^2)$. It is zero at $z = c/(3k_\mathrm{B}T)$, where $K = c/z = 3k_\mathrm{B}T$. The densest part of each band holds atoms faster than the mean, and it lies at two thirds of the deflection for $2k_\mathrm{B}T$.
:::

::: answer exr:stg-hydrogen
(a) $\qty{3150}{m/s}$. (b) $\qty{0.504}{mm}$. (c) The splitting depends on the kinetic energy, not on the speed or the mass.
:::

::: solution exr:stg-hydrogen
(a) $K = 2k_\mathrm{B}T = \qty{8.284e-21}{J}$ and $m_\mathrm{H} = \qty{1.674e-27}{kg}$, so $v = \sqrt{2K/m_\mathrm{H}} = \qty{3146}{m/s}$. (b) By @eq:stg-splitting, $\Delta = \mu_\mathrm{B}GD^2/(4k_\mathrm{B}T) = \qty{9.274e-24}{J/T} \times \qty{1000}{T/m} \times (\qty{0.030}{m})^2/\qty{1.657e-20}{J} = \qty{0.504}{mm}$. (c) A light atom feels a larger acceleration, $F/m$, but it crosses the magnet faster, in the time $D/v$. The product $(F/m)(D/v)^2$ is $FD^2/(mv^2) = FD^2/(2K)$, so the mass drops out.
:::

::: answer exr:stg-spots-count
(a) Seven beams with $\mu_z = 3, 2, 1, 0, -1, -2$ and $-3$ Bohr magnetons. (b) Three for $l = 1$, and two for silver. (c) An orbital moment gives $2l + 1$ beams, and $l$ is a whole number.
:::

::: solution exr:stg-spots-count
(a) By @eq:stg-lz, $m_l$ runs from $-3$ to $3$, which is seven values. By @eq:stg-muz-orbit they carry $\mu_z = -m_l\mu_\mathrm{B}$, from $-3\mu_\mathrm{B}$ to $3\mu_\mathrm{B}$ in steps of $\mu_\mathrm{B}$. (b) For $l = 1$ the values $m_l = -1, 0, 1$ give three beams. Silver has no orbital moment, and its spin gives two beams, @fig:stg-spots. (c) For a whole number $l$, $2l + 1$ is odd. Only a half-integer quantum number, as the spin $s = \tfrac12$, gives an even number.
:::
