---
title: Solutions
---

## Check yourself

::: answer chk:saf-ready
1. By @eq:const-a-speed with the final speed zero, $d = v^2/(2a) = (\qty{14}{m/s})^2/(2 \times \qty{7.0}{m/s^2}) = \qty{14.0}{m}$.
2. The impulse is the change of momentum, $\qty{1500}{kg} \times \qty{15}{m/s} = \qty{22500}{N s}$. The mean force is the impulse divided by the time, $\qty{22500}{N s}/\qty{0.10}{s} = \qty{225}{kN}$.
3. The speed is $\qty{50}{km/h} = \qty{13.89}{m/s}$, so the kinetic energy is $\tfrac12 \times \qty{70}{kg} \times (\qty{13.89}{m/s})^2 = \qty{6750}{J}$.
4. By @ex:fall-speed, $v = \sqrt{2gh} = \sqrt{2 \times \const{g_n} \times \qty{1.5}{m}} = \qty{5.42}{m/s}$.
:::

::: answer chk:saf-stopping
1. The speed is $\qty{8.333}{m/s}$. The reaction distance is $\qty{8.333}{m/s} \times \qty{1.5}{s} = \qty{12.5}{m}$. The deceleration is $0.5\,g = \qty{4.90}{m/s^2}$, so the braking distance is $(\qty{8.333}{m/s})^2/(2 \times \qty{4.90}{m/s^2}) = \qty{7.1}{m}$. The stop takes $\qty{19.6}{m}$.
2. The reaction time is $\qty{0.8}{s}$ shorter, and the car covers $\qty{13.89}{m/s} \times \qty{0.8}{s} = \qty{11.1}{m}$ less before the brakes act. The braking distance stays the same. The stop shortens from $\qty{33.1}{m}$ to $\qty{22.0}{m}$.
3. The speed is $v_2 = \qty{15.28}{m/s}$. In the reaction time the car goes $\qty{15.28}{m/s} \times \qty{1.5}{s} = \qty{22.9}{m}$, which leaves $33.1 - 22.9 = \qty{10.2}{m}$ of braking. Then $v_\mathrm{i}^2 = (\qty{15.28}{m/s})^2 - 2 \times \qty{7.85}{m/s^2} \times \qty{10.2}{m} = \qty{73}{m^2/s^2}$, and $v_\mathrm{i} = \qty{8.6}{m/s}$, about $\qty{31}{km/h}$.
:::

::: answer chk:saf-crumple
1. The speed is $\qty{10}{m/s}$. By @eq:saf-mean-decel, $\bar a = (\qty{10}{m/s})^2/(2 \times \qty{0.50}{m}) = \qty{100}{m/s^2}$, which is 10.2 $g$.
2. The crush is $d = v_0\sqrt{m/k}$, so it changes by $1/\sqrt2 = 0.71$. The peak is $v_0^2/d$, so it grows by $\sqrt2 = 1.41$.
3. The person keeps moving at the speed of the car before the crash, while the car slows and then moves back from the wall. The person meets the wheel when the wheel is already moving the other way. The speed of the hit is the speed of the person relative to the wheel, which is more than the speed of the car against the wall.
:::

::: answer chk:saf-helmets
1. The deceleration is $\qty{5000}{N}/\qty{4.7}{kg} = \qty{1064}{m/s^2}$, which is 108 $g$. By @eq:saf-liner the crush is $(\qty{5.42}{m/s})^2/(2 \times \qty{1064}{m/s^2}) = \qty{13.8}{mm}$.
2. The acceleration is constant, so the mean over any window is 80, and @eq:saf-hic grows with the length of the window. The whole pulse of $\qty{12}{ms}$ is shorter than $\qty{15}{ms}$, so it gives the largest value: $0.012 \times 80^{2.5} = 687$.
3. The foam of the liner takes the energy by crushing, and crushed foam does not spring back. A liner that has crushed in one place has less left to crush there in the next fall. The damage is under the shell and cannot be seen.
:::

::: answer chk:saf-falls
1. By $v = \sqrt{2gh}$, $v = \sqrt{2 \times \const{g_n} \times \qty{2.0}{m}} = \qty{6.26}{m/s}$, which is $\qty{22.5}{km/h}$.
2. By @eq:saf-landing, $\bar F/mg = 1 + h/s = 1 + \qty{1.5}{m}/\qty{0.15}{m} = 11$. The legs push with 11 times the weight of the cat.
3. With stiff legs, $\bar F/mg = 1 + 0.5/0.10 = 6$. With bent knees the same force needs $1 + h/0.40 = 6$, so $h = 5 \times \qty{0.40}{m} = \qty{2.0}{m}$.
:::

::: answer chk:saf-risk
1. At $\qty{40}{km/h}$, $z = -7.850 + 0.1095 \times 40 = -3.470$, and $P = 1/(1 + e^{3.470}) = 1/(1 + 32.1) = 0.030$, a risk of $3.0\,\%$.
2. The deaths change by $(81/90)^{4.6} = 0.9^{4.6} = 0.62$, so they fall by $38\,\%$.
3. Such a study holds a far larger share of deaths than the roads do, because it picks the crashes by their outcome. A third of the sample of Richards died, but only $2.4\,\%$ of the pedestrians hurt on the roads. Without weights, the fit takes this share as the risk at every speed, and gives odds of death about 21 times too large.
:::

## Problems

::: answer exr:saf-wet-town
(a) $\qty{26.5}{m}$ at $\qty{40}{km/h}$ and $\qty{17.5}{m}$ at $\qty{30}{km/h}$; only the slower car stops in time. (b) $\qty{33}{km/h}$.
:::

::: solution exr:saf-wet-town
(a) On the wet road the deceleration is $0.5 \times \const{g_n} = \qty{4.90}{m/s^2}$. At $\qty{40}{km/h} = \qty{11.11}{m/s}$ the reaction distance is $\qty{11.11}{m/s} \times \qty{1.25}{s} = \qty{13.9}{m}$. The braking distance is $(\qty{11.11}{m/s})^2/(2 \times \qty{4.90}{m/s^2}) = \qty{12.6}{m}$. The stop takes $\qty{26.5}{m}$, more than the $\qty{20}{m}$ to the pedestrian.

At $\qty{30}{km/h} = \qty{8.333}{m/s}$ the two parts are $\qty{10.4}{m}$ and $\qty{7.1}{m}$, together $\qty{17.5}{m}$. This car stops $\qty{2.5}{m}$ short of the pedestrian.

(b) Put $d = \qty{20}{m}$ in @eq:saf-stopping:
$$ \frac{v^2}{2 \times 4.90} + 1.25\,v - 20 = 0 , $$
with $v$ in metres per second. This is a quadratic equation in $v$, $0.102\,v^2 + 1.25\,v - 20 = 0$. Its positive root is
$$ v = \frac{-1.25 + \sqrt{1.25^2 + 4 \times 0.102 \times 20}}{2 \times 0.102} = \frac{-1.25 + 3.12}{0.204} = 9.2 , $$
so $v = \qty{9.2}{m/s}$, which is $\qty{33}{km/h}$.
:::

::: answer exr:saf-ruler
(a) 0.186, 0.207, 0.197, 0.217 and $\qty{0.192}{s}$; the mean is $\qty{0.200}{s}$ and the standard deviation $\qty{0.012}{s}$. (b) $\qty{2.78}{m}$. (c) See the solution.
:::

::: solution exr:saf-ruler
(a) The ruler falls from rest, so $d = \tfrac12 g t^2$ and $t = \sqrt{2d/g}$. For the first catch, $t = \sqrt{2 \times \qty{0.17}{m}/\const{g_n}} = \qty{0.186}{s}$. The others give 0.207, 0.197, 0.217 and $\qty{0.192}{s}$. The mean is $\qty{0.999}{s}/5 = \qty{0.200}{s}$. The deviations from the mean are $-0.014$, $+0.007$, $-0.003$, $+0.017$ and $-0.008$ seconds. The sum of their squares is $\qty{6.07e-4}{s^2}$, and the standard deviation is $\sqrt{6.07 \times 10^{-4}/4} = \qty{0.012}{s}$.

(b) In $\qty{0.200}{s}$ a car at $\qty{13.89}{m/s}$ goes $\qty{2.78}{m}$.

(c) The friend waits for the ruler and has only one thing to do, close the fingers. A driver does not know when or where a danger will come, must first see it among many other things, and must then decide what to do. Moving the foot from one pedal to the other also takes time. The tests of Green, quoted in @sec:saf-stopping, give 0.7 to $\qty{1.5}{s}$ on the road.
:::

::: answer exr:saf-two-second
(a) $\qty{50}{m}$. (b) $\qty{18.75}{m}$ is left. (c) No: the stop needs $\qty{71.1}{m}$, and the car hits at $\qty{18.2}{m/s}$, about $\qty{65}{km/h}$.
:::

::: solution exr:saf-two-second
(a) At $\qty{90}{km/h} = \qty{25}{m/s}$ the car goes $\qty{25}{m/s} \times \qty{2}{s} = \qty{50}{m}$ in two seconds.

(b) While you react, the car in front slows and you do not, so the gap shrinks. Once you brake, both cars lose speed at the same rate. Both cars start to brake at $\qty{25}{m/s}$, so your braking distance equals the braking distance of the car in front. The gap loses only what you travel during the reaction, $\qty{25}{m/s} \times \qty{1.25}{s} = \qty{31.25}{m}$. Of the $\qty{50}{m}$, $\qty{18.75}{m}$ is left.

(c) Now the car in front stops at once, and your whole stop must fit in the $\qty{50}{m}$. On the dry road your braking distance is $(\qty{25}{m/s})^2/(2 \times \qty{7.85}{m/s^2}) = \qty{39.8}{m}$, so the stop takes $31.25 + 39.8 = \qty{71.1}{m}$. You do not stop in time. You have $\qty{18.75}{m}$ to brake, and by @eq:saf-impact
$$ v_\mathrm{i}^2 = (\qty{25}{m/s})^2 - 2 \times \qty{7.85}{m/s^2} \times \qty{18.75}{m} = \qty{331}{m^2/s^2} , $$
so you hit at $\qty{18.2}{m/s}$, about $\qty{65}{km/h}$. The two-second gap protects you against a car that brakes, not against one that stops in a crash.
:::

::: answer exr:saf-skid
(a) $\qty{59}{km/h}$. (b) $\qty{48}{km/h}$. (c) $\qty{62}{km/h}$. (d) See the solution.
:::

::: solution exr:saf-skid
(a) While the wheels are locked, the friction of the road gives the deceleration $\mu g = 0.75 \times \const{g_n} = \qty{7.35}{m/s^2}$. A car that stops at the end of the marks had at their start $v_0^2 = 2 \times \qty{7.35}{m/s^2} \times \qty{18}{m} = \qty{265}{m^2/s^2}$, so $v_0 = \qty{16.3}{m/s}$, which is $\qty{59}{km/h}$.

(b) With $\mu = 0.5$ the deceleration is $\qty{4.90}{m/s^2}$, and $v_0^2 = \qty{176}{m^2/s^2}$. Then $v_0 = \qty{13.3}{m/s}$, which is $\qty{48}{km/h}$. The same marks mean a lower speed on a wet road, because the wet road takes speed away more slowly.

(c) The car still had $\qty{20}{km/h} = \qty{5.56}{m/s}$ at the post. By @eq:const-a-speed, $v_0^2 = (\qty{5.56}{m/s})^2 + \qty{265}{m^2/s^2} = \qty{296}{m^2/s^2}$, so $v_0 = \qty{17.2}{m/s}$, which is $\qty{62}{km/h}$.

(d) The marks record only the part of the stop with the wheels locked. The driver may have braked for a short time before the wheels locked, and the car lost some speed then. A car with anti-lock brakes leaves faint marks or none. The speed from the marks is therefore the least speed the car could have had.
:::

::: hint exr:saf-triangle
For (c), split the stop at $\qty{50}{ms}$. In each part the deceleration changes at a steady rate, so the speed changes as the square of the time. In the second part, run the film backwards: the cabin starts from rest and speeds up with an acceleration that grows at a steady rate.
:::

::: answer exr:saf-triangle
(a) $\qty{15.69}{m/s}$, which is $\qty{56.5}{km/h}$. (b) 20.0 $g$ and $\qty{29.4}{kN}$. (c) $\qty{5.88}{m/s}$ and $\qty{0.680}{m}$.
:::

::: solution exr:saf-triangle
(a) The peak is $40 \times \const{g_n} = \qty{392.3}{m/s^2}$. The speed lost is the area under the pulse, $\tfrac12 \times \qty{0.080}{s} \times \qty{392.3}{m/s^2} = \qty{15.69}{m/s}$. The cabin ends at rest, so this was its speed, $\qty{56.5}{km/h}$.

(b) The mean over the time is $\qty{15.69}{m/s}/\qty{0.080}{s} = \qty{196.1}{m/s^2}$, which is 20.0 $g$, half the peak, as for any triangle. The largest force on the occupant is $\qty{75}{kg} \times \qty{392.3}{m/s^2} = \qty{29.4}{kN}$.

(c) Up to $\qty{50}{ms}$ the speed falls by the area of the first triangle, $\tfrac12 \times \qty{0.050}{s} \times \qty{392.3}{m/s^2} = \qty{9.81}{m/s}$. The speed at $\qty{50}{ms}$ is $15.69 - 9.81 = \qty{5.88}{m/s}$.

In the first part the deceleration is $a_\mathrm{max} t/T_1$, with $T_1 = \qty{0.050}{s}$. The speed lost by the time $t$ is the area of a small triangle, $a_\mathrm{max} t^2/(2T_1)$. The distance lost, compared with a car that kept its speed $v_0$, is the area under this curve, $a_\mathrm{max} t^3/(6T_1)$. At $t = T_1$ it is $a_\mathrm{max} T_1^2/6$, so the cabin moves
$$ x_1 = v_0 T_1 - \frac{a_\mathrm{max} T_1^2}{6} = \qty{0.7845}{m} - \qty{0.1635}{m} = \qty{0.6210}{m} . $$
In the second part, run the film backwards. The cabin starts from rest, and its acceleration grows at a steady rate from zero to $a_\mathrm{max}$ in $T_2 = \qty{0.030}{s}$. By the same steps as before, it moves $a_\mathrm{max} T_2^2/6 = \qty{392.3}{m/s^2} \times (\qty{0.030}{s})^2/6 = \qty{0.0588}{m}$. The crush is $0.6210 + 0.0588 = \qty{0.680}{m}$, close to that of the Camry.
:::

::: answer exr:saf-airbag
(a) 45.9 $g$ and $\qty{2.25}{kN}$. (b) 574 $g$ and $\qty{28}{kN}$.
:::

::: solution exr:saf-airbag
(a) By @eq:saf-mean-decel, $\bar a = (\qty{15}{m/s})^2/(2 \times \qty{0.25}{m}) = \qty{450}{m/s^2}$. In units of $g$ this is $\qty{450}{m/s^2}/\const{g_n} = 45.9$. The mean force is $\qty{5.0}{kg} \times \qty{450}{m/s^2} = \qty{2.25}{kN}$.

(b) Over $\qty{0.02}{m}$ the distance is $12.5$ times shorter, so the deceleration is $12.5$ times larger: $\qty{5625}{m/s^2}$, which is 574 $g$. The mean force is $\qty{28}{kN}$. The belt and the airbag lower the force by the same factor as they lengthen the stop.
:::

::: hint exr:saf-head-on
Take the direction in which the large car moves as positive. Then the small car starts with a negative velocity.
:::

::: answer exr:saf-head-on
(a) $\qty{4.63}{m/s}$, in the direction in which the large car was going. (b) $\qty{66.7}{km/h}$ for the small car and $\qty{33.3}{km/h}$ for the large one. (c) $\qty{309}{kJ}$, $89\,\%$. (d) The occupants of the small car have twice the mean deceleration.
:::

::: solution exr:saf-head-on
(a) The speed is $\qty{50}{km/h} = \qty{13.89}{m/s}$. The total momentum is $\qty{2400}{kg} \times \qty{13.89}{m/s} - \qty{1200}{kg} \times \qty{13.89}{m/s} = \qty{16670}{kg m/s}$. After the crash it is shared by $\qty{3600}{kg}$, so the common velocity is $\qty{16670}{kg m/s}/\qty{3600}{kg} = \qty{4.63}{m/s}$, in the direction of the large car.

(b) The small car goes from $\qty{13.89}{m/s}$ one way to $\qty{4.63}{m/s}$ the other way, a change of $\qty{18.52}{m/s}$, or $\qty{66.7}{km/h}$. The large car goes from $\qty{13.89}{m/s}$ to $\qty{4.63}{m/s}$ in the same direction, a change of $\qty{9.26}{m/s}$, or $\qty{33.3}{km/h}$. The small car is hit as if it had driven into a wall at $\qty{67}{km/h}$.

(c) Before the crash the kinetic energy is $\tfrac12 \times \qty{3600}{kg} \times (\qty{13.89}{m/s})^2 = \qty{347.2}{kJ}$. After it, it is $\tfrac12 \times \qty{3600}{kg} \times (\qty{4.63}{m/s})^2 = \qty{38.6}{kJ}$. The crash takes $\qty{309}{kJ}$, which is $89\,\%$ of the energy, into bent steel, heat and sound.

(d) The mean deceleration is the change of speed divided by the time. With the same time, the occupants of the small car have twice the mean deceleration of those in the large car. The forces of the two cars on each other are equal and opposite, but the same force gives the lighter car twice the change of speed. The large car is safer to be in, and more dangerous to meet.
:::

::: answer exr:saf-spring-time
(a) See the solution. (b) $\qty{790}{kN/m}$ and $\qty{73}{ms}$. (c) $\qty{0.518}{m}$ and 24.3 $g$. (d) Yes; the crash took $\qty{74}{ms}$.
:::

::: solution exr:saf-spring-time
(a) The derivation gives $d = v_0\sqrt{m/k}$ and $t_\mathrm{s} = \pi d/(2v_0)$. Put the first into the second: the speed $v_0$ cancels, and $t_\mathrm{s} = \frac{\pi}{2}\sqrt{m/k}$, which holds at every speed. A faster car crushes the front further, so the front pushes harder. The larger force takes away the larger speed in the same time.

(b) The speed is $\qty{57.09}{km/h} = \qty{15.86}{m/s}$. From $d = v_0\sqrt{m/k}$, $k = m v_0^2/d^2 = \qty{1719}{kg} \times (\qty{15.86}{m/s})^2/(\qty{0.74}{m})^2 = \qty{790}{kN/m}$. Then $\sqrt{m/k} = \sqrt{\qty{1719}{kg}/\qty{790000}{N/m}} = \qty{0.0466}{s}$, and the time of the stop is $\frac{\pi}{2} \times \qty{0.0466}{s} = \qty{73}{ms}$.

(c) At $\qty{40}{km/h} = \qty{11.11}{m/s}$ the crush is $\qty{11.11}{m/s} \times \qty{0.0466}{s} = \qty{0.518}{m}$. By @eq:saf-spring-peak the peak is $(\qty{11.11}{m/s})^2/\qty{0.518}{m} = \qty{238}{m/s^2}$, which is 24.3 $g$. The stop still takes $\qty{73}{ms}$.

(d) The measured cabin stopped at $\qty{74}{ms}$ (@fig:saf-crash-pulse), so the time agrees. The model gets the time right because $k$ was chosen to give the right crush, and once the crush is right, the time $\pi d/(2v_0)$ follows. A test at $\qty{40}{km/h}$ would show whether the time of a real car stays the same.
:::

::: answer exr:saf-kerb
(a) $\qty{4.56}{m/s}$ and $\qty{48.9}{J}$. (b) $\qty{25.5}{mm}$, $\qty{3.83}{kN}$ and 83 $g$. (c) No, with $\qty{1.5}{mm}$ to spare.
:::

::: solution exr:saf-kerb
(a) Without air the head falls freely, so $v = \sqrt{2gh} = \sqrt{2 \times \const{g_n} \times \qty{1.06}{m}} = \qty{4.56}{m/s}$. The kinetic energy is $mgh = \qty{4.7}{kg} \times \const{g_n} \times \qty{1.06}{m} = \qty{48.9}{J}$.

(b) The liner stops the head when its stored energy $\tfrac12 k x^2$ equals the kinetic energy. So $x = \sqrt{2E/k} = \sqrt{2 \times \qty{48.9}{J}/\qty{150000}{N/m}} = \qty{0.0255}{m}$, or $\qty{25.5}{mm}$. The force is then $\qty{150}{N/mm} \times \qty{25.5}{mm} = \qty{3.83}{kN}$, and the deceleration is $\qty{3830}{N}/\qty{4.7}{kg} = \qty{815}{m/s^2}$, which is 83 $g$.

(c) The foam can crush gently to $0.9 \times \qty{30}{mm} = \qty{27}{mm}$. The head needs $\qty{25.5}{mm}$, so the liner does not bottom out, but only $\qty{1.5}{mm}$ is left. A fall from a little higher would use it up, and the force would then rise steeply.
:::

::: hint exr:saf-helmet-curve
The work done on the liner is the area under the curve of the force against the crush. In (a) and (b), each line makes a triangle with the axis. In (d), the force is largest where the headform turns back.
:::

::: answer exr:saf-helmet-curve
(a) $\qty{69.3}{J}$ and $\qty{5.43}{m/s}$. (b) $\qty{7.1}{J}$ and $\qty{1.74}{m/s}$. (c) $90\,\%$. (d) 128 $g$, about half the limit.
:::

::: solution exr:saf-helmet-curve
(a) The work is the area under the upper line, a triangle: $\tfrac12 \times \qty{5920}{N} \times \qty{0.0234}{m} = \qty{69.3}{J}$. All of the kinetic energy of the headform went into this work, so $\tfrac12 m v^2 = \qty{69.3}{J}$ and $v = \sqrt{2 \times \qty{69.3}{J}/\qty{4.7}{kg}} = \qty{5.43}{m/s}$.

(b) On the way back the force falls from $\qty{5.92}{kN}$ to zero while the crush goes from 23.4 to $\qty{21.0}{mm}$. The area under the lower line is $\tfrac12 \times \qty{5920}{N} \times \qty{0.0024}{m} = \qty{7.1}{J}$. This is the kinetic energy of the headform as it leaves, so $v = \sqrt{2 \times \qty{7.1}{J}/\qty{4.7}{kg}} = \qty{1.74}{m/s}$.

(c) The liner keeps $69.3 - 7.1 = \qty{62.2}{J}$, which is $90\,\%$ of the energy. It goes into bending and breaking the walls of the foam cells, and ends as heat. That is why the liner stays crushed by $\qty{21}{mm}$.

(d) The largest force is $\qty{5.92}{kN}$, so the peak deceleration is $\qty{5920}{N}/\qty{4.7}{kg} = \qty{1260}{m/s^2}$, which is 128 $g$. That is about half of the limit of 250 $g$.
:::

::: answer exr:saf-hic-plateau
(a) Any window of $\qty{15}{ms}$ inside the pulse; HIC15 is 418. (b) $\qty{11.8}{m/s}$. (c) 73.7 $g$.
:::

::: solution exr:saf-hic-plateau
(a) Inside the pulse the mean acceleration over any window is 60. Then @eq:saf-hic gives $(t_2 - t_1) \times 60^{2.5}$, which grows with the length of the window. The longest allowed window is $\qty{15}{ms}$, and it fits inside the pulse of $\qty{20}{ms}$. A window that reaches past the end of the pulse has a smaller mean. So HIC15 $= 0.015 \times 60^{2.5}$. Since $60^{2.5} = 60^2 \times \sqrt{60} = 3600 \times 7.746 = 27885$, HIC15 is 418.

(b) The change of speed is $60 \times \const{g_n} \times \qty{0.020}{s} = \qty{11.8}{m/s}$.

(c) For a constant acceleration $a$ held for at least $\qty{15}{ms}$, HIC15 $= 0.015\,a^{2.5}$. Setting this to 700 gives $a^{2.5} = 46700$, and $a = 46700^{0.4} = 73.7$, in units of $g$. A small rise of the acceleration, from 60 to 74 $g$, takes the HIC from 418 to 700, because of the power 2.5.
:::

::: hint exr:saf-liner-scaling
In (b), write $t_\mathrm{s}\,a_\mathrm{max}^{2.5}$ with the results of (a) and collect the powers of $k$, $m$ and $v$. In (d), set the factor of (b) to one.
:::

::: answer exr:saf-liner-scaling
(a) See the solution. (b) $\mathrm{HIC} \propto (k/m)^{0.75} v^{2.5}$. (c) 1.27. (d) The stiffness must fall to 0.73 of its value, and the crush grows by 1.29.
:::

::: solution exr:saf-liner-scaling
(a) The derivation gives the crush $d = v\sqrt{m/k}$. The peak is $a_\mathrm{max} = v^2/d = v^2/(v\sqrt{m/k}) = v\sqrt{k/m}$. The stop takes a quarter of a period, $t_\mathrm{s} = \pi d/(2v) = \frac{\pi}{2}\sqrt{m/k}$, and the whole pulse lasts twice as long.

(b) Multiply the time of the stop by the peak to the power 2.5:
$$ t_\mathrm{s}\,a_\mathrm{max}^{2.5} = \frac{\pi}{2}\left(\frac{m}{k}\right)^{0.5} \left(\frac{k}{m}\right)^{1.25} v^{2.5} = \frac{\pi}{2}\left(\frac{k}{m}\right)^{0.75} v^{2.5} . $$
For a given head, the HIC grows as $k^{0.75} v^{2.5}$.

(c) The factor is $1.1^{2.5} = 1.27$. A head that hits $10\,\%$ faster gets a HIC $27\,\%$ higher.

(d) Let the stiffness change by a factor $f$. The HIC stays the same if $f^{0.75} \times 1.1^{2.5} = 1$, so $f = 1.1^{-2.5/0.75} = 1.1^{-3.33} = 0.73$. The crush $v\sqrt{m/k}$ then grows by $1.1/\sqrt{0.73} = 1.1 \times 1.17 = 1.29$. A softer liner keeps the head safe at the higher speed only if it is $29\,\%$ thicker.
:::

::: answer exr:saf-stunt
(a) $\qty{15.3}{m/s}$. (b) 6.0 times the weight, $\qty{4.1}{kN}$. (c) 41 times the weight.
:::

::: solution exr:saf-stunt
(a) By $v = \sqrt{2gh}$, $v = \sqrt{2 \times \const{g_n} \times \qty{12}{m}} = \qty{15.3}{m/s}$.

(b) By @eq:saf-landing, $\bar F/mg = 1 + h/s = 1 + \qty{12}{m}/\qty{2.4}{m} = 6.0$. The weight is $\qty{70}{kg} \times \const{g_n} = \qty{686}{N}$, so the mean force is $6.0 \times \qty{686}{N} = \qty{4.1}{kN}$.

(c) On the mattress, $\bar F/mg = 1 + \qty{12}{m}/\qty{0.30}{m} = 41$. The bag is thick because the force falls as the stop grows longer.
:::

::: answer exr:saf-parachute
(a) $\qty{1.27}{m}$. (b) About 17 times the weight with stiff legs, and 4.2 times with bent knees. (c) The roll spreads the stop over a longer path and over a larger part of the body.
:::

::: solution exr:saf-parachute
(a) From $v = \sqrt{2gh}$, $h = v^2/(2g) = (\qty{5.0}{m/s})^2/(2 \times \const{g_n}) = \qty{1.27}{m}$.

(b) By @eq:saf-landing with this height, $\bar F/mg = 1 + 1.27/0.08 = 16.9$ with stiff legs, about 17. With bent knees, $\bar F/mg = 1 + 1.27/0.40 = 4.2$.

(c) The energy to take is fixed by the speed and the mass. The force is this energy divided by the distance over which the body stops. In the roll, the centre of mass keeps moving after the feet stop, and the body goes on down and sideways. The path of the stop grows longer, so the mean force falls. The roll also spreads the blow over the calf, the thigh, the hip and the back, so no single part takes all of it.
:::

::: hint exr:saf-egg-pads
For (a), solve @eq:saf-landing for the height, with the full crush as $s$. For (c), look at how the force of a spring changes as it is pressed.
:::

::: answer exr:saf-egg-pads
(a) $\qty{0.33}{m}$, between the drop of $\qty{0.25}{m}$ that the egg survived and the drop of $\qty{0.50}{m}$ that broke it. (b) $\qty{0.608}{J}$ against $\qty{0.724}{J}$. (c) The force of the cushion peaks at about twice its mean, near $\qty{24}{N}$.
:::

::: solution exr:saf-egg-pads
(a) From @eq:saf-landing, $h = s(\bar F/mg - 1)$. With the full crush, $h = \qty{0.012}{m} \times (16.9/0.588 - 1) = \qty{0.012}{m} \times 27.7 = \qty{0.33}{m}$. The table agrees: the egg survived $\qty{0.25}{m}$ and broke at $\qty{0.50}{m}$.

(b) The egg falls the height and then the crush, so gravity does the work $mg(h + s) = \qty{0.588}{N} \times \qty{1.034}{m} = \qty{0.608}{J}$. The pad can take $\qty{18.1}{N} \times \qty{0.040}{m} = \qty{0.724}{J}$ before it is crushed fully. About a sixth of its room was left over.

(c) The straws buckle at a near constant force, so their peak is close to their mean, $\qty{18.1}{N}$. The cushion pushes back like a spring: its force starts at zero and grows with the crush. For a spring the peak is twice the mean, so at $\qty{1.50}{m}$ the cushion pushed with about $2 \times \qty{11.8}{N} = \qty{24}{N}$ at the end of the stop. A shell breaks at the peak force, not at the mean.
:::

::: answer exr:saf-risk-odds
(a) $0.35\,\%$, $22\,\%$ and $45\,\%$. (b) 0.278 and 0.831, ratio 2.99. (c) $\qty{52}{km/h}$.
:::

::: solution exr:saf-risk-odds
(a) At $\qty{20}{km/h}$, $z = -7.850 + 2.190 = -5.660$ and $P = 1/(1 + e^{5.660}) = 1/(1 + 287) = 0.0035$. At $\qty{60}{km/h}$, $z = -1.280$ and $P = 1/(1 + 3.60) = 0.22$. At $\qty{70}{km/h}$, $z = -0.185$ and $P = 1/(1 + 1.20) = 0.45$.

(b) From @eq:saf-risk, $1 - P = e^{-z}/(1 + e^{-z})$, so the odds are $P/(1 - P) = e^{z}$. At $\qty{60}{km/h}$ they are $e^{-1.280} = 0.278$, and at $\qty{70}{km/h}$ they are $e^{-0.185} = 0.831$. The ratio is $0.831/0.278 = 2.99 = e^{0.1095 \times 10} = e^{1.095}$.

(c) A risk of $10\,\%$ has odds $0.1/0.9$, so $z = \ln(0.1/0.9) = -2.197$. Then $0.1095\,v/(\qty{1}{km/h}) = 7.850 - 2.197 = 5.653$, and $v = \qty{52}{km/h}$.
:::

::: answer exr:saf-motorway
(a) About 75 deaths each year. (b) From 71 to 79. (c) 2.4, with a range of confidence so wide that it says almost nothing.
:::

::: solution exr:saf-motorway
(a) The ratio of the speeds is $120/110 = 1.091$. By @eq:saf-power the deaths change by $1.091^{4.6} = 1.49$, so $50 \times 1.49 = 75$ people die each year.

(b) With $k = 4.0$ the factor is $1.091^{4.0} = 1.42$, and with $k = 5.2$ it is $1.091^{5.2} = 1.57$. The deaths lie between 71 and 79 a year.

(c) The ratio is $(40/30)^{3.0} = 2.4$. On urban roads the range of $k$ runs from $-0.5$ to $6.5$. The ends of that range give $(40/30)^{-0.5} = 0.87$ and $(40/30)^{6.5} = 6.5$. The data allow fewer deaths as well as six times as many, so the power model fixes almost nothing here. On a slow street the risk curve of the pedestrian says more.
:::

::: hint exr:saf-weights
Multiply the deaths and the survivors each by its weight. Each person in the sample then stands for that many people on the roads.
:::

::: answer exr:saf-weights
(a) $30\,\%$. (b) $2.0\,\%$. (c) The odds fall from 0.429 to 0.0207, by a factor of 20.7. (d) It lowers the risk.
:::

::: solution exr:saf-weights
(a) In the sample, 12 of 40 died, a risk of $12/40 = 30\,\%$.

(b) The 12 deaths stand for $12 \times 5.26 = 63.1$ deaths on the roads, and the 28 survivors stand for $28 \times 109 = 3052$ survivors. The risk is $63.1/(63.1 + 3052) = 2.0\,\%$.

(c) In the sample the odds are $12/28 = 0.429$. Weighted, they are $63.1/3052 = 0.0207$. The ratio is $0.429/0.0207 = 20.7$, which is $109/5.26$, about 21.

(d) The weights come from the national numbers. If some survivors are missing from those numbers, the true weight of each survivor is larger than 109. A larger weight for the survivors gives a smaller risk, so the weighted risk of (b) is a little too high.
:::
