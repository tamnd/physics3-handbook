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

::: answer chk:stg-filters
1. By @eq:stg-tilted, $\cos^2 30^\circ = \tfrac34$ of the atoms pass.
2. Half the atoms pass the filter $+x$. The filter $-x$ is turned by $180^\circ$ from $+x$, so none of these atoms pass it. The fraction is $\tfrac12 \times 0 = 0$.
3. A magnet $x$ gives each atom one of two answers, $S_x = +\tfrac12\hbar$ or $-\tfrac12\hbar$, and each answer means a push to one side. No atom gives $S_x = 0$, so no atom flies straight on.
:::

::: answer chk:stg-zeeman
1. By @eq:stg-zeeman-df, $\Delta f = \qty{14.0}{GHz/T} \times \qty{2.0}{T} = \qty{28.0}{GHz}$.
2. In a jump, $m_l$ of the upper sublevel minus $m_l$ of the lower one is $0$ or $\pm 1$. Both levels have the same spacing $\mu_\mathrm{B}B$, so the photon energy is $E_\mathrm{ph}$ plus this difference times $\mu_\mathrm{B}B$, which takes only three values. The five sublevels give nine jumps, but only three energies.
3. The field of a sunspot points roughly along the line of sight, so Hale looked along the field. Seen along the field the middle line is missing, and only the two outer lines remain, circularly polarized in opposite senses.
:::

::: answer chk:stg-magnet-lab
1. By @eq:stg-axis-gradient the gradient goes as $1/z^4$, and the force $\mu'G$ with it. Doubling the distance makes the force $\tfrac1{16}$ as large.
2. Turned over, the second moment points along the field, and the magnets attract. The upper magnet pulls the lower one up, so the scale carries less than when it was set to zero.
3. The magnet makes the steel a magnet too and is pulled down to it. That force is far larger than the force from the upper magnet, and the steel also changes the field around the magnet. The upturned glass keeps the steel far away.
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
(a) By @ex:stg-moment-1922, $\mu = 6k_\mathrm{B}Tb/(GD^2)$. With $6k_\mathrm{B}Tb = \qty{2.192e-23}{J}$ and $D^2 = \qty{1.225e-3}{m^2}$ this is $\mu = \qty{1.789e-20}{J/(T.m)}/G$. The four gradients 2350, 1810, 1360 and $\qty{1120}{T/m}$ give 0.82, 1.07, 1.42 and $1.72\,\mu_\mathrm{B}$. (b) Setting $\mu = \mu_\mathrm{B}$ gives $G = \qty{1.789e-20}{J/(T.m)}/\mu_\mathrm{B} = \qty{1929}{T/m}$. (c) It lies between $\qty{2.35}{T/mm}$ at $\qty{0.150}{mm}$ and $\qty{1.81}{T/mm}$ at $\qty{0.201}{mm}$. A straight line between them reaches $\qty{1.93}{T/mm}$ at $\qty{0.190}{mm}$.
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

::: answer exr:stg-two-filters
(a) 0.933 at $30^\circ$ and 0.067 at $150^\circ$. (b) At $120^\circ$.
:::

::: solution exr:stg-two-filters
(a) By @eq:stg-tilted, $\cos^2 15^\circ = 0.933$ and $\cos^2 75^\circ = 0.067$. The two add to 1, since $\cos^2 75^\circ = \sin^2 15^\circ$. (b) $\cos^2(\theta/2) = \tfrac14$ gives $\cos(\theta/2) = \tfrac12$, so $\theta/2 = 60^\circ$ and $\theta = 120^\circ$.
:::

::: answer exr:stg-filter-chain
(a) $\tfrac9{16} = 0.5625$. (b) A single filter at $120^\circ$ passes 0.25. (c) $\tfrac{27}{64} = 0.42$, against none through a single filter at $180^\circ$.
:::

::: solution exr:stg-filter-chain
(a) Each filter turns the axis by $60^\circ$ from the one before. The atoms that leave a filter belong to its beam, so the next filter passes $\cos^2 30^\circ = \tfrac34$ of them. Two steps pass $\left(\tfrac34\right)^2 = \tfrac9{16}$. (b) One filter at $120^\circ$ passes $\cos^2 60^\circ = \tfrac14$. Small steps lose fewer atoms than one large step. (c) Three steps pass $\left(\tfrac34\right)^3 = \tfrac{27}{64} = 0.42$. A single filter at $180^\circ$ is the filter $-z$ and passes none.
:::

::: answer exr:stg-many-filters
(a) Each of the $N$ filters passes $\cos^2(\pi/2N)$ of the atoms from the one before. (b) 0.250, 0.781 and 0.976. (c) $\ln\left[\cos^{2N}(\pi/2N)\right] \approx -\pi^2/(4N)$.
:::

::: hint exr:stg-many-filters
In (c), take the logarithm of the fraction and use $\cos x \approx 1 - x^2/2$ and $\ln(1 - y) \approx -y$ for small $x$ and $y$ (math3:N1, Chapter 9).
:::

::: solution exr:stg-many-filters
(a) The atoms that leave a filter all belong to its beam $+$. The next filter is turned by $\pi/N$ from it, so by @eq:stg-tilted it passes the fraction $\cos^2(\pi/2N)$. The same holds at each of the $N$ steps, and the fractions multiply to $\cos^{2N}(\pi/2N)$. (b) $N = 2$ gives $\left(\cos^2 45^\circ\right)^2 = 0.250$, as in @ex:stg-zxz. $N = 10$ gives $\left(\cos^2 9^\circ\right)^{10} = 0.781$, and $N = 100$ gives 0.976. (c) With $x = \pi/(2N)$,
$$
\ln\left(\cos^{2N} x\right) = 2N\ln\cos x \approx 2N\ln\left(1 - \frac{x^2}{2}\right) \approx -N x^2 = -\frac{\pi^2}{4N}.
$$
So the fraction is about $e^{-\pi^2/(4N)} \approx 1 - \pi^2/(4N)$, and the fraction lost is about $\pi^2/(4N)$. For $N = 100$ that gives 0.0247, against the exact 0.0244. With many small steps the filters turn almost every atom from $+z$ to $-z$.
:::

::: answer exr:stg-cadmium
(a) $\qty{5.79e-5}{eV}$. (b) $\qty{14.0}{GHz}$. (c) $\qty{0.0194}{nm}$.
:::

::: solution exr:stg-cadmium
(a) By @eq:stg-zeeman-levels the sublevels lie $\mu_\mathrm{B}B = \qty{5.788e-5}{eV/T} \times \qty{1.00}{T} = \qty{5.79e-5}{eV}$ apart. (b) $\Delta f = \mu_\mathrm{B}B/h = \qty{14.0}{GHz}$, @eq:stg-zeeman-df. (c) $\Delta\lambda = \lambda^2\Delta f/c = (\qty{6.43847e-7}{m})^2 \times \qty{1.3996e10}{Hz}/\qty{2.998e8}{m/s} = \qty{1.94e-11}{m}$, or $\qty{0.0194}{nm}$. That is three parts in a hundred thousand of the wavelength.
:::

::: answer exr:stg-zeeman-em
(a) $\qty{1.759e11}{C/kg}$. (b) It agrees with $e/m_\mathrm{e}$ to better than a tenth of a percent and is 1830 times the ratio of the hydrogen ion. (c) The width of a widened line is about twice the shift.
:::

::: solution exr:stg-zeeman-em
(a) Solving @eq:stg-zeeman-dl for $e/m$ gives
$$
\frac{e}{m} = \frac{4\pi c\,\Delta\lambda}{B\lambda^2} = \frac{4\pi(\qty{2.998e8}{m/s})(\qty{9.68e-12}{m})}{(\qty{0.500}{T})(\qty{6.43847e-7}{m})^2} = \qty{1.759e11}{C/kg}.
$$
(b) The value of today is $e/m_\mathrm{e} = \qty{1.7588e11}{C/kg}$, so the two agree to 0.03 percent. Against the hydrogen ion the ratio is $\qty{1.759e11}{C/kg}/\qty{9.6e7}{C/kg} = 1830$. The charge that gives out the light is an electron. (c) The outer lines lie $\Delta\lambda$ on each side of the centre. A line that is widened but not split spreads over about $2\Delta\lambda$, so its width gives $\Delta\lambda$ within a factor of about two. Since $e/m$ is proportional to $\Delta\lambda$, it has the same accuracy.
:::

::: answer exr:stg-sunspot-field
(a) About $\qty{0.03}{T}$ for the spectrograph; the width of the line itself raises the limit to about $\qty{0.1}{T}$. (b) No: $\qty{1e-4}{T}$ is about 300 times weaker than even $\qty{0.03}{T}$.
:::

::: hint exr:stg-sunspot-field
Two lines can be told apart when they lie at least $\delta\lambda$ apart. Along the field the line splits into two parts. How far apart are they in terms of the shift $\Delta\lambda$?
:::

::: solution exr:stg-sunspot-field
(a) Along the field only the two outer lines appear, at $\pm\Delta\lambda$ from the centre, so they lie $2\Delta\lambda$ apart. The shift is $g_\mathrm{eff}$ times @eq:stg-zeeman-dl. Setting $2\Delta\lambda = \delta\lambda = \lambda/(2.0 \times 10^5)$ gives
$$
B_\mathrm{min} = \frac{2\pi m_\mathrm{e}c}{g_\mathrm{eff}\,e\lambda}\,\frac{\delta\lambda}{\lambda} = \frac{2\pi(\qty{9.109e-31}{kg})(\qty{2.998e8}{m/s})}{2.5\,(\qty{1.602e-19}{C})(\qty{6.3025e-7}{m})(2.0 \times 10^5)} = \qty{0.034}{T}.
$$
So $\qty{0.034}{T}$ is the limit of the spectrograph. The line in the hot gas of the Sun has a width of its own. Iron atoms at $\qty{5500}{K}$ move at the most probable speed $\sqrt{2k_\mathrm{B}T/m_\mathrm{Fe}} = \qty{1.3}{km/s}$, and the gas itself moves at about $\qty{1}{km/s}$. The two random motions add in quadrature, to $v = \qty{1.6}{km/s}$. As an estimate, the Doppler effect then gives the line a full width at half maximum of $2\sqrt{\ln 2}\,\lambda v/c = \qty{5.7}{pm}$, nearly twice $\delta\lambda = \qty{3.2}{pm}$. The two parts merge unless $2\Delta\lambda$ reaches about this width, which raises the limit to about $\qty{0.06}{T}$. Collisions and the strength of the line make the real line wider still, and the limit comes near $\qty{0.1}{T}$. The fields of sunspots, near $\qty{0.2}{T}$, are still above it. (b) The field of $\qty{1e-4}{T}$ is about 300 times weaker than $B_\mathrm{min}$, and its splitting would hide inside the line. Weaker fields show in the polarization instead. The two circular parts shift in opposite directions, and their difference reveals a shift far smaller than the width of the line.
:::

::: answer exr:stg-lab-distance
(a) The field falls to 0.296 of its value, and the gradient and the force fall to 0.198. (b) The record gives 0.285 for the field and 0.196 for the force.
:::

::: solution exr:stg-lab-distance
(a) The distance grows by the factor $\tfrac32$. By @eq:stg-axis-field the field changes by $\left(\tfrac23\right)^3 = 0.296$. By @eq:stg-axis-gradient the gradient $3B/z$ changes by $\left(\tfrac23\right)^4 = 0.198$, and the force $\mu'G$ with it. (b) In @tbl:stg-magnet-record the field falls from $\qty{1821}{\micro T}$ to $\qty{519}{\micro T}$, a factor of 0.285. The reading with like poles facing falls from $\qty{4.48}{g}$ to $\qty{0.88}{g}$, a factor of 0.196. An error of $\qty{0.3}{mm}$ in a distance of $\qty{30}{mm}$ changes the field by 3 percent, which covers the difference.
:::

::: answer exr:stg-lab-moment
(a) $\qty{0.240}{A.m^2}$. (b) $G = \qty{0.0563}{T/m}$, $F = \qty{13.7}{mN}$ and $\mu' = \qty{0.244}{A.m^2}$. (c) $2.63 \times 10^{22}$ Bohr magnetons.
:::

::: solution exr:stg-lab-moment
(a) By @eq:stg-axis-field, $\mu = 2\pi Bz^3/\mu_0 = 2\pi(\qty{7.51e-4}{T})(\qty{0.040}{m})^3/\qty{1.2566e-6}{T.m/A} = \qty{0.240}{A.m^2}$. (b) By @eq:stg-axis-gradient, $G = 3B/z = 3 \times \qty{7.51e-4}{T}/\qty{0.040}{m} = \qty{0.0563}{T/m}$. The reading of $\qty{1.40}{g}$ means $F = \qty{1.40e-3}{kg} \times \qty{9.81}{m/s^2} = \qty{13.7}{mN}$. Then $\mu' = F/G = \qty{0.244}{A.m^2}$. One row has larger errors than the fit of all seven, which gives $\qty{0.238}{A.m^2}$. (c) $\qty{0.244}{A.m^2}/\qty{9.274e-24}{A.m^2} = 2.63 \times 10^{22}$.
:::
