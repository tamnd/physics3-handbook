---
title: Solutions
---

## Check yourself

::: answer chk:emr-ready
1. By @eq:gau-line, $E = 2k\lambda/r = 2 \times 8.988 \times 10^9 \times 2.0 \times 10^{-9}/0.050 = \qty{719}{V/m}$.
2. By @eq:bsv-wire, $B = \mu_0 I/(2\pi r) = 2 \times 10^{-7} \times 5.0/0.020 = \qty{5.0e-5}{T}$. The force is $evB = 1.602 \times 10^{-19} \times 2.0 \times 10^5 \times 5.0 \times 10^{-5} = \qty{1.60e-18}{N}$.
3. At $0.6c$, $\gamma = 1.25$, so the beads are $1.0/1.25 = \qty{0.80}{mm}$ apart, and each metre holds 1250 of them instead of 1000.
4. By @eq:lrt-add-inverse, $(0.8 - 0.6)/(1 - 0.8 \times 0.6) = 0.2/0.52 = 0.385$, so $0.385c$ along $x$.
:::

::: answer chk:emr-wire
1. With $-u$ in place of $u$, @eq:emr-wire-charge gives $\lambda' = +uI/c^2 = \qty{+1.11e-11}{C/m}$. The wire is positive, and the force of \qty{3.20e-18}{N} pushes the proton away from the wire. In the frame of the wire the magnetic force on a charge that moves against the current also points away.
2. Walking with the electrons means $u = -v$, so $\lambda' = \gamma_v (v^2/c^2)\lambda = \gamma_v\beta_v^2\lambda$, which is positive. Directly: the ions move at $v$ in your frame and hold $\gamma_v\lambda$; the electrons are at rest and hold $-\lambda/\gamma_v$. The sum is $\lambda(\gamma_v - 1/\gamma_v) = \gamma_v\lambda(1 - 1/\gamma_v^2) = \gamma_v\beta_v^2\lambda$. The wire is positive, so the charge in your hand is pushed away from it.
3. By $5.6 \times 10^{-8}$. A force of \qty{3.2e-18}{N} cannot be measured to one part in $10^7$, so no measurement could tell $F$ from $F'$ here.
:::

::: answer chk:emr-moving-charge
1. At $0.6c$, $\gamma = 1.25$. Straight ahead the field is $1/\gamma^2 = 0.64$ times the field at rest, and to the side $\gamma = 1.25$ times.
2. For $\gamma = 2$, $\beta = \sqrt{3}/2$, or $0.866c$. The field along the motion is then $1/\gamma^2 = 1/4$ of the field at rest.
3. Larger: each charge is to the side of the other, where the field is $\gamma$ times that of rest. Each charge also moves through the magnetic field of the other (@sec:emr-transform), and that force pulls them together. @exr:emr-beam-pair shows that the net push is smaller than in their own frame.
:::

::: answer chk:emr-transform
1. At $0.6c$, $\gamma = 1.25$. By @eq:emr-transform-e, $E'_y = -\gamma vB_z = -1.25 \times 0.6 \times 2.998 \times 10^8 \times 1.0 = \qty{-2.25e8}{V/m}$, along $-y$. By @eq:emr-transform-b, $B'_z = \gamma B_z = \qty{1.25}{T}$. The other parts are zero.
2. By @eq:emr-transform-b, $B'_z = -\gamma vE_y/c^2 = -100 \times 1.0 \times 10^6/8.988 \times 10^{16} = \qty{-1.1e-9}{T}$, along $-z$; here $\gamma = 1$.
3. No. By @eq:emr-transform-e, $E'_y = \gamma E_y$, larger than $E_y$ for every speed. @sec:emr-invariants shows that no frame at all can remove it.
:::

::: answer chk:emr-invariants
1. Here $E/c = 3.0 \times 10^8/2.998 \times 10^8 = \qty{1.0}{T}$, less than $B$, so such a frame exists. By @eq:emr-drift-frame it moves at $E/B = \qty{1.5e8}{m/s}$, or $0.50c$, along $\mathbf{E} \times \mathbf{B}$, which is $+x$. Its field is $B/\gamma = 2.0 \times \sqrt{1 - 0.50^2} = \qty{1.73}{T}$.
2. No. The product $\mathbf{E}\cdot\mathbf{B} = EB\cos 30°$ is not zero, and it is the same in every frame. Fields at right angles would give zero.
3. By the factor $1/D = \sqrt{1.6/0.4} = 2$: the field is half as large.
:::

::: answer chk:emr-coil-lab
1. By @eq:far-pulse the area of a lobe is $N$ times the change of the flux through a turn, from its value with the magnet far away to its value with the magnet at the middle. It depends on where the magnet starts and stops, not on the time it takes.
2. At \qty{2}{m/s} the peak would be about \qty{2.8}{V}, more than the \qty{2.5}{V} between the rest level and either end of the range, so the readings would stop at 0 and at 1023. The peaks would also be only about \qty{6}{ms} apart, so few readings would fall near each peak.
3. In the frame of the magnet, the magnetic force $q\mathbf{v} \times \mathbf{B}$ on the charges, which move with the coil. In the frame of the coil, the electric field of the moving magnet, $\mathbf{E}' = \mathbf{v} \times \mathbf{B}$ by @eq:emr-transform-slow, with $\mathbf{v}$ the velocity of the coil relative to the magnet.
:::

## Exercises

::: answer exr:emr-electron-wire
(a) \qty{2.56e-17}{N}, away from the wire. (b) \qty{-4.45e-11}{C/m}, \qty{160}{V/m} toward the wire, the same force. (c) By $2.2 \times 10^{-5}$ of the force.
:::

::: solution exr:emr-electron-wire
(a) By @eq:bsv-wire, $B = 2 \times 10^{-7} \times 2.0/0.0050 = \qty{8.0e-5}{T}$. The force has the size $euB = 1.602 \times 10^{-19} \times 2.0 \times 10^6 \times 8.0 \times 10^{-5} = \qty{2.56e-17}{N}$. A positive charge that moves with the current is pulled toward the wire, so the electron is pushed away. (b) By @eq:emr-wire-charge, with $\gamma_u = 1$ to the digits needed, $\lambda' = -uI/c^2 = -2.0 \times 10^6 \times 2.0/8.988 \times 10^{16} = \qty{-4.45e-11}{C/m}$. By @eq:emr-wire-field the field points toward the wire, with the size $uB = 2.0 \times 10^6 \times 8.0 \times 10^{-5} = \qty{160}{V/m}$. On the electron the force $-eE'$ points away from the wire, with the size $1.602 \times 10^{-19} \times 160 = \qty{2.56e-17}{N}$. (c) By @eq:emr-force-transverse they differ by the factor $\gamma_u$, and $\gamma_u - 1 = \beta_u^2/2 = (2.0 \times 10^6/2.998 \times 10^8)^2/2 = 2.2 \times 10^{-5}$.
:::

::: answer exr:emr-rest-charge
(a) $\lambda' = -\gamma_u uI/c^2$, and the force $\gamma_u quB$ toward the wire. (b) $B' = \gamma_u B$, and the force $\gamma_u quB$ away from the wire. (c) The sum is zero.
:::

::: solution exr:emr-rest-charge
Let the wire lie along $x$ with the current along $+x$, and let $q$ be on the $+y$ side, where $B_z = B = \mu_0 I/(2\pi r)$ points along $+z$. (a) The frame $S'$ moves at $u$ along $+x$, as in @sec:emr-wire, so @eq:emr-wire-charge gives $\lambda' = -\gamma_u uI/c^2$. The wire is negative, and @eq:emr-wire-field gives the field $\gamma_u uB$ toward the wire. The electric force is $\gamma_u quB$ toward the wire. (b) In $S$ there is no electric field, so @eq:emr-transform-b gives $B'_z = \gamma_u B$. In $S'$ the charge moves at $u$ along $-x$. Its magnetic force is $q(-u\hat{\mathbf{x}}) \times (\gamma_u B\hat{\mathbf{z}}) = \gamma_u quB\,\hat{\mathbf{y}}$, away from the wire. (c) The two forces have the same size and opposite directions, so the net force is zero in $S'$ too. A force at right angles to the boost is zero in one frame only if it is zero in both (@eq:emr-force-transverse).
:::

::: answer exr:emr-electron-field
At rest \qty{1.44e-3}{V/m}. Ahead \qty{2.87e-5}{V/m}, which is $1/\gamma^2 = 1/50.3$ of it. To the side \qty{1.02e-2}{V/m}, which is $\gamma = 7.09$ times it.
:::

::: solution exr:emr-electron-field
At $0.99c$, $\gamma = 1/\sqrt{1 - 0.9801} = 7.09$. At rest the field at \qty{1.0}{mm} is $ke/r^2 = 8.988 \times 10^9 \times 1.602 \times 10^{-19}/(1.0 \times 10^{-3})^2 = \qty{1.44e-3}{V/m}$. By @eq:emr-moving-charge, straight ahead ($\theta = 0$) the field is $1/\gamma^2$ of this, $1.44 \times 10^{-3}/50.3 = \qty{2.87e-5}{V/m}$. To the side ($\theta = 90°$) it is $\gamma$ times as large, $7.09 \times 1.44 \times 10^{-3} = \qty{1.02e-2}{V/m}$.
:::

::: answer exr:emr-pancake-angle
(a) See the solution. (b) $21.8°$, against $0.334$ rad, or $19.1°$. (c) $1.06 \times 10^{-4}$ rad.
:::

::: solution exr:emr-pancake-angle
(a) At $\psi = 0$ the angle to the velocity is $\theta = 90°$, and $\sin\theta = \cos\psi$. By @eq:emr-moving-charge the ratio of the field to its value at $\psi = 0$ is $\left((1 - \beta^2)/(1 - \beta^2\cos^2\psi)\right)^{3/2}$. It is $1/2$ when $1 - \beta^2\cos^2\psi = 2^{2/3}(1 - \beta^2)$. With $\cos^2\psi = 1 - \sin^2\psi$ the left side is $1 - \beta^2 + \beta^2\sin^2\psi$, so $\beta^2\sin^2\psi = (2^{2/3} - 1)(1 - \beta^2)$. Divide by $\beta^2$ and use $1 - \beta^2 = 1/\gamma^2$: $\sin\psi = \sqrt{2^{2/3} - 1}/(\gamma\beta) = 0.766/(\gamma\beta)$. (b) At $0.9c$, $\gamma = 2.294$ and $\gamma\beta = 2.065$, so $\sin\psi = 0.371$ and $\psi = 21.8°$. The rule $0.766/\gamma$ gives $0.334$ rad, or $19.1°$; it holds only when $\beta$ is close to 1 and the angle is small. (c) With $\gamma = 7247$ and $\beta = 1$ to many digits, $\psi = 0.766/7247 = 1.06 \times 10^{-4}$ rad.
:::

::: answer exr:emr-gauss
$q/\varepsilon_0$, for every $\beta$.
:::

::: hint exr:emr-gauss
Put $x = \cos\theta$, so that $1 - \beta^2\sin^2\theta = a^2 + \beta^2x^2$ with $a^2 = 1 - \beta^2$. The function $x/(a^2\sqrt{a^2 + \beta^2x^2})$ has the derivative $1/(a^2 + \beta^2x^2)^{3/2}$.
:::

::: solution exr:emr-gauss
(a) The field points away from the centre, so it is normal to the sphere, and its flux through a ring is $E \times 2\pi r^2\sin\theta\,\mathrm{d}\theta$. With @eq:emr-moving-charge the factors $r^2$ cancel:

$$
\Phi = 2\pi kq\,(1 - \beta^2) \int_0^\pi \frac{\sin\theta\,\mathrm{d}\theta}{\left( 1 - \beta^2\sin^2\theta \right)^{3/2}} .
$$

(b) Put $x = \cos\theta$, so that $\mathrm{d}x = -\sin\theta\,\mathrm{d}\theta$ and $x$ runs from $-1$ to 1. With $\sin^2\theta = 1 - x^2$ and $a^2 = 1 - \beta^2$, the denominator is $(a^2 + \beta^2x^2)^{3/2}$. The function of the hint gives

$$
\int_{-1}^{1} \frac{\mathrm{d}x}{\left( a^2 + \beta^2x^2 \right)^{3/2}} = \frac{2}{a^2\sqrt{a^2 + \beta^2}} = \frac{2}{1 - \beta^2} ,
$$

since $a^2 + \beta^2 = 1$. So $\Phi = 2\pi kq\,(1 - \beta^2) \times 2/(1 - \beta^2) = 4\pi kq = q/\varepsilon_0$. (c) Gauss's law holds in every frame by the principle of relativity (@sec:pst-postulates), and the charge of a particle is the same in every frame. So the flux of the field of the moving charge had to be $q/\varepsilon_0$. The weak field near the line of motion and the strong field near the plane at right angles make up for each other exactly.
:::

::: answer exr:emr-beam-pair
(a) \qty{2.31e-22}{N}, a push apart. (b) The electric push \qty{2.88e-22}{N}, the magnetic pull \qty{1.04e-22}{N}. (c) The net push is \qty{1.85e-22}{N}, which is $F'/\gamma$.
:::

::: solution exr:emr-beam-pair
(a) In their own frame the electrons are at rest, and Coulomb's law gives $F' = ke^2/r^2 = 8.988 \times 10^9 \times (1.602 \times 10^{-19})^2/(1.0 \times 10^{-3})^2 = \qty{2.31e-22}{N}$. (b) At $0.6c$, $\gamma = 1.25$. Each electron is to the side of the other, where @eq:emr-moving-charge gives the field $\gamma ke/r^2$. The electric push is $\gamma F' = \qty{2.88e-22}{N}$. By @eq:emr-moving-b the magnetic field there has the size $vE/c^2$, at right angles to the velocity. The magnetic force on the other electron is $evB = \beta^2 eE = 0.36 \times 2.88 \times 10^{-22} = \qty{1.04e-22}{N}$, and it pulls the two together, as for two parallel currents. (c) The net push is $\gamma F'(1 - \beta^2) = F'/\gamma = 2.31 \times 10^{-22}/1.25 = \qty{1.85e-22}{N}$, as @eq:emr-force-transverse requires. In the frame of the beam the electrons push apart by Coulomb's law. In the laboratory the force is smaller by $\gamma$, and the spread follows the clocks of the beam, which run slow by $\gamma$. So a fast beam spreads more slowly.
:::

::: answer exr:emr-plane-wing
(a) \qty{1.0e-2}{V/m}. (b) \qty{0.40}{V}. (c) The leads feel the same field, and the loop through the meter has no net emf.
:::

::: solution exr:emr-plane-wing
(a) In the frame of the Earth there is no electric field. By @eq:emr-transform-slow the frame of the plane has $\mathbf{E}' = \mathbf{v} \times \mathbf{B}$, at right angles to the velocity and to the field, so along the wings, with the size $vB = 250 \times 4.0 \times 10^{-5} = \qty{1.0e-2}{V/m}$. (b) Over \qty{40}{m} the field gives $1.0 \times 10^{-2} \times 40 = \qty{0.40}{V}$. (c) The leads run along the wings in the same field. In the frame of the plane the field is uniform and does not change, so its line integral round the closed loop of wing, leads and meter is zero. Each lead takes back the voltage that the wing gives. In the frame of the Earth the whole loop moves through a uniform field, its flux does not change, and Faraday's law gives no emf.
:::

::: answer exr:emr-inverse
The result is $E_y$ and $B_z$.
:::

::: solution exr:emr-inverse
In $S'$ the fields are $E'_y = \gamma(E_y - vB_z)$ and $B'_z = \gamma(B_z - vE_y/c^2)$. Back in $S$, with $-v$ in place of $v$,

$$
E''_y = \gamma \left( E'_y + vB'_z \right) = \gamma^2 \left( E_y - vB_z + vB_z - \frac{v^2}{c^2}\,E_y \right) = \gamma^2 \left( 1 - \frac{v^2}{c^2} \right) E_y = E_y .
$$

The terms $vB_z$ cancel, and $\gamma^2(1 - v^2/c^2) = 1$. In the same way

$$
B''_z = \gamma \left( B'_z + \frac{v}{c^2}\,E'_y \right) = \gamma^2 \left( B_z - \frac{v}{c^2}\,E_y + \frac{v}{c^2}\,E_y - \frac{v^2}{c^2}\,B_z \right) = B_z .
$$
:::

::: answer exr:emr-no-b-frame
(a) $c^2B/E = \qty{1.50e8}{m/s}$, or $0.500c$, along $+x$. (b) \qty{5.20e8}{V/m}.
:::

::: solution exr:emr-no-b-frame
(a) Here $cB = \qty{3.0e8}{V/m}$, less than $E$, so $E^2 - c^2B^2 > 0$ and a frame without a magnetic field can exist. By @eq:emr-transform-b a frame that moves along $+x$ has $B'_z = \gamma(B - vE/c^2)$, which is zero for $v = c^2B/E = 8.988 \times 10^{16} \times 1.0/6.0 \times 10^8 = \qty{1.50e8}{m/s}$, or $0.500c$. (b) By @eq:emr-transform-e, $E'_y = \gamma(E - vB) = \gamma E(1 - v^2/c^2) = E/\gamma = 6.0 \times 10^8 \times \sqrt{1 - 0.500^2} = \qty{5.20e8}{V/m}$. The invariant gives $E'^2 = E^2 - c^2B^2 = 3.6 \times 10^{17} - 0.90 \times 10^{17} = 2.70 \times 10^{17}$, so $E' = \qty{5.20e8}{V/m}$ as well.
:::

::: answer exr:emr-parallel-frame
(a) See the solution. (b) $v = E/B$. (c) $v = c/\sqrt{3} = 0.577c$; $\mathbf{E}'/c$ and $\mathbf{B}'$ are equal, \qty{0.612}{T} along $y$ and \qty{0.354}{T} along $z$.
:::

::: hint exr:emr-parallel-frame
Two vectors in the $yz$ plane are parallel when $E'_yB'_z - E'_zB'_y = 0$. Put in the rule, and collect the terms with $v$ to the first power and to no power.
:::

::: solution exr:emr-parallel-frame
(a) The parts along $x$ are zero, and the rule keeps them zero. The fields in $S'$ are parallel when $E'_yB'_z - E'_zB'_y = 0$. By @eq:emr-transform-e and @eq:emr-transform-b,

$$
E'_yB'_z - E'_zB'_y = \gamma^2 \left[ \left( E_y - vB_z \right) \left( B_z - \frac{v}{c^2}\,E_y \right) - \left( E_z + vB_y \right) \left( B_y + \frac{v}{c^2}\,E_z \right) \right] .
$$

Multiply out. The terms without $v$, and the terms with $v^2$, give $(1 + v^2/c^2)(E_yB_z - E_zB_y)$. The terms with $v$ give $-v(E_y^2/c^2 + B_z^2 + E_z^2/c^2 + B_y^2) = -v(E^2/c^2 + B^2)$. Here $E_yB_z - E_zB_y$ is the $x$ part of $\mathbf{E} \times \mathbf{B}$, which is $|\mathbf{E} \times \mathbf{B}|$. Set the bracket to zero:

$$
\frac{v}{1 + v^2/c^2} = \frac{|\mathbf{E} \times \mathbf{B}|}{B^2 + E^2/c^2} .
$$

(b) For $\mathbf{E}$ at right angles to $\mathbf{B}$, $|\mathbf{E} \times \mathbf{B}| = EB$. Try $v = E/B$: the left side is $(E/B)/(1 + E^2/(c^2B^2)) = EB/(B^2 + E^2/c^2)$, the right side. This is the frame of @eq:emr-drift-frame, in which $\mathbf{E}' = 0$, parallel to anything. (c) Work with $E/c$ in teslas: $E_y/c = \qty{1.0}{T}$. Then $|\mathbf{E} \times \mathbf{B}|/c = (E_y/c)B_z = \qty{0.866}{T^2}$ and $B^2 + E^2/c^2 = 1.0 + 1.0 = \qty{2.0}{T^2}$. With $\beta = v/c$, the condition is $\beta/(1 + \beta^2) = 0.433$, or $\beta^2 - 2.309\beta + 1 = 0$. The root below 1 is $\beta = (2.309 - \sqrt{2.309^2 - 4})/2 = 0.577$, so $v = c/\sqrt{3}$ and $\gamma = 1.225$. Then $E'_y/c = \gamma(1.0 - 0.577 \times 0.866) = \qty{0.612}{T}$, $E'_z/c = \gamma \times 0.577 \times 0.50 = \qty{0.354}{T}$, $B'_y = \gamma \times 0.50 = \qty{0.612}{T}$ and $B'_z = \gamma(0.866 - 0.577 \times 1.0) = \qty{0.354}{T}$. The two fields are parallel, and here even equal, since in $S$ the invariant $E^2 - c^2B^2$ is zero.
:::

::: answer exr:emr-lab-run
(a) \qty{0.697}{V}. (b) \qty{0.50}{m/s}. (c) \qty{15.4}{mV s}, as in the model. (d) \qty{16.0}{mV s}, close to the slope \qty{16.2}{mV s}.
:::

::: solution exr:emr-lab-run
(a) One step is $\qty{5.00}{V}/1023 = \qty{4.888}{mV}$. Half the difference of the extreme readings is $(654 - 369)/2 = 142.5$ steps, so $V_\mathrm{p} = 142.5 \times \qty{4.888}{mV} = \qty{0.697}{V}$. (b) Between the peaks the magnet moves $2 \times \qty{5.7}{mm} = \qty{11.4}{mm}$, so $v = \qty{11.4}{mm}/\qty{23}{ms} = \qty{0.50}{m/s}$. (c) Each reading lasts \qty{1}{ms}, so the area is $3160 \times \qty{4.888}{mV} \times \qty{1}{ms} = \qty{15.4}{mV s}$. The model gives \qty{15.5}{mV s} for each lobe, and its simulated runs give \qty{15.44}{mV s} and \qty{15.45}{mV s}. (d) $V_\mathrm{p}\,\Delta t_\mathrm{pp} = 0.697 \times 0.023 = \qty{16.0}{mV s}$. The point of this run lies within about 1 percent of the line, at $1/\Delta t_\mathrm{pp} = \qty{43.5}{1/s}$.
:::

::: answer exr:emr-lab-frames
(a) $2\pi auB_\rho$. (b) See the solution. (c) The same, $2\pi auB_\rho$.
:::

::: solution exr:emr-lab-frames
(a) Take the turn moving along $+z$, with the velocity $u\hat{\mathbf{z}}$, and take the direction round the turn as $\hat{\boldsymbol{\varphi}}$, right-handed about $+z$. A charge $q$ of the wire moves with the turn and feels $qu\hat{\mathbf{z}} \times \mathbf{B}$. The part $B_z$ gives nothing, and $\hat{\mathbf{z}} \times \hat{\boldsymbol{\rho}} = \hat{\boldsymbol{\varphi}}$, so the force on each charge is $quB_\rho$ along the wire. The symmetry of the field about the axis makes it the same at every point of the turn. The work on a unit charge round the turn is

$$
\mathcal{E} = 2\pi auB_\rho .
$$

(b) Let $\Phi$ be the flux through the turn along $+z$. In the time $\mathrm{d}t$ the turn moves $u\,\mathrm{d}t$. The disc of the turn at $t$, the disc at $t + \mathrm{d}t$, and the band of the cylinder between them close a surface. Out through the new disc goes $\Phi(t + \mathrm{d}t)$, and out through the old disc goes $-\Phi(t)$. Out through the band goes $B_\rho \times 2\pi a \times u\,\mathrm{d}t$. The sum is zero:

$$
\Phi(t + \mathrm{d}t) - \Phi(t) + 2\pi auB_\rho\,\mathrm{d}t = 0 , \qquad \frac{\mathrm{d}\Phi}{\mathrm{d}t} = -2\pi auB_\rho .
$$

So $\mathcal{E} = -\mathrm{d}\Phi/\mathrm{d}t$, which is @eq:far-faraday for the moving turn. (c) The frame of the turn moves at $u\hat{\mathbf{z}}$ relative to the magnet. By @eq:emr-transform-slow it has $\mathbf{E}' = u\hat{\mathbf{z}} \times \mathbf{B}$, the field $uB_\rho$ along $\hat{\boldsymbol{\varphi}}$. Round the turn it gives $2\pi auB_\rho$ again. One frame calls the cause a magnetic force, and the other an electric field.
:::
