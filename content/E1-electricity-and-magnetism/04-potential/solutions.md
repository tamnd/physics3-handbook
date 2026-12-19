---
title: Solutions
---

## Check yourself

::: answer chk:pot-ready
1. Gravity points down and the ball moves up, so gravity does the negative work $W = -mgh = -\qty{2.0}{kg} \times \const{g} \times \qty{3.0}{m} = \qty{-59}{J}$ on the ball. The gravitational potential energy grows by $\qty{59}{J}$.
2. $E = kq/r^2 = \qty{8.99e9}{N m^2/C^2} \times \qty{4.0e-9}{C}/(\qty{0.10}{m})^2 = \qty{3.6e3}{N/C}$.
3. $\int_a^b \mathrm{d}r/r^2 = \left[-1/r\right]_a^b = 1/a - 1/b$. For $a = 1$ and $b = 2$ it is $1 - 1/2 = 0.5$.
4. $\partial f/\partial x = 2xy$ and $\partial f/\partial y = x^2$.
:::

::: answer chk:pot-work
1. Zero. On the circle the distance from the fixed charge does not change, so the force is always perpendicular to the motion. By @eq:pot-work-point the work depends only on the first and the last distance, and they are equal.
2. Positive, because the charges have the same sign. It falls as they move apart: the electric force of each electron on the other pushes them apart and does positive work.
3. $U = -ke^2/r = -\qty{8.99e9}{N m^2/C^2} \times (\const[4]{e})^2/\qty{1.0e-10}{m} = \qty{-2.3e-18}{J}$.
:::

::: answer chk:pot-potential
1. The proton moves to a lower potential, so its potential energy falls by $e \times \qty{150}{V} = \qty{150}{eV}$. Its kinetic energy grows by $\qty{150}{eV}$.
2. $V = kq/r = \qty{8.99e9}{N m^2/C^2} \times (\qty{-3.0e-9}{C})/\qty{0.50}{m} = \qty{-54}{V}$.
3. The centre is at the same distance from both charges, so $V = kq/r - kq/r = 0$ there. The empty corner next to $+q$ is at the distance $a$ from $+q$ and $\sqrt2\,a$ from $-q$, so $V = kq/a - kq/(\sqrt2\,a) = 0.293\,kq/a$. The other empty corner has $V = -0.293\,kq/a$.
:::

::: answer chk:pot-equipotentials
1. $E \approx \Delta V/\Delta s = \qty{2.0}{V}/\qty{4.0e-3}{m} = \qty{500}{V/m}$. The field points from the line of $\qty{22}{V}$ toward the line of $\qty{20}{V}$, perpendicular to both.
2. No. At a crossing point the potential would have two values.
3. $E_x = -\mathrm{d}V/\mathrm{d}x = -2 \times \qty{5.0}{V/m^2} \times \qty{2.0}{m} = \qty{-20}{V/m}$. The field points toward $-x$.
:::

::: answer chk:pot-continuous
1. Every piece of the half ring is at the distance $R$ from the centre, so by @eq:pot-continuous $V = kQ/R$. The potential is a number, so the direction of each piece plays no part. For the field we would have to add vectors and find which parts cancel.
2. No. By @eq:pot-ring, $V = kQ/R$ at the centre. The field is the slope of $V$, and at the centre the slope along every direction is zero, but $V$ is not.
3. By @eq:pot-line, $V_a - V_b = 2k\lambda\ln(b/a) = 2 \times \qty{8.99e9}{N m^2/C^2} \times \qty{2.0e-9}{C/m} \times \ln 4 = \qty{50}{V}$. The point at $\qty{1.0}{cm}$ is the higher one.
:::

::: answer chk:pot-energy
1. The three pairs are alike, so by @eq:pot-system-energy $U = 3kq^2/a$.
2. By @eq:pot-shell-energy, $U = kQ^2/(2R)$ grows as $Q^2$, so by a factor of 4.
3. By @eq:pot-energy-density, $u_E = \tfrac12 \times \qty{8.85e-12}{F/m} \times (\qty{1.0e4}{V/m})^2 = \qty{4.4e-4}{J/m^3}$, so $\qty{1.0}{m^3}$ holds $\qty{4.4e-4}{J}$.
:::

::: answer chk:pot-laplace
1. \qty{4.0}{V}, the mean $(2.0 + 3.0 + 5.0 + 6.0)/4$.
2. At a minimum every point round it would have a higher potential, so the mean round it would be higher than the value there. But in a region with no charge the value is the mean.
3. Each step goes too far past the mean, the values swing to and fro round the solution, and the count of sweeps grows again. At $\omega = 2$ the values never settle.
4. At the same potential the field near the tip is much larger than at the surface of the ball, as the computed field of @fig:pot-sharp-point shows. It reaches the breakdown field, and the charge leaks into the air by a corona discharge.
:::

::: answer chk:pot-tray-map
1. Reflect the set-up in the line $x = \qty{15}{cm}$. The tins change places, so $V$ becomes $V_+ + V_- - V$, while a point on the line stays where it is. So $V = (V_+ + V_-)/2$ there.
2. $E = \qty{0.80}{V}/\qty{1.0}{cm} = \qty{0.80}{V/cm}$, or \qty{80}{V/m}.
3. No current crosses a wall, so the field has no part across it, and it runs along the wall. The equipotentials are at right angles to the field, so they meet the wall at right angles.
:::

## Problems

::: answer exr:pot-square
(a) $\qty{1.0e3}{V}$. (b) $\qty{1.0e-6}{J}$. (c) $\qty{-1.0e-6}{J}$.
:::

::: solution exr:pot-square
(a) Each corner is at the distance $r = a/\sqrt2 = \qty{0.0707}{m}$ from $O$. The four potentials are equal and add, by @eq:pot-superposition:
$$ V = 4\,\frac{kq}{r} = \frac{4 \times \qty{8.99e9}{N m^2/C^2} \times \qty{2.0e-9}{C}}{\qty{0.0707}{m}} = \qty{1.02e3}{V} . $$
(b) The potential far away is zero. You move $q_0$ slowly, so its kinetic energy does not change, and the work that you do on $q_0$ is the change of its potential energy: $W = q_0 V = \qty{1.0e-9}{C} \times \qty{1.02e3}{V} = \qty{1.0e-6}{J}$.

(c) The electric force of the four charges pushes $q_0$ away from $O$, against its motion. It does the work $-\Delta U = \qty{-1.0e-6}{J}$ on $q_0$. The two works add to zero, so the kinetic energy of $q_0$ does not change.
:::

::: answer exr:pot-alpha
(a) $r_\text{min} = \qty{4.6e-14}{m} = \qty{46}{fm}$. (b) No: it turns back at about six or seven times the radius of the nucleus.
:::

::: solution exr:pot-alpha
(a) Far away the potential energy is zero and the total energy is $K_0$. At $r_\text{min}$ the alpha particle is at rest for a moment, so all of $K_0$ is potential energy, @fig:pot-exr-alpha:
$$ \frac{k(2e)(79e)}{r_\text{min}} = K_0 , \qquad r_\text{min} = \frac{158\,ke^2}{K_0} . $$
With $K_0 = \qty{5.0e6}{eV} \times \qty{1.602e-19}{J/eV} = \qty{8.01e-13}{J}$ and $ke^2 = \qty{2.31e-28}{J m}$, $r_\text{min} = 158 \times \qty{2.31e-28}{J m}/\qty{8.01e-13}{J} = \qty{4.6e-14}{m}$, or $\qty{46}{fm}$.

(b) $\qty{46}{fm}$ is about 6.5 times the radius of $\qty{7}{fm}$. The alpha particle never touches the nucleus, so only the electric force acts on it, and Coulomb's law describes the whole bounce. This is why Rutherford's formula, which uses only Coulomb's law, fitted the data. The gold nucleus is 49 times heavier than the alpha particle and recoils a little, which changes $r_\text{min}$ by about 2 %.
:::

::: answer exr:pot-loop
(a) $W = 2qE_0L^2/a$. (b) No, because the work round a closed path is not zero. (c) A magnetic field that changes in time.
:::

::: hint exr:pot-loop
Do one side first. On the bottom side, $y = -L/2$ and the charge moves along $+x$, so only $E_x = E_0L/(2a)$ does work, and it is the same along the whole side. By the symmetry of the field under a turn of $90^\circ$, the four sides give the same work. Then compare with @eq:pot-loop.
:::

::: answer exr:pot-aa-cell
(a) $\qty{9.0e3}{C}$. (b) $\qty{1.4e4}{J}$. (c) $5.6 \times 10^{22}$ electrons. (d) $\qty{1.4}{km}$.
:::

::: solution exr:pot-aa-cell
(a) $Q = 2.5 \times \qty{3600}{C} = \qty{9.0e3}{C}$.

(b) Each coulomb that goes through the cell gets the energy $\qty{1.5}{J}$, so the energy is $Q\,\Delta V = \qty{9.0e3}{C} \times \qty{1.5}{V} = \qty{1.35e4}{J}$, or $\qty{1.4e4}{J}$.

(c) $N = Q/e = \qty{9.0e3}{C}/\const[4]{e} = 5.6 \times 10^{22}$.

(d) $h = Q\,\Delta V/(mg) = \qty{1.35e4}{J}/(\qty{1.0}{kg} \times \const{g}) = \qty{1.4e3}{m}$. A small cell holds enough energy to lift a bag of sugar higher than the tallest building on Earth, $\qty{828}{m}$, but it gives the energy out slowly, over many hours.
:::

::: answer exr:pot-xray
(a) $\qty{70}{keV} = \qty{1.1e-14}{J}$. (b) 14 % of the rest energy. (c) $\qty{1.6e8}{m/s}$, about half the speed of light. The formula is not good enough here.
:::

::: solution exr:pot-xray
(a) The electron starts at rest, and the field does the work $e \times \qty{70}{kV}$ on it, so $K = \qty{70}{keV} = \qty{7.0e4}{eV} \times \qty{1.602e-19}{J/eV} = \qty{1.12e-14}{J}$.

(b) $K/(m_e c^2) = 70/511 = 0.14$.

(c) $v = \sqrt{2K/m_e} = \sqrt{2 \times \qty{1.12e-14}{J}/\const[3]{m_e}} = \qty{1.57e8}{m/s}$, or $0.52c$. The formula $K = \tfrac12 mv^2$ holds only when $K$ is small next to $mc^2$. Here $K$ is 14 % of $mc^2$, and the speed is half the speed of light, so the formula is not good enough. Special relativity gives $0.48c$: the simple formula is about 10 % high.
:::

::: answer exr:pot-zero-points
(a) $x = \qty{30}{cm}$ and $x = \qty{60}{cm}$. (b) The circle with the centre $(\qty{45}{cm}, 0)$ and the radius $\qty{15}{cm}$. (c) No.
:::

::: solution exr:pot-zero-points
(a) Let $r_1$ and $r_2$ be the distances from $+3q$ and $-q$. Then $V = 3kq/r_1 - kq/r_2 = 0$ where $r_1 = 3r_2$. Between the charges, with $x$ in cm, $x = 3(40 - x)$, so $x = 30$. Beyond $-q$, $x = 3(x - 40)$, so $x = 60$. To the left of the origin, $r_1$ is always smaller than $r_2$, so there is no such point.

(b) With $r_1^2 = x^2 + y^2$ and $r_2^2 = (x - 40)^2 + y^2$, the condition $r_1^2 = 9r_2^2$ gives $8x^2 + 8y^2 - 720x + 14\,400 = 0$, or $x^2 - 90x + y^2 + 1800 = 0$. Complete the square: $(x - 45)^2 + y^2 = 225$. This is a circle with the centre at $x = 45$ and the radius 15. It passes through the two points of (a).

(c) No. At $x = \qty{30}{cm}$ the field of $+3q$ points away from $+3q$, along $+x$, and the field of $-q$ points toward $-q$, also along $+x$. The two fields add, and $E = kq\left[3/(\qty{0.30}{m})^2 + 1/(\qty{0.10}{m})^2\right]$, which is not zero. A zero potential does not mean a zero field.
:::

::: answer exr:pot-dipole-field
(a) $E_z = 2kp/z^3$, along $\mathbf{p}$. (b) $\mathbf{E} = -k\mathbf{p}/r^3$, against $\mathbf{p}$. Both agree with Chapter 2.
:::

::: solution exr:pot-dipole-field
With $r = \sqrt{x^2 + y^2 + z^2}$ we have $\partial r/\partial x = x/r$ and so on. Then
$$ \frac{\partial V}{\partial x} = -\frac{3kpzx}{r^5} , \qquad \frac{\partial V}{\partial y} = -\frac{3kpzy}{r^5} , \qquad \frac{\partial V}{\partial z} = kp\left(\frac{1}{r^3} - \frac{3z^2}{r^5}\right) . $$
(a) On the $z$ axis, $x = y = 0$ and $r = z$ for $z > 0$. The first two derivatives are zero, and $\partial V/\partial z = kp(1/z^3 - 3/z^3) = -2kp/z^3$. So $E_z = 2kp/z^3$, which is @eq:efl-dipole-axis.

(b) In the plane $z = 0$, the first two derivatives are zero, and $\partial V/\partial z = kp/r^3$. So $\mathbf{E} = -(kp/r^3)\,\hat{\mathbf{z}} = -k\mathbf{p}/r^3$, which is @eq:efl-dipole-bisector. The potential gives both results with one derivative each, and with no vector sums.
:::

::: answer exr:pot-rank-map
(a) The left charge, $+\qty{4.0}{nC}$. (b) $D$, $B$, $A$, $C$. (c) Almost straight up, a little to the right. (d) The lines are about $\qty{0.7}{cm}$ apart, and $E \approx \qty{6e4}{V/m}$.
:::

::: solution exr:pot-rank-map
(a) The equipotential $V = 0$ is the set of points where the potentials of the two charges cancel. It closes round the charge of the smaller size, the right one, as in @fig:pot-eq-pair. So the left charge, the positive one, is larger.

(b) The field is large where the equipotentials crowd together. Near $D$, close to the right charge, the lines are closest. At $B$ they are farther apart, at $A$ farther still, and at $C$ they are far apart. Coulomb's law gives \qty{1.2e5}{N/C}, \qty{6.0e4}{N/C}, \qty{2.8e4}{N/C} and \qty{5.3e3}{N/C}.

(c) The field is perpendicular to the equipotential through $A$ and points toward the lower potential, away from the positive charge a short way below $A$. It points almost straight up, about $7^\circ$ to the right of the vertical.

(d) On the axis the line of $\qty{800}{V}$ is about $\qty{0.32}{cm}$ to the left of $B$, and the line of $\qty{400}{V}$ about $\qty{0.34}{cm}$ to the right, $\qty{0.66}{cm}$ apart. So $E \approx \qty{400}{V}/\qty{0.0066}{m} = \qty{6.1e4}{V/m}$, along $+x$. Coulomb's law gives $\qty{6.0e4}{N/C}$ at $B$. A map read by eye gives the field to about 10 %.
:::

::: answer exr:pot-from-v
$\mathbf{E} = (-4.0, 3.0, -2.0)\ \mathrm{V/m}$, of size $\qty{5.4}{V/m}$.
:::

::: solution exr:pot-from-v
By @eq:pot-gradient,
$$ E_x = -\frac{\partial V}{\partial x} = -(2ax - by) , \qquad E_y = -\frac{\partial V}{\partial y} = bx , \qquad E_z = -\frac{\partial V}{\partial z} = -c . $$
At the point, $E_x = -(2 \times 5.0 \times 1.0 - 3.0 \times 2.0)\ \mathrm{V/m} = \qty{-4.0}{V/m}$, $E_y = \qty{3.0}{V/m}$ and $E_z = \qty{-2.0}{V/m}$. The size is $\sqrt{4.0^2 + 3.0^2 + 2.0^2}\ \mathrm{V/m} = \qty{5.4}{V/m}$.
:::

::: answer exr:pot-plates-proton
(a) $\qty{2.5e4}{V/m}$. (b) $\qty{3.1e5}{m/s}$. (c) $\qty{0.80}{cm}$.
:::

::: solution exr:pot-plates-proton
(a) By @eq:pot-uniform, $E = \Delta V/d = \qty{500}{V}/\qty{0.020}{m} = \qty{2.5e4}{V/m}$, from the positive plate toward the negative plate.

(b) The field pushes the proton along its motion and does the positive work $e\,\Delta V = \qty{500}{eV} = \qty{8.01e-17}{J}$ on it. So $K = \qty{8.01e-17}{J}$, and
$$ v = \sqrt{\frac{2K}{m_p}} = \sqrt{\frac{2 \times \qty{8.01e-17}{J}}{\const[4]{m_p}}} = \qty{3.1e5}{m/s} . $$
(c) After the distance $s$ the potential has fallen by $Es$, and the field has done the work $eEs$ on the proton. The kinetic energy is $\qty{200}{eV}$ where $Es = \qty{200}{V}$, so $s = \qty{200}{V}/\qty{2.5e4}{V/m} = \qty{8.0e-3}{m} = \qty{0.80}{cm}$, two fifths of the way across.
:::

::: answer exr:pot-ring-electron
(a) $\qty{994}{V}$. (b) $\qty{1.87e7}{m/s}$. (c) It stops $\qty{10}{cm}$ from the centre on the other side, and swings back and forth along the axis.
:::

::: solution exr:pot-ring-electron
(a) By @ex:pot-ring the potential is $\qty{1798}{V}$ at the centre and $\qty{804}{V}$ at $z = \qty{10}{cm}$. The electron moves up by $\Delta V = \qty{994}{V}$. Its charge is negative, so its potential energy falls by $e\,\Delta V = \qty{994}{eV}$.

(b) By @eq:pot-energy-conservation its kinetic energy at the centre is $K = \qty{994}{eV} = \qty{1.59e-16}{J}$, and
$$ v = \sqrt{\frac{2K}{m_\mathrm{e}}} = \sqrt{\frac{2 \times \qty{1.59e-16}{J}}{\const[4]{m_e}}} = \qty{1.87e7}{m/s} . $$
This is 6 % of the speed of light, so $K = \tfrac12 mv^2$ serves well.

(c) Past the centre the field pushes the electron back. It stops where its potential energy is again what it was at the start, where $V = \qty{804}{V}$: at $z = \qty{-10}{cm}$, by symmetry. Then it comes back, and it swings back and forth along the axis. For the electron the centre is the bottom of a valley along the axis, while for the proton of @ex:pot-ring it is the top of a hill. In the plane of the ring the roles change, as the saddle of @fig:pot-ring-map shows.
:::

::: answer exr:pot-disc-limits
(a) $E_z = (\sigma/2\varepsilon_0)\left(1 - z/\sqrt{z^2 + R^2}\right)$. (b) $\sigma/2\varepsilon_0$ and $kQ/z^2$. (c) At $z = \qty{1.0}{m}$, $R^2/4z^2 = 0.0025$.
:::

::: solution exr:pot-disc-limits
(a) The derivative of $\sqrt{z^2 + R^2}$ is $z/\sqrt{z^2 + R^2}$, so
$$ E_z = -\frac{\mathrm{d}V}{\mathrm{d}z} = -\frac{\sigma}{2\varepsilon_0}\left(\frac{z}{\sqrt{z^2 + R^2}} - 1\right) = \frac{\sigma}{2\varepsilon_0}\left(1 - \frac{z}{\sqrt{z^2 + R^2}}\right) , $$
which is @eq:efl-disc.

(b) As $z \to 0$ the fraction $z/\sqrt{z^2 + R^2}$ goes to zero, and $E_z \to \sigma/2\varepsilon_0$, the field of a plane, @eq:efl-plane. For $z \gg R$, $z/\sqrt{z^2 + R^2} \approx 1 - R^2/(2z^2)$, so $E_z \approx \sigma R^2/(4\varepsilon_0 z^2) = kQ/z^2$ with $Q = \sigma\pi R^2$.

(c) Write $x = R^2/z^2$. Then $\sqrt{z^2 + R^2} - z = z\left(\sqrt{1 + x} - 1\right) \approx z\left(x/2 - x^2/8\right) = R^2/(2z) - R^4/(8z^3)$. So
$$ V \approx \frac{\sigma R^2}{4\varepsilon_0 z}\left(1 - \frac{R^2}{4z^2}\right) = \frac{kQ}{z}\left(1 - \frac{R^2}{4z^2}\right) . $$
For the disc of @ex:pot-disc at $z = \qty{1.0}{m}$, $R^2/4z^2 = 0.01/4 = 0.0025$. The disc gives $0.25\,\%$ less than a point charge, which rounds to the 0.3 % of the example.
:::

::: answer exr:pot-rod-axis
(a) $V = k\lambda\ln\left((L + d)/d\right)$. (c) $V = \qty{723}{V}$ and $E = \qty{7.19e3}{V/m}$, along the rod and away from it.
:::

::: solution exr:pot-rod-axis
(a) Put the near end at the distance $d$ from P and the far end at $d + L$. The piece $\mathrm{d}q = \lambda\,\mathrm{d}x$ at the distance $x$ from P gives $k\lambda\,\mathrm{d}x/x$, so
$$ V = k\lambda\int_d^{d+L} \frac{\mathrm{d}x}{x} = k\lambda\ln\frac{L + d}{d} . $$
(b) On the line of the rod, $r_1 = d$ and $r_2 = d + L$. Then @eq:pot-rod gives $k\lambda\ln\left((2d + 2L)/(2d)\right)$, the same.

(c) $k\lambda = \qty{8.99e9}{N m^2/C^2} \times \qty{5.0e-8}{C/m} = \qty{450}{V}$, and $\ln(\qty{25}{cm}/\qty{5.0}{cm}) = \ln 5 = 1.61$, so $V = \qty{723}{V}$. The field is minus the slope:
$$ E = -\frac{\mathrm{d}V}{\mathrm{d}d} = k\lambda\left(\frac1d - \frac{1}{L + d}\right) = \frac{k\lambda L}{d(L + d)} = \frac{\qty{450}{V} \times \qty{0.20}{m}}{\qty{0.050}{m} \times \qty{0.25}{m}} = \qty{7.19e3}{V/m} . $$
It points away from the rod, along its line.

(d) For $d \gg L$, $\ln(1 + L/d) \approx L/d$, so $V \approx k\lambda L/d = kQ/d$, the potential of a point charge.
:::

::: answer exr:pot-rod-ellipse
(a) and (b) are proofs. (c) $V$ depends only on $r_1 + r_2$. (d) $V \approx k\lambda L/r = kQ/r$.
:::

::: hint exr:pot-rod-ellipse
Put $u = x' - x$. The integral of $\mathrm{d}u/\sqrt{u^2 + y^2}$ is $\ln\left(u + \sqrt{u^2 + y^2}\right)$. For (b), call the top and the bottom of the fraction $A$ and $B$, and use $r_1^2 - r_2^2 = 2xL$.
:::

::: solution exr:pot-rod-ellipse
(a) The piece $\lambda\,\mathrm{d}x'$ at $x'$ is at the distance $\sqrt{(x' - x)^2 + y^2}$ from P. With $u = x' - x$,
$$ V = k\lambda\int_{-L/2 - x}^{L/2 - x} \frac{\mathrm{d}u}{\sqrt{u^2 + y^2}} = k\lambda\left[\ln\left(u + \sqrt{u^2 + y^2}\right)\right]_{-L/2 - x}^{L/2 - x} . $$
At the upper end $\sqrt{u^2 + y^2} = r_2$, and at the lower end it is $r_1$, which gives the result.

(b) Call the top of the fraction $A = L/2 - x + r_2$ and the bottom $B = r_1 - x - L/2$, and let $S = r_1 + r_2$. Then $A - B = L + r_2 - r_1$ and $A + B = S - 2x$. The claim $A/B = (S + L)/(S - L)$ is the same as $S(A - B) = L(A + B)$, or $S(L + r_2 - r_1) = L(S - 2x)$, or $(r_1 + r_2)(r_1 - r_2) = 2xL$. This holds, because $r_1^2 = (x + L/2)^2 + y^2$ and $r_2^2 = (x - L/2)^2 + y^2$ differ by $2xL$.

(c) $V$ depends on P only through $S = r_1 + r_2$, and it falls as $S$ grows. So $V$ has one value on each curve of fixed $S$. The points whose distances from two fixed points add to a fixed sum make an ellipse with its foci at the two points (math3:N1). Here the foci are the ends of the rod.

(d) Far away $r_1 \approx r_2 \approx r$, so $S \approx 2r$, and $V \approx k\lambda\ln\left((1 + L/2r)/(1 - L/2r)\right) \approx k\lambda L/r$, with $\ln(1 + x) \approx x$.
:::

::: answer exr:pot-geiger
(a) $\lambda = \qty{9.3e-9}{C/m}$. (b) $\qty{6.7e6}{V/m}$ at the wire and $\qty{1.7e4}{V/m}$ at the tube. (c) Out to $\qty{56}{\mu m}$ from the axis, a layer about $\qty{30}{\mu m}$ thick round the wire.
:::

::: solution exr:pot-geiger
(a) By @eq:pot-line, $\Delta V = 2k\lambda\ln(b/a)$, with $\ln(\qty{1.0e-2}{m}/\qty{2.5e-5}{m}) = \ln 400 = 5.99$. So
$$ \lambda = \frac{\Delta V}{2k\ln(b/a)} = \frac{\qty{1000}{V}}{2 \times \qty{8.99e9}{N m^2/C^2} \times 5.99} = \qty{9.3e-9}{C/m} . $$
(b) The field is $E = 2k\lambda/r = \Delta V/(r\ln(b/a))$. At the wire, $E = \qty{1000}{V}/(\qty{2.5e-5}{m} \times 5.99) = \qty{6.7e6}{V/m}$. At the tube, $E = \qty{1000}{V}/(\qty{0.010}{m} \times 5.99) = \qty{1.7e4}{V/m}$, 400 times less.

(c) The field reaches $\qty{3e6}{V/m}$ at $r = \Delta V/(E\ln(b/a)) = \qty{1000}{V}/(\qty{3e6}{V/m} \times 5.99) = \qty{5.6e-5}{m}$. Only a thin layer round the wire, from $\qty{25}{\mu m}$ to $\qty{56}{\mu m}$, has the strong field. An electron set free anywhere in the tube drifts to this layer and starts a burst of new electrons there.

(d) The field at the surface is $\Delta V/(a\ln(b/a))$. For a thin wire, $a$ is small and the field at its surface is large, while $\ln(b/a)$ grows only slowly. A rod of radius $\qty{2}{mm}$ would have a field of only $\qty{3e5}{V/m}$ at its surface at the same voltage.
:::

::: answer exr:pot-three-in-line
(a) $U = \qty{-1.17e-6}{J}$. (c) $\qty{1.44e-6}{J}$.
:::

::: solution exr:pot-three-in-line
(a) Write the charges in nC and the distances in metres. Each pair gives $k q_iq_j/r_{ij}$, with $k \times \qty{1}{nC^2/m} = \qty{8.99e-9}{J}$:
$$ U = \left(\frac{3.0 \times (-2.0)}{0.050} + \frac{3.0 \times 1.0}{0.10} + \frac{(-2.0) \times 1.0}{0.050}\right) \times \qty{8.99e-9}{J} = (-120 + 30 - 40) \times \qty{8.99e-9}{J} = \qty{-1.17e-6}{J} . $$
(b) The potentials at the three charges are
$$ V_1 = k\left(\frac{\qty{-2.0}{nC}}{\qty{0.050}{m}} + \frac{\qty{1.0}{nC}}{\qty{0.10}{m}}\right) = \qty{-270}{V} , \quad V_2 = k\,\frac{\qty{3.0}{nC} + \qty{1.0}{nC}}{\qty{0.050}{m}} = \qty{719}{V} , \quad V_3 = k\left(\frac{\qty{3.0}{nC}}{\qty{0.10}{m}} - \frac{\qty{2.0}{nC}}{\qty{0.050}{m}}\right) = \qty{-89.9}{V} . $$
Then $\tfrac12(q_1V_1 + q_2V_2 + q_3V_3) = \tfrac12(-0.809 - 1.438 - 0.090) \times 10^{-6}\ \mathrm{J} = \qty{-1.17e-6}{J}$, the same.

(c) Without the middle charge the energy is that of the outer pair, $30 \times \qty{8.99e-9}{J} = \qty{0.270e-6}{J}$. The work is the change, $\qty{0.270e-6}{J} - (\qty{-1.17e-6}{J}) = \qty{1.44e-6}{J}$. It is also $-q_2V_2 = \qty{2.0e-9}{C} \times \qty{719}{V}$.
:::

::: answer exr:pot-ion-chain
(b) $U = -2\ln 2\,ke^2/a$ per pair. (c) $\qty{-7.08}{eV}$. (d) More tightly.
:::

::: hint exr:pot-ion-chain
Add the potentials of the neighbours on both sides, pair by pair. The series $1 - \tfrac12 + \tfrac13 - \dots$ is $\ln 2$. Then use @eq:pot-half-sum, which counts each pair once.
:::

::: solution exr:pot-ion-chain
(a) Take a positive ion. Its two nearest neighbours, at the distance $a$, are negative and give $-2ke/a$. The two at $2a$ are positive and give $+2ke/(2a)$, the two at $3a$ give $-2ke/(3a)$, and so on:
$$ V = -\frac{2ke}{a}\left(1 - \frac12 + \frac13 - \frac14 + \dots\right) = -\frac{2ke\ln 2}{a} . $$
At a negative ion every sign changes, and $V = +2ke\ln 2/a$.

(b) In a long row of $N$ ions, far from its ends, every ion has $qV = -2ke^2\ln 2/a$. By @eq:pot-half-sum, $U = \tfrac12 N(-2ke^2\ln 2/a)$, and the $N/2$ pairs give
$$ \frac{U}{N/2} = -\frac{2\ln 2\,ke^2}{a} = -1.386\,\frac{ke^2}{a} . $$
(c) With $ke^2 = \qty{1.440}{eV nm}$, $ke^2/a = \qty{1.440}{eV nm}/\qty{0.282}{nm} = \qty{5.11}{eV}$, and the energy per pair is $\qty{-7.08}{eV}$.

(d) The crystal has $-1.748\,ke^2/a = \qty{-8.93}{eV}$ per pair, lower than the row. Each ion of the crystal has six unlike neighbours at the distance $a$, not two, so it is bound more tightly. The repulsion of the ions at short range, which this sum leaves out, makes the real energy smaller in size.
:::

::: answer exr:pot-ball-inside-energy
(d) $\qty{7.19e-6}{J}$ inside and $\qty{3.60e-5}{J}$ outside.
:::

::: solution exr:pot-ball-inside-energy
(a) Inside, $E = kQr/R^3$, so $u_E = \varepsilon_0k^2Q^2r^2/(2R^6)$. A layer of radius $r$ has the volume $4\pi r^2\,\mathrm{d}r$, and
$$ U_\text{in} = \int_0^R \frac{\varepsilon_0k^2Q^2r^2}{2R^6}\,4\pi r^2\,\mathrm{d}r = \frac{2\pi\varepsilon_0k^2Q^2}{R^6}\,\frac{R^5}{5} = \frac{kQ^2}{10R} , $$
with $2\pi\varepsilon_0k = 1/2$.

(b) Outside, the field is that of a point charge, the same as the field of a shell, so the integral is the one of @sec:pot-energy, $kQ^2/(2R)$.

(c) $kQ^2/(10R) + kQ^2/(2R) = 6kQ^2/(10R) = \tfrac35 kQ^2/R$, @eq:pot-ball-energy. The part inside is $1/6$ of the whole.

(d) For the ball of @ex:pot-ball, $kQ^2/R = \qty{8.99e9}{N m^2/C^2} \times (\qty{2.0e-8}{C})^2/\qty{0.050}{m} = \qty{7.19e-5}{J}$. Inside there is $\qty{7.19e-6}{J}$ and outside $\qty{3.60e-5}{J}$, together $\qty{4.31e-5}{J}$.
:::

::: answer exr:pot-proton-energy
(a) $\qty{1.03}{MeV}$. (b) About 0.11 %. (c) The electric energy is a small part, and other parts make the neutron heavier.
:::

::: solution exr:pot-proton-energy
(a) By @eq:pot-ball-energy with $ke^2 = \qty{1.440}{MeV fm}$,
$$ U = \frac35\,\frac{ke^2}{r_\mathrm{p}} = 0.6 \times \frac{\qty{1.440}{MeV fm}}{\qty{0.84075}{fm}} = \qty{1.03}{MeV} . $$
(b) $\qty{1.03}{MeV}/\qty{938.3}{MeV} = 0.0011$, about 0.11 %.

(c) If the two particles were the same apart from the charge, the proton would be the heavier one by about $\qty{1}{MeV}$. It is the lighter one by $\qty{1.29}{MeV}$. So the parts of the energy that do not come from the charge differ by more than $\qty{2}{MeV}$ between the two. They come from the quarks inside, which differ, and from the strong force that binds them. The electric energy is a small correction to them.
:::

::: answer exr:pot-dome-spark
(a) $Q = \qty{5.0e-6}{C}$. (b) $U = \qty{0.75}{J}$. (c) $E = \qty{2.0e6}{V/m}$ and $u_E = \qty{18}{J/m^3}$. (d) No: at $\qty{500}{kV}$ the field would be above the breakdown field.
:::

::: solution exr:pot-dome-spark
(a) The dome is a shell, with $V = kQ/R$ by @eq:pot-shell, so
$$ Q = \frac{VR}{k} = \frac{\qty{3.0e5}{V} \times \qty{0.15}{m}}{\qty{8.99e9}{N m^2/C^2}} = \qty{5.0e-6}{C} . $$
(b) By @eq:pot-shell-energy, $U = \tfrac12 QV = \tfrac12 \times \qty{5.0e-6}{C} \times \qty{3.0e5}{V} = \qty{0.75}{J}$.

(c) In the air at the surface, $E = kQ/R^2 = V/R = \qty{3.0e5}{V}/\qty{0.15}{m} = \qty{2.0e6}{V/m}$, and by @eq:pot-energy-density, $u_E = \tfrac12 \times \qty{8.85e-12}{F/m} \times (\qty{2.0e6}{V/m})^2 = \qty{18}{J/m^3}$.

(d) The breakdown field of air is about $\qty{3e6}{V/m}$, with $\qty{40}{J/m^3}$. At $\qty{300}{kV}$ the dome is below both. At $\qty{500}{kV}$ the field at the surface would be $\qty{3.3e6}{V/m}$, above the breakdown field, so the air round the dome would spark first. This dome holds at most $E_\mathrm{b}R = \qty{450}{kV}$, as in @est:pot-van-de-graaff.
:::

::: answer exr:pot-laplace-check
(a) The three second derivatives add to $-3/r^3 + 3(x^2 + y^2 + z^2)/r^5 = 0$. (b) The four neighbours give $1.25$, $-0.75$, $-1.25$ and $0.75$, in volts, with the mean $0$, the value at $(1, 1)$.
:::

::: solution exr:pot-laplace-check
(a) Differentiate $-x/r^3$ again with respect to $x$. With $\partial r/\partial x = x/r$,
$$ \frac{\partial^2}{\partial x^2}\frac{1}{r} = -\frac{1}{r^3} + \frac{3x}{r^4}\,\frac{x}{r} = -\frac{1}{r^3} + \frac{3x^2}{r^5} . $$
The derivatives along $y$ and $z$ are the same with $y$ and $z$ in place of $x$. The sum is
$$ \nabla^2\frac{1}{r} = -\frac{3}{r^3} + \frac{3(x^2 + y^2 + z^2)}{r^5} = -\frac{3}{r^3} + \frac{3}{r^3} = 0 . $$
So $\nabla^2(kQ/r) = 0$ wherever $r \ne 0$. At $r = 0$ the potential has no derivatives, and the charge sits there.

(b) At $(1, 1)$, $V = 1 - 1 = 0$. The neighbours are $(1.5, 1)$ with $2.25 - 1 = 1.25$, $(0.5, 1)$ with $0.25 - 1 = -0.75$, $(1, 1.5)$ with $1 - 2.25 = -1.25$ and $(1, 0.5)$ with $1 - 0.25 = 0.75$. Their sum is $0$, so their mean is $0$, the value at the node. Here the rule holds exactly, since the terms of order $h^4$ in the Taylor expansion are zero for $x^2 - y^2$.
:::

::: answer exr:pot-poisson-slab
(a) $V = -\rho x^2/(2\varepsilon_0)$. (b) $E_x = \rho x/\varepsilon_0$. (c) $V = \qty{-5.6}{V}$ and $E = \qty{1.1e3}{V/m}$.
:::

::: solution exr:pot-poisson-slab
(a) With $V$ a function of $x$ only, @eq:pot-poisson is $\mathrm{d}^2V/\mathrm{d}x^2 = -\rho/\varepsilon_0$. Integrate twice: $V = -\rho x^2/(2\varepsilon_0) + Cx + D$. The slab is the same on both sides of $x = 0$, so $V(-x) = V(x)$ and $C = 0$. With $V(0) = 0$, $D = 0$.

(b) $E_x = -\mathrm{d}V/\mathrm{d}x = \rho x/\varepsilon_0$. It is zero in the middle and points away from it on both sides, for $\rho > 0$. Check: a box with faces of area $A$ at $-x$ and $x$ holds the charge $2\rho Ax$. The field leaves through both faces, so the flux is $2E_xA$. Gauss's law gives $2E_xA = 2\rho Ax/\varepsilon_0$, the same $E_x$.

(c) $V(a) = -\frac{\qty{1.0e-6}{C/m^3} \times (\qty{0.010}{m})^2}{2 \times \const[3]{epsilon_0}} = \qty{-5.6}{V}$ and $E = \frac{\qty{1.0e-6}{C/m^3} \times \qty{0.010}{m}}{\const[3]{epsilon_0}} = \qty{1.1e3}{V/m}$.
:::

::: answer exr:pot-relax-two
(a) After one sweep $a = \qty{20}{V}$, $b = \qty{0}{V}$; after two sweeps $a = \qty{25}{V}$, $b = \qty{5}{V}$. (b) $a = \qty{30}{V}$ and $b = \qty{10}{V}$. (c) $30 + 30 + 10 + 10 = 80$, in volts.
:::

::: solution exr:pot-relax-two
(a) A top node has the neighbours \qty{80}{V} (the top side), \qty{0}{V} (a side wall), the other top node and the bottom node below it. A bottom node has \qty{0}{V} below, \qty{0}{V} at the side, the other bottom node and the top node above it. Sweep 1: $a = (80 + 0 + 0 + 0)/4 = 20$ and $b = 0$. Sweep 2: $a = (80 + 0 + 20 + 0)/4 = 25$ and $b = (0 + 0 + 0 + 20)/4 = 5$, all in volts.

(b) The rule of the mean gives
$$ 4a = 80 + a + b , \qquad 4b = b + a . $$
The second gives $a = 3b$. Then $12b = 80 + 4b$, so $b = \qty{10}{V}$ and $a = \qty{30}{V}$.

(c) Take the top left node. With the top side at \qty{80}{V} it is a node next to the hot side, so it has $a = \qty{30}{V}$. With the left side at \qty{80}{V} it is again next to the hot side: \qty{30}{V}. With the bottom side or the right side at \qty{80}{V} it is a node away from the hot side: \qty{10}{V} each. The sum is $30 + 30 + 10 + 10 = 80$, in volts, as it must be, since the four problems add up to the box with all sides at \qty{80}{V}.
:::

::: answer exr:pot-earnshaw
(a) No. The potential at the centre is the mean over a small sphere round it. So some points of the sphere are at the same or a lower potential, and the charge can move toward them. (b) The flux through a small sphere round the point would be negative, but with no charge inside it is zero. (c) Any point where the charge could rest is in empty space, so (a) and (b) apply to it.
:::

::: hint exr:pot-earnshaw
For (a), a stable point is a minimum of $qV$. Can the potential at a point of empty space be lower than at every point of a small sphere round it? For (b), find the sign of the flux through a small sphere round a point where the field points inward on every side.
:::

::: answer exr:pot-tray-lab
(a) Yes: $(V_+ + V_-)/2 = \qty{4.39}{V}$. (b) \qty{0.57}{V/cm}. (c) \qty{5.24}{V} and \qty{3.76}{V}, so \qty{0.74}{V/cm}, 1 % above the model. (d) \qty{1.14}{V} at the $+$ tin and \qty{0.92}{V} at the $-$ tin.
:::

::: solution exr:pot-tray-lab
(a) By the symmetry of @sec:pot-tray-lab the centre is at $(V_+ + V_-)/2 = (\qty{7.86}{V} + \qty{0.92}{V})/2 = \qty{4.39}{V}$, the reading.

(b) $E \approx (\qty{4.96}{V} - \qty{3.82}{V})/\qty{2.0}{cm} = \qty{0.57}{V/cm}$.

(c) The span between the tins is $V_+ - V_- = \qty{6.94}{V}$. Scaled, $\qty{9}{V} \times (4.96 - 0.92)/6.94 = \qty{5.24}{V}$ and $\qty{9}{V} \times (3.82 - 0.92)/6.94 = \qty{3.76}{V}$. The field is $(\qty{5.239}{V} - \qty{3.761}{V})/\qty{2.0}{cm} = \qty{0.74}{V/cm}$. This is 1 % above the model value \qty{0.73}{V/cm}, well within the uncertainty of the place of the probe.

(d) The water next to the $+$ tin is at \qty{7.86}{V}, so $\qty{9.00}{V} - \qty{7.86}{V} = \qty{1.14}{V}$ is lost at that tin. The water next to the $-$ tin is \qty{0.92}{V} above it.
:::

::: answer exr:pot-mis-zero
(a) $x = d/3$. (b) $E = 13.5\,kq/d^2$, toward the $-2q$ charge. (c) $x = -2.41d$, where $V = -0.172\,kq/d$.
:::

::: solution exr:pot-mis-zero
(a) Between the charges $V = kq/x - 2kq/(d - x)$. It is zero where $d - x = 2x$, at $x = d/3$.

(b) The charge $+q$ is $d/3$ away and pushes a test charge along $+x$ with $kq/(d/3)^2 = 9\,kq/d^2$. The charge $-2q$ is $2d/3$ away and pulls it along $+x$ with $2kq/(2d/3)^2 = 4.5\,kq/d^2$. The field is $13.5\,kq/d^2$ along $+x$, toward the $-2q$ charge. The potential is zero there, but the field is not.

(c) Between the charges both fields point along $+x$, and beyond the $-2q$ charge its field is the larger. So $\mathbf{E} = \mathbf{0}$ only at a point $x = -s$ on the far side of $+q$, where $kq/s^2 = 2kq/(d + s)^2$. Then $d + s = \sqrt2\,s$ and $s = d/(\sqrt2 - 1) = 2.41d$. There $V = kq/(2.414d) - 2kq/(3.414d) = -0.172\,kq/d$. The field is zero there, but the potential is not.
:::
