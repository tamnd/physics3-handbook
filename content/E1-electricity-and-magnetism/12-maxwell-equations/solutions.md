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

::: answer chk:mxw-matter
1. $\rho_\mathrm{b} = -\nabla\cdot\mathbf{P} = -\partial P_x/\partial x = \qty{-2.0e-6}{C/m^3}$.
2. The fraction is $1 - 1/\kappa = 6/7$, or 86 percent.
3. No. They are counted inside $\mathbf{D}$ and $\mathbf{H}$, and their effect comes back through the ties of @eq:mxw-linear, in the values of $\kappa$ and $\mu_\mathrm{r}$.
:::

::: answer chk:mxw-wk
1. $\tau = \qty{0.020915}{s} \times 0.0074952 = \qty{1.568e-4}{s}$, and $E/\tau = 49.70 \times 10^6/\qty{1.568e-4}{s} = 3.170 \times 10^{11}$ mm/s, or \qty{3.170e8}{m/s}.
2. The kick of the needle measures the whole charge only if all of it passes before the needle has moved much. Then the needle starts its swing with an angular velocity set only by the charge, and how the current varied in the short discharge does not matter.
3. Yes. It tests whether the constant $1/\sqrt{\mu_0\varepsilon_0}$ of the forces between charges and currents is the speed of light, which is what the equations of Maxwell say.
:::

::: answer chk:mxw-c-lab
1. $\tfrac12\sqrt{6^2 + 2^2}$ percent $= 3.2$ percent.
2. $c_\text{lab}$ goes as $\varepsilon_0^{-1/2}$, so it is too small by the factor $1.10^{-1/2} = 0.953$: about 5 percent low, half of the error of $\varepsilon_0$.
3. The two errors come from separate labs, so they are independent. Each can have either sign, and they partly cancel as often as they add. The variance of a sum of independent errors is the sum of their variances.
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

::: answer exr:mxw-dielectric-ac
(a) \qty{72}{mA}. (b) \qty{72}{mA}: \qty{33}{mA} from the changing field and \qty{39}{mA} of polarization current. (c) \qty{0.45}{\mu F} and \qty{33}{mA}.
:::

::: solution exr:mxw-dielectric-ac
(a) $I = \omega C V = 2\pi \times \qty{50}{Hz} \times \qty{1.0e-6}{F} \times \qty{230}{V} = \qty{72}{mA}$ rms. (b) The flux of $\partial\mathbf{D}/\partial t$ through the film equals the current in the wires, \qty{72}{mA}. With $D = \kappa\varepsilon_0 E$, the part $\varepsilon_0\,\partial E/\partial t$ is the fraction $1/\kappa$ of it, \qty{33}{mA}, and the polarization current is the rest, $(1 - 1/\kappa) \times \qty{72}{mA} = \qty{39}{mA}$, as in @ex:mxw-dielectric-gap. (c) Without the film $C$ falls to $\qty{1.0}{\mu F}/2.2 = \qty{0.45}{\mu F}$, and the current to \qty{33}{mA}. The field between the foils at a given voltage is the same as before, so the vacuum part of the current is unchanged; only the polarization current is gone.
:::

::: answer exr:mxw-bound-slab
(a) $\rho_\mathrm{b} = -P_0/L$. (b) Zero on the face at $x = 0$ and $+P_0$ on the face at $x = L$. (c) $-P_0 A + P_0 A = 0$. (d) $\rho_\mathrm{b} = \qty{-1.5e-3}{C/m^3}$; \qty{-3.0e-10}{C} inside and \qty{+3.0e-10}{C} on the right face.
:::

::: solution exr:mxw-bound-slab
(a) By @eq:mxw-bound-density, $\rho_\mathrm{b} = -\nabla\cdot\mathbf{P} = -\mathrm{d}(P_0 x/L)/\mathrm{d}x = -P_0/L$, the same everywhere in the slab. (b) The bound charge per area on a face is $\mathbf{P}\cdot\hat{\mathbf{n}}$ with the outward normal (@eq:cap-bound). At $x = 0$, $\mathbf{P} = 0$, so the face has no bound charge. At $x = L$, $\hat{\mathbf{n}} = \hat{\mathbf{x}}$ and the charge per area is $P_0$. (c) The charge inside is $\rho_\mathrm{b} A L = -P_0 A$, and the charge on the right face is $P_0 A$. The sum is zero, as it must be for a slab that was neutral before it was polarized. (d) $\rho_\mathrm{b} = -\qty{3.0e-6}{C/m^2}/\qty{2.0e-3}{m} = \qty{-1.5e-3}{C/m^3}$. The charge inside is $-P_0 A = -\qty{3.0e-6}{C/m^2} \times \qty{1.0e-4}{m^2} = \qty{-3.0e-10}{C}$, and the right face carries \qty{+3.0e-10}{C}.
:::

::: answer exr:mxw-leaky-film
(a) $\tau = \qty{40}{min}$. (b) $\sigma = \qty{1.1e-14}{S/m}$. (c) No. (d) \qty{0.45}{V}.
:::

::: solution exr:mxw-leaky-film
(a) The voltage is proportional to the charge, so it falls as $e^{-t/\tau}$. It reaches $\qty{9.0}{V}/e = \qty{3.3}{V}$ at the dot, at \qty{40}{min}, so $\tau = \qty{40}{min} = \qty{2.4e3}{s}$. (b) By @eq:mxw-relaxation, $\sigma = \kappa\varepsilon_0/\tau = 3.0 \times \const[3]{epsilon_0}/\qty{2.4e3}{s} = \qty{1.1e-14}{S/m}$. (c) No. The area and the gap cancel in $\tau = \kappa\varepsilon_0/\sigma$: twice the area doubles both the capacitance and the leak current. (d) \qty{2.0}{h} is $3\tau$, so $V = \qty{9.0}{V} \times e^{-3} = \qty{0.45}{V}$.
:::

::: answer exr:mxw-linear-bound
(a) and (b) See the solution. (c) The bound charge is \qty{-0.55}{nC}, and $E = \qty{1.6e3}{V/m}$.
:::

::: solution exr:mxw-linear-bound
(a) From $\mathbf{D} = \varepsilon_0\mathbf{E} + \mathbf{P}$ and $\varepsilon_0\mathbf{E} = \mathbf{D}/\kappa$, $\mathbf{P} = \mathbf{D} - \mathbf{D}/\kappa = (1 - 1/\kappa)\,\mathbf{D}$. (b) In a uniform material $\kappa$ is the same everywhere, so $\rho_\mathrm{b} = -\nabla\cdot\mathbf{P} = -(1 - 1/\kappa)\,\nabla\cdot\mathbf{D} = -(1 - 1/\kappa)\,\rho_\mathrm{f}$ by @eq:mxw-matter-gauss. Where there is no free charge there is no bound charge inside; the bound charge sits on surfaces, where $\kappa$ jumps, and next to the free charge. (c) The oil next to the ball holds the bound charge $-(1 - 1/2.2) \times \qty{1.0}{nC} = \qty{-0.55}{nC}$, so the total charge inside a sphere round the ball is $q/\kappa$. Gauss's law for $\mathbf{D}$ gives $D = q/(4\pi r^2)$, so
$$ E = \frac{q}{4\pi\kappa\varepsilon_0 r^2} = \frac{\qty{1.0e-9}{C}}{4\pi \times 2.2 \times \const[3]{epsilon_0} \times (\qty{0.050}{m})^2} = \qty{1.6e3}{V/m} . $$
:::

::: answer exr:mxw-wk-run
(a) $\tau = \qty{1.589e-4}{s}$ and $E/\tau = \qty{3.125e8}{m/s}$, 4.2 percent above $c$. (b) The mean is $\qty{3.078e8}{m/s}$ with the standard error $\qty{0.041e8}{m/s}$, 1.9 standard errors above $c$. (c) No, unless a fault in run 2 is found that does not depend on its result.
:::

::: solution exr:mxw-wk-run
(a) $\tau = A\varphi = \qty{0.020915}{s} \times 0.0075962 = \qty{1.589e-4}{s}$. Then $E/\tau = 49.66 \times 10^6/\qty{1.589e-4}{s} = 3.125 \times 10^{11}$ mm/s $= \qty{3.125e8}{m/s}$, which is $(3.125 - 2.998)/2.998 = 4.2$ percent above $c$. (b) The other four values are 3.020, 3.170, 2.997 and 3.125, in units of $10^8$ m/s. Their mean is 3.078 and their standard deviation 0.083, so the standard error is $0.083/\sqrt4 = 0.041$. The mean is $(3.078 - 2.998)/0.041 = 1.9$ standard errors above $c$. (c) Not on the ground that it is far from $c$. A run may be left out only for a fault found in the run itself, such as a slip in the reading, and the rule must not depend on the answer we hope for. Without run 2 the mean still lies above $c$, so the shared error of @ex:mxw-wk-speed does not go away.
:::

::: answer exr:mxw-gaussian-units
<!-- phb:allow U008 the speed of light in cm/s, the unit of the Gaussian system, where \const prints m/s -->
(a) and (b) See the solution. (c) $2.998 \times 10^{10}$ cm/s, the speed of light; the mean of 1856 is $3.108 \times 10^{10}$ cm/s.
:::

::: solution exr:mxw-gaussian-units
(a) By @der:mxw-units-ratio the electrostatic number of \qty{1}{C} is $q_\mathrm{s} = q/\sqrt{4\pi\varepsilon_0} = 1/\sqrt{\qty{1.1127e-10}{F/m}} = 9.480 \times 10^4\ \mathrm{N^{1/2}\,m}$. With $\qty{1}{N} = 10^5$ dyn, $\mathrm{N^{1/2}} = 316.2\ \mathrm{dyn^{1/2}}$, and $\qty{1}{m} = 100$ cm, this is $9.480 \times 10^4 \times 316.2 \times 100 = 2.998 \times 10^9\ \mathrm{dyn^{1/2}\,cm}$. (b) The magnetic number is $q_\mathrm{m} = q\sqrt{\mu_0/(4\pi)} = \qty{1}{C} \times \sqrt{\qty{1.000e-7}{N/A^2}} = 3.162 \times 10^{-4}\ \mathrm{N^{1/2}\,s}$, which is $3.162 \times 10^{-4} \times 316.2 = 0.1000\ \mathrm{dyn^{1/2}\,s}$. (c) The ratio is $2.998 \times 10^9/0.1000 = 2.998 \times 10^{10}$ in $\mathrm{cm/s}$, the speed of light in the units of the system. The mean of 1856 is $3.108 \times 10^{10}$ cm/s.
:::

::: answer exr:mxw-lab-student
(a) $c_\text{lab} = \qty{2.93e8}{m/s}$. (b) 3.0 percent, so $c_\text{lab} = \qty{2.93(9)e8}{m/s}$. (c) 0.8 uncertainties below; it agrees.
:::

::: solution exr:mxw-lab-student
(a) $\mu_0\varepsilon_0 = \qty{1.27e-6}{T m/A} \times \qty{9.2e-12}{F/m} = \qty{1.168e-17}{s^2/m^2}$, so $c_\text{lab} = 1/\sqrt{\qty{1.168e-17}{s^2/m^2}} = \qty{2.93e8}{m/s}$. (b) $u_\varepsilon = 0.5/9.2 = 0.054$ and $u_\mu = 0.03/1.27 = 0.024$, so $\delta c/c = \tfrac12\sqrt{0.054^2 + 0.024^2} = 0.030$ and $\delta c = \qty{0.09e8}{m/s}$. (c) With the unrounded values, $(2.998 - 2.926)/0.087 = 0.8$. The exact value lies inside one uncertainty, so the result agrees with it.
:::

::: answer exr:mxw-eps0-from-mu0
(a) $\varepsilon_0 = \qty{8.8(4)e-12}{F/m}$. (b) 0.13 combined uncertainties. (c) See the solution.
:::

::: solution exr:mxw-eps0-from-mu0
(a) $\varepsilon_0 = 1/(\mu_0 c^2) = 1/(\qty{1.262e-6}{T m/A} \times (\const[4]{c})^2) = \qty{8.82e-12}{F/m}$. The value of $c$ is exact, so the relative uncertainty is that of $\mu_0$, 4.0 percent, or $\qty{0.35e-12}{F/m}$. (b) The foil gave $\qty{8.88e-12}{F/m}$ with $\qty{0.36e-12}{F/m}$. The difference is $\qty{0.06e-12}{F/m}$, and the combined uncertainty is $\sqrt{0.35^2 + 0.36^2} \times 10^{-12} = \qty{0.50e-12}{F/m}$, so they are 0.13 combined uncertainties apart. (c) The foil measured $\varepsilon_0$ from charges at rest, and the balance measured $\mu_0$ from currents. The value of (a) uses the speed of light as well. The equations of Maxwell say that $\mu_0\varepsilon_0 c^2 = 1$, so the agreement of the two numbers tests them, as @lab:mxw-speed-of-light does.
:::

::: answer exr:mxw-wk-galvanometer
(a) Larger, by about 3.7 percent. (b) and (c) See the hint.
:::

::: hint exr:mxw-wk-galvanometer
$\tau = A\varphi$, so every value of $E/\tau$ is proportional to $1/A$, and the same factor changes all five runs. The standard error comes from the differences between the runs, which a common factor does not change. Look for the other numbers that enter every run once: the share of the charge that the large ball takes, and the constant of the torsion balance.
:::
