---
title: Solutions
---

## Check yourself

::: answer chk:emw-ready
1. $\partial f/\partial z = k\cos(kz - \omega t)$, $\partial f/\partial t = -\omega\cos(kz - \omega t)$, $\partial^2 f/\partial z^2 = -k^2 f$ and $\partial^2 f/\partial t^2 = -\omega^2 f$.
2. $\partial g/\partial z = g'(s)$ and $\partial g/\partial t = -c\,g'(s)$.
3. $\nabla\cdot\mathbf{E} = 0$, $\nabla\cdot\mathbf{B} = 0$, $\nabla\times\mathbf{E} = -\partial\mathbf{B}/\partial t$ and $\nabla\times\mathbf{B} = \mu_0\varepsilon_0\,\partial\mathbf{E}/\partial t$. The two curl equations connect $\mathbf{E}$ with $\mathbf{B}$.
4. $u = \varepsilon_0E^2/2 = \qty{4.43e-6}{J/m^3}$.
5. $v = f\lambda = \qty{2.0}{m/s}$.
:::

::: answer chk:emw-wave-equation
1. For a front at rest, the area behind the front in the loop $C_1$ does not change, so the flux of $\mathbf{B}$ does not change. Faraday's law then says that the circulation $E\ell$ is zero, so $E = 0$. In the same way the Ampère-Maxwell law gives $B = 0$. A front with fields must move.
2. $\sin(kz - kct)$, $(z - ct)^3$ and $\sin(kz)\cos(kct)$ solve it. $z^2 - c^2t^2$ gives $2$ on the left and $-2$ on the right, and $\mathrm{e}^{-z^2}\cos(kct)$ does not solve it either.
3. $B_y = -E_x/c = \qty{-1.0e-8}{T}$: the size is \qty{10}{nT}, and $\mathbf{B}$ points along $-y$.
4. $\mathrm{N/A^2} \times \mathrm{C^2/(N\,m^2)} = \mathrm{C^2/(A^2\,m^2)} = \mathrm{s^2/m^2}$, since $\mathrm{C} = \mathrm{A\,s}$. One over the square root has the unit m/s.
:::

::: answer chk:emw-plane-waves
1. Along $+y$: $\hat{\mathbf{k}}\times\hat{\mathbf{E}} = (-\hat{\mathbf{x}})\times\hat{\mathbf{z}} = \hat{\mathbf{y}}$.
2. $f = c/\lambda = \qty{5.45e14}{Hz}$.
3. The first passes $I_\mathrm{u}/2$, the second $\cos^2 60° = 1/4$ of that, so $I_\mathrm{u}/8$.
4. A grid works when its wires are closer than the wavelength. Wires \qty{1}{mm} apart are much closer than the \qty{12}{cm} of a microwave, but two thousand times wider than the wavelength of light, which passes through the gaps as through an open window.
:::

::: answer chk:emw-energy
1. Neither: they are equal at every point and time.
2. $E_0 = \sqrt{2I/(c\varepsilon_0)} = \qty{27}{V/m}$.
3. $\mathbf{E}$ points to the right, along the current. $\mathbf{B}$ points out of the page above the wire. $\mathbf{S} = \mathbf{E}\times\mathbf{B}/\mu_0$ points down, into the wire.
4. In a resistor $\mathbf{J}$ is along $\mathbf{E}$, so $\mathbf{J}\cdot\mathbf{E} > 0$ and the term is negative: the fields lose energy to heat. In the cell of a battery the current flows from the negative to the positive terminal, against $\mathbf{E}$, so the term is positive: the cell gives energy to the fields.
:::

## Exercises

::: answer exr:emw-units-c
(a) $\const[4]{c}$. (b) 7.5 times.
:::

::: solution exr:emw-units-c
(a) $\mu_0\varepsilon_0 = \const[5]{mu_0} \times \const[5]{epsilon_0} = \qty{1.1127e-17}{s^2/m^2}$, so $1/\sqrt{\mu_0\varepsilon_0} = \const[4]{c}$. The units are worked out in the answer to @chk:emw-wave-equation. (b) In one second light goes $\const[4]{c} \times \qty{1}{s}$, and $\const[4]{c} \times \qty{1}{s}/\qty{4.00e7}{m} = 7.5$.
:::

::: answer exr:emw-pulse-later
(a) At $z = \qty{6.0}{m}$. (b) $B_y = \qty{4.0e-8}{T}$. (c) $B_y = \qty{-4.0e-8}{T}$.
:::

::: solution exr:emw-pulse-later
(a) The peak moves at $c$: $ct = \const{c} \times \qty{20e-9}{s} = \qty{6.0}{m}$. (b) By @eq:emw-b-equals-e-over-c, $B_y = E_x/c = (\qty{12}{V/m})/\const{c} = \qty{4.0e-8}{T}$, along $+y$. (c) For a wave along $-z$, $B_y = -E_x/c = \qty{-4.0e-8}{T}$: $\mathbf{B}$ points along $-y$, so that $\mathbf{E}\times\mathbf{B}$ points along $-z$.
:::

::: answer exr:emw-which-solution
(a) Yes, one pattern to the right. (b) Yes, a sum of two. (c) No. (d) No. (e) No.
:::

::: solution exr:emw-which-solution
(a) It is $f(z - ct)$ with $f(s) = E_0\mathrm{e}^{-s^2/w^2}$: a pulse that moves along $+z$. (b) $\partial^2/\partial z^2$ gives $-k^2$ times the function and $(1/c^2)\partial^2/\partial t^2$ gives $-k^2$ times it, so it is a solution. Since $\sin a\sin b = \tfrac{1}{2}[\cos(a - b) - \cos(a + b)]$, it is a sum of a wave to the right and a wave to the left. (c) The left side is $2E_0/w^2$ and the right side $-2E_0/w^2$. (d) It moves at $2c$: the left side is $-k^2$ times the function and the right side $-4k^2$ times it. (e) The left side is $(4z^2/w^4 - 2/w^2)$ times the function and the right side $(4c^2t^2/w^4 - 2/w^2)$ times it; these differ unless $z^2 = c^2t^2$.
:::

::: answer exr:emw-standing
(c) $\mathbf{B}$ is largest where $\mathbf{E}$ is zero, in space and in time: picture (b). (d) A standing wave is not a plane wave that moves one way.
:::

::: solution exr:emw-standing
(a) $\cos(a - b) + \cos(a + b) = 2\cos a\cos b$ with $a = kz$ and $b = \omega t$. (b) The wave along $+z$ has $B_y = (E_0/c)\cos(kz - \omega t)$, and the wave along $-z$ has $B_y = -(E_0/c)\cos(kz + \omega t)$. With $\cos(a - b) - \cos(a + b) = 2\sin a\sin b$, the sum is $(2E_0/c)\sin(kz)\sin(\omega t)$. (c) $E_x$ is largest at $kz = 0, \pi, \dots$, where $B_y = 0$, and $B_y$ is largest at $kz = \pi/2, \dots$, where $E_x = 0$. In time they are a quarter of a period apart. So the standing wave fits picture (b) of @fig:emw-predict, and here the energy does go back and forth between $\mathbf{E}$ and $\mathbf{B}$, as in a pendulum. (d) @sec:emw-plane-waves showed that $\mathbf{E}$ and $\mathbf{B}$ are in phase for one wave that moves in one direction. A standing wave is the sum of two such waves, and for each of them the fields are in phase. It carries no energy on average: the two waves carry equal energy in opposite directions.
:::

::: answer exr:emw-frequencies
(a) \qty{300}{m}. (b) \qty{6.0}{cm}. (c) \qty{4.61e14}{Hz}. (d) \qty{3.0e18}{Hz}.
:::

::: solution exr:emw-frequencies
By @eq:emw-c-f-lambda: (a) $\lambda = c/f = \const{c}/(\qty{1.0e6}{Hz}) = \qty{300}{m}$. (b) $\const{c}/(\qty{5.0e9}{Hz}) = \qty{0.060}{m}$. (c) $f = c/\lambda = \const{c}/(\qty{650e-9}{m}) = \qty{4.61e14}{Hz}$. (d) $\const{c}/(\qty{1.0e-10}{m}) = \qty{3.0e18}{Hz}$.
:::

::: answer exr:emw-b-from-e
<!-- phb:allow U008 a frequency of 3.00e8 Hz, not the speed of light -->
(a) Along $-x$. (b) $\lambda = \qty{1.00}{m}$, $f = \qty{3.00e8}{Hz}$. (c) $\mathbf{B} = -(\qty{2.0e-8}{T})\,\hat{\mathbf{z}}\cos(kx + \omega t)$.
:::

::: solution exr:emw-b-from-e
<!-- phb:allow U008 a frequency of 3.00e8 Hz, not the speed of light -->
(a) The phase $kx + \omega t$ stays constant when $x$ falls as $t$ grows, so the wave moves along $-x$. (b) $\lambda = 2\pi/k = \qty{1.00}{m}$ and $f = c/\lambda = \qty{3.00e8}{Hz}$. (c) By @eq:emw-b0, $\mathbf{B}_0 = \hat{\mathbf{k}}\times\mathbf{E}_0/c$ with $\hat{\mathbf{k}} = -\hat{\mathbf{x}}$ and $\mathbf{E}_0 = (\qty{6.0}{V/m})\,\hat{\mathbf{y}}$. Since $-\hat{\mathbf{x}}\times\hat{\mathbf{y}} = -\hat{\mathbf{z}}$, $\mathbf{B}_0 = -(\qty{2.0e-8}{T})\,\hat{\mathbf{z}}$, and $\mathbf{B}$ has the same phase as $\mathbf{E}$.
:::

::: answer exr:emw-wave-direction
(a) Into the page. (b) Down. (c) To the right.
:::

::: solution exr:emw-wave-direction
The wave moves along $\mathbf{E}\times\mathbf{B}$. Take $\hat{\mathbf{x}}$ to the right, $\hat{\mathbf{y}}$ up and $\hat{\mathbf{z}}$ out of the page. (a) $\hat{\mathbf{y}}\times\hat{\mathbf{x}} = -\hat{\mathbf{z}}$: into the page. (b) $\hat{\mathbf{x}}\times\hat{\mathbf{z}} = -\hat{\mathbf{y}}$: down. (c) $(-\hat{\mathbf{z}})\times\hat{\mathbf{y}} = \hat{\mathbf{x}}$: to the right.
:::

::: answer exr:emw-circular
(b) Clockwise. (c) $\mathbf{B} = (E_0/c)\left(-\sin(kz - \omega t)\,\hat{\mathbf{x}} + \cos(kz - \omega t)\,\hat{\mathbf{y}}\right)$. (d) $I = c\varepsilon_0E_0^2$, twice the intensity of a linearly polarized wave with the same $E_0$.
:::

::: solution exr:emw-circular
Write $\phi = kz - \omega t$. (a) $|\mathbf{E}|^2 = E_0^2(\cos^2\phi + \sin^2\phi) = E_0^2$. (b) At $z = 0$, $\mathbf{E} = E_0(\cos\omega t, -\sin\omega t)$: it starts along $+x$ and turns toward $-y$. Seen from the side of $+z$, looking toward the source, with $x$ to the right and $y$ up, this is clockwise. (c) The wave is a sum of two linearly polarized waves along $z$, so by @eq:emw-b0, $\mathbf{B} = \hat{\mathbf{z}}\times\mathbf{E}/c$, which gives the answer. Then $\mathbf{E}\cdot\mathbf{B} = (E_0^2/c)(-\cos\phi\sin\phi + \sin\phi\cos\phi) = 0$. (d) $\mathbf{E}\times\mathbf{B} = (E_0^2/c)(\cos^2\phi + \sin^2\phi)\,\hat{\mathbf{z}}$, so $\mathbf{S} = (E_0^2/(\mu_0c))\,\hat{\mathbf{z}} = c\varepsilon_0E_0^2\,\hat{\mathbf{z}}$ at all times. A linearly polarized wave has the mean $\tfrac{1}{2}c\varepsilon_0E_0^2$; the circular wave is two such waves, each with the amplitude $E_0$.
:::

::: answer exr:emw-three-polarizers
(a) $I_\mathrm{u}/2$, $I_\mathrm{u}/4$ and $I_\mathrm{u}/8$. (b) Zero. (c) At $45°$.
:::

::: solution exr:emw-three-polarizers
(a) The first polarizer passes half of unpolarized light. Each next one is turned by $45°$, and $\cos^2 45° = \tfrac{1}{2}$, so each halves the intensity again. (b) The axes of the first and the last are at $90°$, and $\cos^2 90° = 0$. (c) With the middle axis at the angle $\theta$, the light that passes is $\tfrac{1}{2}I_\mathrm{u}\cos^2\theta\cos^2(90° - \theta) = \tfrac{1}{8}I_\mathrm{u}\sin^2 2\theta$. This is largest at $\theta = 45°$.
:::

::: answer exr:emw-many-polarizers
(b) $0.250\,I_0$, $0.781\,I_0$ and $0.976\,I_0$.
:::

::: solution exr:emw-many-polarizers
(a) Each polarizer is turned by $\pi/(2N)$ from the direction of $\mathbf{E}$ that leaves the one before it, so each passes the fraction $\cos^2(\pi/(2N))$, by @eq:emw-malus. The light that leaves it is polarized along its axis, and the next step is the same. After $N$ steps, $I = I_0\cos^{2N}(\pi/(2N))$. (b) For $N = 2$, $(\cos 45°)^4 = 0.250$. For $N = 10$, $(\cos 9°)^{20} = 0.781$. For $N = 100$, $(\cos 0.9°)^{200} = 0.976$. (c) $\ln(I/I_0) = 2N\ln\cos(\pi/(2N)) \approx -2N \times \tfrac{1}{2}(\pi/(2N))^2 = -\pi^2/(4N)$, which goes to zero, so $I \to I_0$.
:::

::: answer exr:emw-lab-malus
(b) 200. (c) About $4°$. (d) From the half-maximum points.
:::

::: solution exr:emw-lab-malus
(a) The screen sends light polarized along some direction. At the angle $\theta$ from the axis of the lens, the parts along and across the axis have the intensities $I_\mathrm{A}\cos^2\theta$ and $I_\mathrm{A}\sin^2\theta$. The lens passes $a$ of the first and $b$ of the second, so $I = I_\mathrm{A}(a\cos^2\theta + b\sin^2\theta) = I_\mathrm{A}(b + (a - b)\cos^2\theta)$. (b) $I_\mathrm{max}/I_\mathrm{min} = a/b = 200$. (c) Twice the minimum means $(a - b)\cos^2\theta = b$, so $\cos\theta = \sqrt{b/(a - b)} = 0.071$ and $\theta = 85.9°$: about $4°$ from the minimum. (d) Near the minimum the curve is flat: a turn of $4°$ changes the reading only by $b I_\mathrm{A}$, which is lost in the dark level and the noise. At half the maximum, near $45°$, the curve is steepest, and a turn of $2°$ changes the reading by about 7 percent of $I_\mathrm{max}$. The middle of the two half-maximum angles gives $\theta_0 + 90°$ well.
:::

::: answer exr:emw-sun-mars
$I = \qty{589}{W/m^2}$, $E_0 = \qty{666}{V/m}$, $B_0 = \qty{2.22}{\mu T}$.
:::

::: solution exr:emw-sun-mars
The power of the Sun spreads over a sphere, so the intensity falls as $1/r^2$: $I = (\qty{1361}{W/m^2})/1.52^2 = \qty{589}{W/m^2}$. By @eq:emw-intensity, $E_0 = \sqrt{2I/(c\varepsilon_0)} = \qty{666}{V/m}$, and $B_0 = E_0/c = \qty{2.22e-6}{T}$.
:::

::: answer exr:emw-phone
(a) \qty{0.016}{W/m^2} and \qty{3.5}{V/m}. (b) \qty{1.6}{W/m^2} and \qty{35}{V/m}. (c) Sunlight has about 900 times the intensity of (b).
:::

::: solution exr:emw-phone
(a) $I = P/(4\pi r^2) = (\qty{0.2}{W})/(4\pi \times (\qty{1.0}{m})^2) = \qty{0.016}{W/m^2}$, and $E_0 = \sqrt{2I/(c\varepsilon_0)} = \qty{3.5}{V/m}$. (b) A tenth of the distance gives 100 times the intensity, \qty{1.6}{W/m^2}, and 10 times the field, \qty{35}{V/m}. (c) $1361/1.6 \approx 900$. The intensity by itself does not say what the wave does in the body. Radio waves go some centimetres into tissue and warm it, while most of the energy of sunlight is taken up near the skin. The ultraviolet part of sunlight harms cells by acting on single molecules, an effect that depends on the frequency, not on the intensity (Volume Q1, Modern Physics, explains why). A fair comparison uses the power taken up per kilogram of tissue, and the frequency.
:::

::: answer exr:emw-energy-box
(a) \qty{4.54}{\mu J}. (b) \qty{3.34}{ns}.
:::

::: solution exr:emw-energy-box
(a) The mean energy per volume is $\bar u = I/c = (\qty{1361}{W/m^2})/\const{c} = \qty{4.54e-6}{J/m^3}$, so a cube of \qty{1}{m^3} holds \qty{4.54}{\mu J}. (b) $t = (\qty{1}{m})/\const{c} = \qty{3.34e-9}{s}$. In this time all the energy of the cube leaves through one face of \qty{1}{m^2}, so $I = (\qty{4.54e-6}{J})/(\qty{1}{m^2} \times \qty{3.34e-9}{s}) = \qty{1361}{W/m^2}$.
:::

::: answer exr:emw-poynting-coax
(c) $S = VI/(2\pi r^2\ln(b/a))$ along the cable, from the battery to the resistor. (d) None.
:::

::: solution exr:emw-poynting-coax
(a) With the charge $\lambda$ per length on the wire, Gauss's law gives $E = \lambda/(2\pi\varepsilon_0 r)$, and the voltage between the wire and the tube is $V = \lambda\ln(b/a)/(2\pi\varepsilon_0)$, as for the coaxial capacitor of Chapter 5. So $E = V/(r\ln(b/a))$, pointing out from the axis if the wire is at the higher potential. (b) A circle of radius $r$ between them encloses the current $I$ of the wire, so $B = \mu_0I/(2\pi r)$, circling the axis. (c) $\mathbf{E}$ is radial and $\mathbf{B}$ circles the axis, so $\mathbf{E}\times\mathbf{B}$ points along the axis, in the direction of the current in the wire: from the battery to the resistor. $S = EB/\mu_0 = VI/(2\pi r^2\ln(b/a))$. Through a ring of radius $r$ and width $\mathrm{d}r$, the power is $S \cdot 2\pi r\,\mathrm{d}r$, so the total is
$$ \int_a^b \frac{VI}{2\pi r^2\ln(b/a)}\,2\pi r\,\mathrm{d}r = \frac{VI}{\ln(b/a)}\int_a^b\frac{\mathrm{d}r}{r} = VI . $$
(d) In a wire with no resistance, $\mathbf{E} = 0$ inside the metal, so $\mathbf{S} = 0$ there. All the power flows in the space between the wire and the tube.
:::

::: answer exr:emw-charging-capacitor
(a) $E = Q/(\varepsilon_0\pi R^2)$, across the gap. (b) $B = \mu_0I/(2\pi R)$, circling the axis. (c) $S = EB/\mu_0$, toward the axis. (d) Through the side of the gap.
:::

::: hint exr:emw-charging-capacitor
(a) $E = Q/(\varepsilon_0\pi R^2)$, uniform. (b) The flux of $\mathbf{E}$ through the circle is $Q/\varepsilon_0$, so the displacement current through it is $I$, and $B = \mu_0I/(2\pi R)$ at the edge. (c) $\mathbf{E}$ points across the gap and $\mathbf{B}$ circles the axis; check with the right-hand rule that $\mathbf{E}\times\mathbf{B}$ points to the axis. (d) Multiply $S = EB/\mu_0$ by the area $2\pi Rd$ of the side, and use $Ed = Q/C$ and $I = \mathrm{d}Q/\mathrm{d}t$. The energy comes in through the side of the gap, not along the wires.
:::

::: answer exr:emw-laser-pointer
(a) \qty{2.8e3}{W/m^2} and \qty{1.5}{kV/m}. (b) About \qty{3e7}{W/m^2}. (c) The Sun gives about \qty{4e5}{W/m^2} on the retina, so the laser is about 80 times worse.
:::

::: solution exr:emw-laser-pointer
(a) The beam area is $\pi(\qty{0.75}{mm})^2 = \qty{1.77e-6}{m^2}$, so $I = (\qty{5e-3}{W})/(\qty{1.77e-6}{m^2}) = \qty{2.8e3}{W/m^2}$, twice sunlight, and $E_0 = \sqrt{2I/(c\varepsilon_0)} = \qty{1.5}{kV/m}$. (b) All \qty{5}{mW} go into a spot of the area $\pi(\qty{7.5}{\mu m})^2 = \qty{1.8e-10}{m^2}$, so $I \approx \qty{3e7}{W/m^2}$. (c) The pupil takes in $\qty{1000}{W/m^2} \times \pi(\qty{1.5}{mm})^2 = \qty{7}{mW}$, which spreads over an image of the area $\pi(\qty{0.08}{mm})^2 = \qty{2e-8}{m^2}$: about \qty{4e5}{W/m^2}. The laser is about 80 times worse, because its light is parallel and focuses to a much smaller spot, although its power is smaller. Both can burn the retina.
:::

::: answer exr:emw-current-sheet
(b) $B = \mu_0K/2$ and $E = \mu_0cK/2$. (c) Both are $\mu_0cK^2/2$ per area.
:::

::: hint exr:emw-current-sheet
(a) Right after $t = 0$, the current makes $\mathbf{B}$ near the sheet, and by the argument of @der:emw-step-speed a front with uniform fields behind it cannot stand still. By symmetry the two fronts move away from the sheet at $c$. (b) Take a thin rectangular loop with two sides of length $\ell$ parallel to the sheet, one on each side. The flux of $\mathbf{E}$ through it goes to zero as the loop gets thinner, so the circulation $2B\ell$ equals $\mu_0K\ell$, and $B = \mu_0K/2$. Then $E = cB = \mu_0cK/2$. (c) Each front carries $EB/\mu_0$ per area. Compare the sum with the power $EK$ that the source must give, per area, to keep the current $K$ flowing against $E$. Find also the direction of $\mathbf{E}$ at the sheet.
:::
