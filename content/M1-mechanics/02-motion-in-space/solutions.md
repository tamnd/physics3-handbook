---
title: Solutions
---

## Check yourself

::: answer chk:ready-motion-in-space
1. $x = \qty{5.0}{m} \times \cos 37^\circ = \qty{4.0}{m}$ and $y = \qty{5.0}{m} \times \sin 37^\circ = \qty{3.0}{m}$.
2. $\overrightarrow{AB} = (4 - 1, 6 - 2, 2 - 2)\ \mathrm{m} = (3, 4, 0)\ \mathrm{m}$, of length $\sqrt{9 + 16}\ \mathrm{m} = \qty{5}{m}$.
3. By the chain rule, $\dfrac{\mathrm{d}}{\mathrm{d}t}\cos(\omega t) = -\omega\sin(\omega t)$.
4. $v = \omega r = \qty{2.0}{rad/s} \times \qty{0.30}{m} = \qty{0.60}{m/s}$.
:::

::: answer chk:vectors-for-motion
1. $\Delta\mathbf{r} = (3.0, 4.0, 0)\ \mathrm{m}$ and $\lvert\Delta\mathbf{r}\rvert = \qty{5.0}{m}$.
2. The displacement is zero, because she ends at the start. The distance travelled is $\qty{400}{m}$.
3. With $\varphi = 90^\circ$, @eq:rotate-components gives $x' = y = \qty{3.0}{m}$ and $y' = -x = \qty{-4.0}{m}$. The arrow is the same; only its components change.
:::

::: answer chk:velocity-and-acceleration-vectors
1. $\mathbf{v} = 3.0\,\hat{\mathbf{x}} + (12 - 9.8\,t)\,\hat{\mathbf{y}}$, so at $\qty{1.0}{s}$, $\mathbf{v} = (3.0, 2.2)\ \mathrm{m/s}$. $\mathbf{a} = -9.8\,\hat{\mathbf{y}}\ \mathrm{m/s^2}$ at all times.
2. The speed is steady, so $a_\parallel = 0$. $a_\perp = v^2/\rho = (\qty{8.0}{m/s})^2/(\qty{20}{m}) = \qty{3.2}{m/s^2}$, toward the inner side of the curve.
3. The track is straight, so $\rho = \infty$ and $a_\perp = 0$. The train slows down, so $a_\parallel < 0$.
:::

::: answer chk:projectiles
1. $t_\text{f} = 2 \times \qty{20}{m/s} \times \sin 30^\circ/\const{g} = \qty{2.04}{s}$ and $R = (\qty{20}{m/s})^2 \sin 60^\circ/\const{g} = \qty{35.3}{m}$. The launch at 60° has the same range.
2. They reach the floor at the same time. The vertical motion of each is $y = -\tfrac12 gt^2$, and the horizontal speed does not enter it.
3. At the top $v_y = 0$, so $\mathbf{v} = (10 \cos 60^\circ, 0)\ \mathrm{m/s} = (5.0, 0)\ \mathrm{m/s}$, horizontal. The acceleration is $\mathbf{g}$, $\const{g}$ down, as at every point of the path. Neither is zero.
:::

::: answer chk:projectiles-in-air
1. The ratio is $(v/v_t)^2$: 0.01 at $\qty{4}{m/s}$ and 1 at $\qty{40}{m/s}$. At $\qty{40}{m/s}$ the air cancels gravity for a ball that falls.
2. The body cannot pass $x = v_{0x}v_t/g = \qty{10}{m/s} \times \cos 60^\circ \times \qty{5}{m/s}/\const{g} = \qty{2.55}{m}$.
3. On the way up the air and gravity both slow the ball, so the size of its acceleration is more than $g$. On the way down the air works against gravity, so the size is less than $g$. The fall covers the same height with a smaller acceleration, so it takes longer.
:::

::: answer chk:circular-motion
1. $\omega = 2\pi \times \qty{3.0}{Hz} = \qty{18.8}{rad/s}$ and $T = 1/\qty{3.0}{Hz} = \qty{0.33}{s}$.
2. Both points have the same $\omega$. The point at $\qty{10}{cm}$ has twice the speed, $v = \omega r$, and twice the acceleration, $a = \omega^2 r$.
3. $\hat{\mathbf{r}}$ points out from the centre, and $\hat{\boldsymbol{\theta}}$ and $\mathbf{v}$ point along the motion. The car slows down, so $\mathbf{a}$ points inward and backward, between $-\hat{\mathbf{r}}$ and $-\hat{\boldsymbol{\theta}}$.
:::

::: answer chk:relative-motion
1. $\mathbf{v}_\mathrm{BA} = \mathbf{v}_\mathrm{B} - \mathbf{v}_\mathrm{A}$: $\qty{35}{m/s}$ to the west. A moves relative to B at $\qty{35}{m/s}$ to the east.
2. $\mathbf{v}' = \mathbf{v} - \mathbf{v}_0 = (2.0, 4.0)\ \mathrm{m/s}$. The acceleration is the same, $(0, -9.8)\ \mathrm{m/s^2}$, by @prop:same-acceleration.
3. It comes back to your hand: in the frame of the train it moves straight up and down. In the frame of the ground it moves on a parabola, forward with the train, and you move forward with it.
:::

## Exercises

::: answer exr:hiker-displacement
$\Delta\mathbf{r} = (2.50, 2.60, 0.50)\ \mathrm{km}$, of size $\qty{3.64}{km}$. She walks $\qty{7.04}{km}$, 1.9 times as far.
:::

::: solution exr:hiker-displacement
The first leg is $(4.0, 0, 0)\ \mathrm{km}$. The second leg points 60° north of west, so its horizontal part is $\qty{3.0}{km} \times (-\cos 60^\circ, \sin 60^\circ) = (-1.50, 2.598)\ \mathrm{km}$, and it climbs $\qty{0.50}{km}$. The sum is $\Delta\mathbf{r} = (2.50, 2.598, 0.50)\ \mathrm{km}$, and $\lvert\Delta\mathbf{r}\rvert = \sqrt{6.25 + 6.75 + 0.25}\ \mathrm{km} = \qty{3.64}{km}$. The second leg is straight, so its length is $\sqrt{3.0^2 + 0.50^2}\ \mathrm{km} = \qty{3.04}{km}$, and the distance walked is $\qty{4.0}{km} + \qty{3.04}{km} = \qty{7.04}{km}$. The distance is larger than the size of the displacement, as it must be: the straight line is the shortest path.
:::

::: answer exr:range-30-60
At 30°: $t_\text{f} = \qty{2.04}{s}$, $R = \qty{35.3}{m}$, $y_\text{max} = \qty{5.10}{m}$. At 60°: $t_\text{f} = \qty{3.53}{s}$, $R = \qty{35.3}{m}$, $y_\text{max} = \qty{15.3}{m}$. Only the range is the same.
:::

::: solution exr:range-30-60
By @eq:projectile-range with $v_0^2/g = (\qty{20}{m/s})^2/\const{g} = \qty{40.77}{m}$: $R = \qty{40.77}{m} \times \sin 60^\circ = \qty{35.3}{m}$ for both angles, since $\sin 60^\circ = \sin 120^\circ$. The time of flight is $2v_0\sin\theta/g$: $\qty{4.077}{s} \times 0.5 = \qty{2.04}{s}$ and $\qty{4.077}{s} \times 0.866 = \qty{3.53}{s}$. The height is $v_0^2\sin^2\theta/(2g)$: $\qty{20.39}{m} \times 0.25 = \qty{5.10}{m}$ and $\qty{20.39}{m} \times 0.75 = \qty{15.3}{m}$. The steep throw stays $\sqrt3$ times as long in the air and rises 3 times as high.
:::

::: answer exr:velocity-from-position
$\mathbf{v} = (3.0\,t, 4.0, -0.60\,t^2)\ \mathrm{m/s}$ and $\mathbf{a} = (3.0, 0, -1.2\,t)\ \mathrm{m/s^2}$. At $\qty{2.0}{s}$ the speed is $\qty{7.60}{m/s}$ and $a = \qty{3.84}{m/s^2}$. It speeds up.
:::

::: solution exr:velocity-from-position
By @prop:vector-derivative, differentiate each component: $\mathbf{v} = 3.0\,t\,\hat{\mathbf{x}} + 4.0\,\hat{\mathbf{y}} - 0.60\,t^2\,\hat{\mathbf{z}}$ and $\mathbf{a} = 3.0\,\hat{\mathbf{x}} - 1.2\,t\,\hat{\mathbf{z}}$. At $t = \qty{2.0}{s}$, $\mathbf{v} = (6.0, 4.0, -2.4)\ \mathrm{m/s}$ with $v = \sqrt{36 + 16 + 5.76}\ \mathrm{m/s} = \qty{7.60}{m/s}$, and $\mathbf{a} = (3.0, 0, -2.4)\ \mathrm{m/s^2}$ with $a = \sqrt{9 + 5.76}\ \mathrm{m/s^2} = \qty{3.84}{m/s^2}$. Then $\mathbf{a} \cdot \mathbf{v} = (18 + 5.76)\ \mathrm{m^2/s^3} = \qty{23.8}{m^2/s^3} > 0$. Since $v^2 = \mathbf{v} \cdot \mathbf{v}$, the product rule gives $2v\,\mathrm{d}v/\mathrm{d}t = 2\,\mathbf{a} \cdot \mathbf{v}$. So the speed grows, at the rate $a_\parallel = \mathbf{a} \cdot \mathbf{v}/v = \qty{23.76}{m^2/s^3}/\qty{7.60}{m/s} = \qty{3.13}{m/s^2}$.
:::

::: answer exr:air-one-percent
Below $\qty{2.0}{m/s}$ for 1 percent, and below $\qty{6.3}{m/s}$ for 10 percent.
:::

::: solution exr:air-one-percent
The ratio of the air part to $g$ is $(v/v_t)^2$. It is less than 0.01 when $v < 0.1\,v_t = \qty{2.0}{m/s}$, and less than 0.1 when $v < \sqrt{0.1}\,v_t = \qty{6.3}{m/s}$.
:::

::: answer exr:washing-machine
$\omega = \qty{147}{rad/s}$, $T = \qty{42.9}{ms}$, $v = \qty{36.7}{m/s}$ and $a = \qty{5.37e3}{m/s^2}$, about 548 times $g$.
:::

::: solution exr:washing-machine
The frequency is $f = 1400/\qty{60}{s} = \qty{23.33}{Hz}$. Then $\omega = 2\pi f = \qty{146.6}{rad/s}$ and $T = 1/f = \qty{0.0429}{s}$. At the wall $v = \omega r = \qty{146.6}{rad/s} \times \qty{0.25}{m} = \qty{36.7}{m/s}$ and $a = \omega^2 r = (\qty{146.6}{rad/s})^2 \times \qty{0.25}{m} = \qty{5374}{m/s^2}$. This is 548 times $g$.
:::

::: answer exr:plane-crosswind
Head $8.7^\circ$ west of north. The speed relative to the ground is $\qty{58.6}{m/s}$, and the flight takes $\qty{5.12e3}{s}$, about 85 minutes.
:::

::: solution exr:plane-crosswind
Take $\hat{\mathbf{x}}$ east and $\hat{\mathbf{y}}$ north. The wind blows toward the south-east, so its velocity is $\qty{15}{m/s} \times (\cos 45^\circ, -\sin 45^\circ) = (10.61, -10.61)\ \mathrm{m/s}$. The plane heads at the angle $\phi$ west of north, so its velocity relative to the air is $\qty{70}{m/s} \times (-\sin\phi, \cos\phi)$. Its velocity relative to the ground adds the wind, by @eq:relative-velocity. For a path due north the east part is zero: $\sin\phi = 10.61/70 = 0.152$, so $\phi = 8.7^\circ$. The speed relative to the ground is the north part, $\qty{70}{m/s} \times \cos 8.7^\circ - \qty{10.61}{m/s} = \qty{69.19}{m/s} - \qty{10.61}{m/s} = \qty{58.6}{m/s}$, and the flight takes $\qty{300}{km}/\qty{58.6}{m/s} = \qty{5.12e3}{s}$, or 85.3 minutes. The wind costs 16 percent of the speed. The turn of the nose costs only about 1 percent; the rest is the part of the wind that blows against the plane, which the current of @ex:boat-river does not have.
:::

::: answer exr:clear-the-wall
All angles from 31.7° to 69.6°.
:::

::: solution exr:clear-the-wall
The ball grazes the top of the wall when the path passes through $(20, 4.0)\ \mathrm{m}$. With $gx^2/(2v_0^2) = \const{g} \times (\qty{20}{m})^2/(2 \times (\qty{18}{m/s})^2) = \qty{6.056}{m}$, @eq:aim-quadratic is $6.056\tan^2\theta - 20\tan\theta + 10.056 = 0$. Its roots are $\tan\theta = (20 \pm \sqrt{400 - 243.6})/12.11 = (20 \pm 12.51)/12.11$, that is 2.684 and 0.6187, or 69.6° and 31.7°. Between the two roots the left side of the quadratic is negative, which means that the path at $x = \qty{20}{m}$ is above $\qty{4.0}{m}$. So every angle from 31.7° to 69.6° clears the wall.
:::

::: answer exr:stone-from-cliff
It lands after $\qty{2.95}{s}$, $\qty{30.7}{m}$ from the foot of the cliff, at $\qty{25.2}{m/s}$ and 65.6° below the horizontal.
:::

::: solution exr:stone-from-cliff
Put the origin at the top edge with $y$ up. Then $v_x = \qty{12}{m/s} \times \cos 30^\circ = \qty{10.39}{m/s}$ and $v_{0y} = \qty{12}{m/s} \times \sin 30^\circ = \qty{6.0}{m/s}$. The stone lands at $y = \qty{-25}{m}$: with lengths in metres and times in seconds, $-25 = 6.0\,t - 4.905\,t^2$, so $4.905\,t^2 - 6.0\,t - 25 = 0$ and the positive root is $t = (6.0 + \sqrt{36 + 490.5})/(2 \times 4.905) = 2.95$, that is $\qty{2.95}{s}$. Then $x = \qty{10.39}{m/s} \times \qty{2.951}{s} = \qty{30.7}{m}$. At the ground $v_y = v_{0y} - gt = \qty{6.0}{m/s} - \const{g} \times \qty{2.951}{s} = \qty{-22.95}{m/s}$, so $v = \sqrt{v_x^2 + v_y^2} = \qty{25.2}{m/s}$, at $\arctan(22.95/10.39) = 65.6^\circ$ below the horizontal. The check: $v_y^2 = v_{0y}^2 + 2gh = (\qty{6.0}{m/s})^2 + 2 \times \const{g} \times \qty{25}{m} = \qty{526.5}{m^2/s^2}$, and $v^2 = v_x^2 + v_y^2 = \qty{634.5}{m^2/s^2}$, so $v = \qty{25.2}{m/s}$ again.
:::

::: answer exr:curvature-top
$\rho_\text{top} = v_0^2\cos^2\theta/g$ and $\rho_\text{launch} = v_0^2/(g\cos\theta)$. For $\qty{20}{m/s}$ at 60°: $\qty{10.2}{m}$ at the top and $\qty{81.5}{m}$ at the launch. The path bends more sharply at the top.
:::

::: solution exr:curvature-top
At the top the velocity is horizontal, $v = v_0\cos\theta$, and $\mathbf{g}$ is at right angles to it, so all of $\mathbf{g}$ is $a_\perp$. Then $a_\perp = v^2/\rho$ gives $\rho = v_0^2\cos^2\theta/g$. At the launch the speed is $v_0$, and the part of $\mathbf{g}$ across the velocity is $g\cos\theta$, so $\rho = v_0^2/(g\cos\theta)$. For $\qty{20}{m/s}$ at 60°: $\rho_\text{top} = (\qty{20}{m/s})^2 \times 0.25/\const{g} = \qty{10.2}{m}$ and $\rho_\text{launch} = (\qty{20}{m/s})^2/(\const{g} \times 0.5) = \qty{81.5}{m}$. The top is where the speed is smallest and all of $\mathbf{g}$ turns the velocity, so the path bends most there.
:::

::: answer exr:galileo-folio
(1) 1131, 1306, 1329 and 1461 punti; the measured distances are larger by 3.6, 1.7, 0.8 and 2.7 percent. (2) $H = 7A^2/20 = 776(9)$ punti, 6 percent less than 828.
:::

::: solution exr:galileo-folio
1. $800\sqrt{600/300} = 1131$, $800\sqrt{800/300} = 1306$, $800\sqrt{828/300} = 1329$ and $800\sqrt{1000/300} = 1461$ punti. The measured distances 1172, 1328, 1340 and 1500 are larger by 41, 22, 11 and 39 punti: 3.6, 1.7, 0.8 and 2.7 percent. All four differences have one sign, which suggests that the first point is low rather than that the law fails.
2. From $A = 2\sqrt{5H/7}$, $H = 7A^2/20 = 7 \times 47.09^2/20 = 776$ punti. The relative uncertainty of $H$ is twice that of $A$, $2 \times 0.26/47.09 = 1.1$ percent, so $H = 776(9)$ punti. The table is 828 punti high, 52 punti or six uncertainties more. The rolling model without losses does not fit; the ball leaves the table about 3 percent slower than the model says.
3. The comparison of part 1 uses one point as the standard, so the error of that point enters every comparison. The fit uses all five points and gives an uncertainty, but it needs a model of the errors (equal and random), which Galileo did not state. The fit is the better test of the law $d \propto \sqrt{h}$; part 1 is a test that Galileo could do with his tools.
:::

::: answer exr:fire-hose
At 47.8° or at 73.1° above the horizontal. The low jet is better.
:::

::: solution exr:fire-hose
Put the origin at the nozzle. The sill is at $x = \qty{15}{m}$ and $y = \qty{10}{m} - \qty{1.0}{m} = \qty{9.0}{m}$. With $gx^2/(2v_0^2) = \const{g} \times (\qty{15}{m})^2/(2 \times (\qty{18}{m/s})^2) = \qty{3.406}{m}$, @eq:aim-quadratic is $3.406\tan^2\theta - 15\tan\theta + 12.406 = 0$, with the roots $\tan\theta = (15 \pm \sqrt{225 - 169.0})/6.813 = (15 \pm 7.48)/6.813$, that is 3.300 and 1.104, or 73.1° and 47.8°. The low jet takes $t = \qty{15}{m}/(\qty{18}{m/s} \times \cos 47.8^\circ) = \qty{1.24}{s}$ and arrives with $v_y = \qty{18}{m/s} \times \sin 47.8^\circ - \const{g} \times \qty{1.24}{s} = \qty{1.2}{m/s}$: it still rises a little, so it goes in over the sill and into the room. The high jet takes $\qty{2.87}{s}$ and arrives with $v_y = \qty{-11.0}{m/s}$, so it falls steeply. For the high jet, a small error in the angle moves the point where the water meets the wall about five times as far as for the low jet. The low jet is better. In real air a jet of $\qty{18}{m/s}$ breaks into drops and slows, so the firefighter aims a little higher than 47.8°.
:::

::: answer exr:hammer-release
(1) Path A. (2) $\qty{27.6}{m/s}$ and $\qty{382}{m/s^2}$, toward the centre. (3) $\mathbf{g}$, $\const{g}$ down.
:::

::: solution exr:hammer-release
1. After the release nothing pulls the ball toward the centre. Its only acceleration is $\mathbf{g}$, which is vertical, so the horizontal part of its velocity stays constant. Seen from above, the ball moves on a straight line in the direction of its velocity at the release, which is tangent to the circle. This is path A.
2. $\omega = 2\pi \times \qty{2.2}{Hz} = \qty{13.82}{rad/s}$, so $v = \omega r = \qty{27.6}{m/s}$ and $a = \omega^2 r = (\qty{13.82}{rad/s})^2 \times \qty{2.0}{m} = \qty{382}{m/s^2}$, about 39 times $g$.
3. An instant after the release the acceleration is $\mathbf{g}$. It changes from $\qty{382}{m/s^2}$ toward the centre to $\const{g}$ down at the instant of the release.
:::

::: answer exr:roundabout
$r = \qty{47.0}{m}$ and $\mathrm{d}v/\mathrm{d}t = \qty{-2.57}{m/s^2}$. The car slows down.
:::

::: solution exr:roundabout
The part of $\mathbf{a}$ toward the centre is $v^2/r = \qty{4.0}{m/s^2} \times \cos 40^\circ = \qty{3.064}{m/s^2}$, so $r = (\qty{12}{m/s})^2/(\qty{3.064}{m/s^2}) = \qty{47.0}{m}$. The part along the motion is $\qty{4.0}{m/s^2} \times \sin 40^\circ = \qty{2.57}{m/s^2}$, and it points backward, so by @eq:circular-acceleration $\mathrm{d}v/\mathrm{d}t = \qty{-2.57}{m/s^2}$. The car slows down.
:::

::: answer exr:linear-drag-top
(3) $t_\text{top} = \qty{0.707}{s}$ and $y_\text{max} = \qty{3.13}{m}$, against $\qty{1.02}{s}$ and $\qty{5.10}{m}$ in vacuum.
:::

::: solution exr:linear-drag-top
1. From @der:linear-drag-path, $e^{-gt_\text{top}/v_t} = v_t/(v_{0y} + v_t)$, so $1 - e^{-gt_\text{top}/v_t} = v_{0y}/(v_{0y} + v_t)$. Put this and $t_\text{top} = (v_t/g)\ln(1 + v_{0y}/v_t)$ into $y(t)$: $y_\text{max} = (v_t/g)\,v_{0y} - (v_t^2/g)\ln(1 + v_{0y}/v_t)$.
2. Put $w = v_{0y}/v_t$, which tends to 0. With $\ln(1 + w) = w - w^2/2 + w^3/3 - \dotsb$, $y_\text{max} = (v_t^2/g)(w^2/2 - w^3/3 + \dotsb) = v_{0y}^2/(2g) - v_{0y}^3/(3gv_t) + \dotsb$. The first term is the vacuum value, and the others tend to 0.
3. $t_\text{top} = (v_t/g)\ln 2 = \qty{0.707}{s}$ and $y_\text{max} = (v_t/g)(v_{0y} - v_t\ln 2) = \qty{3.13}{m}$. In vacuum, $v_{0y}/g = \qty{1.02}{s}$ and $v_{0y}^2/(2g) = \qty{5.10}{m}$.
:::

::: answer exr:polar-acceleration
(3) $\mathbf{a} = -r\omega^2\,\hat{\mathbf{r}} + 2u\omega\,\hat{\boldsymbol{\theta}}$.
:::

::: solution exr:polar-acceleration
1. Differentiate $\mathbf{v} = \dot{r}\,\hat{\mathbf{r}} + r\dot{\theta}\,\hat{\boldsymbol{\theta}}$ term by term with the product rule and @eq:polar-unit-derivatives: $\mathbf{a} = \ddot{r}\,\hat{\mathbf{r}} + \dot{r}\dot{\theta}\,\hat{\boldsymbol{\theta}} + (\dot{r}\dot{\theta} + r\ddot{\theta})\,\hat{\boldsymbol{\theta}} - r\dot{\theta}^2\,\hat{\mathbf{r}}$. Collect the terms.
2. With $\dot{r} = \ddot{r} = 0$, $\mathbf{a} = -r\dot{\theta}^2\,\hat{\mathbf{r}} + r\ddot{\theta}\,\hat{\boldsymbol{\theta}}$, which is @eq:circular-acceleration with $v = r\dot{\theta}$.
3. With $\dot{r} = u$, $\ddot{r} = 0$, $\dot{\theta} = \omega$ and $\ddot{\theta} = 0$, $\mathbf{a} = -r\omega^2\,\hat{\mathbf{r}} + 2u\omega\,\hat{\boldsymbol{\theta}}$. The part along $\hat{\boldsymbol{\theta}}$ has two equal causes. The bead moves out, so its speed across the rod, $\omega r$, grows at the rate $\omega u$. Its velocity along the rod, $u\,\hat{\mathbf{r}}$, turns with the rod, and this changes the velocity at the rate $u\omega$ along $\hat{\boldsymbol{\theta}}$.
:::

::: answer exr:rain-streaks
1. $\qty{6.68}{m/s}$. 2. From $\qty{6.06}{m/s}$ (at $68^\circ$) to $\qty{7.32}{m/s}$ (at $64^\circ$). 3. About $\qty{2.1}{mm}$, between about 1.8 and $\qty{2.4}{mm}$.
:::

::: solution exr:rain-streaks
1. Take $\hat{\mathbf{x}}$ forward and $\hat{\mathbf{y}}$ up. Relative to the train the drops move at $\mathbf{v}_\mathrm{R} - \mathbf{v}_\mathrm{T}$, by @eq:relative-velocity: backward at $v_\mathrm{T}$ and down at $v_\mathrm{R}$, as in @ex:rain-on-car. A streak follows a drop across the glass, so $\tan\beta = v_\mathrm{T}/v_\mathrm{R}$, and $v_\mathrm{R} = v_\mathrm{T}/\tan\beta = \qty{15.0}{m/s}/\tan 66^\circ = \qty{6.68}{m/s}$.
2. At $64^\circ$, $v_\mathrm{R} = \qty{15.0}{m/s}/2.050 = \qty{7.32}{m/s}$. At $68^\circ$, $v_\mathrm{R} = \qty{15.0}{m/s}/2.475 = \qty{6.06}{m/s}$. An error of only $2^\circ$ gives an error of about 9 percent in the speed, because $\tan\beta$ changes fast at large angles.
3. The speed $\qty{6.68}{m/s}$ lies between $\qty{6.49}{m/s}$ and $\qty{6.90}{m/s}$. A straight line between the two gives $\qty{2.0}{mm} + \qty{0.2}{mm} \times 0.19/0.41 = \qty{2.1}{mm}$. The range of part 2 gives a little less than $\qty{1.8}{mm}$ to a little more than $\qty{2.4}{mm}$. The air that flows round the train also bends the paths of the drops near the glass, so the true error is larger.
:::

::: answer exr:spinner-limit
1. $\qty{18.8}{rad/s}$, or 2.99 turns per second. 2. $\qty{38.9}{m/s^2}$, about $4g$.
:::

::: solution exr:spinner-limit
1. From $a = \omega^2 r$, the sensor stays inside its range while $\omega \le \sqrt{a_\text{max}/r} = \sqrt{\qty{30}{m/s^2}/\qty{0.0848}{m}} = \qty{18.8}{rad/s}$. In turns per second, $f = \omega/(2\pi) = 2.99$. The limit of 3 turns per second in the safety block of the lab keeps such a sensor inside its range, with little to spare.
2. At one rate $a$ grows as $r$, so at the rim $a = \qty{30}{m/s^2} \times 0.11/0.0848 = \qty{38.9}{m/s^2}$, about four times $g$.
3. With your slope $r$, the limit is $\sqrt{(\qty{30}{m/s^2})/r}$. A sensor nearer the axis allows a faster turn.
:::

::: answer exr:envelope
(1) The focus is the launch point. (2) The path touches the envelope at $x = v_0^2/(g\tan\theta)$. (3) There $\mathbf{v} \cdot \mathbf{v}_0 = 0$.
:::

::: hint exr:envelope
1. Write the envelope as $x^2 = -(2v_0^2/g)(y - v_0^2/(2g))$. A parabola $x^2 = -4f(y - y_0)$ has its focus at the distance $f$ below its vertex. 2. Subtract @eq:projectile-path from the envelope: the difference is a perfect square in $x$, zero at one point only. 3. At that point $t = v_0/(g\sin\theta)$; compute $\mathbf{v} \cdot \mathbf{v}_0$.
:::

::: answer exr:best-angle-height
For $\qty{13}{m/s}$ from $\qty{2.0}{m}$: 42.0°, with a range of $\qty{19.1}{m}$. At 45° the range is $\qty{19.0}{m}$, $\qty{0.09}{m}$ less.
:::

::: hint exr:best-angle-height
The landing point satisfies $-h = x\tan\theta - gx^2(1 + \tan^2\theta)/(2v_0^2)$. Treat $x$ as a function of $\tan\theta$ and set $\mathrm{d}x/\mathrm{d}(\tan\theta) = 0$: this gives $\tan\theta = v_0^2/(gx)$. Put it back into the equation and solve for $x$. Another route uses the envelope: the largest range is where the envelope of @sec:envelope, moved down by $h$, meets the ground.
:::

::: answer exr:river-least-drift
3. Head at $53.1^\circ$ from the upstream direction of the bank. The least drift is $\qty{80}{m}$, and the crossing takes $\qty{62.5}{s}$.
:::

::: hint exr:river-least-drift
Draw $\mathbf{u}$ from one point. Whatever the heading, the tip of $\mathbf{v} = \mathbf{u} + \mathbf{v}'$ lies on a circle of radius $v'$ about the tip of $\mathbf{u}$, and this circle does not reach the line across when $u > v'$. The drift is least when $\mathbf{v}$ makes the largest angle with the bank, that is when it touches the circle. Then $\sin\theta = v'/u$ for the angle $\theta$ of $\mathbf{v}$ with the bank, and the drift is $d/\tan\theta = d\sqrt{u^2 - v'^2}/v'$.
:::
