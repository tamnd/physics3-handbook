---
title: Solutions
---

## Check yourself

::: answer chk:weight-and-normal-force
1. The box is at rest, so the forces on it add to zero: $F_N = mg + \qty{15}{N} = \qty{2.0}{kg} \times \const{g} + \qty{15}{N} = \qty{34.6}{N}$, up.
2. Take $y$ up. The lift moves down and speeds up, so $a_y = \qty{-2.0}{m/s^2}$. By @eq:apparent-weight, $F_N = m(g + a_y) = \qty{60}{kg} \times (\const{g} - \qty{2.0}{m/s^2}) = \qty{468.6}{N}$. The scale divides by $g$ and shows $\qty{468.6}{N} / \const{g} = \qty{47.8}{kg}$.
3. The partner of the weight is the pull of the book on the Earth, up, on the Earth. The partner of the normal force is the push of the book on the table, down, on the table.
4. No. From $\qty{33}{kg} \times g = \qty{30}{kg} \times (g + a_y)$ you get $a_y = +0.10\,g = \qty{+0.981}{m/s^2}$: the acceleration points up. The lift either moves up and speeds up, or moves down and slows down. A scale measures the acceleration, not the velocity.
:::

::: answer chk:friction
1. The largest static friction is $\mu_s F_N = 0.50 \times \qty{20}{kg} \times \const{g} = \qty{98.1}{N}$. The push of 60 N is less, so the box does not move, and the friction is 60 N, against the push.
2. Now the push is more than 98.1 N, so the box slides. The friction is $F_{f,k} = \mu_k F_N = 0.40 \times \qty{196.2}{N} = \qty{78.5}{N}$, and $a = (120 - 78.5)\ \mathrm{N} / \qty{20}{kg} = \qty{2.08}{m/s^2}$.
3. By @eq:repose, $\mu_s = \tan 17° = 0.31$.
4. Forward, in the direction of the motion. The driving wheels push back on the road; the road pushes forward on the wheels with static friction. This is the force that speeds up the car.
:::

::: answer chk:slopes
1. $a = g\sin 20° = \const{g} \times 0.342 = \qty{3.36}{m/s^2}$, down the slope.
2. By @eq:slope-friction, $a = \const{g} \times (0.342 - 0.20 \times 0.940) = \qty{1.51}{m/s^2}$.
3. Neither. In @eq:slope-friction the mass cancels, so both blocks have the same acceleration.
4. $\mu_s \ge \tan 12° = 0.21$. The weight, the normal force and the largest friction are all proportional to $m$, so $m$ cancels from the condition $mg\sin\theta \le \mu_s mg\cos\theta$.
:::

::: answer chk:springs
1. The spring holds the weight $\qty{0.20}{kg} \times \const{g} = \qty{1.962}{N}$ at a stretch of 0.040 m, so $k = \qty{1.962}{N} / \qty{0.040}{m} = \qty{49}{N/m}$.
2. The whole spring is the two halves in series. By @eq:springs-series, $1/k = 2/k_\text{half}$, so $k_\text{half} = 2k = \qty{98}{N/m}$. Each half has half the stretch under the same force.
3. By @eq:springs-parallel, $k = 98 + 98 = \qty{196}{N/m}$, four times the constant of the whole spring.
4. $T = 2\pi\sqrt{m/k} = 2\pi\sqrt{0.20/49.05}\ \mathrm{s} = \qty{0.40}{s}$.
:::

::: answer chk:tension
1. $F_T = ma = \qty{10}{kg} \times \qty{2.0}{m/s^2} = \qty{20}{N}$. An ideal rope has no mass, so the tension is the same at both ends, even though the rope accelerates.
2. Three parts of the rope hold the moving block, so $3F_T = \qty{600}{N}$ and the pull is 200 N.
3. @eq:capstan gives $\theta = \ln 10 / 0.20 = \qty{11.5}{rad} = 1.83$ turns. So two full turns are needed.
:::

::: answer chk:drag
1. Zero. At the terminal speed the drag equals the weight. The ball moves at a constant velocity and does not accelerate.
2. By @eq:terminal-speed, $v_t$ grows as $\sqrt{m}$, so it is $\sqrt{4} = 2$ times as large.
3. $\mathrm{Re} = \rho v d/\eta = 1.204 \times 10 \times 0.01 / (1.81 \times 10^{-5}) = 6.7 \times 10^3$. This is in the range from $10^3$ to $10^5$, so the drag is quadratic.
4. By @eq:terminal-speed, $v_t$ grows as $1/\sqrt{A}$, so it is $\sqrt{2} = 1.41$ times as large.
:::

::: answer chk:forces-in-circles
1. Static friction of the road on the tyres.
2. By a factor of 4, because the force is $mv^2/r$.
3. $\sqrt{gr} = \sqrt{\const{g} \times \qty{0.90}{m}} = \qty{2.97}{m/s}$.
4. The periods are equal, because $T = 2\pi\sqrt{L\cos\alpha/g}$ has no mass in it. The tension $mg/\cos\alpha$ of the heavier ball is twice as large.
:::

## Exercises

::: answer exr:box-at-rest
1. It stays at rest; the friction is 80 N. 2. It slides with $a = \qty{3.06}{m/s^2}$.
:::

::: solution exr:box-at-rest
The forces on the box are the weight down, the normal force up, the push to the right and the friction to the left. Vertically $F_N = mg = \qty{25}{kg} \times \const{g} = \qty{245.3}{N}$.

1. The largest static friction is $\mu_s F_N = 0.45 \times \qty{245.3}{N} = \qty{110.4}{N}$. The push of 80 N is less, so the box stays at rest, and the friction is 80 N, to the left.
2. 150 N is more than 110.4 N, so the box slides. The friction is $F_{f,k} = 0.30 \times \qty{245.3}{N} = \qty{73.6}{N}$, and $a = (150 - 73.6)\ \mathrm{N} / \qty{25}{kg} = \qty{3.06}{m/s^2}$.
:::

::: answer exr:slope-30
$a = \qty{2.78}{m/s^2}$; after 2.0 s, 5.56 m/s and 5.56 m.
:::

::: solution exr:slope-30
Take $x$ down the slope. As in @eq:slope-friction, $a = g(\sin 30° - \mu_k\cos 30°) = \const{g} \times (0.500 - 0.25 \times 0.866) = \qty{2.78}{m/s^2}$. After 2.0 s the speed is $at = \qty{5.56}{m/s}$ and the distance is $\tfrac12 at^2 = \qty{5.56}{m}$.
:::

::: answer exr:sand-pile
$\theta_r \approx 34°$ and $\mu_s \approx 0.67$.
:::

::: solution exr:sand-pile
The side of the pile rises 0.30 m over the radius of 0.45 m, so $\tan\theta_r = 0.30 / 0.45 = 0.67$ and $\theta_r = 34°$. By @eq:repose, $\mu_s \approx 0.67$. It is only an estimate. The side of a real pile is not a straight line, and the height and the base are hard to measure to better than a few centimetres. Grains also roll as well as slide.
:::

::: answer exr:lift-reading
$a_y = \qty{1.07}{m/s^2}$, up; the lift moves up and speeds up.
:::

::: solution exr:lift-reading
The scale shows $F_N / g$. So $F_N = \qty{61}{kg} \times g$, and by @eq:apparent-weight $a_y = (61/55 - 1)\,g = \qty{1.07}{m/s^2}$, up. The acceleration points up. At the start of a ride the lift speeds up, so it moves up. A lift on its way down has an upward acceleration only when it slows down, at the end of a ride.
:::

::: answer exr:parallel-springs
The stretch is 7.36 cm; the springs pull with 11.0 N and 18.4 N.
:::

::: solution exr:parallel-springs
The bar stays level, so both springs have the same stretch $x$, and by @eq:springs-parallel the pair has $k = \qty{150}{N/m} + \qty{250}{N/m} = \qty{400}{N/m}$. The bar is at rest, so the springs hold the weight $\qty{3.0}{kg} \times \const{g} = \qty{29.43}{N}$, and $x = \qty{29.43}{N} / \qty{400}{N/m} = \qty{7.36}{cm}$. The forces are $\qty{150}{N/m} \times \qty{0.0736}{m} = \qty{11.0}{N}$ and $\qty{250}{N/m} \times \qty{0.0736}{m} = \qty{18.4}{N}$. Their sum is the weight, and the stiffer spring carries more.
:::

::: answer exr:cyclist-drag
About 17 N and 140 W.
:::

::: solution exr:cyclist-drag
The speed is $30/3.6 = \qty{8.3}{m/s}$. @eq:drag-quadratic gives $F_D = \tfrac12 \times 1.2 \times 0.4 \times 8.3^2\ \mathrm{N} \approx \qty{17}{N}$. The power is $F_D v \approx \qty{17}{N} \times \qty{8.3}{m/s} \approx \qty{140}{W}$, about what a fit person can keep up for an hour. A racing cyclist who bends low makes $A$ smaller, and $C_\mathrm{D}A$ falls to about 0.3 m². The drag at a given speed falls in the same ratio, and the power at a given speed falls too.
:::

::: answer exr:flat-curve
18.5 m/s (66.7 km/h) on the dry road and 15.7 m/s (56.4 km/h) on the wet road; the mass cancels.
:::

::: solution exr:flat-curve
On a flat curve static friction is the only force toward the centre, so $mv^2/r \le \mu_s mg$, and @eq:flat-curve-vmax gives $v_\text{max} = \sqrt{\mu_s g r}$. On the dry road $v_\text{max} = \sqrt{0.70 \times \const{g} \times \qty{50}{m}} = \qty{18.5}{m/s}$, which is 66.7 km/h. On the wet road $v_\text{max} = \sqrt{0.50 \times \const{g} \times \qty{50}{m}} = \qty{15.7}{m/s}$, which is 56.4 km/h. The mass is on both sides of the inequality and cancels, so a heavy truck and a light car with the same tyres have the same top speed.
:::

::: answer exr:hold-on-slope
From 12.9 N to 32.2 N.
:::

::: solution exr:hold-on-slope
Take $x$ up the slope. The forces are the weight, the normal force $F_N = mg\cos 35° = \qty{32.14}{N}$, the push $F$ up the slope and the static friction. The part of the weight down the slope is $mg\sin 35° = \qty{22.51}{N}$, and the largest friction is $\mu_s F_N = \qty{9.64}{N}$.

With the smallest push, the block is about to slide down, so the friction points up the slope at its limit: $F + \qty{9.64}{N} = \qty{22.51}{N}$, and $F = \qty{12.9}{N}$. With the largest push, the block is about to slide up, so the friction points down the slope at its limit: $F = \qty{22.51}{N} + \qty{9.64}{N} = \qty{32.2}{N}$. For each push between these values, static friction takes the size and the direction that hold the block.
:::

::: answer exr:wet-road
79.6 m and 6.37 s on the wet road, 45.5 m on the dry road; the mass cancels.
:::

::: solution exr:wet-road
The forces on the car are the weight, the normal force $F_N = mg$ and kinetic friction $\mu_k mg$ backward. So the car slows at $a = \mu_k g$, and $m$ cancels. On the wet road $a = 0.40 \times \const{g} = \qty{3.92}{m/s^2}$. The stopping distance is $v^2/(2a) = (\qty{25}{m/s})^2 / (2 \times \qty{3.92}{m/s^2}) = \qty{79.6}{m}$, and the time is $v/a = \qty{6.37}{s}$. On the dry road $a = \qty{6.87}{m/s^2}$ and the distance is 45.5 m. A heavier car needs a larger force to stop, but it also presses harder on the road, and the two effects cancel. Anti-lock brakes keep the wheels turning, so that the friction stays static, which is larger than kinetic friction.
:::

::: answer exr:book-on-wall
$F \ge mg/\mu_s = \qty{19.6}{N}$.
:::

::: solution exr:book-on-wall
The forces on the book are the weight $mg$ down, the push $F$ into the wall, the normal force of the wall $F_N$ out of the wall, and static friction $F_{f,s}$ along the wall. Horizontally $F_N = F$. Vertically $F_{f,s} = mg$, up. The book stays while $F_{f,s} \le \mu_s F_N$, that is $mg \le \mu_s F$, or $F \ge mg/\mu_s$. For $m = \qty{0.80}{kg}$ and $\mu_s = 0.40$ this is $F \ge \qty{19.6}{N}$. A larger push makes the largest possible friction larger, but the friction itself stays at $mg$, because that is the value that holds the book.
:::

::: answer exr:spring-in-lift
1. 7.85 cm at rest, 9.05 cm in the lift. 2. $a_y = \qty{-2.31}{m/s^2}$, down.
:::

::: solution exr:spring-in-lift
Take $y$ up. The forces on the mass are the weight $mg$ down and the spring force $kx$ up, so $kx - mg = ma_y$ and $x = m(g + a_y)/k$.

1. At rest $x = \qty{2.0}{kg} \times \const{g} / \qty{250}{N/m} = \qty{7.85}{cm}$. With $a_y = \qty{+1.5}{m/s^2}$, $x = \qty{2.0}{kg} \times \qty{11.31}{m/s^2} / \qty{250}{N/m} = \qty{9.05}{cm}$.
2. $a_y = kx/m - g = (\qty{250}{N/m} \times \qty{0.060}{m} / \qty{2.0}{kg} - \const{g}) = \qty{-2.31}{m/s^2}$. The acceleration points down. The lift either moves down and speeds up, or moves up and slows down. The spring cannot tell which. The scale of @sec:weight-and-normal-force cannot tell either.
:::

::: answer exr:rope-over-bar
430 N to lift the bucket, 89.5 N to lower it.
:::

::: solution exr:rope-over-bar
The weight of the bucket is $\qty{20}{kg} \times \const{g} = \qty{196.2}{N}$, and the angle of contact is $\pi$. To lift the bucket, the free end is the end that pulls harder, so @eq:capstan gives $F = \qty{196.2}{N} \times e^{0.25\pi} = \qty{196.2}{N} \times 2.193 = \qty{430}{N}$, more than twice the weight. To lower it, the bucket end pulls harder, and $F = \qty{196.2}{N} \times e^{-0.25\pi} = \qty{89.5}{N}$, less than half the weight. A fixed bar is a poor pulley for lifting and a good brake for lowering.
:::

::: answer exr:parachute
1. $v_t = \qty{5.7}{m/s}$. 2. About 75 kN, and an acceleration of about $94\,g$ up.
:::

::: solution exr:parachute
1. Her weight is $\qty{80}{kg} \times \const{g} = \qty{785}{N}$. @eq:terminal-speed gives $v_t = \sqrt{2 \times \qty{785}{N} / (\qty{1.20}{kg/m^3} \times \qty{40}{m^2})} = \qty{5.7}{m/s}$.
2. The drag is $\tfrac12 C_\mathrm{D}\rho A v^2$, and at $v_\text{new}$ it equals the weight. So at the speed $v_\text{old}$ it is $(v_\text{old}/v_\text{new})^2 = (55.8/5.72)^2 \approx 95$ times the weight, about 75 kN. The net force is then $94\,mg$ up, and her acceleration is $94\,g \approx \qty{920}{m/s^2}$, up.
3. An acceleration of 94 $g$ would injure her and could tear the canopy. A parachute that opens over 2 to 3 s lets her slow down while the drag grows, so that the largest acceleration stays at a few $g$.
:::

::: answer exr:raindrops
$C_\mathrm{D} = 0.67$, 0.51, 0.50 and 0.66 for 1, 2, 3 and 5 mm.
:::

::: solution exr:raindrops
At the terminal speed $mg = \tfrac12 C_\mathrm{D}\rho A v_t^2$, with $m = \rho_\text{water}\pi d^3/6$ and $A = \pi d^2/4$. Then $C_\mathrm{D} = 2mg/(\rho A v_t^2) = 4\rho_\text{water}gd/(3\rho v_t^2)$. For the four drops: $C_\mathrm{D} = 0.67$ for 1.0 mm, 0.51 for 2.0 mm, 0.50 for 3.0 mm and 0.66 for 5.0 mm. $C_\mathrm{D}$ is nearly constant, near 0.5, from 2 mm to 3 mm, where the quadratic law holds well. The small drop is still near the range where viscosity adds to the drag. The large drop flattens as it falls, so its area grows and its shape is no longer a sphere; the formula for a sphere then gives a larger $C_\mathrm{D}$.
:::

::: answer exr:tanh-fall
$y = (v_t^2/g)\ln\cosh(gt/v_t)$; the body falls behind by $(v_t^2/g)\ln 2$.
:::

::: solution exr:tanh-fall
1. With $z = gt/v_t$, $\dot{v} = v_t (g/v_t)(1 - \tanh^2 z) = g(1 - v^2/v_t^2)$, which is @eq:fall-drag. Also $v(0) = 0$.
2. $y = \int_0^t v\,\mathrm{d}t' = v_t\int_0^t \tanh(gt'/v_t)\,\mathrm{d}t' = (v_t^2/g)\ln\cosh(gt/v_t)$, because the derivative of $\ln\cosh z$ is $\tanh z$, and $\ln\cosh 0 = 0$.
3. For large $z$, $\cosh z \approx e^z/2$, so $\ln\cosh z \approx z - \ln 2$ and $y \approx v_t t - (v_t^2/g)\ln 2$. The body is behind by $(v_t^2/g)\ln 2 = 0.69\,v_t^2/g$, the distance lost while it gained its speed.
:::

::: answer exr:swing-ride
$r = \qty{5.87}{m}$, $v = \qty{6.35}{m/s}$, one turn in 5.81 s, and a tension of 838 N.
:::

::: solution exr:swing-ride
The seat is $\qty{5.0}{m} \times \sin 35° = \qty{2.87}{m}$ farther out than the rim, so $r = \qty{3.0}{m} + \qty{2.87}{m} = \qty{5.87}{m}$. The forces on the rider and the seat are the weight and the tension along the chain, as for the conical pendulum of @fig:conical-pendulum. Vertically $F_T\cos 35° = mg$, and toward the axis $F_T\sin 35° = mv^2/r$. The ratio gives $\tan 35° = v^2/(gr)$, so $v = \sqrt{gr\tan 35°} = \sqrt{\const{g} \times \qty{5.87}{m} \times 0.700} = \qty{6.35}{m/s}$. One turn takes $2\pi r/v = \qty{5.81}{s}$, about 10 turns a minute. The tension is $F_T = mg/\cos 35° = \qty{70}{kg} \times \const{g} / 0.819 = \qty{838}{N}$, 1.22 times the weight. The formula $T = 2\pi\sqrt{L\cos\alpha/g}$ of @eq:conical-pendulum does not hold here, because the chain hangs from a point 3.0 m from the axis and not on it.
:::


::: answer exr:filter-steps
1. The step values are $v = 0.490, 0.884, 1.058, \qty{1.095}{m/s}$ and $y = 0, 0.025, 0.069, \qty{0.122}{m}$.
2. The exact values are $v = 0.460, 0.784, 0.958, \qty{1.040}{m/s}$ and $y = 0.012, 0.044, 0.088, \qty{0.138}{m}$. The step $v$ is too large and the step $y$ too small.
3. The steps give 1.908 s against the exact 1.896 s, an error of 0.012 s. With $\Delta t = \qty{0.025}{s}$ the steps give 1.901 s: the error halves.
:::

::: solution exr:filter-steps
1. Each step uses the values at the start of the step. At $t = 0$, $v = 0$, so $v_1 = g\Delta t = \const{g} \times \qty{0.05}{s} = \qty{0.4905}{m/s}$ and $y_1 = 0$. Then $v_2 = \qty{0.4905}{m/s} + \const{g} \times (1 - 0.4905^2/1.10^2) \times \qty{0.05}{s} = \qty{0.8835}{m/s}$ and $y_2 = \qty{0.4905}{m/s} \times \qty{0.05}{s} = \qty{0.0245}{m}$. In the same way $v_3 = \qty{1.0576}{m/s}$, $y_3 = \qty{0.0687}{m}$, $v_4 = \qty{1.0947}{m/s}$ and $y_4 = \qty{0.1216}{m}$.
2. With $v_t/g = \qty{0.1121}{s}$, @eq:fall-tanh gives $v = 0.4604$, $0.7835$, $0.9582$ and $\qty{1.0396}{m/s}$. The distance is $y = 0.0119$, $0.0437$, $0.0877$ and $\qty{0.1379}{m}$. The step $v$ is too large, because each step uses the acceleration at its start, and the acceleration falls during the step. The step $y$ is too small, because each step uses the speed at its start, and the speed rises during the step.
3. The steps pass 2.0 m between 1.90 s and 1.95 s. A straight line between the two steps gives 1.908 s. The exact time is $t = (v_t/g)\,\mathrm{arccosh}\,e^{gh/v_t^2} = \qty{1.896}{s}$. The error is 0.012 s, less than 1 percent, because the filter falls at $v_t$ for most of the time. With $\Delta t = \qty{0.025}{s}$ the time is 1.901 s, an error of 0.005 s. With $\Delta t = \qty{0.01}{s}$ it is 1.898 s. The error is close to proportional to $\Delta t$, as for any method of this kind.
:::


::: answer exr:ice-slope
1. $\mu_s \ge \tan 15° = 0.27$.
2. No. Even the highest $\mu_s$ of ice, about 0.2, is less than 0.27, so the car slides.
3. 2.9° for $\mu_s = 0.05$, 5.7° for 0.10 and 11.3° for 0.20.
4. No. While it slides, the friction is $\mu_k F_N$ with $\mu_k < \mu_s < \tan 15°$, so the car speeds up down the slope.
:::

::: solution exr:ice-slope
1. Three forces act on the car: the weight $\mathbf{F}_g$, the normal force $\mathbf{F}_N$ of the road, out of the road, and static friction up the slope. Across the slope $F_N = mg\cos 15°$. Along the slope the car stays at rest when $mg\sin 15° = F_{f,s} \le \mu_s mg\cos 15°$. The mass cancels, and $\mu_s \ge \tan 15° = 0.268$. This is the angle of repose of @eq:repose.
2. The highest value for ice is about 0.2, below 0.268. So the street cannot hold the car on any kind of ice, and the car slides down the slope.
3. The steepest slope is $\theta = \arctan\mu_s$: $\arctan 0.05 = 2.9°$, $\arctan 0.10 = 5.7°$ and $\arctan 0.20 = 11.3°$. On wet ice even a slope of 3° can be too steep.
4. Once the car slides, kinetic friction acts. For tyres on ice $\mu_k$ is less than $\mu_s$, which is less than 0.268. The net force down the slope is $mg(\sin 15° - \mu_k\cos 15°) > 0$, so the car speeds up. For $\mu_k = 0.10$ the acceleration is $\const{g} \times (0.259 - 0.10 \times 0.966) = \qty{1.6}{m/s^2}$. It slows down only where the slope is flatter than $\arctan\mu_k$.
:::


::: answer exr:lab-mu
1. $\bar\theta_s = 24.6°$, $\sigma = 1.2°$, standard error $0.4°$; $\mu_s = 0.458 \pm 0.008$, so $\mu_s = 0.46 \pm 0.01$.
2. It stays at rest, because $\tan 22° = 0.40 < 0.46$. After the push it speeds up, because $0.40 > \mu_k$.
3. No. $\tan 20° = 0.364$ is within one uncertainty of $\mu_k = 0.355 \pm 0.016$.
:::

::: solution exr:lab-mu
1. The sum of the ten angles is 246.1°, so $\bar\theta_s = 24.61°$. The sum of the squares of the deviations from the mean is 13.41, so $\sigma = \sqrt{13.41/9} = 1.22°$. The standard error is $\sigma/\sqrt{10} = 0.39°$. By @eq:repose, $\mu_s = \tan 24.61° = 0.458$. The uncertainty is $0.39° \times (\pi/180)/\cos^2 24.61° = 0.0068/0.826 = 0.008$. So $\mu_s = 0.46 \pm 0.01$.
2. At rest, the phone stays when $\tan\theta \le \mu_s$. Here $\tan 22° = 0.404$, well below $0.46$, so it stays. Once it slides, the acceleration down the board is $g(\sin 22° - \mu_k\cos 22°) = \const{g} \times (0.375 - 0.355 \times 0.927) = \qty{0.45}{m/s^2}$. This is positive, so the phone speeds up and slides to the end of the board.
3. At 20° the acceleration is $\const{g} \times (0.342 - \mu_k \times 0.940)$. For $\mu_k = 0.355$ it is $\qty{+0.08}{m/s^2}$, so the phone slowly speeds up. But $\tan 20° = 0.364$ lies within the uncertainty of $\mu_k$. For $\mu_k = 0.371$ the acceleration is $\qty{-0.06}{m/s^2}$, and the phone stops. The record cannot decide. To decide, measure $\mu_k$ more precisely, or make the test at 20° directly.
:::

::: answer exr:sledge-up-slope
The best angle is the one of @eq:sledge-best; 80.1 N along the slope, 79.7 N at 5.7°.
:::

::: hint exr:sledge-up-slope
Take $x$ up the slope and $y$ out of it. The rope gives $F_T\cos\phi$ along $x$ and $F_T\sin\phi$ along $y$. Then $F_N = mg\cos\theta - F_T\sin\phi$, and the condition of constant speed is $F_T\cos\phi = mg\sin\theta + \mu_k F_N$. Solve for $F_T$; the numerator does not depend on $\phi$, so the best angle is the one of @eq:sledge-best. For the numbers, the pull along the slope is 80.1 N, and the pull at 5.7° is 79.7 N.
:::

::: answer exr:throw-up-drag
$t_\text{up} = \qty{1.80}{s}$, $h = \qty{16.9}{m}$, final speed 16.6 m/s.
:::

::: hint exr:throw-up-drag
On the way up both the weight and the drag point down, so $m\dot{v} = -mg - Bv^2$ with $B = mg/v_t^2$. Separate the variables and use $\int \mathrm{d}u/(1 + u^2) = \arctan u$. For the height, write $\dot{v} = v\,\mathrm{d}v/\mathrm{d}y$ and integrate $v\,\mathrm{d}v/(1 + v^2/v_t^2) = -g\,\mathrm{d}y$. On the way down use @eq:fall-drag in the same way, and the height $h$ of part 1. For the numbers: $t_\text{up} = \qty{1.80}{s}$, $h = \qty{16.9}{m}$ and the final speed 16.6 m/s, against 2.04 s, 20.4 m and 20 m/s without drag.
:::

::: answer exr:heavy-rope-capstan
1. The balance of a piece of rope across and along the bar gives the equation.
2. $F_T = C e^{\mu\phi} + \lambda gR\,\big[(1 - \mu^2)\cos\phi + 2\mu\sin\phi\big]/(1 + \mu^2)$, which gives the result.
3. For $\mu = 0$, $L_2 = L_1$. For $R \to 0$, $L_2 = L_1 e^{\mu\pi}$, @eq:capstan.
4. $k = \qty{0.0275}{m}$ and $L_2 = \qty{2.66}{m}$, against $L_1 e^{0.30\pi} = \qty{2.57}{m}$.
:::

::: hint exr:heavy-rope-capstan
Put the piece of rope at the point $R(\sin\phi, \cos\phi)$. Its weight is $\lambda gR\,\mathrm{d}\phi$, down. Out of the bar, the normal force $\mathrm{d}F_N$ balances the pull $F_T\,\mathrm{d}\phi$ of the two tensions and the part $\lambda gR\cos\phi\,\mathrm{d}\phi$ of the weight into the bar. Along the rope, $\mathrm{d}F_T$ and the part $\lambda gR\sin\phi\,\mathrm{d}\phi$ of the weight toward the right are balanced by the largest friction, $\mu\,\mathrm{d}F_N$, toward the left. For part 2, try $F_T = A\cos\phi + B\sin\phi$ for a particular solution. You get $A = \lambda gR(1 - \mu^2)/(1 + \mu^2)$ and $B = \lambda g k$, and $C$ follows from the tension at $\phi = -\pi/2$. Also check that $\mathrm{d}F_N/\mathrm{d}\phi = F_T + \lambda gR\cos\phi$ stays positive, so that the rope presses on the bar everywhere. For part 4, $e^{0.30\pi} = 2.566$, so $L_2 = \qty{1.0275}{m} \times 2.566 + \qty{0.0275}{m} = \qty{2.664}{m}$. The rope on the bar adds about 0.10 m, 4 percent.
:::
