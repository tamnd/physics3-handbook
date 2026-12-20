---
title: Solutions
---

## Check yourself

::: answer chk:bsv-ready
1. $\mathbf{a}\times\mathbf{b} = (0, 1, 0)$. With $x$ to the east, $y$ to the north and $z$ up, it points north.
2. $F = ILB = \qty{0.50}{m} \times \qty{3.0}{A} \times \qty{0.20}{T} = \qty{0.30}{N}$.
3. $\oint(-y\,\mathrm{d}x + x\,\mathrm{d}y)$ is twice the area of the circle: $2 \times \pi \times 2^2 = 8\pi \approx 25.1$.
4. With $y = x\tan\theta$ the integral becomes $\frac{1}{x^2}\int_{-\pi/2}^{\pi/2}\cos\theta\,\mathrm{d}\theta = \frac{2}{x^2}$.
:::

::: answer chk:bsv-biot-savart
1. Along $+z$, because $\hat{\mathbf{x}}\times\hat{\mathbf{y}} = \hat{\mathbf{z}}$. On the $+x$ axis the field is zero, because $\mathrm{d}\boldsymbol{\ell}$ and $\hat{\mathbf{r}}$ are parallel.
2. $r = \mu_0 I/(2\pi B) = \qty{0.20}{m}$.
3. The loop, by the factor $\pi$: $\mu_0 I/(2R)$ against $\mu_0 I/(2\pi R)$.
4. At the centre the field falls to one half, because $B_0 \propto 1/R$. Far away on the axis it grows by the factor 4, because $B \propto m \propto R^2$.
:::

::: answer chk:bsv-parallel-wires
1. $F/L = \mu_0 I^2/(2\pi d) = \qty{2.0e-3}{N/m}$. They attract.
2. Both forces double. They are a pair of Newton's third law, so they stay equal and opposite.
3. Toward the wire. The near side, at the distance $a$, has the same direction as the wire and is pulled with $\mu_0 I^2 a/(2\pi a)$. The far side, at $2a$, has the opposite direction and is pushed away with half of that. The forces on the two other sides cancel. The net pull is $\mu_0 I^2/(4\pi)$.
4. No. It is a measured number, $1.00000000055$ times that value, with an uncertainty of about one part in $10^{10}$. The elementary charge $e$ is exact.
:::

::: answer chk:bsv-ampere
1. $\pm\mu_0 \times \qty{3.0}{A}$, which is $\pm\qty{3.8e-6}{T m}$, with the plus sign when the curve goes round counterclockwise as seen from above.
2. Not always. In a uniform field, or round a curve that does not go round any wire, the circulation is zero but the field is not.
3. Nothing. The field of a long solenoid is $\mu_0 n I$ for every radius.
4. At the surface. It grows linearly inside and falls as $1/r$ outside.
:::

::: answer chk:bsv-differential
1. $\nabla\times\mathbf{F} = (0, 0, -1)$. The wheel turns clockwise, seen from $+z$.
2. No. Its divergence is $2B_0/L$, not zero.
3. Yes. The circulation round each circle is not zero, so by Stokes' theorem the curl is not zero somewhere inside each circle. It can be on the axis only, as for a long wire.
4. The lines cannot end. Each line that leaves the north end of the solenoid must come back, and outside the solenoid is the only way back to the south end.
:::

::: answer chk:bsv-helmholtz
1. A Helmholtz pair has $d = R$, so the coils are \qty{20}{cm} apart.
2. The field stays $B_0$. At the centre $B_0 = (4/5)^{3/2}\mu_0 N I/R$, and the factor 2 of $I$ cancels the factor 2 of $R$.
3. Zero: at the midpoint the two fields have the same size and opposite directions. Near the midpoint the field grows in proportion to the distance from it, and it points in opposite directions on the two sides. Such a pair gives a uniform gradient of the field, not a uniform field.
:::

::: answer chk:bsv-coil-lab
1. The field of the coil changes sign with the current. The field of the Earth and the offset of the phone do not. The difference of the two readings is twice the field of the coil, and the rest cancels.
2. No. The slope is \qty{417.6}{\mu T}, \qty{1.4}{\mu T} below the prediction of \qty{419}{\mu T}, and its standard error is \qty{2.2}{\mu T}. A difference smaller than one standard error is what the random errors of the readings give.
3. The gap is the largest error, and the error of the gap stays about \qty{0.3}{mm}. Since $F$ is inversely proportional to $d$, this is 3 percent of $\mu_0$ at \qty{10}{mm} and 15 percent at \qty{2}{mm}. Also, the band of turns is \qty{2}{mm} thick, so at a gap of \qty{2}{mm} the turns are not near one circle and the model of two thin circles fails.
:::

## Exercises

::: answer exr:bsv-wire-distance
\qty{6.0}{cm}; one percent of the field is at \qty{6.0}{m}.
:::

::: solution exr:bsv-wire-distance
From @eq:bsv-wire, $r = \mu_0 I/(2\pi B) = \const{mu_0} \times \qty{15}{A}/(2\pi \times \qty{5.0e-5}{T}) = \qty{0.060}{m}$. The field falls as $1/r$, so one hundredth of it is at 100 times the distance, \qty{6.0}{m}.
:::

::: answer exr:bsv-solenoid-design
About \qty{1.99}{A}, and about \qty{151}{m} of wire.
:::

::: solution exr:bsv-solenoid-design
The turns on each metre are $n = 1200/\qty{0.30}{m} = \qty{4000}{1/m}$. From @eq:bsv-solenoid, $I = B/(\mu_0 n) = \qty{0.010}{T}/(\const{mu_0} \times \qty{4000}{1/m}) = \qty{1.99}{A}$. Each turn is $\pi \times \qty{0.040}{m} = \qty{0.126}{m}$ long, so the wire is $1200 \times \qty{0.126}{m} = \qty{151}{m}$. The tube is 15 times as long as its radius, and the field at its middle is about one percent below $\mu_0 n I$, @fig:bsv-solenoid-axis.
:::

::: answer exr:bsv-toroid
\qty{2.0}{mT} at the inner edge and \qty{1.67}{mT} at the outer edge, a change of 17 percent.
:::

::: solution exr:bsv-toroid
From @eq:bsv-toroid at $r = \qty{0.10}{m}$, $B = \const{mu_0} \times 500 \times \qty{2.0}{A}/(2\pi \times \qty{0.10}{m}) = \qty{2.0e-3}{T}$. At $r = \qty{0.12}{m}$ the field is smaller by the factor $10/12$: \qty{1.67e-3}{T}. The change, $1 - 10/12 = 0.17$, is the relative width of the ring.
:::

::: answer exr:bsv-curl-check
$\mathbf{J} = (c/\mu_0)\,\hat{\mathbf{z}} = \qty{7.96e5}{A/m^2}$ along $+z$. The divergence is zero.
:::

::: solution exr:bsv-curl-check
By @eq:bsv-curl, the only part is $(\nabla\times\mathbf{B})_z = \partial B_y/\partial x = c$. So $\mathbf{J} = (c/\mu_0)\,\hat{\mathbf{z}}$, and $c/\mu_0 = \qty{1.0}{T/m}/\const{mu_0} = \qty{7.96e5}{A/m^2}$. The divergence is $\partial(cx)/\partial y = 0$, so the field is allowed. It is the field inside a wide slab of current along $z$.
:::

::: answer exr:bsv-not-a-field
(a) Yes, with $\mathbf{J} = 0$. (b) No. (c) Yes, with $\mathbf{J} = (2c/\mu_0)\,\hat{\mathbf{z}}$. (d) No.
:::

::: solution exr:bsv-not-a-field
A magnetic field needs zero divergence. (a) $\nabla\cdot\mathbf{B} = c - c = 0$, and $\nabla\times\mathbf{B} = 0$, so it is a field in a region with no current, as near the middle of four wires. (b) $\nabla\cdot\mathbf{B} = 2c$, so it is not a magnetic field. It has the form of the electric field of a uniform line of charge near its axis. (c) $\nabla\cdot\mathbf{B} = 0$ and $(\nabla\times\mathbf{B})_z = 2c$, so it is the field inside a wire with the uniform current density $2c/\mu_0$, as in @ex:bsv-curl-thick-wire. (d) $\nabla\cdot\mathbf{B} = c$, so it is not a magnetic field.
:::

::: answer exr:bsv-hairpin
(b) \qty{129}{\mu T}, at right angles to the plane of the hairpin.
:::

::: solution exr:bsv-hairpin
(a) Each straight part is a half of a long wire that ends at the foot of the perpendicular from C. By @eq:bsv-finite-wire with $\beta_1 = 0$ and $\beta_2 = 90^\circ$, it gives $\mu_0 I/(4\pi R)$. The half circle gives half of @eq:bsv-loop-centre, $\mu_0 I/(4R)$. At C all three fields point the same way, at right angles to the plane: the current goes round C in one sense along the whole hairpin. The sum is $\frac{\mu_0 I}{2\pi R} + \frac{\mu_0 I}{4R} = \frac{\mu_0 I}{4R}\left(1 + \frac{2}{\pi}\right)$. (b) $\const{mu_0} \times \qty{5.0}{A}/(4 \times \qty{0.020}{m}) = \qty{7.85e-5}{T}$, and the factor $1 + 2/\pi = 1.64$ gives \qty{1.29e-4}{T}.
:::

::: answer exr:bsv-square-loop
\qty{11.3}{\mu T}. The circle inside gives \qty{12.6}{\mu T}, and the circle round it \qty{8.9}{\mu T}.
:::

::: solution exr:bsv-square-loop
Each side is at the distance $a/2$ from the centre and is seen under $\beta = \pm 45^\circ$. By @eq:bsv-finite-wire it gives $\frac{\mu_0 I}{4\pi(a/2)} \times 2\sin 45^\circ = \frac{\sqrt{2}\mu_0 I}{2\pi a}$. The four sides add: $B = \frac{2\sqrt{2}\mu_0 I}{\pi a} = \qty{1.13e-5}{T}$. The circle of radius $a/2$ gives $\mu_0 I/a = \qty{1.26e-5}{T}$, and the circle of radius $a/\sqrt{2}$ gives $\mu_0 I/(\sqrt{2}a) = \qty{8.9e-6}{T}$. The square lies between its two circles, nearer to the inner one, because its sides are nearer to the centre than its corners.
:::

::: answer exr:bsv-two-wires
\qty{80}{\mu T} at M and \qty{20}{\mu T} at P. Both fields are at right angles to the line between the wires and point the same way.
:::

::: solution exr:bsv-two-wires
At M each wire is \qty{5.0}{cm} away and gives $\mu_0 I/(2\pi r) = \qty{40}{\mu T}$. For opposite currents the two fields point the same way between the wires, at right angles to the line between them, so $B = \qty{80}{\mu T}$. At P each wire is \qty{10}{cm} away and gives \qty{20}{\mu T}, at right angles to the line from that wire to P. These two lines make the angles $\pm 30^\circ$ with the line MP, so the two fields make $\pm 60^\circ$ with the line between the wires. Their parts along the line between the wires cancel, and their parts along MP add: $2 \times \qty{20}{\mu T} \times \cos 60^\circ = \qty{20}{\mu T}$, along MP.
:::

::: answer exr:bsv-ampere-balance
About \qty{7.1}{A}. The answer is a little too small, by about one percent.
:::

::: solution exr:bsv-ampere-balance
From @eq:bsv-parallel-force with $I_1 = I_2 = I$, $I^2 = 2\pi d F/(\mu_0 L) = 2\pi \times \qty{0.010}{m} \times \qty{5.0e-4}{N}/(\const{mu_0} \times \qty{0.50}{m}) = \qty{50}{A^2}$, so $I = \qty{7.1}{A}$. A short wire makes a weaker field than a long one, mostly near its ends, so the real wires pull with less force than @eq:bsv-parallel-force gives for the same current. To make \qty{0.50}{mN} the real current must be a little larger. For wires 50 times longer than their distance, the force is two percent smaller, and the current is one percent larger.
:::

::: answer exr:bsv-coax
$B = \mu_0 I r/(2\pi a^2)$ for $r < a$, $\mu_0 I/(2\pi r)$ for $a < r < b$, and 0 for $r > b$. At \qty{2.0}{mm}, \qty{200}{\mu T}. At \qty{5.0}{mm}, zero.
:::

::: solution exr:bsv-coax
By symmetry the field lines are circles round the axis, so take circles of radius $r$ as Amperian loops. Inside the inner wire the loop encloses $I r^2/a^2$, as in @der:bsv-thick-wire. Between the wire and the tube it encloses $I$. Outside the tube it encloses $I - I = 0$, so $B = 0$. At $r = \qty{2.0}{mm}$, $B = \const{mu_0} \times \qty{2.0}{A}/(2\pi \times \qty{2.0e-3}{m}) = \qty{2.0e-4}{T}$. A coaxial cable keeps its field inside, between the wire and the tube.
:::

::: answer exr:bsv-sheet
(a) $\mu_0 K/2$. (b) $\mu_0 K$ between the sheets, zero outside. (c) It is a solenoid cut open along its length and laid flat, with $K = nI$.
:::

::: solution exr:bsv-sheet
(a) The field of each strip of the sheet, a long wire along $x$, is at right angles to $x$. The strips on the two sides of a point add to a field parallel to the sheet, along $-y$ above the sheet and along $+y$ below it, with the same size at the same distance. Take a rectangle in the $yz$ plane with two sides of length $w$ parallel to the sheet, one above and one below. The sides at right angles to the sheet give nothing, so $2Bw = \mu_0 K w$ and $B = \mu_0 K/2$. The size does not depend on the distance from the sheet. (b) Between the sheets the two fields point the same way and add to $\mu_0 K$. Outside they point opposite ways and cancel. (c) A solenoid has the current $nI$ on each metre of its length, going round. Seen in a cut along its axis, its two walls are two sheets with opposite currents. The field is $\mu_0 n I$ inside and zero outside, as in @eq:bsv-solenoid.
:::

::: answer exr:bsv-earth-dipole
About \qty{7.8e22}{A m^2}, and a current of about \qty{2e9}{A}.
:::

::: solution exr:bsv-earth-dipole
On the axis of a dipole, @eq:bsv-dipole-axis gives $B = \mu_0 m/(2\pi R^3)$, so $m = 2\pi R^3 B/\mu_0 = 2\pi \times (\const[3]{R_E_mean})^3 \times \qty{6.0e-5}{T}/\const{mu_0} = \qty{7.8e22}{A m^2}$. A loop of radius $a = \qty{3.5e6}{m}$ needs $I = m/(\pi a^2) = \qty{2.0e9}{A}$. The field of the Earth does come from currents in the liquid iron of the outer core, but they are spread through its volume.
:::

::: answer exr:bsv-cable
About \qty{4}{\mu T}, one tenth of the field of a single wire, \qty{40}{\mu T}.
:::

::: solution exr:bsv-cable
The two wires are at $r - d/2$ and $r + d/2$ from the point, with opposite currents, so the fields subtract: $B = \frac{\mu_0 I}{2\pi}\left(\frac{1}{r - d/2} - \frac{1}{r + d/2}\right) \approx \frac{\mu_0 I d}{2\pi r^2}$. With $d = \qty{5}{mm}$ and $r = \qty{5}{cm}$ this is $\qty{40}{\mu T} \times d/r = \qty{4}{\mu T}$. The field of the pair falls as $1/r^2$, not $1/r$, so it is small a short distance away. Cables carry the current there and back side by side to keep their fields small, so that they do not disturb compasses, sensors and other circuits.
:::

::: answer exr:bsv-loop-axis-max
(a) At $z = \pm R/2$. (c) Within about $0.3R$ of the midpoint.
:::

::: hint exr:bsv-loop-axis-max
(a) With $u = z/R$, $B_z \propto (1 + u^2)^{-3/2}$. Differentiate twice and set the second derivative to zero: you get $1 - 4u^2 = 0$. (b) Near the midpoint the field of each loop is near its point of zero second derivative, and the first derivatives of the two loops cancel by symmetry. So the first, second and third derivatives of the sum are zero at the midpoint. (c) The term of order $z^4$ is $-\frac{144}{125}(z/R)^4$ times the value at the midpoint. Set it to $0.01$: $z \approx 0.305R$. The exact field stays within one percent out to $0.314R$ (@fig:bsv-helmholtz-spacing).
:::
