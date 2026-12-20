---
title: Solutions
---

## Check yourself

::: answer chk:mmt-ready
1. $m = I\pi a^2 = \qty{3.77e-3}{A.m^2}$, normal to the plane of the loop, in the direction of the thumb of the right hand when the fingers follow the current.
2. $B = \mu_0 n I$ with $n = 800/\qty{0.40}{m} = \qty{2000}{m^{-1}}$, so $B = \qty{1.26e-3}{T}$.
3. $B = \mu_0 I a^2/\left(2(a^2 + z^2)^{3/2}\right)$, along the axis.
4. $U = -\mathbf{m}\cdot\mathbf{B}$. The moment turns to point along $\mathbf{B}$, where its energy is lowest.
5. It falls as $1/r^3$, so it becomes 8 times smaller.
:::

::: answer chk:mmt-atoms
1. The angular momentum points down. The electron has a negative charge, so its moment points against the angular momentum: up.
2. The two electrons of helium have opposite spins and no orbital angular momentum, so their moments cancel. Sodium has one unpaired outer electron, whose spin gives it a moment of about one Bohr magneton.
3. The component of the moment of a silver atom along the field has only two values, so the force on an atom has only two values.
4. On the axis the field falls as $1/z^3$: $\qty{400}{\mu T}/8 = \qty{50}{\mu T}$. In the middle plane, at the same distance, the field is half the field on the axis: $\qty{25}{\mu T}$.
:::

::: answer chk:mmt-magnetization
1. $m = MV = \qty{1.0e6}{A/m} \times \qty{1.0e-6}{m^3} = \qty{1.0}{A.m^2}$. A current $K_\mathrm{b} = M$ per length flows round the four side faces, $Ma = \qty{1.0e4}{A}$ in total.
2. Inside, each side of a small loop is shared with a neighbour whose current flows the other way, so the two cancel. On the surface there is no neighbour.
3. $B = \mu_0 M = \qty{0.63}{T}$, as inside a long solenoid. Then $H = B/\mu_0 - M = 0$, as Ampère's law for $\mathbf{H}$ with no free current requires for a long rod.
4. Against it, because $\chi_m < 0$. $\mu_r = 1 + \chi_m = 0.99999$.
:::

::: answer chk:mmt-dia-para
1. Aluminium is paramagnetic and is pulled. Copper is diamagnetic and is pushed.
2. A field speeds up the orbits whose moment points against it and slows down the orbits whose moment points along it, so in both cases the change of the moment points against the field.
3. $\chi_m = 3.0 \times 10^{-4} \times 300/100 = 9.0 \times 10^{-4}$.
4. Neither. The force depends on $B\,\mathrm{d}B/\mathrm{d}z$, which does not depend on the sign of $\mathbf{B}$. The body moves out of the strong field near either pole.
:::

::: answer chk:mmt-ferro
1. Above its Curie temperature, $\qty{627}{K}$.
2. No: $B = B_\mathrm{r}$, the remanence, stays. Drive a reverse current through the coil, so that $H = -H_\mathrm{c}$, the coercivity, and then switch it off slowly. To remove the magnetization completely, take the iron round smaller and smaller loops with an alternating current that falls to zero.
3. $g = \qty{0.10}{mm}$: by @eq:mmt-circuit the denominator $\ell/\mu_r + g$ doubles.
4. Inside a magnet with no free current, $\mathbf{H}$ points against $\mathbf{M}$ (@fig:mmt-bhm). A soft material, with a small coercivity, would lose its magnetization to this reverse $H$. A hard material has a coercivity larger than the reverse $H$, so it keeps its magnetization.
:::

::: answer chk:mmt-lab
1. The background, mostly the field of the Earth, adds to the reading with one face toward the phone and subtracts from the size of the reading with the other face. The mean of the two sizes removes most of the error of a background that you subtracted badly.
2. Any two of these: the error in $z$, which is larger at short distances, because the place of the sensor is uncertain; near the magnet the field is not yet the dipole field (@fig:mmt-dipole-fall); at large distances the background, which changes as you move, is a large part of the reading.
3. From $B = \mu_0 m/(2\pi z^3)$, $z^3 = \mu_0 m/(2\pi B) = \qty{1.6e-3}{m^3}$, so $z = \qty{11.7}{cm}$.
:::

## Exercises

::: answer exr:mmt-coil-moment
$m = \qty{1.88e-2}{A.m^2}$; $B = \qty{0.47}{\mu T}$, about a hundredth of the field of the Earth.
:::

::: solution exr:mmt-coil-moment
Each turn has the moment $I\pi a^2$, so $m = NI\pi a^2 = 50 \times \qty{0.30}{A} \times \pi \times (\qty{0.020}{m})^2 = \qty{1.88e-2}{A.m^2}$. At $z = \qty{0.20}{m}$, ten times the radius, @eq:mmt-dipole-axis holds within about 2 %: $B = \mu_0 m/(2\pi z^3) = \qty{4.7e-7}{T} = \qty{0.47}{\mu T}$. That is about 1 % of the field of the Earth: a compass at this distance barely notices the coil.
:::

::: answer exr:mmt-nickel
$n = \qty{9.14e28}{m^{-3}}$, $m = \qty{5.31e-24}{A.m^2} = 0.57\,\mu_\mathrm{B}$, about a quarter of the $2.2\,\mu_\mathrm{B}$ of iron.
:::

::: solution exr:mmt-nickel
The number per volume is $n = \rho N_\mathrm{A}/M_\mathrm{mol} = \qty{8908}{kg/m^3} \times \qty{6.022e23}{mol^{-1}}/\qty{0.05869}{kg/mol} = \qty{9.14e28}{m^{-3}}$. The moment of one atom is $m = M/n = \qty{4.85e5}{A/m}/\qty{9.14e28}{m^{-3}} = \qty{5.31e-24}{A.m^2}$, and $m/\mu_\mathrm{B} = 0.57$. Nickel has more $3d$ electrons than iron, so fewer of them are unpaired, and its moment per atom is smaller.
:::

::: answer exr:mmt-toroid
$H = \qty{191}{A/m}$, $B = \qty{0.36}{T}$, $M = \qty{2.86e5}{A/m}$; with no iron $B = \qty{2.4e-4}{T}$.
:::

::: solution exr:mmt-toroid
By symmetry $\mathbf{H}$ runs round the ring with the same size on the circle of radius $r$. Ampère's law for $\mathbf{H}$ round this circle, @eq:mmt-ampere-h, gives $H \times 2\pi r = NI$, so $H = 300 \times \qty{0.20}{A}/(2\pi \times \qty{0.050}{m}) = \qty{191}{A/m}$. Then $B = \mu_0\mu_r H = \qty{0.36}{T}$ and $M = (\mu_r - 1)H = \qty{2.86e5}{A/m}$. With no iron, $B = \mu_0 H = \qty{2.4e-4}{T}$, 1500 times less. $H$ is the same in both cases, because it depends only on the free current.
:::

::: answer exr:mmt-salt-cold
$\chi_m = 1.2 \times 10^{-3}$ at $\qty{77}{K}$. At $\qty{2}{K}$ and $\qty{5}{T}$, no: the moments are close to saturation.
:::

::: solution exr:mmt-salt-cold
Curie's law says $\chi_m T$ is constant, so $\chi_m = 3.0 \times 10^{-4} \times 300/77 = 1.2 \times 10^{-3}$. Curie's law holds only while $mB \ll k_\mathrm{B}T$. At $\qty{2}{K}$ and $\qty{5}{T}$, a moment of one Bohr magneton has $mB/(k_\mathrm{B}T) = 1.7$, not small. @exr:mmt-two-state shows that the law then overstates the magnetization by a factor of 1.8.
:::

::: answer exr:mmt-which-pole
No. It moves the same way, out of the strong field.
:::

::: solution exr:mmt-which-pole
The force of @eq:mmt-force-linear depends on $B\,\mathrm{d}B/\mathrm{d}z$, which is half the rate of change of $B^2$ with $z$. Reversing the current changes the sign of $\mathbf{B}$ everywhere but not $B^2$, so the force does not change. Bismuth has $\chi_m < 0$ and moves toward the weaker field, away from the pole, whichever pole it is.
:::

::: answer exr:mmt-orientation
$\langle\cos^2\theta\rangle = 1/3$, and $\langle m_z\rangle = m^2 B/(3k_\mathrm{B}T)$.
:::

::: solution exr:mmt-orientation
The fraction of the directions in the band is $\tfrac12\sin\theta\,\mathrm{d}\theta$; these fractions add up to $\tfrac12\int_0^\pi \sin\theta\,\mathrm{d}\theta = 1$. So
$$ \langle\cos^2\theta\rangle = \frac12\int_0^\pi \cos^2\theta\,\sin\theta\,\mathrm{d}\theta = \frac12\left[-\frac{\cos^3\theta}{3}\right]_0^\pi = \frac12 \times \frac23 = \frac13 . $$
In a weak field, the chance of each direction is multiplied by $1 + mB\cos\theta/(k_\mathrm{B}T)$. The component along the field is $m\cos\theta$, so its mean is $\langle m\cos\theta\rangle + (m^2 B/(k_\mathrm{B}T))\langle\cos^2\theta\rangle$. The first mean is zero, because the directions with $\cos\theta > 0$ and $\cos\theta < 0$ cancel. So $\langle m_z\rangle = m^2 B/(3k_\mathrm{B}T)$, one third of the two-state result. The factor $1 + mB\cos\theta/(k_\mathrm{B}T)$ also changes the total of the chances, but only at second order in $B$.
:::

::: answer exr:mmt-liquid-oxygen
$B\,|\mathrm{d}B/\mathrm{d}z| = \qty{3.6}{T^2/m}$, about 380 times less than for water.
:::

::: solution exr:mmt-liquid-oxygen
As in @ex:mmt-frog, the volume cancels: $B\,|\mathrm{d}B/\mathrm{d}z| = \mu_0\rho g/\chi_m = \mu_0 \times \qty{1141}{kg/m^3} \times \qty{9.81}{m/s^2}/(3.9 \times 10^{-3}) = \qty{3.6}{T^2/m}$. For water it is $\qty{1.37e3}{T^2/m}$, 380 times more, because $|\chi_m|$ of water is 430 times smaller and its density a little smaller. An electromagnet with $\qty{1}{T}$ between its poles, falling to zero over a few centimetres, gives tens of $\mathrm{T^2/m}$: enough for liquid oxygen, far too little for water. The force on liquid oxygen points into the strong field, so the stream is held between the poles.
:::

::: answer exr:mmt-two-state
(a) At $\qty{300}{K}$, $x = 0.0112$ and $\tanh x = 0.0112$. At $\qty{2}{K}$, $x = 1.68$ and $\tanh x = 0.933$. (b) By a factor of 1.8.
:::

::: hint exr:mmt-two-state
(a) Find $mB$ with $m = \mu_\mathrm{B}$ and compare it with $k_\mathrm{B}T$. (b) Curie's law gives the mean moment $mx$, and the two-state model gives $m\tanh x$. (c) Ask what $\tanh x$ does when $x$ is large.
:::

::: solution exr:mmt-two-state
(a) $\mu_\mathrm{B} \times \qty{5}{T} = \qty{4.64e-23}{J}$. At $\qty{300}{K}$, $k_\mathrm{B}T = \qty{4.14e-21}{J}$, so $x = 0.0112$, and $\tanh x$ equals $x$ to four figures. At $\qty{2}{K}$, $k_\mathrm{B}T = \qty{2.76e-23}{J}$, so $x = 1.68$ and $\tanh x = 0.933$: 93 % of the moments point along the field, on average. (b) Curie's law gives $\langle m_z\rangle = mx$, which here is $1.68\,m$, more than the full moment. The true value is $0.933\,m$, so the law overstates it by $1.68/0.933 = 1.8$. (c) The line $x$ grows without limit; $\tanh x$ bends over and approaches 1, because no moment can point more than fully along the field. Once nearly all moments are lined up, a stronger field or a lower temperature adds almost nothing: the magnetization saturates at $nm$.
:::

::: answer exr:mmt-lab-moment
(a) Yes: the ratio is 8.0, and $2^3 = 8$. (b) $m = \qty{0.40}{A.m^2}$. (c) $M = \qty{1.02e6}{A/m}$, $\mu_0 M = \qty{1.28}{T}$. (d) About 25 %.
:::

::: solution exr:mmt-lab-moment
(a) Doubling $z$ should divide $B$ by $2^3 = 8$. The readings give $370/46 = 8.0$. (b) From @eq:mmt-dipole-axis, $m = 2\pi z^3 B/\mu_0 = 2\pi \times (\qty{0.060}{m})^3 \times \qty{3.70e-4}{T}/\mu_0 = \qty{0.40}{A.m^2}$. (c) The volume is $\qty{3.93e-7}{m^3}$ (@ex:mmt-ndfeb), so $M = m/V = \qty{1.02e6}{A/m}$ and $\mu_0 M = \qty{1.28}{T}$, close to the remanence of NdFeB. (d) $m$ is proportional to $z^3$, so a relative error of $\qty{5}{mm}/\qty{60}{mm} = 8.3$ % in $z$ gives about $3 \times 8.3 = 25$ % in $m$. The reading at $\qty{12}{cm}$ gives $m$ with half that error from $z$, but the background matters more there.
:::

::: answer exr:mmt-loop-area
About 48 squares, so about $\qty{240}{J/m^3}$ per cycle; about $\qty{3}{W}$.
:::

::: solution exr:mmt-loop-area
One square of the grid is $\qty{20}{A/m}$ wide and $\qty{0.25}{T}$ high, so its area is $\qty{20}{A/m} \times \qty{0.25}{T} = \qty{5}{J/m^3}$, since $\mathrm{T\,A/m} = \mathrm{J/m^3}$. The loop covers about 48 squares: it is about $\qty{80}{A/m}$ wide, 4 squares, and $\qty{3.0}{T}$ high, 12 squares, with its corners rounded. By @eq:mmt-loop-loss, its area is the energy that turns into heat per cycle: $W/V \approx 48 \times \qty{5}{J/m^3} = \qty{240}{J/m^3}$. The core has the volume $\qty{2.0}{kg}/\qty{7650}{kg/m^3} = \qty{2.61e-4}{m^3}$, so it loses $\qty{240}{J/m^3} \times \qty{2.61e-4}{m^3} = \qty{0.063}{J}$ per cycle, and at 50 cycles per second
$$ P = 50 \times \qty{0.063}{J} = \qty{3.1}{W} . $$
This is about $\qty{1.6}{W}$ for each kilogram. Your count can differ by a few squares; any answer from 2.8 to 3.4 W is good.
:::

::: answer exr:mmt-gap-design
$g = \qty{0.35}{mm}$; $I = \qty{2.1}{A}$.
:::

::: solution exr:mmt-gap-design
From @eq:mmt-circuit, $\ell/\mu_r + g = \mu_0 NI/B = \mu_0 \times \qty{200}{A}/\qty{0.50}{T} = \qty{5.03e-4}{m}$. With $\ell/\mu_r = \qty{1.5e-4}{m}$, $g = \qty{3.5e-4}{m} = \qty{0.35}{mm}$. With $g = \qty{2.0}{mm}$, $I = B(\ell/\mu_r + g)/(\mu_0 N) = \qty{0.50}{T} \times \qty{2.15e-3}{m}/(\mu_0 \times 400) = \qty{2.1}{A}$. Both answers keep $\mu_r = 2000$, which is reasonable at $\qty{0.5}{T}$, well below saturation.
:::

::: answer exr:mmt-ring-magnet
$B = \mu_0 M\ell/(\ell + g)$ and $H = -Mg/(\ell + g)$. As the gap grows, $H$ in the magnet points against $M$ and its size grows toward $M$.
:::

::: hint exr:mmt-ring-magnet
Write $H$ in the magnet as $B/\mu_0 - M$ and $H$ in the gap as $B/\mu_0$. With no free current, the line integral of $\mathbf{H}$ round the ring is zero.
:::

::: solution exr:mmt-ring-magnet
In the magnet, @eq:mmt-h-field gives $H_\mathrm{m} = B/\mu_0 - M$; in the gap, $H_\mathrm{g} = B/\mu_0$. There is no free current, so Ampère's law for $\mathbf{H}$ round the ring gives $H_\mathrm{m}\ell + H_\mathrm{g}g = 0$, or $(B/\mu_0 - M)\ell + Bg/\mu_0 = 0$. So $B = \mu_0 M\ell/(\ell + g)$, and $H_\mathrm{m} = M\ell/(\ell + g) - M = -Mg/(\ell + g)$. With no gap, $H_\mathrm{m} = 0$ and $B = \mu_0 M$, as in a long rod. As the gap grows, the reverse $H$ in the magnet grows. A magnet whose coercivity is smaller than this $H$ loses its magnetization: this is why a soft magnet cannot be a permanent magnet with an open gap, and why horseshoe magnets of old steel were kept with an iron bar across their poles.
:::
