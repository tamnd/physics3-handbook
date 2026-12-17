---
title: Solutions
---

## Check yourself

::: answer chk:ready-motion-in-space
1. $x = 5.0\ \mathrm{m} \times \cos 37^\circ = 4.0$ m and $y = 5.0\ \mathrm{m} \times \sin 37^\circ = 3.0$ m.
2. $\overrightarrow{AB} = (4 - 1, 6 - 2, 2 - 2)$ m $= (3, 4, 0)$ m, of length $\sqrt{9 + 16}$ m $= 5$ m.
3. By the chain rule, $\dfrac{\mathrm{d}}{\mathrm{d}t}\cos(\omega t) = -\omega\sin(\omega t)$.
4. $v = \omega r = 2.0\ \mathrm{rad/s} \times 0.30\ \mathrm{m} = 0.60$ m/s.
:::

::: answer chk:vectors-for-motion
1. $\Delta\mathbf{r} = (3.0, 4.0, 0)$ m and $\lvert\Delta\mathbf{r}\rvert = 5.0$ m.
2. The displacement is zero, because she ends at the start. The distance travelled is 400 m.
3. With $\varphi = 90^\circ$, @eq:rotate-components gives $x' = y = 3.0$ m and $y' = -x = -4.0$ m. The arrow is the same; only its components change.
:::

::: answer chk:velocity-and-acceleration-vectors
1. $\mathbf{v} = 3.0\,\hat{\mathbf{x}} + (12 - 9.8\,t)\,\hat{\mathbf{y}}$, so at 1.0 s, $\mathbf{v} = (3.0, 2.2)$ m/s. $\mathbf{a} = -9.8\,\hat{\mathbf{y}}$ m/s² at all times.
2. The speed is steady, so $a_\parallel = 0$. $a_\perp = v^2/\rho = 64/20$ m/s² $= 3.2$ m/s², toward the inner side of the curve.
3. The track is straight, so $\rho = \infty$ and $a_\perp = 0$. The train slows down, so $a_\parallel < 0$.
:::

::: answer chk:projectiles
1. $t_\text{f} = 2 \times 20 \times \sin 30^\circ/9.81$ s $= 2.04$ s and $R = 400 \sin 60^\circ/9.81$ m $= 35.3$ m. The launch at 60° has the same range.
2. They reach the floor at the same time. The vertical motion of each is $y = -\tfrac12 gt^2$, and the horizontal speed does not enter it.
3. At the top $v_y = 0$, so $\mathbf{v} = (10 \cos 60^\circ, 0)$ m/s $= (5.0, 0)$ m/s, horizontal. The acceleration is $\mathbf{g}$, 9.81 m/s² down, as at every point of the path. Neither is zero.
:::

## Exercises

::: solution exr:hiker-displacement
Answer: $\Delta\mathbf{r} = (2.50, 2.60, 0.50)$ km, of size 3.64 km. She walks 7.04 km, 1.9 times as far.

The first leg is $(4.0, 0, 0)$ km. The second leg points 60° north of west, so its horizontal part is $3.0 \times (-\cos 60^\circ, \sin 60^\circ) = (-1.50, 2.598)$ km, and it climbs 0.50 km. The sum is $\Delta\mathbf{r} = (2.50, 2.598, 0.50)$ km, and $\lvert\Delta\mathbf{r}\rvert = \sqrt{6.25 + 6.75 + 0.25}$ km $= 3.64$ km. The second leg is straight, so its length is $\sqrt{3.0^2 + 0.50^2}$ km $= 3.04$ km, and the distance walked is $4.0 + 3.04 = 7.04$ km. The distance is larger than the size of the displacement, as it must be: the straight line is the shortest path.
:::

::: solution exr:range-30-60
Answer: At 30°: $t_\text{f} = 2.04$ s, $R = 35.3$ m, $y_\text{max} = 5.10$ m. At 60°: $t_\text{f} = 3.53$ s, $R = 35.3$ m, $y_\text{max} = 15.3$ m. Only the range is the same.

By @eq:projectile-range with $v_0^2/g = 400/9.81$ m $= 40.77$ m: $R = 40.77 \sin 60^\circ$ m $= 35.3$ m for both angles, since $\sin 60^\circ = \sin 120^\circ$. The time of flight is $2v_0\sin\theta/g$: $40 \times 0.5/9.81 = 2.04$ s and $40 \times 0.866/9.81 = 3.53$ s. The height is $v_0^2\sin^2\theta/(2g)$: $20.39 \times 0.25 = 5.10$ m and $20.39 \times 0.75 = 15.3$ m. The steep throw stays $\sqrt3$ times as long in the air and rises 3 times as high.
:::

::: solution exr:velocity-from-position
Answer: $\mathbf{v} = (3.0\,t, 4.0, -0.60\,t^2)$ m/s and $\mathbf{a} = (3.0, 0, -1.2\,t)$ m/s². At 2.0 s the speed is 7.60 m/s and $a = 3.84$ m/s². It speeds up.

By @prop:vector-derivative, differentiate each component: $\mathbf{v} = 3.0\,t\,\hat{\mathbf{x}} + 4.0\,\hat{\mathbf{y}} - 0.60\,t^2\,\hat{\mathbf{z}}$ and $\mathbf{a} = 3.0\,\hat{\mathbf{x}} - 1.2\,t\,\hat{\mathbf{z}}$. At $t = 2.0$ s, $\mathbf{v} = (6.0, 4.0, -2.4)$ m/s with $v = \sqrt{36 + 16 + 5.76}$ m/s $= 7.60$ m/s, and $\mathbf{a} = (3.0, 0, -2.4)$ m/s² with $a = \sqrt{9 + 5.76}$ m/s² $= 3.84$ m/s². Then $\mathbf{a} \cdot \mathbf{v} = 18 + 5.76 = 23.8$ m²/s³ $> 0$. Since $\mathrm{d}(v^2)/\mathrm{d}t = 2\,\mathbf{a} \cdot \mathbf{v}$, the speed grows: $a_\parallel = 23.76/7.60$ m/s² $= 3.13$ m/s².
:::

::: solution exr:clear-the-wall
Answer: All angles from 31.7° to 69.6°.

The ball grazes the top of the wall when the path passes through $(20, 4.0)$ m. With $gx^2/(2v_0^2) = 9.81 \times 400/648$ m $= 6.056$ m, @eq:aim-quadratic is $6.056\tan^2\theta - 20\tan\theta + 10.056 = 0$. Its roots are $\tan\theta = (20 \pm \sqrt{400 - 243.6})/12.11 = (20 \pm 12.51)/12.11$, that is 2.684 and 0.6187, or 69.6° and 31.7°. Between the two roots the left side of the quadratic is negative, which means that the path at $x = 20$ m is above 4.0 m. So every angle from 31.7° to 69.6° clears the wall.
:::

::: solution exr:stone-from-cliff
Answer: It lands after 2.95 s, 30.7 m from the foot of the cliff, at 25.2 m/s and 65.6° below the horizontal.

Put the origin at the top edge with $y$ up. Then $v_x = 12 \cos 30^\circ = 10.39$ m/s and $v_{0y} = 12 \sin 30^\circ = 6.0$ m/s. The stone lands at $y = -25$ m: $-25 = 6.0\,t - 4.905\,t^2$, so $4.905\,t^2 - 6.0\,t - 25 = 0$ and the positive root is $t = (6.0 + \sqrt{36 + 490.5})/9.81$ s $= 2.95$ s. Then $x = 10.39 \times 2.951$ m $= 30.7$ m. At the ground $v_y = 6.0 - 9.81 \times 2.951 = -22.95$ m/s, so $v = \sqrt{10.39^2 + 22.95^2}$ m/s $= 25.2$ m/s, at $\arctan(22.95/10.39) = 65.6^\circ$ below the horizontal. The check: $v_y^2 = 36 + 2 \times 9.81 \times 25 = 526.5$ m²/s², and $v^2 = 108.0 + 526.5 = 634.5$ m²/s², so $v = 25.2$ m/s again.
:::

::: solution exr:curvature-top
Answer: $\rho_\text{top} = v_0^2\cos^2\theta/g$ and $\rho_\text{launch} = v_0^2/(g\cos\theta)$. For 20 m/s at 60°: 10.2 m at the top and 81.5 m at the launch. The path bends more sharply at the top.

At the top the velocity is horizontal, $v = v_0\cos\theta$, and $\mathbf{g}$ is at right angles to it, so all of $\mathbf{g}$ is $a_\perp$. Then $a_\perp = v^2/\rho$ gives $\rho = v_0^2\cos^2\theta/g$. At the launch the speed is $v_0$, and the part of $\mathbf{g}$ across the velocity is $g\cos\theta$, so $\rho = v_0^2/(g\cos\theta)$. For 20 m/s at 60°: $\rho_\text{top} = 400 \times 0.25/9.81$ m $= 10.2$ m and $\rho_\text{launch} = 400/(9.81 \times 0.5)$ m $= 81.5$ m. The top is where the speed is smallest and all of $\mathbf{g}$ turns the velocity, so the path bends most there.
:::

::: solution exr:galileo-folio
Answer: (1) 1131, 1306, 1329 and 1461 punti; the measured distances are larger by 3.6, 1.7, 0.8 and 2.7 percent. (2) $H = 7A^2/20 = 776(9)$ punti, 6 percent less than 828.

1. $800\sqrt{600/300} = 1131$, $800\sqrt{800/300} = 1306$, $800\sqrt{828/300} = 1329$ and $800\sqrt{1000/300} = 1461$ punti. The measured distances 1172, 1328, 1340 and 1500 are larger by 41, 22, 11 and 39 punti: 3.6, 1.7, 0.8 and 2.7 percent. All four differences have one sign, which suggests that the first point is low rather than that the law fails.
2. From $A = 2\sqrt{5H/7}$, $H = 7A^2/20 = 7 \times 47.09^2/20 = 776$ punti. The relative uncertainty of $H$ is twice that of $A$, $2 \times 0.26/47.09 = 1.1$ percent, so $H = 776(9)$ punti. The table is 828 punti high, 52 punti or six uncertainties more. The rolling model without losses does not fit; the ball leaves the table about 3 percent slower than the model says.
3. The comparison of part 1 uses one point as the standard, so the error of that point enters every comparison. The fit uses all five points and gives an uncertainty, but it needs a model of the errors (equal and random), which Galileo did not state. The fit is the better test of the law $d \propto \sqrt{h}$; part 1 is a test that Galileo could do with his tools.
:::

::: solution exr:fire-hose
Answer: At 47.8° or at 73.1° above the horizontal. The low jet is better.

Put the origin at the nozzle. The sill is at $x = 15$ m and $y = 10 - 1.0 = 9.0$ m. With $gx^2/(2v_0^2) = 9.81 \times 225/648$ m $= 3.406$ m, @eq:aim-quadratic is $3.406\tan^2\theta - 15\tan\theta + 12.406 = 0$, with the roots $\tan\theta = (15 \pm \sqrt{225 - 169.0})/6.813 = (15 \pm 7.48)/6.813$, that is 3.300 and 1.104, or 73.1° and 47.8°. The low jet takes $t = 15/(18\cos 47.8^\circ)$ s $= 1.24$ s and arrives with $v_y = 18 \sin 47.8^\circ - 9.81 \times 1.24 = +1.2$ m/s: it still rises a little, so it goes in over the sill and into the room. The high jet takes 2.87 s and arrives with $v_y = -11.0$ m/s, so it falls steeply. For the high jet, a small error in the angle moves the point where the water meets the wall about five times as far as for the low jet. The low jet is better. In real air a jet of 18 m/s breaks into drops and slows, so the firefighter aims a little higher than 47.8°.
:::

::: hint exr:envelope
Answer: (1) The focus is the launch point. (2) The path touches the envelope at $x = v_0^2/(g\tan\theta)$. (3) There $\mathbf{v} \cdot \mathbf{v}_0 = 0$.

1. Write the envelope as $x^2 = -(2v_0^2/g)(y - v_0^2/(2g))$. A parabola $x^2 = -4f(y - y_0)$ has its focus at the distance $f$ below its vertex. 2. Subtract @eq:projectile-path from the envelope: the difference is a perfect square in $x$, zero at one point only. 3. At that point $t = v_0/(g\sin\theta)$; compute $\mathbf{v} \cdot \mathbf{v}_0$.
:::

::: hint exr:best-angle-height
Answer: For 13 m/s from 2.0 m: 42.0°, with a range of 19.1 m. At 45° the range is 19.0 m, 0.08 m less.

The landing point satisfies $-h = x\tan\theta - gx^2(1 + \tan^2\theta)/(2v_0^2)$. Treat $x$ as a function of $\tan\theta$ and set $\mathrm{d}x/\mathrm{d}(\tan\theta) = 0$: this gives $\tan\theta = v_0^2/(gx)$. Put it back into the equation and solve for $x$. Another route uses the envelope: the largest range is where the envelope of @sec:envelope, moved down by $h$, meets the ground.
:::
