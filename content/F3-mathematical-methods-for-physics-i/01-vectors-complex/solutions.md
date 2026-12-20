---
title: Solutions
---

## Check yourself

::: answer chk:vec-ready
1. The third side is $\sqrt{6^2 + 8^2} = 10$. The smaller angle is opposite the side 6: $\arctan(6/8) = 36.9^\circ$.
2. $\sin 30^\circ = \tfrac12$, $\cos 60^\circ = \tfrac12$, $\cos 90^\circ = 0$ and $\cos 180^\circ = -1$.
3. $W = Fd = (\qty{20}{N})(\qty{3.0}{m}) = \qty{60}{J}$.
4. $\tau = rF = (\qty{0.80}{m})(\qty{15}{N}) = \qty{12}{N m}$.
5. No number on the number line has a negative square, so no such number can be $x$. @sec:vec-complex adds the number $i$ with $i^2 = -1$, and then $x = 2i$ and $x = -2i$.
:::

::: answer chk:vec-adding
1. The legs are $(3.0,\ 0)$ and $(4.0\cos 60^\circ,\ 4.0\sin 60^\circ) = (2.0,\ 3.46)$ in kilometres. The sum is $(5.0,\ 3.46)\ \mathrm{km}$, of length $\sqrt{25 + 12} = \qty{6.08}{km}$, at $\arctan(3.46/5.0) = 34.7^\circ$ north of east.
2. The sum of two equal forces at the angle $\theta$ has the size $2F\cos(\theta/2)$ (@exr:vec-predict-check). For \qty{5.0}{N}, $\cos(\theta/2) = \tfrac12$ and $\theta = 120^\circ$. For \qty{7.07}{N}, $\cos(\theta/2) = 0.707$ and $\theta = 90^\circ$.
3. Both components are negative, so the vector is in the third quarter of the plane. The angle is $53.1^\circ + 180^\circ = 233.1^\circ$ from the $+x$ axis, or $-126.9^\circ$. The function $\operatorname{atan2}(-4, -3)$ gives $-126.9^\circ$.
:::

::: answer chk:vec-dot-product
1. $\mathbf{a} \cdot \mathbf{b} = 2 + 2 - 4 = 0$, so the angle is $90^\circ$. Both vectors have the length 3.
2. The weight points down, and the displacement points down the slope, at $70^\circ$ to the vertical. So $W = (\qty{200}{N})(\qty{4.0}{m})\cos 70^\circ = \qty{274}{J}$. The same number comes from the weight times the drop in height, $(\qty{4.0}{m})\sin 20^\circ = \qty{1.37}{m}$.
3. The length is $\sqrt{6.94^2 + 6.94^2}\ \mathrm{m/s^2}$, which is $g$, as it must be for a phone at rest. The reading is $(0,\ g\cos\theta,\ g\sin\theta)$ with $\cos\theta = \sin\theta$, so the screen makes $45^\circ$ with the vertical.
:::

::: answer chk:vec-cross-product
1. By @eq:vec-cross-components, $\mathbf{a} \times \mathbf{b} = (0,\ 0,\ 1 \cdot 1 - 2 \cdot 3) = (0,\ 0,\ -5)$. It points along $-z$, so the short turn from $\mathbf{a}$ to $\mathbf{b}$ is clockwise, seen from $+z$. The angles confirm it: $\mathbf{a}$ is at $63.4^\circ$ and $\mathbf{b}$ at $18.4^\circ$.
2. With $\mathbf{a} = (2,\ 0,\ 0)$ and $\mathbf{b} = (0,\ 3,\ 1)$, $\mathbf{a} \times \mathbf{b} = (0,\ -2,\ 6)$, of length $\sqrt{40} = 6.32$. The triangle is half the parallelogram: its area is \qty{3.16}{m^2}.
3. $\boldsymbol{\tau} = \mathbf{r} \times \mathbf{F} = (0,\ 0 \cdot 0 - 0.50 \cdot (-20),\ 0) = (0,\ 10,\ 0)\ \mathrm{N\,m}$. The torque of \qty{10}{N m} points along $+y$: it turns the body about the $y$ axis, from $+z$ toward $+x$.
:::

::: answer chk:vec-three-dimensions
1. $a = \sqrt{4 + 1 + 4} = 3$, so the direction cosines are $\tfrac23$, $-\tfrac13$ and $\tfrac23$. Their squares add to $\tfrac49 + \tfrac19 + \tfrac49 = 1$.
2. Yes. The triple product is $(7,\ 8,\ 9) \cdot \bigl((1,\ 2,\ 3) \times (4,\ 5,\ 6)\bigr) = (7,\ 8,\ 9) \cdot (-3,\ 6,\ -3) = -21 + 48 - 27 = 0$, so the box has no volume. The third vector is $2(4,\ 5,\ 6) - (1,\ 2,\ 3)$.
3. $v = \omega R\cos\lambda = (\qty{464.6}{m/s})\cos 60^\circ = \qty{232}{m/s}$, to the east, along the circle of latitude.
:::

::: answer chk:vec-complex
1. $(2 - i)(1 + 3i) = 2 + 6i - i - 3i^2 = 5 + 5i$. For the quotient, multiply above and below by $1 - 3i$: $(2 - i)(1 - 3i)/10 = (-1 - 7i)/10 = -0.1 - 0.7i$.
2. $\lvert -1 - i \rvert = \sqrt{2}$, and the point is in the third quarter, at $225^\circ$. So $-1 - i = \sqrt{2}\,e^{5\pi i/4} = \sqrt{2}\,e^{-3\pi i/4}$.
3. $e^{2\pi i/3} = -\tfrac12 + i\tfrac{\sqrt{3}}{2}$. Its cube is $e^{2\pi i} = 1$: three turns of $120^\circ$ make one full turn.
:::

::: answer chk:vec-oscillations
1. $2\cos\omega t$ has $\tilde{x} = 2$. Since $\operatorname{Re}(ie^{i\omega t}) = -\sin\omega t$, $-3\sin\omega t$ has $\tilde{x} = 3i$. $\cos(\omega t + \pi/4)$ has $\tilde{x} = e^{i\pi/4}$.
2. The complex amplitudes are $1$ and $i$, and their sum is $1 + i = \sqrt{2}\,e^{i\pi/4}$. So $\cos\omega t - \sin\omega t = \sqrt{2}\cos(\omega t + \pi/4)$.
3. A time derivative multiplies the complex amplitude by $i\omega$, so the velocity has $i\omega\tilde{x} = i(\qty{10}{rad/s})(\qty{2.0}{cm}) = (\qty{0.20}{m/s})\,i$. The largest speed is its length, \qty{0.20}{m/s}, and the velocity is a quarter period ahead of the position.
:::

## Exercises

::: answer exr:vec-predict-check
(b) \qty{60}{N}, \qty{42.4}{N}, \qty{30}{N} and zero.
:::

::: solution exr:vec-predict-check
(a) Put the first pull along $x$ and the second at the angle $\theta$. The sum is $F(1 + \cos\theta,\ \sin\theta)$, and its length squared is $F^2(1 + 2\cos\theta + \cos^2\theta + \sin^2\theta) = 2F^2(1 + \cos\theta)$. With $1 + \cos\theta = 2\cos^2(\theta/2)$, the length is $2F\cos(\theta/2)$ for $\theta$ from $0^\circ$ to $180^\circ$. (b) For $F = \qty{30}{N}$: \qty{60}{N} at $0^\circ$, $60\cos 45^\circ = \qty{42.4}{N}$ at $90^\circ$, $60\cos 60^\circ = \qty{30}{N}$ at $120^\circ$ and zero at $180^\circ$. At $120^\circ$ the sum has the size of each pull, which most predictions miss.
:::

::: answer exr:vec-hiker
\qty{1.21}{km} at $24.5^\circ$ north of east.
:::

::: solution exr:vec-hiker
Take $x$ to the east and $y$ to the north, in kilometres. The legs are $(0,\ 2.0)$, $(3.0\cos 30^\circ,\ -3.0\sin 30^\circ) = (2.60,\ -1.50)$ and $(-1.5,\ 0)$. The sum is $(1.10,\ 0.50)\ \mathrm{km}$, of length $\sqrt{1.10^2 + 0.50^2} = \qty{1.21}{km}$, at $\arctan(0.50/1.10) = 24.5^\circ$ north of east. On a drawing at \qty{1}{cm} for \qty{0.5}{km}, the line from start to end is about \qty{2.4}{cm} long.
:::

::: answer exr:vec-sign
$T_1 = \qty{87.8}{N}$ in the cable at $30^\circ$ and $T_2 = \qty{107.6}{N}$ in the cable at $45^\circ$. The steeper cable carries more.
:::

::: solution exr:vec-sign
Take $x$ to the right and $y$ up. The cable at $30^\circ$ pulls with $T_1(-\cos 30^\circ,\ \sin 30^\circ)$, the cable at $45^\circ$ with $T_2(\cos 45^\circ,\ \sin 45^\circ)$, and the weight is $(0,\ -120)\ \mathrm{N}$. By @eq:vec-equilibrium, the $x$ components give $T_1\cos 30^\circ = T_2\cos 45^\circ$, so $T_2 = 1.225\,T_1$. The $y$ components give $T_1\sin 30^\circ + T_2\sin 45^\circ = \qty{120}{N}$, so $T_1(0.500 + 0.866) = \qty{120}{N}$ and $T_1 = \qty{87.8}{N}$, $T_2 = \qty{107.6}{N}$. The two horizontal parts must cancel. The steeper cable has the smaller cosine, so it needs the larger tension for the same horizontal part. Both tensions are less than the weight, because both cables are steep. As the cables become flat, the tensions grow without limit.
:::

::: answer exr:vec-plane-wind
(a) $13.9^\circ$ west of north. (b) \qty{242.7}{km/h} and \qty{2.06}{h}.
:::

::: solution exr:vec-plane-wind
The wind from the west blows to the east, $\mathbf{u} = (60,\ 0)\ \mathrm{km/h}$, with $x$ to the east and $y$ to the north. The aircraft points at the angle $\beta$ west of north, so its velocity through the air is $250(-\sin\beta,\ \cos\beta)$. By @eq:vec-relative-velocity, the $x$ component over the ground is $60 - 250\sin\beta$, and it must be zero: $\sin\beta = 0.24$ and $\beta = 13.9^\circ$. The speed over the ground is $250\cos\beta = \qty{242.7}{km/h}$, and \qty{500}{km} takes $500/242.7 = \qty{2.06}{h}$. The wind costs about 4 minutes on this flight.
:::

::: answer exr:vec-slope-push
$P = \qty{71.4}{N}$ and $N = \qty{208.8}{N}$.
:::

::: solution exr:vec-slope-push
Take $x$ down the slope and $y$ out of the slope, as in @eq:vec-slope, with $\alpha = 20^\circ$ and $mg = \qty{196.2}{N}$. (a) The weight is $(mg\sin\alpha,\ -mg\cos\alpha) = (67.1,\ -184.4)\ \mathrm{N}$. The horizontal push points into the hill, so it has the components $(-P\cos\alpha,\ -P\sin\alpha)$. The normal force is $(0,\ N)$. (b) The $x$ components give $P\cos\alpha = mg\sin\alpha$, so $P = mg\tan\alpha = \qty{71.4}{N}$. The $y$ components give $N = mg\cos\alpha + P\sin\alpha = 184.4 + 24.4 = \qty{208.8}{N}$. The push presses the box into the slope, so the normal force is larger than $mg\cos\alpha$.
:::

::: answer exr:vec-work-components
$W = \qty{12}{J}$, at $45.6^\circ$.
:::

::: solution exr:vec-work-components
By @eq:vec-dot-components, $W = \mathbf{F} \cdot \mathbf{d} = 4 \cdot 3 + (-2) \cdot 1 + 1 \cdot 2 = \qty{12}{J}$. The lengths are $F = \sqrt{21} = \qty{4.58}{N}$ and $d = \sqrt{14} = \qty{3.74}{m}$, so $\cos\theta = 12/(4.58 \times 3.74) = 0.700$ and $\theta = 45.6^\circ$.
:::

::: answer exr:vec-cube-angles
(a) $54.7^\circ$. (b) $70.5^\circ$, or its supplement $109.5^\circ$. (c) $35.3^\circ$.
:::

::: solution exr:vec-cube-angles
Take a cube of edge 1 with a corner at the origin. (a) The diagonal $(1,\ 1,\ 1)$ and the edge $(1,\ 0,\ 0)$ give $\cos\theta = 1/\sqrt{3}$, so $\theta = 54.7^\circ$. (b) A second diagonal goes from $(1,\ 0,\ 0)$ to $(0,\ 1,\ 1)$, along $(-1,\ 1,\ 1)$. The dot product with $(1,\ 1,\ 1)$ is 1, so $\cos\theta = 1/3$ and $\theta = 70.5^\circ$. The two lines also make the supplement, $109.5^\circ$: the angle of the bonds of methane in @ex:vec-methane. (c) The face diagonal $(1,\ 1,\ 0)$ gives $\cos\theta = 2/(\sqrt{3}\sqrt{2}) = 0.816$ and $\theta = 35.3^\circ$.
:::

::: answer exr:vec-door
(a) \qty{27.0}{N m} and \qty{13.5}{N m}. (b) \qty{23.4}{N m}. (c) \qty{0.667}{m}. Each torque points along the hinge line, up out of the page.
:::

::: solution exr:vec-door
Take $x$ along the door from the hinges and $y$ in the direction of the pushes, so that $z$ points up out of the page. (a) At the free edge, $\tau = rF = (\qty{0.90}{m})(\qty{30}{N}) = \qty{27.0}{N m}$; at the middle, $(\qty{0.45}{m})(\qty{30}{N}) = \qty{13.5}{N m}$. (b) At $60^\circ$ to the door, only the part $F\sin 60^\circ$ turns it: $\tau = (\qty{27.0}{N m})(0.866) = \qty{23.4}{N m}$. (c) The torque is largest for a push at a right angle, so the shortest distance is $r = \tau/F = \qty{0.667}{m}$ from the hinges. In each case $\mathbf{r} \times \mathbf{F}$ points along $+z$, and the door turns counterclockwise, seen from above.
:::

::: answer exr:vec-cross-check
(a) $(2,\ -7,\ -3)$. (b) $\sqrt{62}/2 = 3.94$. (c) $(-2,\ 7,\ 3)$.
:::

::: solution exr:vec-cross-check
(a) By @eq:vec-cross-components, $\mathbf{a} \times \mathbf{b} = (1 \cdot 3 - (-1)(-1),\ (-1) \cdot 1 - 2 \cdot 3,\ 2 \cdot (-1) - 1 \cdot 1) = (2,\ -7,\ -3)$. The dot products are $(2,\ -7,\ -3) \cdot (2,\ 1,\ -1) = 4 - 7 + 3 = 0$ and $(2,\ -7,\ -3) \cdot (1,\ -1,\ 3) = 2 + 7 - 9 = 0$. (b) $\lvert \mathbf{a} \times \mathbf{b} \rvert = \sqrt{4 + 49 + 9} = \sqrt{62} = 7.87$ is the area of the parallelogram, so the triangle has $3.94$. (c) $\mathbf{b} \times \mathbf{a} = -\mathbf{a} \times \mathbf{b} = (-2,\ 7,\ 3)$.
:::

::: answer exr:vec-lagrange
(c) $\lvert \mathbf{a} \times \mathbf{b} \rvert = \sqrt{108} = 10.4$, and the angle is $60^\circ$.
:::

::: solution exr:vec-lagrange
(a) $\lvert \mathbf{a} \times \mathbf{b} \rvert^2 + (\mathbf{a} \cdot \mathbf{b})^2 = a^2b^2\sin^2\theta + a^2b^2\cos^2\theta = a^2b^2$. (b) In @exr:vec-cross-check, $\lvert \mathbf{a} \times \mathbf{b} \rvert^2 = 62$, $\mathbf{a} \cdot \mathbf{b} = 2 - 1 - 3 = -2$, $a^2 = 6$ and $b^2 = 11$. Then $62 + 4 = 66 = 6 \times 11$. (c) $\lvert \mathbf{a} \times \mathbf{b} \rvert^2 = 144 - 36 = 108$, so $\lvert \mathbf{a} \times \mathbf{b} \rvert = 10.4$. The angle has $\cos\theta = 6/12 = \tfrac12$, so $\theta = 60^\circ$, and $12\sin 60^\circ = 10.4$ agrees.
:::

::: answer exr:vec-copper-cell
(a) $V = a^3/4 = \qty{1.1810e-29}{m^3}$. (b) $\rho = \qty{8934}{kg/m^3}$, 0.3 percent below the measured value.
:::

::: solution exr:vec-copper-cell
(a) $\mathbf{e}_2 \times \mathbf{e}_3 = \tfrac{a^2}{4}(0 \cdot 0 - 1 \cdot 1,\ 1 \cdot 1 - 1 \cdot 0,\ 1 \cdot 1 - 0 \cdot 1) = \tfrac{a^2}{4}(-1,\ 1,\ 1)$. Then $\mathbf{e}_1 \cdot (\mathbf{e}_2 \times \mathbf{e}_3) = \tfrac{a^3}{8}(0 + 1 + 1) = a^3/4$. With $a = \qty{0.3615e-9}{m}$, $V = \qty{1.1810e-29}{m^3}$. A cube holds four atoms, one from its eight corners and three from its six faces, so a quarter of the cube for one atom agrees. (b) $\rho = m/V = (\qty{1.0552e-25}{kg})/(\qty{1.1810e-29}{m^3}) = \qty{8934}{kg/m^3}$. The measured density is 0.3 percent higher. The lattice edge is measured at room temperature with X-rays, and a real crystal has some empty sites and impurities, so agreement to a few parts in a thousand is what we can expect.
:::

::: answer exr:vec-complex-sums
(a) $4 + 2i$, $11 - 2i$ and $-1 + 2i$. (b) $5$ at $53.1^\circ$, $\sqrt{5}$ at $-63.4^\circ$, $\sqrt{125}$ at $-10.3^\circ$. (c) $2e^{i\pi/3}$, and the sixth power is 64.
:::

::: solution exr:vec-complex-sums
(a) $z_1 + z_2 = 4 + 2i$. $z_1 z_2 = 3 - 6i + 4i - 8i^2 = 11 - 2i$. $z_1/z_2 = (3 + 4i)(1 + 2i)/5 = (3 + 6i + 4i - 8)/5 = -1 + 2i$. (b) $\lvert z_1 \rvert = 5$ and $\arg z_1 = \arctan(4/3) = 53.1^\circ$. $\lvert z_2 \rvert = \sqrt{5} = 2.24$ and $\arg z_2 = \arctan(-2) = -63.4^\circ$. $\lvert z_1 z_2 \rvert = \sqrt{121 + 4} = 11.18 = 5 \times 2.24$, and $\arg(z_1 z_2) = \arctan(-2/11) = -10.3^\circ = 53.1^\circ - 63.4^\circ$. (c) $\lvert 1 + i\sqrt{3} \rvert = 2$ and the argument is $\arctan\sqrt{3} = 60^\circ$, so $1 + i\sqrt{3} = 2e^{i\pi/3}$. By @eq:vec-product, the sixth power is $2^6 e^{2\pi i} = 64$. Six multiplications by hand give the same, with more work.
:::

::: answer exr:vec-speakers
\qty{0.346}{Pa}, \qty{0.200}{Pa} and zero. The amplitude is that of one speaker for $\delta = 120^\circ$.
:::

::: solution exr:vec-speakers
The complex amplitudes are $p_0$ and $p_0 e^{-i\delta}$, with $p_0 = \qty{0.20}{Pa}$. Two arrows of equal length at the angle $\delta$ add to an arrow of length $2p_0\cos(\delta/2)$, as in @exr:vec-predict-check. This gives $(\qty{0.40}{Pa})\cos 30^\circ = \qty{0.346}{Pa}$ for $60^\circ$, $(\qty{0.40}{Pa})\cos 60^\circ = \qty{0.200}{Pa}$ for $120^\circ$ and zero for $180^\circ$. The two arrows and the sum make a triangle with three equal sides when $\delta = 120^\circ$, and again for $240^\circ$.
:::

::: answer exr:vec-lab-calibrate
(a) $s_z = 1.0041$ and $b_z = \qty{0.08}{m/s^2}$. (b) $b_y = \qty{-0.05}{m/s^2}$ and $s_y = 0.998$. (c) $29.86^\circ$ before and $30.50^\circ$ after the correction.
:::

::: solution exr:vec-lab-calibrate
(a) Screen up, the true $a_z$ is $+g$; screen down, it is $-g$. So $9.93 = s_z g + b_z$ and $-9.77 = -s_z g + b_z$, in metres per second squared. Half the sum gives $b_z = 0.08$, and half the difference gives $s_z g = 9.85$, so $s_z = 9.85/g = 1.0041$. (b) In P1 and P2 the true $a_y$ is zero, and both read $-0.05$, so $b_y = -0.05$. In P3 the true $a_y$ is $g$, so $s_y = (9.74 + 0.05)/g = 0.998$. In the same way, P1 and P3 give $b_x = 0.03$. (c) The raw reading of P4 gives $\tan\alpha = 4.92/8.57$ and $\alpha = 29.86^\circ$. The corrected components are $a_y = (4.92 + 0.05)/0.998 = 4.98$ and $a_z = (8.57 - 0.08)/1.0041 = 8.46$, and they give $\alpha = 30.50^\circ$. The correction moves the angle by $0.6^\circ$, onto the protractor reading. The two offsets give about $0.25^\circ$ each, and the two scales give the rest.
:::

::: answer exr:vec-de-moivre
$\cos 3\theta = 4\cos^3\theta - 3\cos\theta$ and $\sin 3\theta = 3\sin\theta - 4\sin^3\theta$.
:::

::: solution exr:vec-de-moivre
(a) Write $c = \cos\theta$ and $s = \sin\theta$. Then $(c + is)^3 = c^3 + 3ic^2 s - 3cs^2 - is^3$, and $e^{3i\theta} = \cos 3\theta + i\sin 3\theta$. The real parts give $\cos 3\theta = c^3 - 3cs^2 = c^3 - 3c(1 - c^2) = 4c^3 - 3c$. The imaginary parts give $\sin 3\theta = 3c^2 s - s^3 = 3(1 - s^2)s - s^3 = 3s - 4s^3$. (b) At $60^\circ$, $c = \tfrac12$ and $s = \tfrac{\sqrt{3}}{2}$. Then $4c^3 - 3c = \tfrac12 - \tfrac32 = -1 = \cos 180^\circ$, and $3s - 4s^3 = \tfrac{3\sqrt{3}}{2} - \tfrac{3\sqrt{3}}{2} = 0 = \sin 180^\circ$.
:::

::: answer exr:vec-go-forces
(a) \qty{36.1}{N} at $226.1^\circ$. (b) Zero, to about $10^{-16}$ of \qty{1}{N}. (c) \qty{11.17}{N} at $16.9^\circ$.
:::

::: solution exr:vec-go-forces
The package `examples/F3/holdforce` does the three parts, and its tests check the answers below. Its function `Hold(f, deg)` takes the sizes and the angles of the pulls and returns the size and the angle of the holding force. Its body is the listing below; `Star(n)` makes the $n$ pulls of (b).

```go file=examples/F3/holdforce/holdforce.go region=hold
var x, y float64
for k := range f {
    t := deg[k] * math.Pi / 180
    x += f[k] * math.Cos(t)
    y += f[k] * math.Sin(t)
}
a := math.Atan2(-y, -x) * 180 / math.Pi
if a < 0 {
    a += 360
}
return math.Hypot(x, y), a
```

(a) `Hold` gives \qty{36.06}{N} at $226.1^\circ$, as in @ex:vec-third-rope. (b) The $N$ arrows of equal length at equal angles close into a polygon with $N$ sides, so the sum is zero, and no holding force is needed. The function gives sizes near $10^{-16}$, the rounding error of numbers with 16 digits. Its angle has no meaning. (c) The sum of the pulls is $(-10.69,\ -3.25)\ \mathrm{N}$, so the holding force is $(10.69,\ 3.25)\ \mathrm{N}$: \qty{11.17}{N} at $16.9^\circ$. A drawing at \qty{1}{cm} for \qty{5}{N} closes the four arrows with an arrow of about \qty{2.2}{cm}.
:::

::: answer exr:vec-three-phase
(a) $V_0$, $V_0 e^{-2\pi i/3}$ and $V_0 e^{-4\pi i/3}$. (c) $\sqrt{3}\,V_0 = \qty{563}{V}$, and \qty{398}{V} after division by $\sqrt{2}$.
:::

::: solution exr:vec-three-phase
(a) Each phase is a third of a period, $2\pi/3$, behind the one before, so the complex amplitudes are $V_0$, $V_0 e^{-2\pi i/3}$ and $V_0 e^{-4\pi i/3}$. (b) The three arrows have equal length and point at $120^\circ$ to each other. Head to tail they make a triangle with three equal sides, which closes, so their sum is zero. By @eq:vec-add-oscillations the sum of the three voltages is then zero at every time. (c) $1 - e^{-2\pi i/3} = 1 + \tfrac12 + i\tfrac{\sqrt{3}}{2}$, of length $\sqrt{9/4 + 3/4} = \sqrt{3}$. So the voltage between two lines has the amplitude $\sqrt{3} \times \qty{325}{V} = \qty{563}{V}$, and $563/\sqrt{2} = \qty{398}{V}$. A single phase gives $325/\sqrt{2} = \qty{230}{V}$. The labels of the two kinds of socket read \qty{230}{V} and \qty{400}{V}.
:::

::: answer exr:vec-earth-area
(a) \qty{1.9246e20}{m^2}. (b) \qty{7.0297e22}{m^2}. (c) $\pi ab = \qty{7.0298e22}{m^2}$; the two agree to 1 part in $10^5$.
:::

::: solution exr:vec-earth-area
In a short time $\mathrm{d}t$ the line from the Sun sweeps the thin triangle with the sides $\mathbf{r}$ and $\mathbf{v}\,\mathrm{d}t$. Its area is half the length of $\mathbf{r} \times \mathbf{v}\,\mathrm{d}t$, so the rate is $h/2$. (a) In one day, $\tfrac12(\qty{4.4551e15}{m^2/s})(\qty{86400}{s}) = \qty{1.9246e20}{m^2}$. (b) In one year, $365.256$ times as much: \qty{7.0297e22}{m^2}. (c) $b = a\sqrt{1 - 0.0167^2} = \qty{1.49577e11}{m}$, and $\pi ab = \qty{7.0298e22}{m^2}$. The difference is smaller than the rounding of $h$. The constant $h$ is Kepler's second law, and the area of one orbit fixes the year.
:::

::: answer exr:vec-slow-boat
(c) The least drift is \qty{139}{m}, and the crossing takes \qty{92}{s}. Pointed straight across, the boat drifts \qty{160}{m} in \qty{80}{s}.
:::

::: hint exr:vec-slow-boat
The tip of $\mathbf{u} + \mathbf{v}$ moves on a circle when $\mathbf{v}$ turns. The path with the least drift is the steepest line from the start to a point of this circle. That line touches the circle.
:::

::: solution exr:vec-slow-boat
(a) By @eq:vec-relative-velocity the velocity over the bed is $\mathbf{u} + \mathbf{v}$. Draw $\mathbf{u}$ from the start. The boat can point in any direction, so $\mathbf{v}$ can be any arrow of length $v$ from the tip of $\mathbf{u}$, and its tip lies on the circle of radius $v$ round the tip of $\mathbf{u}$. (b) The boat moves along $\mathbf{u} + \mathbf{v}$, and it drifts least when this arrow is steepest, at the largest angle $\phi$ to the bank. The circle is inside the angle between the two lines from the start that touch it. A line that touches a circle is at a right angle to the radius at that point, so the triangle with the sides $\mathbf{u}$, $\mathbf{v}$ and $\mathbf{u} + \mathbf{v}$ has its right angle between $\mathbf{v}$ and $\mathbf{u} + \mathbf{v}$. Then $\sin\phi = v/u$, and the boat points at a right angle to its path. (c) $\sin\phi = \tfrac12$, so $\phi = 30^\circ$. The speed along the path is $\sqrt{u^2 - v^2} = \qty{1.732}{m/s}$, and the path is $w/\sin\phi = \qty{160}{m}$ long. The crossing takes $160/1.732 = \qty{92.4}{s}$, and the drift is $w/\tan\phi = \qty{138.6}{m}$. Pointed straight across, the boat crosses in $w/v = \qty{80}{s}$ and drifts $u \times \qty{80}{s} = \qty{160}{m}$. The best path costs \qty{12}{s} and saves \qty{21}{m} of drift.
:::

::: answer exr:vec-hanoi-latitude
At $20^\circ$ to $50^\circ$ of latitude, the ground moves about 300 to \qty{440}{m} in one second. The orbit moves the Earth about \qty{30}{km} in one second, some 70 times as far.
:::

::: solution exr:vec-hanoi-latitude
<!-- phb:allow U008 the radius of the orbit of the Earth, not the constant au -->
By @eq:vec-omega-cross-r, the ground moves at $\omega R\cos\lambda = (\qty{465}{m/s})\cos\lambda$: \qty{434}{m/s} at Hanoi, $\lambda = 21^\circ$, and \qty{300}{m/s} at $50^\circ$. The orbit has the radius $r = \qty{1.50e11}{m}$ and the period of one year, \qty{3.16e7}{s}, so the Earth moves at $2\pi r/(\qty{3.16e7}{s}) \approx \qty{30}{km/s}$. At Hanoi the ratio is $29.8/0.434 \approx 69$. A body feels a change of velocity, and not the velocity itself. Both velocities turn slowly: the accelerations are $\omega^2 R\cos\lambda \approx \qty{0.03}{m/s^2}$ for the rotation and $v^2/r \approx \qty{0.006}{m/s^2}$ for the orbit. The Sun also pulls on you as on the Earth, so you fall round the Sun together with the ground.
:::

::: answer exr:vec-rotation-two-ways
(a) $(a_x\cos\varphi - a_y\sin\varphi,\ a_x\sin\varphi + a_y\cos\varphi)$. (c) A turn keeps lengths and dot products, so it keeps angles.
:::

::: hint exr:vec-rotation-two-ways
For (c), write the dot product of $\mathbf{a}$ and $\mathbf{b}$ as the real part of $(a_x + ia_y)(b_x - ib_y)$.
:::

::: solution exr:vec-rotation-two-ways
(a) $(a_x + ia_y)(\cos\varphi + i\sin\varphi) = (a_x\cos\varphi - a_y\sin\varphi) + i(a_x\sin\varphi + a_y\cos\varphi)$. The real part is the new $x$ component, and the imaginary part is the new $y$ component. (b) With complex numbers, $(ze^{i\alpha})e^{i\beta} = ze^{i(\alpha + \beta)}$ by @eq:vec-product. With the rule of (a), the first turn gives $a_x' = a_x\cos\alpha - a_y\sin\alpha$ and $a_y' = a_x\sin\alpha + a_y\cos\alpha$. The second turn gives
$$ a_x'' = a_x(\cos\alpha\cos\beta - \sin\alpha\sin\beta) - a_y(\sin\alpha\cos\beta + \cos\alpha\sin\beta) , $$
and $a_y''$ in the same way. By @eq:vec-addition-formulas, the two brackets are $\cos(\alpha + \beta)$ and $\sin(\alpha + \beta)$, which is the turn by $\alpha + \beta$. The complex numbers do in one line what the components do in four. (c) $\lvert ze^{i\varphi} \rvert = \lvert z \rvert\,\lvert e^{i\varphi} \rvert = \lvert z \rvert$, so the length stays. Write $z_a = a_x + ia_y$, $z_b = b_x + ib_y$ and $\bar{z}_b = b_x - ib_y$. The real part of $z_a\bar{z}_b$ is $a_x b_x + a_y b_y = \mathbf{a} \cdot \mathbf{b}$. After the turn, $z_a e^{i\varphi}\,\overline{z_b e^{i\varphi}} = z_a\bar{z}_b\,e^{i\varphi}e^{-i\varphi} = z_a\bar{z}_b$, so the dot product stays. By @eq:vec-angle, the angle between two vectors depends only on their lengths and their dot product, so a turn keeps every angle. A turned drawing has the same shape.
:::
