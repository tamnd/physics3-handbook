---
title: Solutions
---

## Check yourself

::: answer chk:mag-ready
1. $(2, 0, 0) \times (0, 3, 0) = (0, 0, 6)$ and $(0, 1, 0) \times (0, 0, 1) = (1, 0, 0)$. The length of the cross product is $2 \times 3 \times \sin 30^\circ = 3$.
2. $a = v^2/r = (\qty{3.0}{m/s})^2/\qty{0.50}{m} = \qty{18}{m/s^2}$, toward the centre. The net force is $ma = \qty{0.20}{kg} \times \qty{18}{m/s^2} = \qty{3.6}{N}$, also toward the centre.
3. $K = e \times \qty{1000}{V} = \qty{1000}{eV} = \qty{1.602e-16}{J}$. Then $v = \sqrt{2K/m_\mathrm{p}} = \sqrt{2 \times \qty{1.602e-16}{J}/\const[4]{m_p}} = \qty{4.38e5}{m/s}$.
4. $Q = It = \qty{2.0}{A} \times \qty{60}{s} = \qty{120}{C}$. That is $\qty{120}{C}/\const[4]{e} = \qty{7.5e20}{}$ electrons.
:::

::: answer chk:mag-field
1. North is $\hat{\mathbf{y}}$ and up is $\hat{\mathbf{z}}$, so the direction of the force on the proton is $\hat{\mathbf{y}}\times\hat{\mathbf{z}} = \hat{\mathbf{x}}$, east. The force on the electron points west.
2. Neither. The net force $q(\mathbf{E} + \mathbf{v}\times\mathbf{B})$ is zero. This can happen with $\mathbf{E} = 0$ and $\mathbf{B}$ along $\mathbf{v}$, or with crossed fields whose forces cancel, as in a velocity selector.
3. Its direction and its momentum. The speed and the kinetic energy do not change, because the magnetic force does no work.
4. $\qty{1}{N} = \qty{1}{kg m/s^2}$, so $\qty{1}{N/(A m)} = \qty{1}{kg m/(s^2 A m)} = \qty{1}{kg/(A s^2)}$.
:::

::: answer chk:mag-motion
1. By @eq:mag-radius, $r = mv/(eB)$, so the circle of the proton is larger by the ratio of the masses, $m_\mathrm{p}/m_\mathrm{e} = 1836$. By @eq:mag-period, the electron goes round in a time 1836 times shorter.
2. The radius and the period both become half as large.
3. Double $B$ too, because the selected speed is $v = E/B$.
4. The proton crosses the gap many times, and it gains $e\,\Delta V$ at each crossing. With $\Delta V = \qty{50}{kV}$, for example, $\qty{27}{MeV}$ needs 540 crossings, which is 270 turns.
:::

::: answer chk:mag-force-on-wire
1. North is $\hat{\mathbf{y}}$ and down is $-\hat{\mathbf{z}}$. The force is along $\hat{\mathbf{y}}\times(-\hat{\mathbf{z}}) = -\hat{\mathbf{x}}$, west.
2. $F = I\ell B\sin\theta = \qty{3.0}{A} \times \qty{0.20}{m} \times \qty{0.40}{T} \times \sin 30^\circ = \qty{0.12}{N}$.
3. By @eq:mag-curved-wire the force is the same as on the straight wire between the ends: $2IRB$, in the plane of the half circle, at a right angle to the line between the ends.
4. It cannot move off, because the net force on a closed loop in a uniform field is zero (@eq:mag-closed-loop). It can turn, because the forces on its sides can make a torque. The next section shows this.
:::

## Problems

::: answer exr:mag-directions
(a) To the left. (b) Toward the top of the page. (c) Zero. (d) To the left.
:::

::: solution exr:mag-directions
Take $\hat{\mathbf{x}}$ to the right, $\hat{\mathbf{y}}$ toward the top of the page and $\hat{\mathbf{z}}$ out of the page.

(a) $\mathbf{v}\times\mathbf{B}$ is along $\hat{\mathbf{y}}\times(-\hat{\mathbf{z}}) = -\hat{\mathbf{x}}$. The proton is positive, so the force points to the left.

(b) $\mathbf{v}\times\mathbf{B}$ is along $\hat{\mathbf{x}}\times\hat{\mathbf{z}} = -\hat{\mathbf{y}}$. The electron is negative, so the force points the other way, toward the top of the page.

(c) The velocity is along the field (the opposite sense), so $\sin\theta = 0$ and the force is zero.

(d) $\mathbf{v}\times\mathbf{B}$ is along $(-\hat{\mathbf{z}})\times\hat{\mathbf{y}} = \hat{\mathbf{x}}$. The electron is negative, so the force points along $-\hat{\mathbf{x}}$, to the left. Check this with the right hand: the fingers point into the page and bend up, and the thumb points to the right, so the force on a positive charge is to the right and on an electron to the left.
:::

::: answer exr:mag-force-vector
(a) $\mathbf{F} = (\qty{1.44e-14}{N}, \qty{-9.6e-15}{N}, \qty{1.28e-14}{N})$. (b) $\qty{2.2e-14}{N}$. (d) $48^\circ$.
:::

::: solution exr:mag-force-vector
(a) In units of $\qty{1e5}{m/s}$ and $\qty{1}{T}$, $\mathbf{v} = (2.0, 3.0, 0)$ and $\mathbf{B} = (0, 0.40, 0.30)$. Then
$$ \mathbf{v}\times\mathbf{B} = (3.0 \times 0.30 - 0,\ 0 - 2.0 \times 0.30,\ 2.0 \times 0.40 - 0) = (0.90, -0.60, 0.80) , $$
in units of $\qty{1e5}{T m/s}$. Multiply by $e = \const[4]{e}$: $\mathbf{F} = (\qty{1.44e-14}{N}, \qty{-9.6e-15}{N}, \qty{1.28e-14}{N})$.

(b) $|\mathbf{v}\times\mathbf{B}| = \sqrt{0.81 + 0.36 + 0.64} \times \qty{1e5}{T m/s} = \qty{1.35e5}{T m/s}$, so $F = \qty{2.2e-14}{N}$.

(c) $\mathbf{v}\cdot(\mathbf{v}\times\mathbf{B}) = 2.0 \times 0.90 + 3.0 \times (-0.60) + 0 = 0$ and $\mathbf{B}\cdot(\mathbf{v}\times\mathbf{B}) = 0 - 0.40 \times 0.60 + 0.30 \times 0.80 = 0$.

(d) $v = \qty{3.61e5}{m/s}$, $B = \qty{0.50}{T}$ and $\mathbf{v}\cdot\mathbf{B} = \qty{1.2e5}{T m/s}$, so $\cos\theta = 1.2/(3.61 \times 0.50) = 0.666$ and $\theta = 48^\circ$. Then $evB\sin\theta = \const[4]{e} \times \qty{3.61e5}{m/s} \times \qty{0.50}{T} \times 0.746 = \qty{2.2e-14}{N}$, the same.
:::

::: answer exr:mag-crt
(a) $\qty{9.4e7}{m/s}$. (b) $\qty{18}{m}$. (c) About $\qty{2.5}{mm}$.
:::

::: solution exr:mag-crt
(a) $K = e \times \qty{25}{kV} = \qty{4.0e-15}{J}$, and $v = \sqrt{2K/m_\mathrm{e}} = \qty{9.4e7}{m/s}$. This is 0.31 times the speed of light, so the formula of Newton is only a fair estimate. The theory of relativity gives a radius about 1 % larger in (b), which does not change the conclusion.

(b) $r = m_\mathrm{e}v/(eB) = \const[4]{m_e} \times \qty{9.38e7}{m/s}/(\const[4]{e} \times \qty{30e-6}{T}) = \qty{18}{m}$.

(c) $y \approx L^2/(2r) = (\qty{0.30}{m})^2/(2 \times \qty{17.8}{m}) = \qty{2.5}{mm}$.

(d) A few millimetres is a visible shift of the picture. The field of the Earth has a different direction relative to the tube when the set faces another way, so the shift changes. Iron guides the field round the inside of the shield and makes the field in the tube much smaller.
:::

::: answer exr:mag-fine-beam
(b) $\qty{1.74e11}{C/kg}$. (c) About 1.3 % low. The radius or the field is the likely cause.
:::

::: solution exr:mag-fine-beam
(a) Energy gives $\tfrac12 m_\mathrm{e}v^2 = eV$, so $v^2 = 2eV/m_\mathrm{e}$. The circle gives $r = m_\mathrm{e}v/(eB)$, so $v = eBr/m_\mathrm{e}$ and $v^2 = e^2B^2r^2/m_\mathrm{e}^2$. Equate the two and divide by $e/m_\mathrm{e}$: $e/m_\mathrm{e} = 2V/(B^2r^2)$.

(b) $r = \qty{0.060}{m}$, so $e/m_\mathrm{e} = 2 \times \qty{200}{V}/((\qty{0.80e-3}{T})^2 \times (\qty{0.060}{m})^2) = \qty{1.74e11}{C/kg}$.

(c) The value of the constants is $e/m_\mathrm{e} = \qty{1.759e11}{C/kg}$, so the result is 1.3 % low. $B$ and $r$ enter as squares, so an error of 0.7 % in either gives the whole difference. The diameter of a glowing circle, read against a scale outside the glass, is hard to measure to better than a millimetre, which is 0.8 %. The field of the coils is not exactly uniform either.
:::

::: answer exr:mag-alpha-proton
(a) $f_\alpha/f_\mathrm{p} = 1/2$. (b) The radii are equal. (c) $r_\alpha/r_\mathrm{p} = 2$.
:::

::: solution exr:mag-alpha-proton
(a) By @eq:mag-cyclotron, $f = qB/(2\pi m)$ is proportional to $q/m$. The ratio is $(2e/4m_\mathrm{p})/(e/m_\mathrm{p}) = 1/2$.

(b) $p = mv = \sqrt{2mK}$, so $r = \sqrt{2mK}/(qB)$. The ratio is $\sqrt{4}/2 = 1$.

(c) $r = mv/(qB)$ is proportional to $m/q$. The ratio is $4/2 = 2$.
:::

::: answer exr:mag-helix-pitch
(a) $\qty{3.0}{cm}$. (b) $\qty{7.1e-8}{s}$. (c) $\qty{11}{cm}$.
:::

::: solution exr:mag-helix-pitch
$v_\perp = v\sin 60^\circ = \qty{2.60e6}{m/s}$ and $v_\parallel = v\cos 60^\circ = \qty{1.5e6}{m/s}$.

(a) $r = m_\mathrm{e}v_\perp/(eB) = \const[4]{m_e} \times \qty{2.60e6}{m/s}/(\const[4]{e} \times \qty{0.50e-3}{T}) = \qty{3.0}{cm}$.

(b) $T = 2\pi m_\mathrm{e}/(eB) = \qty{7.1e-8}{s}$.

(c) By @eq:mag-pitch, $d = v_\parallel T = \qty{1.5e6}{m/s} \times \qty{7.14e-8}{s} = \qty{11}{cm}$.
:::

::: answer exr:mag-carbon
<!-- phb:allow U008 a speed of 1.0e5 m/s, not the standard atmosphere -->
(a) $\qty{1.0e5}{m/s}$. (b) $\qty{6.2}{cm}$ and $\qty{7.3}{cm}$. (c) $\qty{1.0}{cm}$.
:::

::: solution exr:mag-carbon
<!-- phb:allow U008 a speed of 1.0e5 m/s, not the standard atmosphere -->
(a) By @eq:mag-selector, $v = E/B = \qty{4.0e4}{V/m}/\qty{0.40}{T} = \qty{1.0e5}{m/s}$.

(b) Each ion lands at the distance $2r = 2mv/(eB)$ from the slit. For carbon-12, $m = 12.000 \times \const[4]{m_u} = \qty{1.993e-26}{kg}$, and
<!-- phb:allow U008 a speed of 1.0e5 m/s, not the standard atmosphere -->
$$ 2r = \frac{2 \times \qty{1.993e-26}{kg} \times \qty{1.0e5}{m/s}}{\const[4]{e} \times \qty{0.40}{T}} = \qty{6.22}{cm} . $$
For carbon-14 the distance is larger by $14.003/12.000$: $\qty{7.26}{cm}$.

(c) $\qty{7.26}{cm} - \qty{6.22}{cm} = \qty{1.04}{cm}$.
:::

::: answer exr:mag-medical-cyclotron
(a) $\qty{29}{MHz}$. (b) $\qty{0.32}{m}$. (c) About 225 turns. (d) Lower the frequency as the protons speed up, or make the field grow with the radius.
:::

::: solution exr:mag-medical-cyclotron
(a) $f = eB/(2\pi m_\mathrm{p}) = \const[4]{e} \times \qty{1.9}{T}/(2\pi \times \const[4]{m_p}) = \qty{29}{MHz}$.

(b) $K = \qty{18}{MeV} = \qty{2.88e-12}{J}$, so $v = \sqrt{2K/m_\mathrm{p}} = \qty{5.87e7}{m/s}$ and $R = m_\mathrm{p}v/(eB) = \qty{0.32}{m}$. The magnet only needs a diameter of about $\qty{0.7}{m}$, so the machine fits in a room of a hospital.

(c) Each turn gives $2 \times \qty{40}{keV} = \qty{80}{keV}$, so $\qty{18}{MeV}/\qty{80}{keV} = 225$ turns.

(d) As the period grows, the protons come to the gap later and later, and after some turns they meet a voltage that slows them. A synchrocyclotron lowers the frequency of the voltage while each bunch of protons speeds up. An isochronous cyclotron, the usual medical type, makes the field a little stronger at larger radius, so that the period stays the same for all turns.
:::

::: answer exr:mag-boris
(a) The speed stays 1 to about $10^{-14}$. The radius is $1.031$ for $\Delta t = 0.5$ and $1.00001$ for $\Delta t = 0.01$. (c) The mean drift speed is $E/B = 1$ and the height of the arches is $2mE/(qB^2) = 2$. (d) The drift has the same direction for both signs.
:::

::: hint exr:mag-boris
Write one function that makes one step and returns the new position and velocity. In (a), take the centre of the circle as the mean of many positions over whole turns, and measure the distance of each position from it. In (c), divide the distance along $x$ by the time.
:::

::: solution exr:mag-boris
The program `examples/E1/boris` does all four parts. Its step is the listing below; the vectors have the methods `Add`, `Scale`, `Cross` and `Norm`.

```go file=examples/E1/boris/boris.go region=step
vm := v.Add(e.Scale(qm * dt / 2)) // the first half of the electric kick
t := b.Scale(qm * dt / 2)
s := t.Scale(2 / (1 + t.Norm()*t.Norm()))
vp := vm.Add(vm.Cross(t))
v = vm.Add(vp.Cross(s))         // the turn about b, which keeps the speed
v = v.Add(e.Scale(qm * dt / 2)) // the second half of the electric kick
return x.Add(v.Scale(dt)), v
```

(a) The function `Circle` follows the charge for 1000 whole turns. The speed differs from 1 by less than $10^{-13}$, for each step. The turn of the Boris step does not change the length of the velocity, whatever the step, so the speed changes only by the rounding of the computer. The points lie on a circle, but its radius is $\sqrt{1 + (\Delta t/2)^2}$: $1.031$ for $\Delta t = 0.5$ and $1.00001$ for $\Delta t = 0.01$. The error falls as the square of the step. The method of Euler, by contrast, makes the speed grow at each step, and the charge spirals out.

(b) The path is a row of arches, the cycloid of @fig:mag-crossed-fields. The charge comes to rest at the bottom of each arch.

(c) The function `Drift` gives the mean speed $1.000$ along $x$, which is $E/B$, and the height $2.000$, which is $2mE/(qB^2)$.

(d) With $q/m = -1$ the arches hang below the axis, but the drift is again along $+x$, with the same speed. The drift velocity $\mathbf{E}\times\mathbf{B}/B^2$ does not depend on the charge.
:::

::: answer exr:mag-rails
(a) $\qty{0.30}{N}$, along the rails away from the battery. (b) $\qty{6.0}{m/s^2}$. (c) Yes, with $a = \qty{2.1}{m/s^2}$.
:::

::: solution exr:mag-rails
(a) The current in the rod points toward the bottom of the page, $-\hat{\mathbf{y}}$, and the field into the page, $-\hat{\mathbf{z}}$. The force is along $(-\hat{\mathbf{y}})\times(-\hat{\mathbf{z}}) = \hat{\mathbf{x}}$, to the right, away from the battery. Its size is $I\ell B = \qty{5.0}{A} \times \qty{0.20}{m} \times \qty{0.30}{T} = \qty{0.30}{N}$.

(b) $a = F/m = \qty{0.30}{N}/\qty{0.050}{kg} = \qty{6.0}{m/s^2}$.

(c) The largest friction force is $\mu mg = 0.40 \times \qty{0.050}{kg} \times \const{g} = \qty{0.20}{N}$. This is less than $\qty{0.30}{N}$, so the rod moves, with $a = (\qty{0.30}{N} - \qty{0.196}{N})/\qty{0.050}{kg} = \qty{2.1}{m/s^2}$. As it speeds up, a voltage is induced in the rod that makes the current smaller. Chapter 9 explains this.
:::

::: answer exr:mag-float-wire
(a) $\qty{0.069}{N}$. (b) $\qty{1.4e3}{A}$. (c) No.
:::

::: solution exr:mag-float-wire
(a) The cross-section is $\pi(\qty{0.50e-3}{m})^2 = \qty{7.85e-7}{m^2}$, so one metre has the mass $\qty{8960}{kg/m^3} \times \qty{7.85e-7}{m^2} \times \qty{1}{m} = \qty{7.0e-3}{kg}$ and the weight $F_\mathrm{g} = \qty{0.069}{N}$.

(b) $I = F_\mathrm{g}/(\ell B) = \qty{0.069}{N}/(\qty{1}{m} \times \qty{50e-6}{T}) = \qty{1.4e3}{A}$.

(c) No. This current is about a hundred times more than the wire can carry; the wire would melt in a fraction of a second. The field of the Earth is too weak for this. With the field of a strong permanent magnet, about $\qty{0.5}{T}$, the current would be only $\qty{0.14}{A}$.
:::

::: answer exr:mag-half-circle
(a) $\mathrm{d}\mathbf{F} = IRB(\cos\phi, \sin\phi, 0)\,\mathrm{d}\phi$. (b) $\mathbf{F} = 2IRB\,\hat{\mathbf{y}}$. (d) $-2IRB\,\hat{\mathbf{y}}$ on the straight wire, and zero on the loop.
:::

::: hint exr:mag-half-circle
The point at the angle $\phi$ is $R(\cos\phi, \sin\phi, 0)$. Differentiate it with respect to $\phi$ to get $\mathrm{d}\boldsymbol{\ell}$, and use $\hat{\mathbf{x}}\times\hat{\mathbf{z}} = -\hat{\mathbf{y}}$ and $\hat{\mathbf{y}}\times\hat{\mathbf{z}} = \hat{\mathbf{x}}$.
:::

::: solution exr:mag-half-circle
(a) The point at the angle $\phi$ is $R(\cos\phi, \sin\phi, 0)$. As $\phi$ grows, the current moves along $\mathrm{d}\boldsymbol{\ell} = R(-\sin\phi, \cos\phi, 0)\,\mathrm{d}\phi$. Then
$$ \mathrm{d}\boldsymbol{\ell}\times\hat{\mathbf{z}} = R(\cos\phi, \sin\phi, 0)\,\mathrm{d}\phi , \qquad \mathrm{d}\mathbf{F} = IRB(\cos\phi, \sin\phi, 0)\,\mathrm{d}\phi . $$
Each piece of force points straight out from the centre.

(b) $\int_0^\pi \cos\phi\,\mathrm{d}\phi = 0$ and $\int_0^\pi \sin\phi\,\mathrm{d}\phi = 2$, so $\mathbf{F} = 2IRB\,\hat{\mathbf{y}}$. The $x$ parts of the forces on the two halves of the arc cancel.

(c) The straight wire from $(R, 0)$ to $(-R, 0)$ is $\boldsymbol{\ell}_{ab} = (-2R, 0, 0)$, and @eq:mag-curved-wire gives $I\boldsymbol{\ell}_{ab}\times\mathbf{B} = I(-2R)B\,\hat{\mathbf{x}}\times\hat{\mathbf{z}} = 2IRB\,\hat{\mathbf{y}}$, the same.

(d) The straight wire carries the current along $+\hat{\mathbf{x}}$, so the force on it is $I(2R)B\,\hat{\mathbf{x}}\times\hat{\mathbf{z}} = -2IRB\,\hat{\mathbf{y}}$. The net force on the loop is zero, as @eq:mag-closed-loop says.
:::

::: answer exr:mag-voice-coil
(a) $\qty{2.1}{m}$. (b) 18 turns. (c) For example, the mass of the coil.
:::

::: solution exr:mag-voice-coil
(a) The wire is everywhere at a right angle to the radial field, so $F = I\ell B$ and $\ell = F/(IB) = \qty{5.0}{N}/(\qty{2.0}{A} \times \qty{1.2}{T}) = \qty{2.1}{m}$.

(b) One turn has the length $2\pi \times \qty{0.019}{m} = \qty{0.119}{m}$, so $N = \qty{2.08}{m}/\qty{0.119}{m} = 17.5$. Take 18 turns.

(c) More turns make the coil heavier, so a part of the larger force only moves the larger mass, and the cone responds more slowly to high notes. The longer wire also has a larger resistance, so it turns more power into heat, and a larger inductance, which makes the current smaller at high frequencies. A coil with more turns is also taller, and its upper and lower turns leave the gap where the field is strong.
:::
