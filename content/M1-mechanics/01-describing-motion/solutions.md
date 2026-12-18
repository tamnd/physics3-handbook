---
title: Solutions
---

## Check yourself

::: answer chk:position-and-time
1. In panel (a) the car ends at $x = 50\ \mathrm{m}$ and its displacement is $50\ \mathrm{m} - 30\ \mathrm{m} = 20\ \mathrm{m}$. In panel (b) it ends at $x = 0$ and its displacement is $0 - (-20\ \mathrm{m}) = 20\ \mathrm{m}$. The positions depend on the origin; the displacement does not.
2. The displacement is zero, because she ends where she started. The distance travelled is $4 \times 50\ \mathrm{m} = 200\ \mathrm{m}$.
3. The first 50 m took 5.47 s from the gun, or $5.47\ \mathrm{s} - 0.146\ \mathrm{s} = 5.32\ \mathrm{s}$ from the start of his motion. The second 50 m took $9.58\ \mathrm{s} - 5.47\ \mathrm{s} = 4.11\ \mathrm{s}$.
4. $1/60\ \mathrm{s} = 0.0167\ \mathrm{s}$, or 16.7 ms.
:::

::: answer chk:velocity
1. The displacement is $30\ \mathrm{km} - 10\ \mathrm{km} = 20\ \mathrm{km}$ north in 0.5 h, so the average velocity is $+40\ \mathrm{km/h}$, toward the north. The distance travelled is 40 km, so the average speed is 80 km/h.
2. $v = \mathrm{d}x/\mathrm{d}t = 4 - 2t$ in m/s. At 1 s, $v = 2\ \mathrm{m/s}$; at 3 s, $v = -2\ \mathrm{m/s}$. The particle is at rest at $t = 2\ \mathrm{s}$, where it turns at $x = 4\ \mathrm{m}$.
3. $50\ \mathrm{m} / (9.58\ \mathrm{s} - 5.47\ \mathrm{s}) = 50\ \mathrm{m} / 4.11\ \mathrm{s} = 12.2\ \mathrm{m/s}$. The uncertainty of 0.028 s on 4.11 s is 0.7 percent, or 0.08 m/s.
4. $[d(0.40\ \mathrm{s}) - d(0.20\ \mathrm{s})] / 0.20\ \mathrm{s} = (0.7848\ \mathrm{m} - 0.1962\ \mathrm{m}) / 0.20\ \mathrm{s} = 2.943\ \mathrm{m/s}$. This is the exact velocity $g t$. The forward average with the same $\Delta t$, 3.43 m/s, is 17 percent too large.
:::

::: answer chk:acceleration
1. $\bar a = (18\ \mathrm{m/s} - 30\ \mathrm{m/s}) / 40\ \mathrm{s} = -0.30\ \mathrm{m/s^2}$. The sign is negative because the train moves toward positive $x$ and slows down.
2. $v = 4 - 2t$ and $a = \mathrm{d}v/\mathrm{d}t = -2\ \mathrm{m/s^2}$ at every instant. At 3 s, $v = -2\ \mathrm{m/s}$ has the same sign as $a$, so the particle speeds up as it moves toward negative $x$.
3. Let $t_n = t_0 + n\,\Delta t$. Then $t_{n+1}^2 - 2t_n^2 + t_{n-1}^2 = (t_n + \Delta t)^2 - 2t_n^2 + (t_n - \Delta t)^2 = 2\,\Delta t^2$, because the terms in $t_n \Delta t$ cancel. So $d_{n+1} - 2d_n + d_{n-1} = \tfrac12 g \times 2\,\Delta t^2 = g\,\Delta t^2$, and the second difference divided by $\Delta t^2$ is $g$.
4. $g\,\Delta t^2 = 9.81\ \mathrm{m/s^2} \times (0.10\ \mathrm{s})^2 = 0.098\ \mathrm{m}$, about 9.8 cm.
:::

::: answer chk:motion-from-acceleration
1. $v = \int_0^t 6t'\,\mathrm{d}t' = 3t^2$ and $x = \int_0^t 3t'^2\,\mathrm{d}t' = t^3$, in m/s and m. At 2 s, $v = 12\ \mathrm{m/s}$ and $x = 8\ \mathrm{m}$.
2. The train stops after $20\ \mathrm{m/s} / 0.50\ \mathrm{m/s^2} = 40\ \mathrm{s}$. With $v = 0$ in @eq:const-a-speed it goes $(20\ \mathrm{m/s})^2 / (2 \times 0.50\ \mathrm{m/s^2}) = 400\ \mathrm{m}$.
3. The graph rises in a straight line from 0 to 6 m/s in 3 s, stays at 6 m/s until 7 s, and falls in a straight line to 0 at 9 s. The area under it is $\tfrac12 \times 3\ \mathrm{s} \times 6\ \mathrm{m/s} + 4\ \mathrm{s} \times 6\ \mathrm{m/s} + \tfrac12 \times 2\ \mathrm{s} \times 6\ \mathrm{m/s} = 9\ \mathrm{m} + 24\ \mathrm{m} + 6\ \mathrm{m} = 39\ \mathrm{m}$.
4. Divide @eq:const-a-position by $t$: $(x - x_0)/t = v_0 + \tfrac12 a t$. With $a t = v - v_0$ from @eq:const-a-velocity, this is $v_0 + \tfrac12 (v - v_0) = \tfrac12 (v_0 + v)$.
:::

::: answer chk:free-fall
1. $d = \tfrac12 g t^2 = \tfrac12 \times 9.81\ \mathrm{m/s^2} \times (2.0\ \mathrm{s})^2 = 19.6\ \mathrm{m}$, about 20 m. The true depth is smaller, because part of the 2.0 s is the time of the sound on its way up. With a speed of sound of 343 m/s the fall takes 1.95 s, and the depth is about 18.6 m.
2. The ball reaches the top after $8.0/9.81\ \mathrm{s} = 0.82\ \mathrm{s}$. The top is $(8.0\ \mathrm{m/s})^2 / (2 \times 9.81\ \mathrm{m/s^2}) = 3.3\ \mathrm{m}$ above the hand.
3. $g = 2H/t^2 = 1.200\ \mathrm{m} / (0.348\ \mathrm{s})^2 = 9.909\ \mathrm{m/s^2}$. The relative uncertainty is $2 \times 0.005/0.348 = 2.9$ percent, and the height adds almost nothing. So $\delta g = 0.28\ \mathrm{m/s^2}$, and $g = 9.9 \pm 0.3\ \mathrm{m/s^2}$.
4. A speed has the dimension $\mathrm{L\,T^{-1}}$. The product $g h$ has the dimension $\mathrm{L^2\,T^{-2}}$, so $\sqrt{gh}$ is a speed, and no mass can appear. The third equation of @eq:free-fall-equations with $v_{0y} = 0$ gives $v_y^2 = 2gh$, so $C = \sqrt2$.
:::

::: answer chk:sensor-data
1. $20\ \mathrm{ms} \times 400\ \mathrm{s^{-1}} = 8$ samples.
2. $\sigma_v = \sqrt2 \times 1\ \mathrm{mm} \times 60\ \mathrm{s^{-1}} = 0.085\ \mathrm{m/s}$.
3. The velocity is wrong by $0.02\ \mathrm{m/s^2} \times 30\ \mathrm{s} = 0.6\ \mathrm{m/s}$. The position is wrong by $\tfrac12 \times 0.02\ \mathrm{m/s^2} \times (30\ \mathrm{s})^2 = 9\ \mathrm{m}$.
4. $\tfrac12 (0 + 1.0) \times 0.50 + \tfrac12 (1.0 + 2.0) \times 0.50 = 0.25 + 0.75 = 1.0\ \mathrm{m/s}$. The samples lie on a straight line, so the rule is exact here.
:::

## Problems

::: answer exr:cyclist-graph
$+5.0\ \mathrm{m/s}$, $0$ and $-5.0\ \mathrm{m/s}$; displacement 900 m; distance 1500 m; average velocity $2.1\ \mathrm{m/s}$ over the 7 min of the ride.
:::

::: solution exr:cyclist-graph
Each velocity is the slope of a straight part of the graph. The first part is $1200\ \mathrm{m} / 240\ \mathrm{s} = 5.0\ \mathrm{m/s}$. During the wait the slope is zero. The third part is $-300\ \mathrm{m} / 60\ \mathrm{s} = -5.0\ \mathrm{m/s}$; the sign says that she rides back. The ride ends at 7 min at $x = 900\ \mathrm{m}$, so the displacement is 900 m. The distance is $1200\ \mathrm{m} + 300\ \mathrm{m} = 1500\ \mathrm{m}$. The average velocity is $900\ \mathrm{m} / 420\ \mathrm{s} = 2.1\ \mathrm{m/s}$, less than her riding speed because of the wait and the way back.
:::

::: answer exr:stopping-distance-wet
40.8 m on the wet road, against 30.4 m on the dry road.
:::

::: solution exr:stopping-distance-wet
The speed is $50\ \mathrm{km/h} = 13.9\ \mathrm{m/s}$. During the reaction time the car goes $13.9\ \mathrm{m/s} \times 1.2\ \mathrm{s} = 16.7\ \mathrm{m}$. The braking distance follows from $v^2 = v_0^2 + 2a(x - x_0)$ with $v = 0$: $v_0^2 / (2 \times 4.0\ \mathrm{m/s^2}) = 24.1\ \mathrm{m}$. The total is 40.8 m. On the dry road the braking distance is $v_0^2 / (2 \times 7.0\ \mathrm{m/s^2}) = 13.8\ \mathrm{m}$, and the total is $16.67\ \mathrm{m} + 13.78\ \mathrm{m} = 30.4\ \mathrm{m}$. The reaction distance is the same; the braking distance grows as $1/\lvert a \rvert$.
:::

::: answer exr:integrate-6t
$v = 3t^2 - 3$ and $x = t^3 - 3t$, in SI units. The particle turns at $t = 1\ \mathrm{s}$, at $x = -2\ \mathrm{m}$.
:::

::: solution exr:integrate-6t
Integrate once: $v(t) = -3 + \int_0^t 6t'\,\mathrm{d}t' = 3t^2 - 3$. Integrate again: $x(t) = \int_0^t (3t'^2 - 3)\,\mathrm{d}t' = t^3 - 3t$. Check: $\mathrm{d}x/\mathrm{d}t = 3t^2 - 3$ and $\mathrm{d}v/\mathrm{d}t = 6t$. The particle turns where $v = 0$, so $t^2 = 1$ and $t = 1\ \mathrm{s}$. There $x = 1 - 3 = -2\ \mathrm{m}$. Before 1 s it moves toward negative $x$; after 1 s it moves toward positive $x$.
:::

::: answer exr:dimensions
(a) and (d) cannot be right. (b), (c) and (e) have the right dimensions, but (e) is wrong by a factor of 2. Dimensions can show that a formula is wrong, but not that it is right.
:::

::: solution exr:dimensions
Write L for length and T for time. (a) $v t^2$ has the dimension $\mathrm{L\,T^{-1}} \cdot \mathrm{T^2} = \mathrm{L\,T}$, not L. (b) Both sides are $\mathrm{L^2\,T^{-2}}$. (c) $x/a$ is $\mathrm{L} / (\mathrm{L\,T^{-2}}) = \mathrm{T^2}$, and its root is a time. (d) $a x$ is $\mathrm{L^2\,T^{-2}}$, not $\mathrm{L\,T^{-1}}$. (e) $v^2/a$ is $\mathrm{L^2\,T^{-2}} / (\mathrm{L\,T^{-2}}) = \mathrm{L}$. The true distance to stop from the speed $v$ at the constant deceleration $a$ is $v^2/2a$, so (e) has the right dimensions and the wrong number. Dimensions cannot see a pure number.
:::

::: answer exr:eyes-off-the-road
About 60 m for 2 s with the eyes off the road; 30 m to 110 m for 1 s to 4 s.
:::

::: solution exr:eyes-off-the-road
The inputs: 100 km/h is 28 m/s, and a short message takes about 2 s to read, between 1 s and 4 s. The car moves at a constant velocity, so the distance is $28\ \mathrm{m/s} \times 2\ \mathrm{s} \approx 56\ \mathrm{m}$, or about 60 m to one significant figure. That is the length of half a football field, driven blind.
:::

::: answer exr:bolt-ends
7.3 m/s over the first 20 m and 12.0 m/s over the last 20 m.
:::

::: solution exr:bolt-ends
His motion starts 0.146 s after the gun. The first 20 m take $2.88\ \mathrm{s} - 0.146\ \mathrm{s} = 2.73\ \mathrm{s}$, so $\bar v = 20\ \mathrm{m} / 2.73\ \mathrm{s} = 7.3\ \mathrm{m/s}$. The last 20 m take $9.58\ \mathrm{s} - 7.92\ \mathrm{s} = 1.66\ \mathrm{s}$, so $\bar v = 12.0\ \mathrm{m/s}$. At the start he speeds up from rest, so his average over the first 20 m is far below his speed at 20 m. At the end he runs at about his top speed. The reaction time is not part of his motion, so it does not belong in the first interval.
:::

::: answer exr:balcony-throw
It hits the ground 3.04 s after the throw, at 19.9 m/s. The top is at 20.1 m, at 1.02 s.
:::

::: solution exr:balcony-throw
With $y_0 = 15\ \mathrm{m}$, $v_0 = 10\ \mathrm{m/s}$ and $a = -g$: $y = 15 + 10t - 4.905t^2$. Set $y = 0$ and solve the quadratic: $t = (10 + \sqrt{100 + 2 \times 9.81 \times 15})/9.81\ \mathrm{s} = (10 + 19.86)/9.81\ \mathrm{s} = 3.04\ \mathrm{s}$. The other root is negative and has no meaning here. The speed follows from $v^2 = v_0^2 + 2a(y - y_0) = 100 + 2 \times 9.81 \times 15 = 394$, so $\lvert v \rvert = 19.9\ \mathrm{m/s}$. The $y$-$t$ graph is a parabola with its top at $t = 10/9.81\ \mathrm{s} = 1.02\ \mathrm{s}$ and $y = 15 + 100/19.62 = 20.1\ \mathrm{m}$. The $v$-$t$ graph is a straight line from $+10$ to $-19.9\ \mathrm{m/s}$ with slope $-g$.
:::

::: answer exr:two-trains
They pass 272.5 s after A leaves, 6.81 km from P.
:::

::: solution exr:two-trains
Take $t = 0$ when A leaves P, and $x$ from P toward Q. Then $x_A = 25t$, and for $t \ge 60\ \mathrm{s}$, $x_B = 10\,000 - 15(t - 60)$, in metres and seconds. They pass where $x_A = x_B$: $25t = 10\,900 - 15t$, so $t = 272.5\ \mathrm{s}$ and $x = 6812\ \mathrm{m}$. On the $x$-$t$ graph A is a line up from the origin with slope 25 m/s. B is flat at 10 km until 60 s and then falls with slope $-15\ \mathrm{m/s}$. The crossing point is the meeting.
:::

::: answer exr:lift-record
The top speed is 2.0 m/s and the lift climbs 25 m.
:::

::: solution exr:lift-record
The area under the $a$-$t$ graph up to 2.5 s is $0.80 \times 2.5 = 2.0\ \mathrm{m/s}$, so the lift reaches 2.0 m/s. The last 2.5 s take the same area off, and it stops. The $v$-$t$ graph is a trapezoid: up in 2.5 s, flat for 10 s, down in 2.5 s. The height is its area: $\tfrac12 \times 2.5 \times 2.0 + 10 \times 2.0 + \tfrac12 \times 2.5 \times 2.0 = 2.5 + 20 + 2.5 = 25\ \mathrm{m}$. The $y$-$t$ graph bends up for 2.5 s, rises in a straight line for 10 s and bends down to a flat end.
:::

::: answer exr:ruler-drop
(a) 0.19 s. (b) At 4.9 cm, 11.0 cm and 19.6 cm. (c) The distance grows as the square of the time.
:::

::: solution exr:ruler-drop
The ruler falls freely from rest, so $d = \tfrac12 g t^2$ and $t = \sqrt{2d/g}$. (a) $t = \sqrt{2 \times 0.18/9.81}\ \mathrm{s} = 0.19\ \mathrm{s}$. (b) $d = \tfrac12 g t^2$ gives 4.9 cm for 0.10 s, 11.0 cm for 0.15 s and 19.6 cm for 0.20 s. (c) The ruler speeds up, so each extra 0.05 s adds more length than the one before. A reaction time near 0.2 s is common; a ruler 30 cm long measures up to 0.25 s.
:::

::: answer exr:central-difference-exact
The central difference is $v_0 + a t = v(t)$; the forward difference is $v(t) + \tfrac12 a\,\Delta t$, which is the exact velocity at $t + \tfrac12 \Delta t$.
:::

::: solution exr:central-difference-exact
$x(t + \Delta t) - x(t - \Delta t) = v_0 \cdot 2\Delta t + \tfrac12 a [(t + \Delta t)^2 - (t - \Delta t)^2] = 2 v_0 \Delta t + 2 a t\,\Delta t$. Divide by $2\Delta t$: $v_0 + a t$, which is $v(t)$ for each $\Delta t$. For the forward difference, $x(t + \Delta t) - x(t) = v_0 \Delta t + \tfrac12 a (2t\,\Delta t + \Delta t^2)$, and division by $\Delta t$ gives $v_0 + a t + \tfrac12 a\,\Delta t = v(t) + \tfrac12 a\,\Delta t$. Since $v(t + \tfrac12\Delta t) = v_0 + a t + \tfrac12 a\,\Delta t$, the forward difference is the exact velocity at the middle of its step.
:::

::: answer exr:galileo-odd
(a) 33, 97, 168, 228, 298, 368, 428, 484; divided by 33: 1.0, 2.9, 5.1, 6.9, 9.0, 11.2, 13.0, 14.7, close to 1, 3, 5, ..., 15. (b) 33.0, 32.5, 33.1, 32.9, 33.0, 33.1, 33.1, 32.9. (c) The distance from rest grows as $t^2$: a constant acceleration.
:::

::: solution exr:galileo-odd
(a) Subtract each total from the next. The ratios to the first interval are close to the odd numbers; the largest gap is 0.3 at the last interval, about 2 percent. (b) The ratio $d/n^2$ is constant to within 2 percent. (c) For a constant acceleration from rest, $d = \tfrac12 a t^2$, so $d/n^2$ is constant, and the distance in the interval $n$ is $\tfrac12 a \Delta t^2 [n^2 - (n - 1)^2] = \tfrac12 a \Delta t^2 (2n - 1)$, which grows as the odd numbers. The data support constant acceleration on the slope. They cannot give $a$ in SI units, because we do not know the punto and the interval to good precision.
:::

::: answer exr:trapezoid-program
(a) The trapezoid result agrees with the exact $x(10\ \mathrm{s}) = 0$ to better than $10^{-6}\ \mathrm{m}$. (b) The error is 0.50 m, as $\tfrac12 \times 0.01 \times 10^2 = 0.5\ \mathrm{m}$ predicts.
:::

::: solution exr:trapezoid-program
The program keeps $v$ and $x$ and repeats, for $k = 0$ to 499 with $\Delta t = 0.02\ \mathrm{s}$: $v_{k+1} = v_k + \tfrac12 (a_k + a_{k+1}) \Delta t$ and $x_{k+1} = x_k + \tfrac12 (v_k + v_{k+1}) \Delta t$, from $v_0 = x_0 = 0$. A record of 50 samples in each period of the shake gives an error far below the size of the swing, 10 cm. With the offset, each step adds $0.01\ \mathrm{m/s^2} \times \Delta t$ to the velocity, so after 10 s the velocity is wrong by 0.10 m/s and the position by 0.50 m. The offset does not cancel; the swing does.
:::

::: answer exr:throw-in-the-hand
About $200\ \mathrm{m/s^2}$, or about $20g$.
:::

::: solution exr:throw-in-the-hand
Model: the hand gives the ball a constant acceleration from rest over $d = 1\ \mathrm{m}$. Then $v^2 = 2 a d$, so $a = v^2/2d = (20\ \mathrm{m/s})^2 / 2\ \mathrm{m} = 200\ \mathrm{m/s^2}$, which is $200/9.81 \approx 20$ times $g$. The real acceleration is not constant, so its peak is larger than this average. The throw takes $2d/v = 0.1\ \mathrm{s}$.
:::

::: answer exr:phone-on-the-floor
(a) $g = 10.11 \pm 0.13\ \mathrm{m/s^2}$. (b) No: it is $0.32\ \mathrm{m/s^2}$ too high, 2.5 standard uncertainties. (c) The click reaches the phone late. After the correction, $g = 9.87 \pm 0.13\ \mathrm{m/s^2}$, which agrees.
:::

::: solution exr:phone-on-the-floor
(a) Take $X = \sqrt{H}$: 0.6325, 0.8367, 1.0000, 1.1180 and 1.2247 in $\sqrt{\mathrm{m}}$. A least-squares fit gives $\beta = 0.4448 \pm 0.0028\ \mathrm{s/\sqrt{m}}$ and $\tau = 0.009 \pm 0.003\ \mathrm{s}$, with the uncertainties from the scatter of the five points about the line. Then $g = 2/\beta^2 = 10.11\ \mathrm{m/s^2}$ and $\delta g = g \times 2\,\delta\beta/\beta = 0.13\ \mathrm{m/s^2}$.

(b) The difference from the local value is $10.11 - 9.787 = 0.32\ \mathrm{m/s^2}$, which is 2.5 times the standard uncertainty. A chance difference this large is rare, so a systematic error is likely.

(c) The phone is on the floor. The click of the ruler starts at the height $H$, and it needs the time $H/(343\ \mathrm{m/s})$ to reach the phone. The landing is next to the phone. So the clock starts late, and each time is short by $H/(343\ \mathrm{m/s})$: 1.2 ms at 0.4 m and 4.4 ms at 1.5 m. This error grows with $H$, so it changes the slope and not only the intercept. Add $H/(343\ \mathrm{m/s})$ to each time: 0.2922, 0.3820, 0.4569, 0.5116 and 0.5574 s. The new fit gives $\beta = 0.4501 \pm 0.0029\ \mathrm{s/\sqrt{m}}$, $\tau = 0.007\ \mathrm{s}$ and $g = 9.87 \pm 0.13\ \mathrm{m/s^2}$. It differs from $9.787\ \mathrm{m/s^2}$ by $0.08\ \mathrm{m/s^2}$, less than one standard uncertainty. With the phone at half height, as the lab asks, the two delays cancel.
:::

::: answer exr:mean-speed-of-a-fall
(a) $\tfrac12 v_\mathrm{f}$. (b) $\tfrac23 v_\mathrm{f}$. (c) The average over the time is the average velocity of @eq:average-velocity.
:::

::: hint exr:mean-speed-of-a-fall
Over time the speed is $g t$, a straight line. Over the height, use the speed after a fall through $s$, $v = \sqrt{2 g s}$, and integrate $s^{1/2}$. The stone spends more of the time at low speed than at high speed, but each centimetre of height counts the same in (b).
:::

::: answer exr:best-step
The best step is about $m = 12$ frames, or $\Delta t \approx 0.05\ \mathrm{s}$, with a root-mean-square error of about 0.016 m/s.
:::

::: hint exr:best-step
For a central difference over $\pm\Delta t$, the error from the curve is about $\tfrac16 \lvert \mathrm{d}^3x/\mathrm{d}t^3 \rvert \Delta t^2$ and the error from the noise is $\sigma_x / (\sqrt2\,\Delta t)$. Here $\lvert \mathrm{d}^3x/\mathrm{d}t^3 \rvert$ is at most $A\omega^3$. Find where their sum is smallest, and compare with the program.
:::

::: answer exr:window
About 2.2 m.
:::

::: hint exr:window
The average velocity over the window, $1.5\ \mathrm{m} / 0.20\ \mathrm{s}$, is the velocity at the middle instant of the 0.20 s, because the acceleration is constant. Find the velocity 0.10 s later, at the top of the window, and use $v^2 = 2 g H$.
:::
