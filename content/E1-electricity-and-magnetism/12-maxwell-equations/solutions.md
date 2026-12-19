---
title: Solutions
---

## Check yourself

::: answer chk:mxw-ready
1. $\Phi_E = Q/\varepsilon_0 = \qty{2.0e-9}{C}/\const[3]{epsilon_0} = \qty{2.3e2}{V m}$.
2. $E = Q/(\varepsilon_0 A) = \qty{1.0e-9}{C}/(\const[3]{epsilon_0} \times \qty{0.010}{m^2}) = \qty{1.1e4}{V/m}$, from the positive plate to the negative one.
3. $B = \mu_0 I/(2\pi r) = \const[3]{mu_0} \times \qty{2.0}{A}/(2\pi \times \qty{0.050}{m}) = \qty{8.0}{\mu T}$.
4. The emf is the rate of change of the flux: $\qty{3.0e-3}{Wb}/\qty{0.10}{s} = \qty{0.030}{V}$.
5. $\nabla\cdot\mathbf{F} = 1 + 1 = 2$ and $\nabla\times\mathbf{G} = (0, 0, 1 - (-1)) = (0, 0, 2)$.
:::

::: answer chk:mxw-displacement-sum
1. $I_d = C\,\mathrm{d}V/\mathrm{d}t = \qty{10e-6}{F} \times \qty{200}{V/s} = \qty{2.0}{mA}$.
2. The current of charges is $I(1 - 1/4) = \qty{3.0}{mA}$ and the displacement current is $I/4 = \qty{1.0}{mA}$. The sum is \qty{4.0}{mA}.
3. The ring is outside the capacitor, where the field of the plates is almost zero. No flux crosses it, and the flux does not change.
:::

::: answer chk:mxw-field-between
1. At \qty{2.5}{cm}, inside: $B = \mu_0 I r/(2\pi R^2) = \qty{1.0}{\mu T}$. At \qty{10}{cm}, outside: $B = \mu_0 I/(2\pi r) = \qty{1.0}{\mu T}$.
2. At the edge $B = \mu_0 I/(2\pi R)$, so it falls to half.
3. No. The field between the plates is $E = Q/(\varepsilon_0 A)$, which does not depend on $d$, so the rate of change of the flux is $I/\varepsilon_0$ for any gap.
:::

::: answer chk:mxw-integral
1. Zero. The lines of $\mathbf{B}$ that leave the magnet through its north pole come back through its south pole, and as many lines enter the surface as leave it.
2. Its size is \qty{0.20}{V}. With the normal of the right-hand rule along the growing field, the circulation is \qty{-0.20}{V}.
3. None of them. All four hold for moving charges, with the fields and the charges at the same instant. Coulomb's law holds only for charges at rest, but Gauss's law holds for all.
:::

::: answer chk:mxw-differential
1. $\nabla\times\mathbf{F} = (0, 0, \partial F_y/\partial x) = (0, 0, 2x)$.
2. $\nabla\times\mathbf{E} = -\partial\mathbf{B}/\partial t = (\qty{-0.30}{T/s})\,\hat{\mathbf{z}}$.
3. Yes, if the displacement current cancels the current there: $\varepsilon_0\,\partial\mathbf{E}/\partial t = -\mathbf{J}$, as in the liquid of @ex:mxw-leaking-sphere.
:::

::: answer chk:mxw-continuity
1. $\nabla\cdot\mathbf{J} = -\partial\rho/\partial t = \qty{-2.0}{A/m^3}$.
2. $\partial\rho/\partial t = 0$: the charge in each piece of the wire stays the same. As much current leaves each piece as enters it.
3. Zero. The current of charges $I$ goes out and the displacement current $I$ goes in.
:::

## Problems

::: answer exr:mxw-mains-capacitor
(a) \qty{0.22}{A}. (b) \qty{0.16}{A}. (c) The same current, \qty{0.16}{A} rms.
:::

::: solution exr:mxw-mains-capacitor
(a) By @eq:mxw-displacement-cv, $I_d = C\,\mathrm{d}V/\mathrm{d}t = C\omega V_0\cos\omega t$. Its largest value is $C\omega V_0 = \qty{2.2e-6}{F} \times \qty{314}{s^-1} \times \qty{325}{V} = \qty{0.22}{A}$. (b) For a sine wave the rms value is the largest value divided by $\sqrt2$: \qty{0.16}{A}. (c) The current of charges stops at each plate, and the displacement current goes on across the gap with the same size. So the wires carry the same current, \qty{0.16}{A} rms. This is why a capacitor seems to let an alternating current through.
:::

::: answer exr:mxw-profile
(a) \qty{1.5}{\mu T}, \qty{6.0}{\mu T} and \qty{4.0}{\mu T}. (b) A straight line from zero to \qty{6.0}{\mu T} at the edge, then a fall as $1/r$ to \qty{3.0}{\mu T} at \qty{8}{cm}.
:::

::: solution exr:mxw-profile
(a) Inside, by @eq:mxw-b-inside, $B = \mu_0 I r/(2\pi R^2)$. At $r = \qty{1.0}{cm}$: $\const[3]{mu_0} \times \qty{1.2}{A} \times \qty{0.010}{m}/(2\pi \times (\qty{0.040}{m})^2) = \qty{1.5e-6}{T}$. At the edge, $r = R$: \qty{6.0}{\mu T}. Outside, by @eq:mxw-b-outside, $B = \mu_0 I/(2\pi r)$: at \qty{6.0}{cm} it is \qty{4.0}{\mu T}. (b) The graph has the shape of @fig:mxw-b-profile, with the peak of \qty{6.0}{\mu T} at \qty{4.0}{cm} and $B = \qty{3.0}{\mu T}$ at \qty{8.0}{cm}, half the peak at twice the radius.
:::

::: answer exr:mxw-closed-plate
(a) $-I$. (b) $\mathrm{d}\Phi_E/\mathrm{d}t = I/\varepsilon_0$ out of $S$, so the displacement current out of $S$ is $I$. (c) $-I + I = 0$. (d) Gauss's law and the conservation of charge hold for every closed surface.
:::

::: solution exr:mxw-closed-plate
(a) The wire carries $I$ into $S$, and no other charge crosses $S$. The current out of $S$ is $-I$. (b) By Gauss's law the flux of $\mathbf{E}$ out of $S$ is $Q/\varepsilon_0$, where $Q$ is the charge of the plate inside. So $\mathrm{d}\Phi_E/\mathrm{d}t = (\mathrm{d}Q/\mathrm{d}t)/\varepsilon_0 = I/\varepsilon_0$, and the displacement current out of $S$ is $\varepsilon_0\,\mathrm{d}\Phi_E/\mathrm{d}t = I$. It crosses $S$ in the gap, where the field is. (c) The total current out of $S$ is $-I + I = 0$. (d) For any closed surface, Gauss's law gives $\varepsilon_0\,\mathrm{d}\Phi_E/\mathrm{d}t = \mathrm{d}Q_\text{enc}/\mathrm{d}t$, and the conservation of charge gives $\mathrm{d}Q_\text{enc}/\mathrm{d}t = -I_\text{out}$. So $I_\text{out} + \varepsilon_0\,\mathrm{d}\Phi_E/\mathrm{d}t = 0$ for every closed surface. The total current, with the displacement current, never piles up anywhere. This is @eq:mxw-continuity in integral form.
:::

::: answer exr:mxw-crossover
(a) \qty{1.1e18}{Hz}; no. (b) About \qty{12}{MHz}. (c) At \qty{1}{MHz} the current of charges, at \qty{100}{MHz} the displacement current.
:::

::: solution exr:mxw-crossover
(a) $f = \qty{5.95e7}{S/m}/(2\pi \times \const[3]{epsilon_0}) = \qty{1.1e18}{Hz}$. This is the frequency of X rays. There the field changes many times between two collisions of an electron, and the conductivity is far from its value at low frequencies. The number says only that the displacement current in copper is negligible at every frequency that a wire carries. (b) $f = \qty{0.01}{S/m}/(2\pi \times 15 \times \const[3]{epsilon_0}) = \qty{1.2e7}{Hz}$, or \qty{12}{MHz}. (c) The ratio of the displacement current to the current of charges is $f/\qty{12}{MHz}$. At \qty{1}{MHz} it is 0.08, and the current of charges dominates. At \qty{100}{MHz} it is 8, and the displacement current dominates: there the ground acts more like a poor insulator than like a poor conductor.
:::

::: answer exr:mxw-fields
(a) $\mathbf{F}_1$: divergence 0, curl 0. $\mathbf{F}_2$: divergence 0, curl $(0, 0, 2)$. $\mathbf{F}_3$: divergence 2, curl 0. (b) $\mathbf{F}_1$. (c) $\mathbf{F}_1$ with $\mathbf{J} = \mathbf{0}$, and $\mathbf{F}_2$ with $\mathbf{J} = \qty{1.6e6}{A/m^2}$ along $+z$.
:::

::: solution exr:mxw-fields
(a) By @eq:mxw-curl-cartesian, for a field $(F_x, F_y, 0)$ that depends only on $x$ and $y$, the curl is $(0, 0, \partial F_y/\partial x - \partial F_x/\partial y)$. $\mathbf{F}_1$: divergence $1 - 1 = 0$, curl $0 - 0 = 0$. $\mathbf{F}_2$: divergence $0 + 0 = 0$, curl $1 - (-1) = 2$. $\mathbf{F}_3$: divergence $1 + 1 = 2$, curl $0$. (b) An electrostatic field has zero curl, and with no charge also zero divergence. Only $\mathbf{F}_1$ has both. $\mathbf{F}_3$ is an electrostatic field in a region with the uniform charge $\rho = 2\varepsilon_0 \times \qty{1}{V/m^2}$, and $\mathbf{F}_2$ cannot be electrostatic. (c) A magnetic field has zero divergence, so $\mathbf{F}_3$ is out. A steady field has $\nabla\times\mathbf{B} = \mu_0\mathbf{J}$. $\mathbf{F}_1$ needs no current. $\mathbf{F}_2$ needs $\mathbf{J} = (\qty{2}{T/m})/\mu_0\,\hat{\mathbf{z}} = \qty{1.6e6}{A/m^2}\,\hat{\mathbf{z}}$, as inside a thick wire along $z$.
:::

::: answer exr:mxw-growing-b
(b) Clockwise. (c) $E = \qty{0.010}{V/m}$ and the emf has the size \qty{3.1}{mV}.
:::

::: solution exr:mxw-growing-b
(a) $\nabla\cdot\mathbf{E} = \partial(\beta y/2)/\partial x + \partial(-\beta x/2)/\partial y = 0$, and $\nabla\cdot\mathbf{B} = 0$ because $\mathbf{B}$ is the same everywhere. The $z$ component of $\nabla\times\mathbf{E}$ is $\partial E_y/\partial x - \partial E_x/\partial y = -\beta/2 - \beta/2 = -\beta$, and the other components are zero. This is $-\partial\mathbf{B}/\partial t$. Last, $\nabla\times\mathbf{B} = \mathbf{0}$, and $\mathbf{E}$ does not change in time, so the Ampère-Maxwell law holds with $\mathbf{J} = \mathbf{0}$. (b) At $(r, 0, 0)$ the field is $(0, -\beta r/2, 0)$, and at $(0, r, 0)$ it is $(\beta r/2, 0, 0)$. Its size is $\beta r/2$ and it is at right angles to the radius. Seen from above, it turns from $+x$ toward $-y$: clockwise, as Lenz's law says. (c) $E = \beta r/2 = \qty{0.40}{T/s} \times \qty{0.050}{m}/2 = \qty{0.010}{V/m}$. The emf is $E \cdot 2\pi r = \qty{3.1e-3}{V}$. By Faraday's law its size is $\mathrm{d}\Phi_B/\mathrm{d}t = \beta\pi r^2 = \qty{0.40}{T/s} \times \pi \times (\qty{0.050}{m})^2 = \qty{3.1e-3}{V}$, the same.
:::

::: answer exr:mxw-continuity-wire
(a) It falls at \qty{0.10}{C/s}. (b) $\nabla\cdot\mathbf{J} = \qty{1.0e7}{A/m^3}$ and $\partial\rho/\partial t = \qty{-1.0e7}{C/(m^3 s)}$. (c) No.
:::

::: solution exr:mxw-continuity-wire
<!-- phb:allow U008 a current density of 1.0e5 A/m^2, not the standard atmosphere -->
(a) \qty{2.0}{A} enters the piece and \qty{2.1}{A} leaves it. The charge inside falls at $\qty{2.1}{A} - \qty{2.0}{A} = \qty{0.10}{C/s}$. (b) The current density rises by $\qty{0.10}{A}/\qty{1.0e-6}{m^2} = \qty{1.0e5}{A/m^2}$ over \qty{0.010}{m}, so $\nabla\cdot\mathbf{J} = \qty{1.0e7}{A/m^3}$. By @eq:mxw-continuity, $\partial\rho/\partial t = -\nabla\cdot\mathbf{J} = \qty{-1.0e7}{C/(m^3 s)}$. (c) The piece becomes negative, and the field of its charge slows the current that leaves and speeds the current that enters. In a metal this evens out the current in a time near $\varepsilon_0/\sigma$, about $10^{-19}$ s for copper by this simple estimate. So in a real wire the current is the same all along the wire, except for changes faster than this time.
:::

::: answer exr:mxw-history
The displacement term is tiny in metal wires, and outside a capacitor it gives the same field as the wire. The first clear effect was the electromagnetic wave, made by Hertz in 1888.
:::

::: solution exr:mxw-history
The experiments of the time used steady or slowly changing currents in metal wires. In a wire the displacement current is about $10^{-17}$ of the current of charges at \qty{50}{Hz} (@est:mxw-copper), and at the slower changes of the time it was even smaller. In a capacitor the displacement current is as large as the current, but @eq:mxw-b-outside shows that outside the plates its field is the field of an unbroken wire. The only new field is inside the narrow gap, where it is a few nanotesla for ordinary currents (@ex:mxw-one-nanofarad). The term shows itself where fields change fast in empty space: in the electromagnetic waves that Hertz made and detected in 1888 (Chapter 13).
:::

::: answer exr:mxw-wire-end
(b) $\mu_0 I/(2\pi s)$, the field of a long wire, and zero. (c) \qty{6.8}{\mu T}, \qty{4.0}{\mu T} and \qty{1.2}{\mu T}.
:::

::: hint exr:mxw-wire-end
Use the circle of radius $s$ at the height $z$ and the flat disc inside it, with the normal along $+z$. By symmetry $B$ is the same all round the circle. The field of the ball is $Q/(4\pi\varepsilon_0 r^2)$, outward. Through the disc it gives the flux $(Q/2\varepsilon_0)(1 - \cos\alpha)$ times a sign, where $\alpha$ is the half angle of the cone from the ball to the circle, $\cos\alpha = |z|/\sqrt{z^2 + s^2}$. For $z > 0$ no wire crosses the disc and only the displacement current counts. For $z < 0$ the wire crosses the disc, and the flux through the disc points down.
:::
