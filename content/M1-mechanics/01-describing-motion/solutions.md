---
title: Solutions
---

## Check yourself

::: answer chk:position-and-time
1. In panel (a) the car ends at $x = \qty{50}{m}$ and its displacement is $\qty{50}{m} - \qty{30}{m} = \qty{20}{m}$. In panel (b) it ends at $x = 0$ and its displacement is $0 - (-\qty{20}{m}) = \qty{20}{m}$. The positions depend on the origin; the displacement does not.
2. The displacement is zero, because she ends where she started. The distance travelled is $4 \times \qty{50}{m} = \qty{200}{m}$.
3. The first \qty{50}{m} took \qty{5.47}{s} from the gun, or $\qty{5.47}{s} - \qty{0.146}{s} = \qty{5.32}{s}$ from the start of his motion. The second \qty{50}{m} took $\qty{9.58}{s} - \qty{5.47}{s} = \qty{4.11}{s}$.
4. $1/60\ \mathrm{s} = \qty{0.0167}{s}$, or \qty{16.7}{ms}.
:::

::: answer chk:velocity
1. The displacement is $\qty{30}{km} - \qty{10}{km} = \qty{20}{km}$ north in \qty{0.5}{h}, so the average velocity is $+\qty{40}{km/h}$, toward the north. The distance travelled is \qty{40}{km}, so the average speed is \qty{80}{km/h}.
2. $v = \mathrm{d}x/\mathrm{d}t = 4 - 2t$ in m/s. At \qty{1}{s}, $v = \qty{2}{m/s}$; at \qty{3}{s}, $v = -\qty{2}{m/s}$. The particle is at rest at $t = \qty{2}{s}$, where it turns at $x = \qty{4}{m}$.
3. $\qty{50}{m} / (\qty{9.58}{s} - \qty{5.47}{s}) = \qty{50}{m} / \qty{4.11}{s} = \qty{12.2}{m/s}$. The uncertainty of \qty{0.028}{s} on \qty{4.11}{s} is 0.7 percent, or \qty{0.08}{m/s}.
4. $[d(\qty{0.40}{s}) - d(\qty{0.20}{s})] / \qty{0.20}{s} = (\qty{0.7848}{m} - \qty{0.1962}{m}) / 0.20\ \mathrm{s} = \qty{2.943}{m/s}$. This is the exact velocity $g t$. The forward average with the same $\Delta t$, \qty{3.43}{m/s}, is 17 percent too large.
:::

::: answer chk:acceleration
1. $\bar a = (\qty{18}{m/s} - \qty{30}{m/s}) / 40\ \mathrm{s} = -\qty{0.30}{m/s^2}$. The sign is negative because the train moves toward positive $x$ and slows down.
2. $v = 4 - 2t$ and $a = \mathrm{d}v/\mathrm{d}t = -\qty{2}{m/s^2}$ at every instant. At \qty{3}{s}, $v = -\qty{2}{m/s}$ has the same sign as $a$, so the particle speeds up as it moves toward negative $x$.
3. Let $t_n = t_0 + n\,\Delta t$. Then $t_{n+1}^2 - 2t_n^2 + t_{n-1}^2 = (t_n + \Delta t)^2 - 2t_n^2 + (t_n - \Delta t)^2 = 2\,\Delta t^2$, because the terms in $t_n \Delta t$ cancel. So $d_{n+1} - 2d_n + d_{n-1} = \tfrac12 g \times 2\,\Delta t^2 = g\,\Delta t^2$, and the second difference divided by $\Delta t^2$ is $g$.
4. $g\,\Delta t^2 = \const{g} \times (\qty{0.10}{s})^2 = \qty{0.098}{m}$, about \qty{9.8}{cm}.
:::

::: answer chk:motion-from-acceleration
1. $v = \int_0^t 6t'\,\mathrm{d}t' = 3t^2$ and $x = \int_0^t 3t'^2\,\mathrm{d}t' = t^3$, in m/s and m. At \qty{2}{s}, $v = \qty{12}{m/s}$ and $x = \qty{8}{m}$.
2. The train stops after $\qty{20}{m/s} / \qty{0.50}{m/s^2} = \qty{40}{s}$. With $v = 0$ in @eq:const-a-speed it goes $(\qty{20}{m/s})^2 / (2 \times \qty{0.50}{m/s^2}) = \qty{400}{m}$.
3. The graph rises in a straight line from 0 to \qty{6}{m/s} in \qty{3}{s}, stays at \qty{6}{m/s} until \qty{7}{s}, and falls in a straight line to 0 at \qty{9}{s}. The area under it is $\tfrac12 \times \qty{3}{s} \times \qty{6}{m/s} + \qty{4}{s} \times \qty{6}{m/s} + \tfrac12 \times \qty{2}{s} \times \qty{6}{m/s} = \qty{9}{m} + \qty{24}{m} + \qty{6}{m} = \qty{39}{m}$.
4. Divide @eq:const-a-position by $t$: $(x - x_0)/t = v_0 + \tfrac12 a t$. With $a t = v - v_0$ from @eq:const-a-velocity, this is $v_0 + \tfrac12 (v - v_0) = \tfrac12 (v_0 + v)$.
:::

::: answer chk:free-fall
1. $d = \tfrac12 g t^2 = \tfrac12 \times \const{g} \times (\qty{2.0}{s})^2 = \qty{19.6}{m}$, about \qty{20}{m}. The true depth is smaller, because part of the \qty{2.0}{s} is the time of the sound on its way up. With a speed of sound of \qty{343}{m/s} the fall takes \qty{1.95}{s}, and the depth is about \qty{18.6}{m}.
2. The ball reaches the top after $\qty{8.0}{m/s} / \const{g} = \qty{0.82}{s}$. The top is $(\qty{8.0}{m/s})^2 / (2 \times \const{g}) = \qty{3.3}{m}$ above the hand.
3. $g = 2H/t^2 = \qty{1.200}{m} / (\qty{0.348}{s})^2 = \qty{9.909}{m/s^2}$. The relative uncertainty is $2 \times 0.005/0.348 = 2.9$ percent, and the height adds almost nothing. So $\delta g = \qty{0.28}{m/s^2}$, and $g = 9.9 \pm 0.3\ \mathrm{m/s^2}$.
4. A speed has the dimension $\mathrm{L\,T^{-1}}$. The product $g h$ has the dimension $\mathrm{L^2\,T^{-2}}$, so $\sqrt{gh}$ is a speed, and no mass can appear. The third equation of @eq:free-fall-equations with $v_{0y} = 0$ gives $v_y^2 = 2gh$, so $C = \sqrt2$.
:::

::: answer chk:sensor-data
1. $\qty{20}{ms} \times \qty{400}{s^-1} = 8$ samples.
2. $\sigma_v = \sqrt2 \times \qty{1}{mm} \times \qty{60}{s^-1} = \qty{0.085}{m/s}$.
3. The velocity is wrong by $\qty{0.02}{m/s^2} \times \qty{30}{s} = \qty{0.6}{m/s}$. The position is wrong by $\tfrac12 \times \qty{0.02}{m/s^2} \times (\qty{30}{s})^2 = \qty{9}{m}$.
4. $\tfrac12 (0 + 1.0) \times 0.50 + \tfrac12 (1.0 + 2.0) \times 0.50 = 0.25 + 0.75 = \qty{1.0}{m/s}$. The samples lie on a straight line, so the rule is exact here.
:::

## Problems

::: answer exr:cyclist-graph
$+\qty{5.0}{m/s}$, $0$ and $-\qty{5.0}{m/s}$; displacement \qty{900}{m}; distance \qty{1500}{m}; average velocity $\qty{2.1}{m/s}$ over the \qty{7}{min} of the ride.
:::

::: solution exr:cyclist-graph
Each velocity is the slope of a straight part of the graph. The first part is $\qty{1200}{m} / \qty{240}{s} = \qty{5.0}{m/s}$. During the wait the slope is zero. The third part is $-\qty{300}{m} / \qty{60}{s} = -\qty{5.0}{m/s}$; the sign says that she rides back. The ride ends at \qty{7}{min} at $x = \qty{900}{m}$, so the displacement is \qty{900}{m}. The distance is $\qty{1200}{m} + \qty{300}{m} = \qty{1500}{m}$. The average velocity is $\qty{900}{m} / \qty{420}{s} = \qty{2.1}{m/s}$, less than her riding speed because of the wait and the way back.
:::

::: answer exr:stopping-distance-wet
\qty{40.8}{m} on the wet road, against \qty{30.4}{m} on the dry road.
:::

::: solution exr:stopping-distance-wet
The speed is $\qty{50}{km/h} = \qty{13.9}{m/s}$. During the reaction time the car goes $\qty{13.9}{m/s} \times \qty{1.2}{s} = \qty{16.7}{m}$. The braking distance follows from $v^2 = v_0^2 + 2a(x - x_0)$ with $v = 0$: $v_0^2 / (2 \times \qty{4.0}{m/s^2}) = \qty{24.1}{m}$. The total is \qty{40.8}{m}. On the dry road the braking distance is $v_0^2 / (2 \times \qty{7.0}{m/s^2}) = \qty{13.8}{m}$, and the total is $\qty{16.67}{m} + \qty{13.78}{m} = \qty{30.4}{m}$. The reaction distance is the same; the braking distance grows as $1/\lvert a \rvert$.
:::

::: answer exr:integrate-6t
$v = 3t^2 - 3$ and $x = t^3 - 3t$, in SI units. The particle turns at $t = \qty{1}{s}$, at $x = -\qty{2}{m}$.
:::

::: solution exr:integrate-6t
Integrate once: $v(t) = -3 + \int_0^t 6t'\,\mathrm{d}t' = 3t^2 - 3$. Integrate again: $x(t) = \int_0^t (3t'^2 - 3)\,\mathrm{d}t' = t^3 - 3t$. Check: $\mathrm{d}x/\mathrm{d}t = 3t^2 - 3$ and $\mathrm{d}v/\mathrm{d}t = 6t$. The particle turns where $v = 0$, so $t^2 = 1$ and $t = \qty{1}{s}$. There $x = 1 - 3 = -\qty{2}{m}$. Before \qty{1}{s} it moves toward negative $x$; after \qty{1}{s} it moves toward positive $x$.
:::

::: answer exr:dimensions
(a) and (d) cannot be right. (b), (c) and (e) have the right dimensions, but (e) is wrong by a factor of 2. Dimensions can show that a formula is wrong, but not that it is right.
:::

::: solution exr:dimensions
Write L for length and T for time. (a) $v t^2$ has the dimension $\mathrm{L\,T^{-1}} \cdot \mathrm{T^2} = \mathrm{L\,T}$, not L. (b) Both sides are $\mathrm{L^2\,T^{-2}}$. (c) $x/a$ is $\mathrm{L} / (\mathrm{L\,T^{-2}}) = \mathrm{T^2}$, and its root is a time. (d) $a x$ is $\mathrm{L^2\,T^{-2}}$, not $\mathrm{L\,T^{-1}}$. (e) $v^2/a$ is $\mathrm{L^2\,T^{-2}} / (\mathrm{L\,T^{-2}}) = \mathrm{L}$. The true distance to stop from the speed $v$ at the constant deceleration $a$ is $v^2/2a$, so (e) has the right dimensions and the wrong number. Dimensions cannot see a pure number.
:::

::: answer exr:eyes-off-the-road
About \qty{60}{m} for \qty{2}{s} with the eyes off the road; \qty{30}{m} to \qty{110}{m} for \qty{1}{s} to \qty{4}{s}.
:::

::: solution exr:eyes-off-the-road
The inputs: \qty{100}{km/h} is \qty{28}{m/s}, and a short message takes about \qty{2}{s} to read, between \qty{1}{s} and \qty{4}{s}. The car moves at a constant velocity, so the distance is $\qty{28}{m/s} \times \qty{2}{s} \approx \qty{56}{m}$, or about \qty{60}{m} to one significant figure. That is the length of half a football field, driven blind.
:::

::: answer exr:bolt-ends
\qty{7.3}{m/s} over the first \qty{20}{m} and \qty{12.0}{m/s} over the last \qty{20}{m}.
:::

::: solution exr:bolt-ends
His motion starts \qty{0.146}{s} after the gun. The first \qty{20}{m} take $\qty{2.88}{s} - \qty{0.146}{s} = \qty{2.73}{s}$, so $\bar v = \qty{20}{m} / \qty{2.73}{s} = \qty{7.3}{m/s}$. The last \qty{20}{m} take $\qty{9.58}{s} - \qty{7.92}{s} = \qty{1.66}{s}$, so $\bar v = \qty{12.0}{m/s}$. At the start he speeds up from rest, so his average over the first \qty{20}{m} is far below his speed at \qty{20}{m}. At the end he runs at about his top speed. The reaction time is not part of his motion, so it does not belong in the first interval.
:::

::: answer exr:balcony-throw
It hits the ground \qty{3.04}{s} after the throw, at \qty{19.9}{m/s}. The top is at \qty{20.1}{m}, at \qty{1.02}{s}.
:::

::: solution exr:balcony-throw
With $y_0 = \qty{15}{m}$, $v_0 = \qty{10}{m/s}$ and $a = -g$: $y = 15 + 10t - 4.905t^2$. Set $y = 0$ and solve the quadratic: $t = (\qty{10}{m/s} + \sqrt{(\qty{10}{m/s})^2 + 2 \times \const{g} \times \qty{15}{m}})/\const{g} = (\qty{10}{m/s} + \qty{19.86}{m/s})/\const{g} = \qty{3.04}{s}$. The other root is negative and has no meaning here. The speed follows from $v^2 = v_0^2 + 2a(y - y_0) = (\qty{10}{m/s})^2 + 2 \times \const{g} \times \qty{15}{m} = \qty{394}{m^2/s^2}$, so $\lvert v \rvert = \qty{19.9}{m/s}$. The $y$-$t$ graph is a parabola with its top at $t = \qty{10}{m/s} / \const{g} = \qty{1.02}{s}$ and $y = 15 + 100/19.62 = \qty{20.1}{m}$. The $v$-$t$ graph is a straight line from $+10$ to $-\qty{19.9}{m/s}$ with slope $-g$.
:::

::: answer exr:two-trains
They pass \qty{272.5}{s} after A leaves, \qty{6.81}{km} from P.
:::

::: solution exr:two-trains
Take $t = 0$ when A leaves P, and $x$ from P toward Q. Then $x_A = 25t$, and for $t \ge \qty{60}{s}$, $x_B = 10\,000 - 15(t - 60)$, in metres and seconds. They pass where $x_A = x_B$: $25t = 10\,900 - 15t$, so $t = \qty{272.5}{s}$ and $x = \qty{6812}{m}$. On the $x$-$t$ graph A is a line up from the origin with slope \qty{25}{m/s}. B is flat at \qty{10}{km} until \qty{60}{s} and then falls with slope $-\qty{15}{m/s}$. The crossing point is the meeting.
:::

::: answer exr:lift-record
The top speed is \qty{2.0}{m/s} and the lift climbs \qty{25}{m}.
:::

::: solution exr:lift-record
The area under the $a$-$t$ graph up to \qty{2.5}{s} is $0.80 \times 2.5 = \qty{2.0}{m/s}$, so the lift reaches \qty{2.0}{m/s}. The last \qty{2.5}{s} take the same area off, and it stops. The $v$-$t$ graph is a trapezoid: up in \qty{2.5}{s}, flat for \qty{10}{s}, down in \qty{2.5}{s}. The height is its area: $\tfrac12 \times 2.5 \times 2.0 + 10 \times 2.0 + \tfrac12 \times 2.5 \times 2.0 = 2.5 + 20 + 2.5 = \qty{25}{m}$. The $y$-$t$ graph bends up for \qty{2.5}{s}, rises in a straight line for \qty{10}{s} and bends down to a flat end.
:::

::: answer exr:ruler-drop
(a) \qty{0.19}{s}. (b) At \qty{4.9}{cm}, \qty{11.0}{cm} and \qty{19.6}{cm}. (c) The distance grows as the square of the time.
:::

::: solution exr:ruler-drop
The ruler falls freely from rest, so $d = \tfrac12 g t^2$ and $t = \sqrt{2d/g}$. (a) $t = \sqrt{2 \times \qty{0.18}{m} / \const{g}} = \qty{0.19}{s}$. (b) $d = \tfrac12 g t^2$ gives \qty{4.9}{cm} for \qty{0.10}{s}, \qty{11.0}{cm} for \qty{0.15}{s} and \qty{19.6}{cm} for \qty{0.20}{s}. (c) The ruler speeds up, so each extra \qty{0.05}{s} adds more length than the one before. A reaction time near \qty{0.2}{s} is common; a ruler \qty{30}{cm} long measures up to \qty{0.25}{s}.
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
(a) The trapezoid result agrees with the exact $x(\qty{10}{s}) = 0$ to better than $10^{-6}\ \mathrm{m}$. (b) The error is \qty{0.50}{m}, as $\tfrac12 \times 0.01 \times 10^2 = \qty{0.5}{m}$ predicts.
:::

::: solution exr:trapezoid-program
The program keeps $v$ and $x$ and repeats, for $k = 0$ to 499 with $\Delta t = \qty{0.02}{s}$: $v_{k+1} = v_k + \tfrac12 (a_k + a_{k+1}) \Delta t$ and $x_{k+1} = x_k + \tfrac12 (v_k + v_{k+1}) \Delta t$, from $v_0 = x_0 = 0$. A record of 50 samples in each period of the shake gives an error far below the size of the swing, \qty{10}{cm}. With the offset, each step adds $\qty{0.01}{m/s^2} \times \Delta t$ to the velocity, so after \qty{10}{s} the velocity is wrong by \qty{0.10}{m/s} and the position by \qty{0.50}{m}. The offset does not cancel; the swing does.
:::

::: answer exr:throw-in-the-hand
About $\qty{200}{m/s^2}$, or about $20g$.
:::

::: solution exr:throw-in-the-hand
Model: the hand gives the ball a constant acceleration from rest over $d = \qty{1}{m}$. Then $v^2 = 2 a d$, so $a = v^2/2d = (\qty{20}{m/s})^2 / 2\ \mathrm{m} = \qty{200}{m/s^2}$, which is $\qty{200}{m/s^2} / \const{g} \approx 20$ times $g$. The real acceleration is not constant, so its peak is larger than this average. The throw takes $2d/v = \qty{0.1}{s}$.
:::

::: answer exr:phone-on-the-floor
(a) $g = 10.11 \pm 0.13\ \mathrm{m/s^2}$. (b) No: it is $\qty{0.32}{m/s^2}$ too high, 2.5 standard uncertainties. (c) The click reaches the phone late. After the correction, $g = 9.87 \pm 0.13\ \mathrm{m/s^2}$, which agrees.
:::

::: solution exr:phone-on-the-floor
(a) Take $X = \sqrt{H}$: 0.6325, 0.8367, 1.0000, 1.1180 and 1.2247 in $\sqrt{\mathrm{m}}$. A least-squares fit gives $\beta = 0.4448 \pm 0.0028\ \mathrm{s/\sqrt{m}}$ and $\tau = 0.009 \pm 0.003\ \mathrm{s}$, with the uncertainties from the scatter of the five points about the line. Then $g = 2/\beta^2 = \qty{10.11}{m/s^2}$ and $\delta g = g \times 2\,\delta\beta/\beta = \qty{0.13}{m/s^2}$.

(b) The difference from the local value is $10.11 - 9.787 = \qty{0.32}{m/s^2}$, which is 2.5 times the standard uncertainty. A chance difference this large is rare, so a systematic error is likely.

(c) The phone is on the floor. The click of the ruler starts at the height $H$, and it needs the time $H/(\qty{343}{m/s})$ to reach the phone. The landing is next to the phone. So the clock starts late, and each time is short by $H/(\qty{343}{m/s})$: \qty{1.2}{ms} at \qty{0.4}{m} and \qty{4.4}{ms} at \qty{1.5}{m}. This error grows with $H$, so it changes the slope and not only the intercept. Add $H/(\qty{343}{m/s})$ to each time: 0.2922, 0.3820, 0.4569, 0.5116 and \qty{0.5574}{s}. The new fit gives $\beta = 0.4501 \pm 0.0029\ \mathrm{s/\sqrt{m}}$, $\tau = \qty{0.007}{s}$ and $g = 9.87 \pm 0.13\ \mathrm{m/s^2}$. It differs from $\qty{9.787}{m/s^2}$ by $\qty{0.08}{m/s^2}$, less than one standard uncertainty. With the phone at half height, as the lab asks, the two delays cancel.
:::

::: answer exr:mean-speed-of-a-fall
(a) $\tfrac12 v_\mathrm{f}$. (b) $\tfrac23 v_\mathrm{f}$. (c) The average over the time is the average velocity of @eq:average-velocity.
:::

::: hint exr:mean-speed-of-a-fall
Over time the speed is $g t$, a straight line. Over the height, use the speed after a fall through $s$, $v = \sqrt{2 g s}$, and integrate $s^{1/2}$. The stone spends more of the time at low speed than at high speed, but each centimetre of height counts the same in (b).
:::

::: answer exr:best-step
The best step is about $m = 12$ frames, or $\Delta t \approx \qty{0.05}{s}$, with a root-mean-square error of about \qty{0.016}{m/s}.
:::

::: hint exr:best-step
For a central difference over $\pm\Delta t$, the error from the curve is about $\tfrac16 \lvert \mathrm{d}^3x/\mathrm{d}t^3 \rvert \Delta t^2$ and the error from the noise is $\sigma_x / (\sqrt2\,\Delta t)$. Here $\lvert \mathrm{d}^3x/\mathrm{d}t^3 \rvert$ is at most $A\omega^3$. Find where their sum is smallest, and compare with the program.
:::

::: answer exr:window
About \qty{2.2}{m}.
:::

::: hint exr:window
The average velocity over the window, $\qty{1.5}{m} / \qty{0.20}{s}$, is the velocity at the middle instant of the \qty{0.20}{s}, because the acceleration is constant. Find the velocity \qty{0.10}{s} later, at the top of the window, and use $v^2 = 2 g H$.
:::
