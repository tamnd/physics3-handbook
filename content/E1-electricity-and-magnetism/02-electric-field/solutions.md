---
title: Solutions
---

## Check yourself

::: answer chk:efl-ready
1. $F = kq^2/r^2 = 8.99 \times 10^9 \times (3.0 \times 10^{-9})^2/0.10^2\ \mathrm{N} = 8.1 \times 10^{-6}\ \mathrm{N}$. The charges have the same sign, so the force pushes them apart.
2. The sum is $(3, 4)$. Its length is $\sqrt{9 + 16} = 5$, and its angle with the $x$ axis is $\arctan(4/3) = 53^\circ$.
3. With $u = x^2 + 1$, $\mathrm{d}u = 2x\,\mathrm{d}x$, and the integral is $\tfrac12\int_1^2 u^{-3/2}\,\mathrm{d}u = \left[-u^{-1/2}\right]_1^2 = 1 - 1/\sqrt2 = 0.293$.
4. $(1 + x)^{-2} \approx 1 - 2x$. At $x = 0.01$ this gives 0.98, and the exact value is $0.98030$. The error, $0.0003$, is of the order of $x^2$.
:::

::: answer chk:efl-field
1. $\mathbf{F} = q\mathbf{E}$, so the force has the size $2.0 \times 10^{-9} \times 3.0 \times 10^4\ \mathrm{N} = 6.0 \times 10^{-5}\ \mathrm{N}$. The charge is negative, so the force points west.
2. $r = \sqrt{kq/E} = \sqrt{8.99 \times 10^9 \times 1.0 \times 10^{-9}/100}\ \mathrm{m} = 0.30\ \mathrm{m}$.
3. The field goes as $q/r^2$: twice the charge and four times $r^2$ give half the field.
4. Zero. The two fields have the same size and opposite directions.
:::

::: answer chk:efl-lines
1. No. Lines start on positive charges, or come in from far away, and end on negative charges. A program may draw some lines from a negative charge backward, but the arrows on them still point toward the charge.
2. The lines leave $A$, so $A$ is positive. The lines end on $B$, so $B$ is negative. The numbers of lines give $|q_A|/|q_B| = 30/10 = 3$, so $q_A/q_B = -3$.
3. At each point the field has one direction. Two lines that cross would give two directions at the crossing point.
4. Like the map of one charge $+2q$, the net charge: straight lines that go out evenly in all directions.
:::

::: answer chk:efl-dipole
1. $p = qd = 2.0 \times 10^{-9} \times 3.0 \times 10^{-3}\ \mathrm{C\,m} = 6.0 \times 10^{-12}\ \mathrm{C\,m}$.
2. 10 cm is more than 30 times $d$, so the far-field formulas hold. On the axis $E = 2kp/r^3 = 2 \times 8.99 \times 10^9 \times 6.0 \times 10^{-12}/0.10^3\ \mathrm{N/C} = 1.1 \times 10^2\ \mathrm{N/C}$, along $\mathbf{p}$. On the bisector the field is half as large, 54 N/C, against $\mathbf{p}$.
3. By $3^3 = 27$.
4. Along $-x$, against $\mathbf{p}$: the $y$ axis is the bisector of this dipole.
:::

::: answer chk:efl-continuous
1. $\lambda = Q/L = -4.0\ \mathrm{nC}/2.0\ \mathrm{m} = -2.0\ \mathrm{nC/m}$.
2. $E = 2k\lambda/x = 2 \times 8.99 \times 10^9 \times 1.0 \times 10^{-9}/0.020\ \mathrm{N/C} = 9.0 \times 10^2\ \mathrm{N/C}$.
3. Zero. Each piece of the ring has a piece of the same charge on the opposite side, at the same distance from the centre, and their fields at the centre cancel.
4. For the large sheet, the field does not change. For the long wire, it falls by a factor of 2. For the point charge, it falls by a factor of 4.
:::

::: answer chk:efl-motion
1. The forces have the same size $eE$, so the electron, 1836 times lighter, has 1836 times the acceleration of the proton. The proton accelerates along $\mathbf{E}$, the electron against it.
2. By 2. The offset at the end of the plates and $\tan\theta$ are both in proportion to $E$, so the spot moves to 32.8 mm.
3. By $1/2$. Both parts of the deflection have $mv_0^2$, twice the kinetic energy, in the denominator, so the spot moves to 8.2 mm.
4. The deflection in the electric field gives only the combination $(e/m)/v^2$. One measurement cannot give two unknowns. The magnetic field gives a second equation, $v = E/B$.
:::

::: answer chk:efl-dipole-in-field
1. Zero, since the forces on $+q$ and $-q$ cancel. The torque is zero too, since $\sin 0 = 0$.
2. $\tau = pE\sin 30^\circ = 2.0 \times 10^{-12} \times 5.0 \times 10^4 \times 0.50\ \mathrm{N\,m} = 5.0 \times 10^{-8}\ \mathrm{N\,m}$, and $U = -pE\cos 30^\circ = -8.7 \times 10^{-8}\ \mathrm{J}$.
3. The paper becomes a dipole in both fields, but a dipole feels a net force only where the field changes from point to point (@eq:efl-dipole-force). Near the middle of a large plate the field is uniform, so the net force is zero. The field of the balloon gets stronger toward the balloon.
:::

::: answer chk:efl-can-meter
1. $\sin\theta$ is in proportion to $E^2$, so to $Q^2$. It becomes $4 \times 0.174 = 0.69$, and $\theta = 44^\circ$.
2. $2n = -2$.
3. The model gives $\sin\theta$ in proportion to $E^2$. The angle $\theta$ itself is in proportion to $E^2$ only for small angles, where $\sin\theta \approx \theta$. At $57^\circ$ the two differ by 19 %.
:::

## Problems

::: answer exr:efl-triangle
$1.1 \times 10^4\ \mathrm{N/C}$, from $O$ toward $C$.
:::

::: solution exr:efl-triangle
The centre is at the distance $r = a/\sqrt3 = 10\ \mathrm{cm}/\sqrt3 = 5.77\ \mathrm{cm}$ from each corner, so each charge gives a field of the same size,
$$ E_1 = \frac{kq}{r^2} = \frac{8.99 \times 10^9 \times 2.0 \times 10^{-9}}{0.0577^2}\ \mathrm{N/C} = 5.4 \times 10^3\ \mathrm{N/C} . $$
Put $x$ along $BC$ and $y$ up. The field of $A$ points away from $A$, straight down: $E_1(0, -1)$. The field of $B$ points away from $B$, toward $O$, at $30^\circ$ above the $x$ axis: $E_1(\cos 30^\circ, \sin 30^\circ)$. The field of $C$ points toward $C$, at $30^\circ$ below the $x$ axis: $E_1(\cos 30^\circ, -\sin 30^\circ)$. The sum is $E_1(2\cos 30^\circ, -1) = E_1(\sqrt3, -1)$, of size $2E_1 = 1.1 \times 10^4\ \mathrm{N/C}$, at $30^\circ$ below the $x$ axis. This is the direction from $O$ toward $C$.
:::

::: answer exr:efl-null-point
(b) At $x = 60\ \mathrm{cm}$, 30 cm beyond the charge $-q$.
:::

::: solution exr:efl-null-point
(a) Between the charges, the field of $+4q$ points away from it, toward $-q$, and the field of $-q$ points toward $-q$ too. The two fields add and cannot cancel. Off the axis, the two fields point along two different lines, so they cannot cancel either. On the axis to the left of $+4q$, the larger charge is always the closer one, and its field is always larger.

(b) The zero is on the axis beyond $-q$, at some $x > 30\ \mathrm{cm}$. There the two fields have opposite directions, and their sizes are equal when
$$ \frac{4q}{x^2} = \frac{q}{(x - 0.30\ \mathrm{m})^2} , \qquad \text{so} \qquad x = 2(x - 0.30\ \mathrm{m}) , $$
which gives $x = 0.60\ \mathrm{m}$. The zero is closer to the smaller charge, as in @fig:efl-opening.
:::

::: answer exr:efl-electron-weight
$5.6 \times 10^{-11}\ \mathrm{N/C}$, pointing down.
:::

::: solution exr:efl-electron-weight
The electric force $eE$ must balance the weight $m_e g$, so
$$ E = \frac{m_e g}{e} = \frac{9.11 \times 10^{-31} \times 9.81}{1.60 \times 10^{-19}}\ \mathrm{N/C} = 5.6 \times 10^{-11}\ \mathrm{N/C} . $$
The force on the electron must point up. The electron is negative, so the field points down. The fair-weather field is $2 \times 10^{12}$ times larger. In the problems of this chapter, the weight of an electron or a proton is much too small to matter.
:::

::: answer exr:efl-balloon
About $5\ \mathrm{\mu C}$, or $3 \times 10^{13}$ extra electrons.
:::

::: solution exr:efl-balloon
The field at the surface of the balloon is $kQ/r^2$. Air breaks down when this field reaches $E_b = 3 \times 10^6\ \mathrm{N/C}$, so the largest charge is
$$ Q = \frac{E_b r^2}{k} = \frac{3 \times 10^6 \times 0.12^2}{8.99 \times 10^9}\ \mathrm{C} = 5 \times 10^{-6}\ \mathrm{C} , $$
or $Q/e = 3 \times 10^{13}$ electrons. A real balloon holds less: the rubber is an insulator, so the charge stays on the side that you rubbed, and the field there is larger than the field of a charge spread evenly.
:::

::: answer exr:efl-read-map
(a) Both are positive. (b) $q_A/q_B = 3$. (c) Between the charges, at $0.37$ of $AB$ from $B$.
:::

::: solution exr:efl-read-map
(a) The arrows on all lines point away from both charges, and no line ends on either of them, so both charges are positive.

(b) Eighteen lines leave $A$ and six leave $B$. The number of lines is in proportion to the charge, so $q_A/q_B = 18/6 = 3$.

(c) Between two charges of the same sign, the fields have opposite directions, so the zero is between them, where the lines of the two charges turn away from each other. Let the zero be at the distance $s$ from $B$, with $AB = 1$. Then $3/(1 - s)^2 = 1/s^2$, so $1 - s = \sqrt3\,s$ and $s = 1/(1 + \sqrt3) = 0.37$. The zero is closer to the smaller charge.
:::

::: answer exr:efl-water
$8.9 \times 10^8\ \mathrm{N/C}$ on the axis and $4.4 \times 10^8\ \mathrm{N/C}$ on the bisector. The distance is 13 times $p/e$.
:::

::: solution exr:efl-water
On the axis,
$$ E = \frac{2kp}{r^3} = \frac{2 \times 8.99 \times 10^9 \times 6.2 \times 10^{-30}}{(0.50 \times 10^{-9})^3}\ \mathrm{N/C} = 8.9 \times 10^8\ \mathrm{N/C} , $$
along $\mathbf{p}$. On the bisector the field is half as large, $4.4 \times 10^8\ \mathrm{N/C}$, against $\mathbf{p}$. The distance $p/e = 0.039\ \mathrm{nm}$ is the distance of two charges $\pm e$ with the same dipole moment. At 0.50 nm we are 13 times this distance away, and @fig:efl-dipole-error shows that the far-field formulas are then good to better than 1 %. In water the next molecule is only about 0.3 nm away, where the shape of the charge cloud of the molecule matters as well.
:::

::: answer exr:efl-quadrupole
$E_z \approx 6kqd^2/z^4$. It falls as $1/z^4$, faster than the $1/z^2$ of a point charge and the $1/z^3$ of a dipole.
:::

::: solution exr:efl-quadrupole
On the axis at $z > d$, all three fields are along $z$:
$$ E_z = kq\left[\frac{1}{(z - d)^2} - \frac{2}{z^2} + \frac{1}{(z + d)^2}\right] = \frac{kq}{z^2}\left[(1 - u)^{-2} - 2 + (1 + u)^{-2}\right] , $$
with $u = d/z$. To second order, $(1 \mp u)^{-2} \approx 1 \pm 2u + 3u^2$. The terms 1 and $-2$ and 1 cancel, and so do the terms $\pm 2u$. What remains is $6u^2$, so $E_z \approx 6kqd^2/z^4$. The first-order terms that cancel are the dipole terms: the two back-to-back dipoles have opposite moments. At $z = 10d$ the formula is 1.7 % too small.
:::

::: answer exr:efl-semicircle
$2kQ/(\pi R^2) = 2.3 \times 10^4\ \mathrm{N/C}$, away from the middle of the arc.
:::

::: solution exr:efl-semicircle
The piece of the arc at the angle $\phi$ from the line of the two ends has the charge $\mathrm{d}q = \lambda R\,\mathrm{d}\phi$, with $\lambda = Q/(\pi R)$, and it is at the distance $R$ from $O$. The pieces at $\phi$ and $\pi - \phi$ give fields with opposite parts along the line of the two ends, so only the part along the line of symmetry remains. It points away from the middle of the arc. The piece at $\phi$ gives the part $(k\lambda R\,\mathrm{d}\phi/R^2)\sin\phi$ along it, so
$$ E = \frac{k\lambda}{R}\int_0^\pi \sin\phi\,\mathrm{d}\phi = \frac{2k\lambda}{R} = \frac{2kQ}{\pi R^2} = \frac{2 \times 8.99 \times 10^9 \times 1.0 \times 10^{-8}}{\pi \times 0.050^2}\ \mathrm{N/C} = 2.3 \times 10^4\ \mathrm{N/C} . $$
A charge $Q$ at the distance $R$ would give $kQ/R^2$; the half circle gives $2/\pi = 0.64$ of this, because its pieces do not all push in the same direction.
:::

::: answer exr:efl-rod-axis
(c) $7.2 \times 10^3\ \mathrm{N/C}$; the point charge at the middle gives $4.0 \times 10^3\ \mathrm{N/C}$.
:::

::: solution exr:efl-rod-axis
(a) Measure $s$ from P along the rod. The piece at $s$ has the charge $\lambda\,\mathrm{d}s$, with $\lambda = Q/L$, and all pieces give fields along the line of the rod, away from it. So
$$ E = \int_a^{a + L} \frac{k\lambda\,\mathrm{d}s}{s^2} = k\lambda\left(\frac{1}{a} - \frac{1}{a + L}\right) = \frac{k\lambda L}{a(a + L)} = \frac{kQ}{a(a + L)} . $$

(b) For $a \gg L$, $a(a + L) \approx a^2$ and $E \approx kQ/a^2$, the field of a point charge.

(c) $E = 8.99 \times 10^9 \times 1.0 \times 10^{-8}/(0.050 \times 0.25)\ \mathrm{N/C} = 7.2 \times 10^3\ \mathrm{N/C}$. A point charge at the middle, 15 cm from P, gives $kQ/0.15^2 = 4.0 \times 10^3\ \mathrm{N/C}$. The near end of the rod is only 5 cm from P, and its field is much stronger: the rod gives 1.8 times the field of the point charge.
:::

::: answer exr:efl-ring-max
At $z = R/\sqrt2$, with $E_z = 2kQ/(3\sqrt3\,R^2) = 0.385\,kQ/R^2$.
:::

::: solution exr:efl-ring-max
Take the derivative of @eq:efl-ring with respect to $z$:
$$ \frac{\mathrm{d}E_z}{\mathrm{d}z} = kQ\,\frac{(z^2 + R^2)^{3/2} - z \cdot \tfrac32 (z^2 + R^2)^{1/2}\,2z}{(z^2 + R^2)^3} = kQ\,\frac{R^2 - 2z^2}{(z^2 + R^2)^{5/2}} . $$
It is zero at $z^2 = R^2/2$, positive below and negative above, so the field is largest at $z = R/\sqrt2$. There $z^2 + R^2 = \tfrac32 R^2$, and
$$ E_z = \frac{kQ R/\sqrt2}{(\tfrac32)^{3/2}R^3} = \frac{kQ}{R^2}\,\frac{1}{\sqrt2}\left(\frac23\right)^{3/2} = \frac{2kQ}{3\sqrt3\,R^2} . $$
:::

::: answer exr:efl-rod-off-bisector
The two formulas follow from $\int \mathrm{d}y/(x^2 + y^2)^{3/2} = y/(x^2\sqrt{x^2 + y^2})$ and $\int y\,\mathrm{d}y/(x^2 + y^2)^{3/2} = -1/\sqrt{x^2 + y^2}$, with $\sin\theta = y/r$ and $\cos\theta = x/r$ at each end.
:::

::: hint exr:efl-rod-off-bisector
The piece at $y$ gives the parts $k\lambda x\,\mathrm{d}y/r^3$ along $x$ and $-k\lambda y\,\mathrm{d}y/r^3$ along $y$, with $r = \sqrt{x^2 + y^2}$. Integrate from $y_1$ to $y_2$ with the two integrals of the answer, and write $y/r = \sin\theta$ and $x/r = \cos\theta$ at each end, so that $1/r = \cos\theta/x$. On the bisector, $\theta_2 = -\theta_1$, so $E_y = 0$ and $E_x = (2k\lambda/x)\sin\theta_2$ with $\sin\theta_2 = (L/2)/\sqrt{x^2 + L^2/4}$. For an infinite line, $\theta_2 \to 90^\circ$ and $\theta_1 \to -90^\circ$.
:::

::: answer exr:efl-electron-proton
(a) $1.76 \times 10^{14}\ \mathrm{m/s^2}$ and $9.58 \times 10^{10}\ \mathrm{m/s^2}$. (b) $1.07 \times 10^{-8}\ \mathrm{s}$ and $4.57 \times 10^{-7}\ \mathrm{s}$. (c) The ratio is 42.8.
:::

::: solution exr:efl-electron-proton
(a) $a = eE/m$: for the electron $1.60 \times 10^{-19} \times 1.0 \times 10^3/(9.11 \times 10^{-31})\ \mathrm{m/s^2} = 1.76 \times 10^{14}\ \mathrm{m/s^2}$, against $\mathbf{E}$; for the proton $9.58 \times 10^{10}\ \mathrm{m/s^2}$, along $\mathbf{E}$.

(b) From rest, $s = \tfrac12 at^2$, so $t = \sqrt{2s/a}$. For the electron $t = \sqrt{0.020/(1.76 \times 10^{14})}\ \mathrm{s} = 1.07 \times 10^{-8}\ \mathrm{s}$, and for the proton $4.57 \times 10^{-7}\ \mathrm{s}$.

(c) $t = \sqrt{2sm/(eE)}$ is in proportion to $\sqrt{m}$, so $t_p/t_e = \sqrt{m_p/m_e} = \sqrt{1836} = 42.8$.
:::

::: answer exr:efl-crt-design
$3.7 \times 10^4\ \mathrm{N/C}$.
:::

::: solution exr:efl-crt-design
The offset on the screen is $(eEl/m_e v_0^2)(l/2 + D)$, in proportion to $E$. To move the spot from 16.4 mm to 30 mm, multiply the field by $30/16.4$: $E = 2.0 \times 10^4 \times 30/16.4\ \mathrm{N/C} = 3.7 \times 10^4\ \mathrm{N/C}$. With the old field, a longer tube gives the same result: $l/2 + D$ must grow by the same factor, from 21 cm to 38 cm, so $D = 37\ \mathrm{cm}$. Slower electrons also work: $v_0^2$ must fall by the factor $16.4/30$.
:::

::: answer exr:efl-inkjet
(a) $9.4 \times 10^5$ electrons. (b) 0.50 mm. (c) $4.9\ \mu\mathrm{m}$, 1 % of the deflection: gravity hardly matters.
:::

::: solution exr:efl-inkjet
(a) $1.5 \times 10^{-13}/(1.60 \times 10^{-19}) = 9.4 \times 10^5$.

(b) The mass of the drop is $\rho\,\tfrac43\pi r^3 = 1000 \times \tfrac43\pi (30 \times 10^{-6})^3\ \mathrm{kg} = 1.13 \times 10^{-10}\ \mathrm{kg}$, and its acceleration is $a = qE/m = 1.5 \times 10^{-13} \times 1.0 \times 10^6/(1.13 \times 10^{-10})\ \mathrm{m/s^2} = 1.33 \times 10^3\ \mathrm{m/s^2}$. It spends $t = 0.010/20\ \mathrm{s} = 5.0 \times 10^{-4}\ \mathrm{s}$ between the plates and leaves them $\tfrac12 at^2 = 0.17\ \mathrm{mm}$ off its path, with $\tan\theta = at/v_0 = 0.033$. On the next 1.0 cm it moves $0.33\ \mathrm{mm}$ more, so it lands $0.50\ \mathrm{mm}$ from its straight path.

(c) The flight to the paper takes $0.020/20\ \mathrm{s} = 1.0\ \mathrm{ms}$, and the drop falls $\tfrac12 g t^2 = 4.9\ \mu\mathrm{m}$, 1 % of the deflection. The ratio $g/a = 0.0074$ says the same: the electric force is 135 times the weight. The printer can ignore gravity, or correct for it once for all drops.
:::

::: answer exr:efl-thomson
(a) $v$ from $2.2 \times 10^7$ to $3.6 \times 10^7\ \mathrm{m/s}$; $m/e$ = 1.39, 1.13, 1.23, 1.62, 1.59, 1.27 and $1.02 \times 10^{-11}\ \mathrm{kg/C}$. (b) Mean $1.32 \times 10^{-11}\ \mathrm{kg/C}$, standard deviation $0.22 \times 10^{-11}$, standard error $0.085 \times 10^{-11}$. (c) The mean is 2.3 times the modern value, 9 standard errors away: a systematic error.
:::

::: solution exr:efl-thomson
(a) For the first run, $B = 5.5 \times 10^{-4}\ \mathrm{T}$, $E = 1.5 \times 10^4\ \mathrm{N/C}$ and $\theta = 8/110 = 0.0727$. Then $v = E/B = 2.73 \times 10^7\ \mathrm{m/s}$ and
$$ \frac{m}{e} = \frac{B^2 l}{E\theta} = \frac{(5.5 \times 10^{-4})^2 \times 0.05}{1.5 \times 10^4 \times 0.0727}\ \mathrm{kg/C} = 1.39 \times 10^{-11}\ \mathrm{kg/C} . $$
The other runs give the speeds 2.78, 2.27, 2.38, 2.17, 3.6 and $2.78 \times 10^7\ \mathrm{m/s}$ and the values of the answer. Thomson printed 1.3, 1.1, 1.2, 1.5, 1.5, 1.3 and $1.1 \times 10^{-11}\ \mathrm{kg/C}$. For four of the runs his printed value differs from the formula by 6 to 8 %, perhaps because he rounded the inputs of the table.

(b) The mean is $1.32 \times 10^{-11}\ \mathrm{kg/C}$. The standard deviation of the seven values is $0.22 \times 10^{-11}\ \mathrm{kg/C}$, 17 %, and the standard error of the mean is $0.22 \times 10^{-11}/\sqrt7 = 0.085 \times 10^{-11}\ \mathrm{kg/C}$.

(c) The mean is $2.3$ times $5.686 \times 10^{-12}\ \mathrm{kg/C}$, and the difference is $(1.32 - 0.57) \times 10^{-11}/(0.085 \times 10^{-11}) = 9$ standard errors. Scatter cannot explain this. All the runs share an error of the method: for example, Thomson took the magnetic and the electric field to act over the same length $l$, and he measured the magnetic field at one place. Such an error moves all the runs the same way. His result still settled the main question: $m/e$ is about a thousand times smaller than for the hydrogen ion, and it does not depend on the gas.
:::

::: answer exr:efl-dipole-flip
(a) $7.1 \times 10^{-24}\ \mathrm{N\,m}$ and $-7.1 \times 10^{-24}\ \mathrm{J}$. (b) $2.0 \times 10^{-23}\ \mathrm{J}$. (c) $4.1 \times 10^8\ \mathrm{N/C}$. No: air breaks down at $3 \times 10^6\ \mathrm{N/C}$.
:::

::: solution exr:efl-dipole-flip
(a) $\tau = pE\sin 45^\circ = 5.0 \times 10^{-30} \times 2.0 \times 10^6 \times 0.707\ \mathrm{N\,m} = 7.1 \times 10^{-24}\ \mathrm{N\,m}$, and $U = -pE\cos 45^\circ = -7.1 \times 10^{-24}\ \mathrm{J}$.

(b) $2pE = 2.0 \times 10^{-23}\ \mathrm{J}$.

(c) $2pE = k_B T$ gives $E = k_B T/(2p) = 4.1 \times 10^{-21}/(1.0 \times 10^{-29})\ \mathrm{N/C} = 4.1 \times 10^8\ \mathrm{N/C}$. This is more than a hundred times the breakdown field of air, so a field in air never lines up such molecules against the random motion at room temperature. Near an ion, the field is this strong.
:::

::: answer exr:efl-dipole-oscillation
(a) $I = md^2/2$, so $\omega^2 = 2qE/(md)$. (b) $T = 1.4\ \mathrm{s}$. (c) $E = 2\pi^2 md/(qT^2)$.
:::

::: hint exr:efl-dipole-oscillation
(a) Each ball is at the distance $d/2$ from the pin, so $I = 2m(d/2)^2 = md^2/2$. The torque @eq:efl-dipole-torque turns the rod back toward $\mathbf{E}$, so with the angle $\theta$ measured from $\mathbf{E}$ it is $-pE\sin\theta \approx -pE\theta$ for a small $\theta$. Newton's law for rotation (M1, Chapter 8), $I\ddot\theta = \tau$, gives $\ddot\theta = -(pE/I)\theta$. This is the equation of simple harmonic motion (math3:N1, Chapter 17), and $\omega^2 = pE/I = qdE/(md^2/2) = 2qE/(md)$.

(b) $\omega^2 = 2 \times 1.0 \times 10^{-8} \times 1.0 \times 10^5/(1.0 \times 10^{-3} \times 0.10)\ \mathrm{s^{-2}} = 20\ \mathrm{s^{-2}}$, so $\omega = 4.5\ \mathrm{s^{-1}}$ and $T = 2\pi/\omega = 1.4\ \mathrm{s}$.

(c) Measure the period with a stopwatch and solve $T = 2\pi\sqrt{md/(2qE)}$ for $E$. The period falls as $1/\sqrt{E}$, so a strong field gives fast swings.
:::

::: answer exr:efl-can-result
(a) $9.0 \times 10^4\ \mathrm{N/C}$. (b) $4.0 \times 10^{-7}\ \mathrm{C}$, about $2.5 \times 10^{12}$ electrons. (c) It is 20 % more than $0.33\ \mu\mathrm{C}$, the same size.
:::

::: solution exr:efl-can-result
(a) Solve @eq:efl-can-meter for $E$:
$$ E = \sqrt{\frac{\rho_A g \sin\theta}{2\varepsilon_0}} = \sqrt{\frac{0.424 \times 0.342}{2 \times 8.85 \times 10^{-12}}}\ \mathrm{N/C} = 9.0 \times 10^4\ \mathrm{N/C} . $$

(b) For a point charge, $E = kQ/r^2$, so $Q = Er^2/k = 9.0 \times 10^4 \times 0.20^2/(8.99 \times 10^9)\ \mathrm{C} = 4.0 \times 10^{-7}\ \mathrm{C}$. This is $4.0 \times 10^{-7}/(1.60 \times 10^{-19}) = 2.5 \times 10^{12}$ extra electrons. The other readings give values from 3.8 to $4.4 \times 10^{-7}\ \mathrm{C}$.

(c) Two different methods give a charge of a few tenths of a microcoulomb on a rubbed balloon. The model of the meter is rough, perhaps by tens of percent, and a balloon takes a different charge each time you rub it, so the two results agree as well as you can expect.
:::
