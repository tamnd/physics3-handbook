---
title: Solutions
---

## Check yourself

::: answer chk:pol-ready
1. The first sheet passes half, \qty{4.0}{W/m^2}. The second passes $4.0\cos^2 30^\circ = \qty{3.0}{W/m^2}$.
2. The two parts are equal and in step, so $\mathbf{E}$ swings along the line at $45^\circ$ between the $x$ and $y$ axes. The amplitude is $\sqrt{2}\,E_0$.
3. $i = e^{i\pi/2}$, $-1 = e^{i\pi}$ and $(1 + i)/\sqrt{2} = e^{i\pi/4}$. $\lvert 3 + 4i \rvert = 5$ and $(1 + i)(1 - i) = 2$.
4. $\mathsf{A}\mathsf{B}$ has the rows $(\tfrac12,\ \tfrac12)$ and $(0,\ 0)$. $\mathsf{B}\mathsf{A}$ has the rows $(\tfrac12,\ 0)$ and $(\tfrac12,\ 0)$. The two products differ.
5. The optical path is $nd = \qty{1.515}{mm}$. The glass holds $nd/\lambda = 1.515 \times 10^{-3}/633 \times 10^{-9} = 2393$ wavelengths.
:::

::: answer chk:pol-states
1. Linear along $y$, with the amplitude \qty{5}{V/m}.
2. $\cos^2 60^\circ = 0.25$.
3. Clockwise. This book calls it right circular light.
4. $P = (60 - 20)/(60 + 20) = 0.50$.
:::

::: answer chk:pol-polarizers
1. $10\cos^2 60^\circ = \qty{2.5}{W/m^2}$.
2. The extinction ratio is $0.80/0.002 = 400$. The sheet passes $(0.80 + 0.002)/2 = 0.401$ of unpolarized light.
3. $T_1T_2 = 0.80 \times 0.002 = 0.0016$.
4. The last element of the pixel is a polarizer. Whatever passes it leaves along its axis, and the voltage only sets how much passes.
:::

::: answer chk:pol-jones
1. $(1,\ -1)/\sqrt{2}$, and $(1,\ -i)/\sqrt{2}$.
2. The ratio $J_y/J_x = -2i$ is imaginary but not $\pm i$, so the light is elliptical, with $E_{0y} = 2E_{0x}$ and $\delta = -90^\circ$. The axes of the ellipse lie along $x$ and $y$. The imaginary part is negative, so the light is left elliptical and turns anticlockwise.
3. $\mathsf{P}(45^\circ)$ has all four entries $\tfrac12$. It sends $(1,\ i)/\sqrt{2}$ to $\tfrac{1 + i}{2\sqrt{2}}(1,\ 1) = e^{i\pi/4}\,\tfrac12(1,\ 1)$. This is linear light at $45^\circ$, and $\lvert\mathbf{J}\rvert^2 = \tfrac12$.
4. $\mathsf{R}(\alpha)(1,\ i) = (\cos\alpha - i\sin\alpha,\ \sin\alpha + i\cos\alpha) = (e^{-i\alpha},\ ie^{-i\alpha})$. Only a common phase changes, so the light stays right circular. A circle turned by any angle is the same circle.
:::

::: answer chk:pol-birefringence
1. In calcite $n_\mathrm{e} < n_\mathrm{o}$, so the extraordinary wave is faster. In quartz $n_\mathrm{o} < n_\mathrm{e}$, so the ordinary wave is faster.
2. $1/n^2 = 0.75/1.54261^2 + 0.25/1.55165^2$, so $n = 1.5449$.
3. Along the optic axis both waves have the index $n_\mathrm{o}$, and @eq:pol-walk-off gives $\rho = 0$ for $\theta = 0$. The two waves stay together and make one image.
4. $\Gamma/2\pi = 0.17221 \times 0.10 \times 10^{-3}/589.3 \times 10^{-9} = 29.2$ waves.
:::

::: answer chk:pol-wave-plates
1. With the fast axis along $x$, the light stays linear along $x$. With the fast axis at $45^\circ$, it leaves right circular.
2. $2 \times 30^\circ - 10^\circ = 50^\circ$.
3. By @eq:pol-crossed-plate, $\sin^2 90^\circ \sin^2 30^\circ = 0.25$. At $0^\circ$, $\sin^2 0^\circ = 0$, and no light passes.
4. Each colour now passes $1 - T$, so the plate shows the complementary colour, blue.
:::

::: answer chk:pol-nature
1. $P(45^\circ) = 0.50/1.50 = 0.33$.
2. In the band $90^\circ$ from the Sun, which runs from the north through the point overhead to the south. The field swings along the band, at a right angle to the plane through the Sun, that point of the sky and the eye. Overhead it swings north and south.
3. Linear glasses mix the two pictures when you tilt your head. A circle turned by any angle is the same circle, so circular light keeps the two pictures apart at every tilt.
:::

## States of polarization

::: answer exr:pol-identify
(a) Linear at $-45^\circ$, with the amplitude \qty{2.8}{V/m}. (b) Left circular. (c) Right elliptical, with the major axis along $x$ and $E_{0y} = E_{0x}/3$. (d) Linear along $y$.
:::

::: solution exr:pol-identify
(a) $-2\cos(\omega t - kz) = 2\cos(\omega t - kz + 180^\circ)$, so $\delta = 180^\circ$. The light is linear at $-45^\circ$, with the amplitude $2\sqrt{2} = \qty{2.8}{V/m}$.

(b) $4\sin(\omega t - kz) = 4\cos(\omega t - kz - 90^\circ)$, so $\delta = -90^\circ$ with equal amplitudes. The light is left circular.

(c) $\delta = +90^\circ$ and $E_{0y} = E_{0x}/3$. The light is right elliptical, with the axes of the ellipse along $x$ and $y$ and the major axis along $x$.

(d) Only the $y$ part is present, so the light is linear along $y$. A phase of the $y$ part on its own only moves the start of the clock.
:::

::: answer exr:pol-ellipse-read
(a) $E_{0x} = \qty{3.0}{V/m}$ and $E_{0y} = \qty{2.0}{V/m}$. (b) $\lvert\sin\delta\rvert = 0.50$. (c) $\delta = 30^\circ$. (d) $\psi = 32.2^\circ$.
:::

::: solution exr:pol-ellipse-read
(a) The rectangle gives $E_{0x} = \qty{3.0}{V/m}$ and $E_{0y} = \qty{2.0}{V/m}$.

(b) At $z = 0$, $E_x = 0$ when $\omega t = \pm 90^\circ$. Then $E_y = E_{0y}\cos(\pm 90^\circ + \delta) = \mp E_{0y}\sin\delta$. The crossings are at $\pm 1.0$, so $\lvert\sin\delta\rvert = 1.0/2.0 = 0.50$.

(c) The tip turns clockwise, so $\sin\delta > 0$, and $\delta$ is $30^\circ$ or $150^\circ$. The major axis lies in the first and the third quadrants, so $E_x$ and $E_y$ are large with the same sign at the same time. This needs $\cos\delta > 0$, so $\delta = 30^\circ$.

(d) $\tan 2\psi = 2 \times 3.0 \times 2.0 \times \cos 30^\circ/(9.0 - 4.0) = 2.08$, so $2\psi = 64.3^\circ$ and $\psi = 32.2^\circ$.
:::

::: answer exr:pol-helix
(a) $\mathbf{E} = E_0(\cos kz,\ \sin kz)$, a right-handed helix of pitch $\lambda$. (b) $\mathbf{E} = E_0(\cos\omega t,\ -\sin\omega t)$, clockwise for the receiver. (c) The field depends only on $\omega t - kz$.
:::

::: solution exr:pol-helix
(a) At $t = 0$, $\mathbf{E} = E_0(\cos kz,\ \sin kz)$. The field makes the angle $kz$ with the $x$ axis. As $z$ grows, it turns from $x$ toward $y$, which is the turn of a right-handed screw that moves along $+z$. One full turn needs $kz = 2\pi$, so the pitch is $\lambda$.

(b) At $z = 0$, $\mathbf{E} = E_0(\cos\omega t,\ -\sin\omega t)$, at the angle $-\omega t$. It turns from $x$ toward $-y$. The receiver looks along $-z$ and sees $x$ to the right and $y$ up, so the turn is clockwise.

(c) The field depends only on $\omega t - kz$. At the time $t + \Delta t$ the pattern is the one at $t$, moved by $c\,\Delta t$ along $z$. A helix moved along its axis looks like the same helix turned, so at a fixed point the field turns.
:::

::: answer exr:pol-mixture
(a) $I_\mathrm{max} = I_\mathrm{u}/2 + I_\mathrm{p}$ and $I_\mathrm{min} = I_\mathrm{u}/2$. (c) 0.66 of the light is linear, and 0.34 is unpolarized.
:::

::: solution exr:pol-mixture
(a) The unpolarized part gives $I_\mathrm{u}/2$ at every angle. The linear part gives $I_\mathrm{p}$ at its best angle and 0 at a right angle to it. So $I_\mathrm{max} = I_\mathrm{u}/2 + I_\mathrm{p}$ and $I_\mathrm{min} = I_\mathrm{u}/2$.

(b) $I_\mathrm{max} - I_\mathrm{min} = I_\mathrm{p}$ and $I_\mathrm{max} + I_\mathrm{min} = I_\mathrm{u} + I_\mathrm{p}$, and @eq:pol-degree gives $P = I_\mathrm{p}/(I_\mathrm{p} + I_\mathrm{u})$.

(c) The fraction 0.66 of the irradiance is linear, and 0.34 is unpolarized.
:::

## Polarizers and Malus's law

::: answer exr:pol-many-sheets
(a) 0.250, 0.422, 0.605 and 0.781. (b) 0.921 for $N = 30$. (c) 0.050.
:::

::: solution exr:pol-many-sheets
(a) The light meets each sheet at $90^\circ/N$ to its axis, so each sheet passes $\cos^2(90^\circ/N)$, and $N$ sheets pass $\cos^{2N}(90^\circ/N)$. This gives 0.250, 0.422, 0.605 and 0.781 for $N = 2$, 3, 5 and 10.

(b) With $x = \pi/(2N)$, $\ln\cos x \approx -x^2/2$. So the logarithm of the fraction is about $2N \times (-\pi^2/8N^2) = -\pi^2/(4N)$. For $N = 30$, $e^{-0.0822} = 0.921$, which agrees with $\cos^{60}(3^\circ) = 0.921$.

(c) $0.76^{10} \times 0.781 = 0.050$. Each real sheet loses \qty{24}{\%} of the light along its axis, and ten such losses are worse than the turn. With these sheets the best stack has three sheets and passes 0.185.
:::

::: answer exr:pol-real-pair
(b) 0.289, 0.145 and 0.00076, against 0.5, 0.25 and 0 for ideal sheets.
:::

::: solution exr:pol-real-pair
(a) Behind the first sheet, the irradiance is $T_1I_\mathrm{u}/2$ along its axis and $T_2I_\mathrm{u}/2$ across it. The second sheet meets the first part at $\theta$ and the second part at $90^\circ - \theta$. @eq:pol-malus-real gives $\tfrac12 T_1 I_\mathrm{u}(T_1\cos^2\theta + T_2\sin^2\theta) + \tfrac12 T_2 I_\mathrm{u}(T_1\sin^2\theta + T_2\cos^2\theta)$, which is the result.

(b) At $0^\circ$, $0.289$, against 0.5 for ideal sheets. At $45^\circ$, $(T_1 + T_2)^2/4 = 0.145$, against 0.25. At $90^\circ$, $T_1T_2 = 0.00076$, against 0.
:::

::: answer exr:pol-sunglasses
(a) 0.10 of the glare and 0.50 of the light from the trees. (b) 5. (c) The sheets then pass up to 0.90 of the glare.
:::

::: solution exr:pol-sunglasses
(a) By @eq:pol-degree, $I_\mathrm{min} = \tfrac12(1 - P)(I_\mathrm{max} + I_\mathrm{min})$. So the vertical sheet passes $(1 - 0.80)/2 = 0.10$ of the glare and 0.50 of the light from the trees.

(b) $0.50/0.10 = 5$.

(c) With the head on one side, the axis of the sheets turns toward the horizontal. It then passes more of the horizontal field of the glare, up to 0.90 of it at $90^\circ$.

(d) Held one way, the screen sends its field across the vertical axis of the sheets, and they stop the light. Turn the phone by $90^\circ$, and the screen is bright again.
:::

## Jones vectors and matrices

::: answer exr:pol-projection
(c) Light with $J = c\,u$ passes unchanged, and light with $J = c\,v$ is stopped.
:::

::: solution exr:pol-projection
(a) $\mathsf{P}(0) = \mathbf{e}_x\mathbf{e}_x^\mathsf{T}$, and $\mathsf{R}(-\theta) = \mathsf{R}(\theta)^\mathsf{T}$. So $\mathsf{R}(\theta)\,\mathsf{P}(0)\,\mathsf{R}(-\theta) = (\mathsf{R}(\theta)\mathbf{e}_x)(\mathsf{R}(\theta)\mathbf{e}_x)^\mathsf{T} = \mathbf{u}\,\mathbf{u}^\mathsf{T}$.

(b) $\mathsf{P}^2 = \mathbf{u}(\mathbf{u}^\mathsf{T}\mathbf{u})\mathbf{u}^\mathsf{T} = \mathbf{u}\,\mathbf{u}^\mathsf{T}$, because $\mathbf{u}$ is a unit vector: a second, parallel sheet passes all the light. With $\mathbf{v}$ the unit vector at $\theta + 90^\circ$, $\mathbf{v}\,\mathbf{v}^\mathsf{T}\mathbf{u}\,\mathbf{u}^\mathsf{T} = \mathbf{v}(\mathbf{v}\cdot\mathbf{u})\mathbf{u}^\mathsf{T} = 0$: crossed sheets pass nothing.

(c) $\mathsf{P}\mathbf{J} = \mathbf{J}$ for $\mathbf{J} = c\,\mathbf{u}$, linear light along the axis. $\mathsf{P}\mathbf{J} = 0$ for $\mathbf{J} = c\,\mathbf{v}$, linear light across the axis.
:::

::: answer exr:pol-rotator
(b) $\alpha = +12.9^\circ$ or $-12.9^\circ$.
:::

::: solution exr:pol-rotator
(a) Behind the first sheet the light is $(1,\ 0)$. The cell makes it $(\cos\alpha,\ \sin\alpha)$, and $\mathsf{P}(90^\circ)$ keeps $(0,\ \sin\alpha)$. The fraction is $\sin^2\alpha$.

(b) $\sin\alpha = \pm\sqrt{0.050} = \pm 0.224$, so $\alpha = +12.9^\circ$ or $-12.9^\circ$.

(c) Turn the second sheet until the light goes out. The dark comes at $\alpha + 90^\circ$, so the sense of the turn gives the sign of $\alpha$.
:::

::: answer exr:pol-real-sheet-matrix
(b) $\mathsf{M}$ has the rows $(0.01245,\ 0.00042)$ and $(0.31926,\ 0.01245)$. (c) The stack passes 0.0511, \qty{7}{\%} below 0.055.
:::

::: solution exr:pol-real-sheet-matrix
(a) $\sqrt{T_1} = 0.8718$ and $\sqrt{T_2} = 0.0316$. The sheet at $\theta$ has $\sqrt{T_1}\,\mathbf{u}\,\mathbf{u}^\mathsf{T} + \sqrt{T_2}\,\mathbf{v}\,\mathbf{v}^\mathsf{T}$. At $45^\circ$ its rows are $(0.4517,\ 0.4201)$ and $(0.4201,\ 0.4517)$. At $90^\circ$ it has 0.0316 and 0.8718 on the diagonal.

(b) $\mathsf{M}$ has the rows $(0.01245,\ 0.00042)$ and $(0.31926,\ 0.01245)$.

(c) $(1,\ 0)$ leaves as $(0.01245,\ 0.31926)$, with $\lvert\mathbf{J}\rvert^2 = 0.1021$. $(0,\ 1)$ leaves as $(0.00042,\ 0.01245)$, with $\lvert\mathbf{J}\rvert^2 = 0.00016$. Unpolarized light passes $\tfrac12(0.1021 + 0.00016) = 0.0511$. This is \qty{7}{\%} below the estimate. The light that leaks across the middle sheet has its field along $135^\circ$. Its part along $y$ has the sign opposite to that of the main part. So it takes away from the light that passes, by the factor $(1 - \sqrt{T_2/T_1})^2 = 0.93$.
:::

## Birefringence

::: answer exr:pol-two-crystals
At $\beta = 0$: two images of $I/2$, at the dot and at $2s$. At $45^\circ$: four images of $I/4$ on a rhombus of side $s$. At $90^\circ$: two images of $I/2$, each moved by $s$ along its arrow, $s\sqrt{2}$ apart.
:::

::: solution exr:pol-two-crystals
The lower plate makes an o image at the dot and an e image at the distance $s$ along its arrow, each with $I/2$. Each is linear, the o image across the principal plane of the lower plate and the e image in it. The principal plane of the upper plate is turned by $\beta$. So the upper plate passes the fraction $\cos^2\beta$ of each image in its own kind and $\sin^2\beta$ in the other kind.

There are four images. The oo image stays at the dot, and the ee image is shifted by both arrows, each with $\tfrac12 I\cos^2\beta$. The oe image is shifted by the upper arrow and the eo image by the lower arrow, each with $\tfrac12 I\sin^2\beta$.

For $\beta = 0$ you see two images, at the dot and at $2s$, each with $I/2$. For $\beta = 45^\circ$ you see four images of $I/4$ at the corners of a rhombus with the side $s$. For $\beta = 90^\circ$ you see two images of $I/2$, at $s$ along each arrow and $s\sqrt{2}$ apart, and none at the dot. Huygens found these images, but his wavelets had no direction across the ray, so he could not explain their brightness.
:::

::: hint exr:pol-two-crystals
Each image of the lower plate is linear. Split it into the o wave and the e wave of the upper plate with Malus's law, and follow where each part goes.
:::

::: answer exr:pol-quartz-plate
(a) 14.29 waves at \qty{632.8}{nm} and 15.44 waves at \qty{589.3}{nm}. (b) \qty{945}{\micro m} and \qty{1015}{\micro m}.
:::

::: solution exr:pol-quartz-plate
(a) $\Gamma/2\pi = \lvert\Delta n\rvert d/\lambda$. At \qty{632.8}{nm} it is $0.00904 \times 10^{-3}/632.8 \times 10^{-9} = 14.29$ waves, and at \qty{589.3}{nm} it is 15.44 waves.

(b) At \qty{632.8}{nm} a thickness $d$ gives $d/\qty{70.0}{\micro m}$ waves. 13.5 and 14.5 waves need \qty{945}{\micro m} and \qty{1015}{\micro m}.

(c) A plate of \qty{1}{mm} gives phases 1.16 waves apart at \qty{589}{nm} and \qty{633}{nm}, so it gives other states for each colour. A plate of \qty{17.5}{\micro m} gives 0.250 waves at \qty{633}{nm} and 0.270 waves at \qty{589}{nm}, close to the same state.
:::

::: answer exr:pol-split-angle
(a) $\rho = -0.34^\circ$, and the images are \qty{0.059}{mm} apart.
:::

::: solution exr:pol-split-angle
(a) $\tan(\theta + \rho) = (1.54421/1.55331)^2 = 0.98832$, so $\theta + \rho = 44.66^\circ$ and $\rho = -0.34^\circ$. The split is $10 \times \tan 0.34^\circ = \qty{0.059}{mm}$.

(b) In quartz $n_\mathrm{e} > n_\mathrm{o}$, so the e wavelet is an ellipse inside the o circle, flattened at a right angle to the optic axis. The point of contact then lies closer to the axis than the wave vector. In calcite the ellipse lies outside the circle, and the point lies further from the axis.

(c) A split of \qty{0.06}{mm} is close to the finest detail that the eye resolves at \qty{25}{cm} (@sec:opi-resolution). The two images of any dot larger than this overlap, and the eye sees one.
:::

## Wave plates

::: answer exr:pol-qwp-states
(a) Left elliptical, axes along $x$ and $y$, axis ratio 0.577. (b) Linear at $45^\circ$. (c) Linear along $y$. (d) Linear at $-45^\circ$.
:::

::: solution exr:pol-qwp-states
$\mathsf{W}(90^\circ)$ multiplies $J_y$ by $-i$ and keeps $J_x$.

(a) $(\cos 30^\circ,\ \sin 30^\circ)$ becomes $(0.866,\ -0.500\,i)$. This is $\delta = -90^\circ$ with $E_{0y}/E_{0x} = \tan 30^\circ = 0.577$: left elliptical light, with the axes of the ellipse along $x$ and $y$ and the major axis along $x$.

(b) $(1,\ i)/\sqrt{2}$ becomes $(1,\ 1)/\sqrt{2}$, linear light at $45^\circ$.

(c) $(0,\ 1)$ becomes $(0,\ -i)$. The factor $-i$ is a common phase, so the light stays linear along $y$.

(d) $(1,\ -i)/\sqrt{2}$ becomes $(1,\ -1)/\sqrt{2}$, linear light at $-45^\circ$.
:::

::: answer exr:pol-half-wave-turn
(c) At twice the rate of the plate, in the same sense. (d) $e^{2i\theta}(1,\ -i)$, left circular at every $\theta$.
:::

::: solution exr:pol-half-wave-turn
(a) With $c = \cos\theta$ and $s = \sin\theta$, $\mathsf{W}(180^\circ)\,\mathsf{R}(-\theta)$ has the rows $(c,\ s)$ and $(s,\ -c)$. Then $\mathsf{R}(\theta)$ gives the rows $(c^2 - s^2,\ 2cs)$ and $(2cs,\ s^2 - c^2)$, which is @eq:pol-half-wave.

(b) The matrix sends $(\cos\alpha,\ \sin\alpha)$ to $(\cos 2\theta\cos\alpha + \sin 2\theta\sin\alpha,\ \sin 2\theta\cos\alpha - \cos 2\theta\sin\alpha) = (\cos(2\theta - \alpha),\ \sin(2\theta - \alpha))$.

(c) With $\theta = \Omega t$, the light behind the plate is at $2\Omega t - \alpha$. It turns at twice the rate of the plate, in the same sense.

(d) The matrix sends $(1,\ i)$ to $(\cos 2\theta + i\sin 2\theta,\ \sin 2\theta - i\cos 2\theta) = e^{2i\theta}(1,\ -i)$. This is left circular light, with a common phase.
:::

::: answer exr:pol-oled
(a) Right circular. (b) Linear along $y$, so no room light leaves. (c) One half. (d) The light leaves linear along $x$, and the sunglasses stop it when their axis lies across $x$.
:::

::: solution exr:pol-oled
(a) Behind the polarizer the light is $(1,\ 0)$, linear along $x$ at $45^\circ$ to the fast axis, so the plate makes it circular (@sec:pol-wave-plates). The product $\mathsf{R}(45^\circ)\,\mathsf{W}(90^\circ)\,\mathsf{R}(-45^\circ)$ sends $(1,\ 0)$ to $\tfrac12(1 - i,\ 1 + i) = e^{-i\pi/4}(1,\ i)/\sqrt{2}$, which is right circular light.

(b) @eq:pol-half-wave with $\theta = 45^\circ$ has the rows $(0,\ 1)$ and $(1,\ 0)$. It sends $(1,\ 0)$ to $(0,\ 1)$, linear light along $y$. The polarizer along $x$ stops it, so no room light leaves an ideal screen.

(c) The plate does not change the irradiance of unpolarized light, and the polarizer passes half of it. So half of the light of the diodes leaves.

(d) The light leaves the screen linear along $x$. When $x$ lies across the axis of the sunglasses, they stop it. Turn the phone by $90^\circ$, and the screen is bright again.
:::

::: answer exr:pol-tape-stair
(a) 0.687, 0.514, 0.392 for one layer; 0.860, 0.999, 0.953 for two; 0.043, 0.457, 0.804 for three; 0.483, 0.003, 0.178 for four. (b) Four layers, purple. (c) Two layers, close to half a wave for all colours. (d) 0.140, 0.001 and 0.047.
:::

::: solution exr:pol-tape-stair
(a) By @eq:pol-crossed-plate at $45^\circ$, a step of $n$ layers passes $\sin^2(\pi n \times \qty{140}{nm}/\lambda)$. At \qty{450}{nm}, \qty{550}{nm} and \qty{650}{nm} the steps pass 0.687, 0.514 and 0.392 for one layer, and 0.860, 0.999 and 0.953 for two. They pass 0.043, 0.457 and 0.804 for three layers, and 0.483, 0.003 and 0.178 for four.

(b) The step of four layers has \qty{560}{nm}, a whole wave for green light. It stops the green and passes blue and some red, so it looks purple.

(c) The step of two layers has \qty{280}{nm}, close to half a wave for every colour from blue to red. It passes nearly all the light and looks bright and almost white.

(d) Between parallel polarizers each step passes $1 - T$. The step of two layers passes 0.140, 0.001 and 0.047, so it looks dark with a faint blue.
:::

## Polarization in nature

::: answer exr:pol-sky-sheet
(a) 0.14, 0.60 and 1.00. (b) 4.9. (c) Near the Sun $P$ goes to 0.
:::

::: solution exr:pol-sky-sheet
(a) $P(30^\circ) = 0.25/1.75 = 0.14$, $P(60^\circ) = 0.75/1.25 = 0.60$ and $P(90^\circ) = 1/1 = 1.00$.

(b) @eq:pol-degree gives $I_\mathrm{max}/I_\mathrm{min} = (1 + P)/(1 - P) = 1.66/0.34 = 4.9$.

(c) Near the Sun, $\gamma$ is small and $\cos^2\gamma$ is close to 1. Both parts of the sunlight are scattered toward the eye almost equally, so $P$ is close to 0.
:::

::: answer exr:pol-sunstone
(a) $I_\mathrm{o} = \tfrac{I}{2}(1 + P\cos 2\alpha)$ and $I_\mathrm{e} = \tfrac{I}{2}(1 - P\cos 2\alpha)$. (c) $4.8^\circ$ for $P = 0.3$ and $2.4^\circ$ for $P = 0.6$.
:::

::: solution exr:pol-sunstone
(a) The unpolarized part, $(1 - P)I$, splits equally between the two images. The polarized part, $PI$, gives $PI\cos^2\alpha$ to the o image and $PI\sin^2\alpha$ to the e image. So
$$ I_\mathrm{o} = \frac{I}{2}\left(1 + P\cos 2\alpha\right) , \qquad I_\mathrm{e} = \frac{I}{2}\left(1 - P\cos 2\alpha\right) . $$

(b) At $\alpha = 45^\circ$, $\cos 2\alpha = 0$, and $I_\mathrm{o} = I_\mathrm{e} = I/2$.

(c) $(I_\mathrm{o} - I_\mathrm{e})/(I_\mathrm{o} + I_\mathrm{e}) = P\cos 2\alpha$. For $P = 0.3$, $\cos 2\alpha = 0.167$ gives $\alpha = 40.2^\circ$, so the setting can be $4.8^\circ$ off. For $P = 0.6$ it can be $2.4^\circ$ off.

(d) The difference $P\cos 2\alpha$ changes fastest with the angle at $45^\circ$, by $2P$ per radian. Near the darkest setting, at $\alpha = 90^\circ$, the brightness changes only with the square of the error. With a small $P$ the darkest image is not dark at all. The eye also compares two patches side by side much better than it judges one faint patch.
:::

::: hint exr:pol-sunstone
Split the light of the sky into an unpolarized part and a linear part. Each image gets half of the first. The linear part follows Malus's law, with $\alpha$ for the o image and $90^\circ - \alpha$ for the e image.
:::

## The lab

::: answer exr:pol-lab-fit
(a) \qty{5.1}{lx}, since the darkest angle is $94^\circ$. (b) 162, about four times too small. (c) 216.
:::

::: solution exr:pol-lab-fit
(a) $385\cos^2(86^\circ) + 3.20 = 385 \times 0.00487 + 3.20 = \qty{5.1}{lx}$. The darkest angle is at $\theta_0 + 90^\circ = 94^\circ$. At $90^\circ$ the sheet is $4^\circ$ from it and passes $E_\mathrm{s}\sin^2 4^\circ = \qty{1.9}{lx}$ more.

(b) $385/(5.0 - 2.63) = 162$, about four times too small.

(c) The leak is $900/760 = \qty{1.18}{lx}$. The largest reading is $900 + 1.18 + 3.0 = \qty{904}{lx}$, and the smallest is $1.18 + 3.0 = \qty{4.18}{lx}$. Their ratio is 216, less than a third of the true 760.
:::
