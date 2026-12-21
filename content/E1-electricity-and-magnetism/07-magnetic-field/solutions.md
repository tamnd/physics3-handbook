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

::: answer chk:mag-torque
1. Up, out of the table, by the right-hand rule.
2. The moment points up and $\mathbf{B}$ points north, so the torque $\mathbf{m}\times\mathbf{B}$ points west. The loop turns about an east-west axis until its moment points north: its north edge goes down and its south edge goes up.
3. The torque $NIAB\sin\theta$ grows as $N$, so the coil of 20 turns feels twice the torque.
4. Without a commutator the torque changes sign each time the moment passes the direction of $\mathbf{B}$. The coil swings about this position and stops there. The commutator reverses the current at this position, so that the torque keeps one sign.
5. With a radial field the plane of the coil is along $\mathbf{B}$ at every angle, so the torque is $NIAB$ at every angle. The angle at which the spring stops the coil is then proportional to the current, and the scale is linear.
:::

::: answer chk:mag-hall
1. The magnetic force on the carriers reverses, so they gather on the other edge, and the Hall voltage changes sign.
2. The current is carried by positive charges, or behaves as if it were: holes, as in a p-type semiconductor or in aluminium in a strong field.
3. $V_\mathrm{H} = IB/(nqh)$ is large when $n$ and $h$ are small. A thin layer of a semiconductor has millions of times fewer carriers than copper, so its voltage is large enough to read. A thick piece of copper gives a few microvolts or less.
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

(d) $v = \qty{3.61e5}{m/s}$, $B = \qty{0.50}{T}$ and $\mathbf{v}\cdot\mathbf{B} = \qty{1.2e5}{T m/s}$, so $\cos\theta = 1.2/(\sqrt{13} \times 0.50) = 0.666$ and $\theta = 48^\circ$. Then $evB\sin\theta = \const[4]{e} \times \qty{3.61e5}{m/s} \times \qty{0.50}{T} \times 0.746 = \qty{2.2e-14}{N}$, the same.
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
(a) $\qty{3.0}{cm}$. (b) $\qty{7.1e-8}{s}$. (c) The pitches are $\qty{11}{cm}$ and $\qty{19}{cm}$, and the electrons are $\qty{7.8}{cm}$ apart.
:::

::: solution exr:mag-helix-pitch
$v_\perp = v\sin 60^\circ = \qty{2.60e6}{m/s}$ and $v_\parallel = v\cos 60^\circ = \qty{1.5e6}{m/s}$.

(a) $r = m_\mathrm{e}v_\perp/(eB) = \const[4]{m_e} \times \qty{2.60e6}{m/s}/(\const[4]{e} \times \qty{0.50e-3}{T}) = \qty{3.0}{cm}$.

(b) $T = 2\pi m_\mathrm{e}/(eB) = \qty{7.1e-8}{s}$.

(c) The period $T = 2\pi m_\mathrm{e}/(eB)$ does not depend on the speed or on the angle, so it is the same for both electrons. Seen along the field, each electron goes once round a circle through the start point in the time $T$, so after one turn both are back on the field line through the start. By @eq:mag-pitch, the first electron is then at $d_1 = v_\parallel T = \qty{1.5e6}{m/s} \times \qty{7.14e-8}{s} = \qty{11}{cm}$ from the start. The second has $v_\parallel = v\cos 30^\circ = \qty{2.60e6}{m/s}$, so $d_2 = \qty{2.60e6}{m/s} \times \qty{7.14e-8}{s} = \qty{19}{cm}$. The two electrons are $d_2 - d_1 = v(\cos 30^\circ - \cos 60^\circ)T = \qty{3.0e6}{m/s} \times 0.366 \times \qty{7.14e-8}{s} = \qty{7.8}{cm}$ apart, on the same field line. Electrons that leave a point at small angles to the field have nearly the same $v_\parallel$, so after one turn they meet again near one point of the field line. In this way a uniform field focuses a beam of electrons.
:::

::: answer exr:mag-carbon
(a) $\qty{1.0e5}{m/s}$. (b) $\qty{6.2}{cm}$ and $\qty{7.3}{cm}$. (c) $\qty{0.039}{mm}$ nearer the slit than carbon-12. The spectrometer measures $m/q$.
:::

::: solution exr:mag-carbon
(a) By @eq:mag-selector, $v = E/B = \qty{4.0e4}{V/m}/\qty{0.40}{T} = \qty{1.0e5}{m/s}$.

(b) Each ion lands at the distance $2r = 2mv/(eB)$ from the slit. For carbon-12, $m = 12.000 \times \const[4]{m_u} = \qty{1.993e-26}{kg}$, and
$$ 2r = \frac{2 \times \qty{1.993e-26}{kg} \times \qty{1.0e5}{m/s}}{\const[4]{e} \times \qty{0.40}{T}} = \qty{6.22}{cm} . $$
For carbon-14 the distance is larger by $14.003/12.000$: $\qty{7.26}{cm}$.

(c) The selector passes the speed $E/B$ for any charge. In the field, the ion of magnesium has $2r = 2mv/(2eB) = 2(m/2)v/(eB)$. So it lands where an ion of the mass $23.985/2 = \qty{11.9925}{u}$ with the charge $e$ would land. This is $\qty{0.0075}{u}$ less than carbon-12, so it lands nearer the slit by $2 \times 0.0075 \times \const[4]{m_u} \times \qty{1.0e5}{m/s}/(\const[4]{e} \times \qty{0.40}{T}) = \qty{0.039}{mm}$. The spectrometer measures the ratio $m/q$, not the mass. To tell these two ions apart, it must resolve a difference of 6 parts in $10^4$.
:::

::: answer exr:mag-medical-cyclotron
(a) $\qty{29}{MHz}$. (b) $\qty{0.32}{m}$. (c) About 225 turns. (d) About two periods. Lower the frequency as the protons speed up, or make the field grow with the radius.
:::

::: solution exr:mag-medical-cyclotron
(a) $f = eB/(2\pi m_\mathrm{p}) = \const[4]{e} \times \qty{1.9}{T}/(2\pi \times \const[4]{m_p}) = \qty{29}{MHz}$.

(b) $K = \qty{18}{MeV} = \qty{2.88e-12}{J}$, so $v = \sqrt{2K/m_\mathrm{p}} = \qty{5.87e7}{m/s}$ and $R = m_\mathrm{p}v/(eB) = \qty{0.32}{m}$. The magnet only needs a diameter of about $\qty{0.7}{m}$, so the machine fits in a room of a hospital.

(c) Each turn gives $2 \times \qty{40}{keV} = \qty{80}{keV}$, so $\qty{18}{MeV}/\qty{80}{keV} = 225$ turns.

(d) The energy grows by the same step in each turn, so in turn $n$ the period is longer by about $0.02 \times n/225$ of itself. The delays add up to $0.02 \times (1 + 2 + \dots + 225)/225 = 0.02 \times 113 = 2.3$ periods, so the proton falls behind by about two periods. A proton that first crosses at the peak of the voltage is a quarter period late after about 75 turns, where $0.02 \times n^2/(2 \times 225) = 1/4$. There the voltage is zero, and in later turns it slows the proton. A synchrocyclotron lowers the frequency of the voltage while each bunch of protons speeds up. An isochronous cyclotron, the usual medical type, makes the field a little stronger at larger radius, so that the period stays the same for all turns.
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

(c) The largest friction force is $\mu mg = 0.40 \times \qty{0.050}{kg} \times \const{g} = \qty{0.196}{N}$. This is less than $\qty{0.30}{N}$, so the rod moves, with $a = (\qty{0.30}{N} - \qty{0.196}{N})/\qty{0.050}{kg} = \qty{2.1}{m/s^2}$. As it speeds up, a voltage is induced in the rod that makes the current smaller. Chapter 10 explains this.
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

::: answer exr:mag-any-loop
(a) and (b) $\boldsymbol{\tau} = IA\,\hat{\mathbf{n}}\times\mathbf{B}$, the same as @eq:mag-torque. (c) The force is zero.
:::

::: hint exr:mag-any-loop
In (b), each strip has the moment $I\,\mathrm{d}A\,\hat{\mathbf{n}}$ with the same $\hat{\mathbf{n}}$, and the areas of the strips add to $A$. In (c), each rectangle feels no net force in a uniform field.
:::

::: solution exr:mag-any-loop
(a) Two neighbouring strips share one side. The current goes round both strips in the same sense, say anticlockwise. On the shared side, the strip on the left has its current going one way, and the strip on the right has it going the other way (@fig:mag-exr-any-loop). The two currents are equal and opposite, so on this side they add to zero, and so do the forces on them. What is left is the current on the outer sides, which make up the edge of the loop. So the strips together are the loop.

(b) Each strip is a rectangle of area $\mathrm{d}A$, with the moment $I\,\mathrm{d}A\,\hat{\mathbf{n}}$, so by @der:mag-loop-torque the torque on it is $\mathrm{d}\boldsymbol{\tau} = I\,\mathrm{d}A\,\hat{\mathbf{n}}\times\mathbf{B}$. All the strips have the same $\hat{\mathbf{n}}$, so
$$ \boldsymbol{\tau} = \sum I\,\mathrm{d}A\,\hat{\mathbf{n}}\times\mathbf{B} = I\Big(\sum \mathrm{d}A\Big)\hat{\mathbf{n}}\times\mathbf{B} = IA\,\hat{\mathbf{n}}\times\mathbf{B} . $$
The ends of the strips are not exactly straight, but as the strips become thinner the error goes to zero.

(c) Each rectangle is a closed loop in a uniform field, so the force on it is zero (@prop:mag-closed-loop), and the sum of zeros is zero.
:::

::: answer exr:mag-galvanometer
(a) $0.52$ rad, or $30^\circ$. (b) $\qty{1.5e-4}{A}$, or $\qty{150}{\mu A}$. (c) $54^\circ$.
:::

::: solution exr:mag-galvanometer
The area is $A = \qty{1.2e-2}{m} \times \qty{1.8e-2}{m} = \qty{2.16e-4}{m^2}$, so $NAB = 120 \times \qty{2.16e-4}{m^2} \times \qty{0.20}{T} = \qty{5.18e-3}{m^2 T}$.

(a) By @eq:mag-galvanometer, $\varphi = NABI/k_\mathrm{t} = \qty{5.18e-3}{m^2 T} \times \qty{5.0e-5}{A}/\qty{5.0e-7}{N m/rad} = 0.52$ rad $= 30^\circ$.

(b) $I = k_\mathrm{t}\varphi/(NAB) = \qty{5.0e-7}{N m/rad} \times (\pi/2)/\qty{5.18e-3}{m^2 T} = \qty{1.5e-4}{A}$.

(c) The coil stops where $NIAB\cos\varphi = k_\mathrm{t}\varphi$, so $\varphi/\cos\varphi = NIAB/k_\mathrm{t} = \pi/2$. By trial, $\varphi = 0.934$ rad $= 54^\circ$, not $90^\circ$. The torque of the field becomes smaller as the coil turns, so equal steps of the current give smaller and smaller steps of the angle, and the scale is crowded at its top end. The coil never reaches $90^\circ$, where the torque of the field is zero.
:::

::: answer exr:mag-bohr-magneton
(a) $\const[4]{mu_B}$, which is $\mathrm{A\,m^2}$. (b) $\qty{1.85e-23}{J}$, or $\qty{1.16e-4}{eV}$. (c) $k_\mathrm{B}T = \qty{0.026}{eV}$, about 220 times more.
:::

::: solution exr:mag-bohr-magneton
(a) $e\hbar/(2m_\mathrm{e}) = \const[4]{e} \times \const[4]{hbar}/(2 \times \const[4]{m_e}) = \const[4]{mu_B}$. The unit is $\mathrm{C\,J\,s/kg}$. With $\qty{1}{T} = \qty{1}{N/(A m)}$, $\qty{1}{J/T} = \qty{1}{A m^2}$, the unit of a magnetic moment.

(b) By @eq:mag-dipole-energy the energy goes from $-\mu_\mathrm{B}B$ to $+\mu_\mathrm{B}B$, so the work is $2\mu_\mathrm{B}B = \qty{1.85e-23}{J}$. Divided by $\const[4]{e}$, this is $\qty{1.16e-4}{eV}$.

(c) $k_\mathrm{B}T = \const[4]{k_B} \times \qty{300}{K} = \qty{4.14e-21}{J} = \qty{0.0259}{eV}$, about 220 times more than the energy of (b). The collisions of the atoms turn their moments much more than the field does. A field of $\qty{1}{T}$ lines up only a small fraction of the moments at room temperature, so the magnetism of most materials is weak. Chapter 9 returns to this.
:::

::: answer exr:mag-spinning-ring
(a) $I = Q\omega/(2\pi)$, so $m = I\pi R^2 = Q\omega R^2/2$. (b) $m/L = Q/(2M)$. (c) The same ratio as @eq:mag-orbit-moment, with $Q$ and $M$ for $e$ and $m_\mathrm{e}$.
:::

::: solution exr:mag-spinning-ring
(a) The ring turns once in the time $2\pi/\omega$, and all its charge $Q$ passes a fixed point in this time, so the current is $I = Q\omega/(2\pi)$. The ring encloses the area $\pi R^2$, so $m = I\pi R^2 = Q\omega R^2/2$.

(b) All the mass is at the distance $R$ from the axis, so the angular momentum is $L = MR^2\omega$, and $m/L = (Q\omega R^2/2)/(MR^2\omega) = Q/(2M)$.

(c) For the electron, $Q = e$ and $M = m_\mathrm{e}$, which gives $e/(2m_\mathrm{e})$, the ratio of @eq:mag-orbit-moment. Both $m$ and $L$ grow as $R^2\omega$, so the radius and the speed cancel. The same ratio holds for any body whose charge and mass are spread in the same way, such as a spinning ball with its charge spread through it like its mass.
:::

::: answer exr:mag-compass-period
(a) $T = 2\pi\sqrt{J/(mH)}$. (b) $\qty{0.82}{s}$. (c) $\qty{1.15}{s}$. (d) $H_1/H_2 = T_2^2/T_1^2$.
:::

::: hint exr:mag-compass-period
In (a), use @eq:mag-torque with $\sin\theta \approx \theta$, and the equation of rotation $J\,\mathrm{d}^2\theta/\mathrm{d}t^2 = \tau$, which has the same form as the equation of a mass on a spring. In (b), take the needle as a thin rod about its centre, $J = ML^2/12$.
:::

::: solution exr:mag-compass-period
(a) The moment of the needle points along the needle, at the angle $\theta$ from $\mathbf{H}$. By @eq:mag-torque the torque has the size $mH\sin\theta$ and turns the needle back toward the north, so $\tau = -mH\sin\theta \approx -mH\theta$ for a small angle. Then $J\,\mathrm{d}^2\theta/\mathrm{d}t^2 = -mH\theta$. This is the equation of simple harmonic motion with $\omega^2 = mH/J$, so the period is $T = 2\pi/\omega = 2\pi\sqrt{J/(mH)}$.

(b) $J = ML^2/12 = \qty{7.0e-5}{kg} \times (\qty{0.030}{m})^2/12 = \qty{5.25e-9}{kg m^2}$. Then $mH = \qty{8.0e-3}{A m^2} \times \qty{38.8e-6}{T} = \qty{3.10e-7}{N m}$, and $T = 2\pi\sqrt{\qty{5.25e-9}{kg m^2}/\qty{3.10e-7}{N m}} = \qty{0.82}{s}$.

(c) $T$ grows as $1/\sqrt{H}$, so in London $T = \qty{0.817}{s} \times \sqrt{38.8/19.6} = \qty{1.15}{s}$.

(d) With the same needle, $J$ and $m$ are the same at both places, so $T^2H = 4\pi^2J/m$ is the same, and $H_1/H_2 = T_2^2/T_1^2$. Gauss did this in the 1830s, and then found $m$ too, so that he gave $H$ in absolute units. The method needs only a clock, as long as the needle keeps its moment.
:::

::: answer exr:mag-car-motor
(a) About $\qty{4}{kN}$. (b) About $\qty{10}{m}$. (c) About $\qty{190}{kW}$.
:::

::: solution exr:mag-car-motor
(a) The torque is the force at the rim times the radius, so $F \approx \qty{300}{N m}/\qty{0.08}{m} = \qty{3750}{N} \approx \qty{4e3}{N}$, the weight of about 400 kilograms.

(b) The wires are at a right angle to the field, so the force on a length $\ell$ of wire is $I\ell B$, and the total length is $\ell \approx F/(IB) = \qty{3750}{N}/(\qty{300}{A} \times \qty{1}{T}) = \qty{12.5}{m}$, about $\qty{10}{m}$ to one figure. Real motors have this much copper in their slots, in many turns.

(c) $\omega = 2\pi \times 6000/(\qty{60}{s}) = \qty{628}{rad/s}$, and $P = \tau\omega = \qty{300}{N m} \times \qty{628}{rad/s} \approx \qty{1.9e5}{W}$, the power of a car of this size.
:::

::: answer exr:mag-hall-semiconductor
(a) p-type. (b) $\qty{2.1e21}{m^-3}$. (c) $\qty{15}{m/s}$. (d) About $4 \times 10^7$ times fewer carriers, with a drift speed about $2 \times 10^4$ times larger.
:::

::: solution exr:mag-hall-semiconductor
(a) Positive carriers, holes, make a p-type semiconductor.

(b) From @eq:mag-hall-voltage, with the thickness $h$, $n = IB/(ehV_\mathrm{H}) = \qty{5.0e-3}{A} \times \qty{0.40}{T}/(\const[4]{e} \times \qty{5.0e-4}{m} \times \qty{0.012}{V}) = \qty{2.1e21}{m^-3}$.

(c) In the steady state $E_\mathrm{H} = v_\mathrm{d}B$ with $E_\mathrm{H} = V_\mathrm{H}/w$, so $v_\mathrm{d} = V_\mathrm{H}/(wB) = \qty{0.012}{V}/(\qty{2.0e-3}{m} \times \qty{0.40}{T}) = \qty{15}{m/s}$.

(d) $\qty{8.5e28}{m^-3}/\qty{2.1e21}{m^-3} = 4 \times 10^7$. The drift speed of @ex:mag-hall-copper is $\qty{7.3e-4}{m/s}$, so the carriers here drift $2 \times 10^4$ times faster, with a much smaller current. Few carriers must move fast to carry a current.
:::

::: answer exr:mag-hall-data
(a) $\qty{-62.6}{mV/T}$. (b) Negative, $n = \qty{1.0e21}{m^-3}$. (c) See the solution.
:::

::: solution exr:mag-hall-data
(a) A least-squares fit of a line gives the slope $\qty{-62.6(2)}{mV/T}$ and the intercept $\qty{0.31(5)}{mV}$.

(b) The Hall voltage has the sign of the carriers, so they are negative: the germanium is n-type. By @eq:mag-hall-voltage the slope is $k = V_\mathrm{H}/B = I/(nqh)$, so $n = I/(|k|\,eh) = \qty{0.0100}{A}/(\qty{0.0626}{V/T} \times \const[4]{e} \times \qty{1.0e-3}{m}) = \qty{1.0e21}{m^-3}$.

(c) The current makes a voltage along the strip by Ohm's law. If one contact is a little ahead of the other along the strip, the voltmeter sees a small part of this voltage. It depends on the current and on the place of the contacts, not on $B$, so it shifts the whole line by the same amount. When the field is reversed, the Hall voltage changes sign but this part does not. Half the difference of the two readings is the Hall voltage, without this part.
:::

::: answer exr:mag-ss49e
(a) $\qty{15}{mT}$. (b) $\qty{0.35}{mT}$; no, the field of the Earth is less than one step. (c) About $\qty{120}{mT}$.
:::

::: solution exr:mag-ss49e
(a) $B = (\qty{2.71}{V} - \qty{2.50}{V})/(\qty{14}{mV/mT}) = \qty{210}{mV}/(\qty{14}{mV/mT}) = \qty{15}{mT}$.

(b) $\qty{4.9}{mV}/(\qty{14}{mV/mT}) = \qty{0.35}{mT}$. The field of the Earth is between $\qty{0.025}{mT}$ and $\qty{0.065}{mT}$, a small fraction of one step, so the Arduino cannot see it. A multimeter that reads $\qty{0.1}{mV}$ sees steps of $\qty{7}{\mu T}$, enough to see the field of the Earth but not to measure it well.

(c) $(\qty{4.2}{V} - \qty{2.50}{V})/(\qty{14}{mV/mT}) = \qty{120}{mT}$. A strong neodymium magnet gives more than this at its face, so the sensor reads its largest value there.
:::

::: answer exr:mag-circle-fit
(b) $P = 52.8$, $Q = -16.2$ and $C = 743$, in the units of microtesla; so $a = \qty{26.4}{\mu T}$, $b = \qty{-8.1}{\mu T}$ and $H = \qty{38.8}{\mu T}$.
:::

::: hint exr:mag-circle-fit
In (a), multiply out $(x - a)^2 + (y - b)^2 = H^2$. In (b), subtract the equations of the points in pairs to remove $C$. In (c), the unknowns enter the sum only to the first power inside the squares.
:::

::: solution exr:mag-circle-fit
(a) $(x - a)^2 + (y - b)^2 = H^2$ gives $x^2 + y^2 = 2ax + 2by + (H^2 - a^2 - b^2)$.

(b) In microtesla, the three points give
$$ 4316.65 = 65.2P - 8.1Q + C , \quad 699.25 = 7.0P + 25.5Q + C , \quad 1787.89 = 7.0P - 41.7Q + C . $$
The second minus the third gives $-1088.64 = 67.2Q$, so $Q = -16.2$. The first minus the second gives $3617.40 = 58.2P - 33.6Q = 58.2P + 544.32$, so $P = 52.80$. Then $C = 699.25 - 7.0 \times 52.80 + 25.5 \times 16.2 = 742.75$. So $a = P/2 = 26.4$, $b = Q/2 = -8.1$, and $H = \sqrt{C + a^2 + b^2} = \sqrt{742.75 + 696.96 + 65.61} = 38.8$.

(c) The quantity $x^2 + y^2 - Px - Qy - C$ is linear in the unknowns $P$, $Q$ and $C$, as $y - kx - c$ is linear in the slope $k$ and the intercept $c$ of a line. The sum of its squares is a quadratic function of the unknowns, and its least value is where the three derivatives are zero. This gives three linear equations, solved in one step, as for a straight line. A fit in the unknowns $a$, $b$ and $H$ directly is not linear, and it needs a guess and repeated steps.

(d) The extremes are the four points that the random scatter has pushed furthest out, so they make the circle too large. A fit uses all the points, and the scatter of each point goes in and out at random and cancels in the sum. With 600 points the fit of the lab gives $H$ within $\qty{0.05}{\mu T}$ of the true value, while the extremes give it $\qty{0.8}{\mu T}$ too large (@ex:mag-lab-analysis).
:::

::: answer exr:mag-igrf-dip
(b) The dipole gives $22.6^\circ$ at Hanoi, $69.5^\circ$ at London and $-8.6^\circ$ at Nairobi; the model gives $31.9^\circ$, $66.5^\circ$ and $-22.5^\circ$. (c) Nairobi, by $13.9^\circ$.
:::

::: solution exr:mag-igrf-dip
(a) $\tan\delta = Z/H = 2B_\mathrm{e}\sin\lambda_\mathrm{m}/(B_\mathrm{e}\cos\lambda_\mathrm{m}) = 2\tan\lambda_\mathrm{m}$.

(b) Hanoi: $\lambda_\mathrm{m} = 11.73^\circ$, so $\tan\delta = 2 \times 0.2076 = 0.415$ and $\delta = 22.6^\circ$, against $31.9^\circ$. London: $\lambda_\mathrm{m} = 53.16^\circ$, $\tan\delta = 2 \times 1.335 = 2.67$ and $\delta = 69.5^\circ$, against $66.5^\circ$. Nairobi: $\lambda_\mathrm{m} = -4.33^\circ$, $\tan\delta = 2 \times (-0.0757) = -0.151$ and $\delta = -8.6^\circ$, against $-22.5^\circ$.

(c) The differences for all 14 cities are in @fig:mag-igrf-dip. The largest is at Nairobi, $13.9^\circ$, and Sao Paulo and Cape Town differ by about $12^\circ$. The dipole gives the right sign and the rough size of the dip everywhere, so the field of the Earth is mostly a dipole. But differences of $10^\circ$ show that it has other parts too, of smaller scale, from the flow in the core. In the South Atlantic the field is also unusually weak: Sao Paulo has the smallest $B$ of the table, $\qty{22.8}{\mu T}$.
:::

::: answer exr:mag-declination
(a) $\qty{0.44}{km}$ east. (b) $21.86^\circ$ to the east of the needle. (c) The declination changes from year to year.
:::

::: solution exr:mag-declination
(a) She walks $\qty{2.0}{km}$ along a line $12.80^\circ$ east of the true north, so she ends $\qty{2.0}{km} \times \sin 12.80^\circ = \qty{0.44}{km}$ east of the true north line, and $\qty{2.0}{km} \times \cos 12.80^\circ = \qty{1.95}{km}$ north of her start.

(b) A negative declination means that the needle points $21.86^\circ$ to the west of the true north. The true north is then $21.86^\circ$ to the east of the needle.

(c) The field of the Earth changes slowly, because the flow in the core changes. The declination at a place changes by up to some tenths of a degree each year, so a map gives the declination for one year, often with its yearly change.
:::
