---
title: Solutions
---

## Check yourself

::: answer chk:jmp-ready
1. $h = v^2/(2g) = (\qty{3.0}{m/s})^2/(2\const{g}) = \qty{0.459}{m}$, and the ball reaches the top after $v/g = \qty{0.306}{s}$.
2. $v = Ft/m = \qty{140}{N} \times \qty{0.50}{s}/\qty{70}{kg} = \qty{1.0}{m/s}$.
3. $P = Fv = \qty{600}{N} \times \qty{2.0}{m/s} = \qty{1200}{W}$.
4. $\omega = \sqrt{\qty{20000}{N/m}/\qty{70}{kg}} = \qty{16.9}{rad/s}$, and $T = 2\pi/\omega = \qty{0.372}{s}$.
5. The area is a triangle, $\tfrac12 \times \qty{1000}{N} \times \qty{0.20}{s} = \qty{100}{N s}$. Its unit is the newton second, the unit of an impulse.
:::

::: answer chk:jmp-standing
1. $h = \const{g} \times (\qty{0.45}{s})^2/8 = \qty{0.248}{m}$, and $v_0 = g t_\mathrm{f}/2 = \qty{2.21}{m/s}$.
2. Too large. With the knees up the feet are higher under the centre of mass, so they touch the floor later, when the centre of mass is lower than at take-off. The flight is longer than the time to rise and fall back to the take-off height.
3. By @eq:jmp-takeoff-speed, $v_0 = \qty{400}{N s}/\qty{65}{kg} - \const{g} \times \qty{0.35}{s} = \qty{6.154}{m/s} - \qty{3.434}{m/s} = \qty{2.72}{m/s}$.
4. By @eq:jmp-push-height, $h = \qty{0.50}{m} \times (2.25 - 1) = \qty{0.625}{m}$.
5. It is not lost, and it does not help either. The negative area gives the body a downward momentum. Before the bottom of the dip the push gives an equal positive area that stops this motion, because the body is at rest at the start and again at the bottom. So the jump gets only the area from the bottom of the dip to take-off.
:::

::: answer chk:jmp-power
1. In the dip the centre of mass moves down while $F_\mathrm{N}$ points up, so $F_\mathrm{N} v$ is negative. The sum of the kinetic and the potential energy of the centre of mass falls. The muscles that lengthen under load take up this energy: most of it becomes heat in the muscles, and part is stored in the stretched tendons.
2. $P_\mathrm{peak} = (60.7 \times 50 + 45.3 \times 80 - 2055)\,\mathrm{W} = \qty{4604}{W}$, about $\qty{4.6}{kW}$, with an error of about $\qty{355}{W}$. The mass of $\qty{80}{kg}$ is inside the range of 45 to $\qty{109}{kg}$ of the fit.
3. By @eq:jmp-push-height, $h = \qty{0.35}{m} \times 1.5 = \qty{0.525}{m}$. The energy of the push is $mg(d + h) = \qty{60}{kg} \times \const{g} \times \qty{0.875}{m} = \qty{515}{J}$. The take-off speed is $\sqrt{2\const{g} \times \qty{0.525}{m}} = \qty{3.209}{m/s}$, so $P_\mathrm{peak} = 2.5 \times \qty{60}{kg} \times \const{g} \times \qty{3.209}{m/s} = \qty{4.72}{kW}$.
4. The fit holds only for the masses of 45 to $\qty{109}{kg}$ of the young adults of the study. At $\qty{25}{kg}$ it is far outside its range, and it can even give a negative power, $\qty{-315.5}{W}$ for a jump of $\qty{10}{cm}$. Measure the force or the take-off speed in place of it: a force plate, or a phone at the waist as in @lab:jmp-phone-jump, gives $F_\mathrm{N}$ and $v$, and so $P = F_\mathrm{N} v$.
5. At the bottom of the dip the centre of mass stops before it moves up, so $v = 0$ and $P = F_\mathrm{N} v = 0$. A force does work only on a body that moves.
:::

::: answer chk:jmp-running
1. $\bar F_\mathrm{c}/W = 1 + 0.10/0.25 = 1.4$, and $f_\mathrm{s} = 1/\qty{0.35}{s} = 2.86$ steps a second.
2. From @eq:jmp-top-speed, $\bar F_\mathrm{c}/W = (v t_\mathrm{sw}/L_\mathrm{c} + 1)/2$. At $\qty{8}{m/s}$ this is $(2.72 + 1)/2 = 1.86$, and at $\qty{10}{m/s}$ it is $(3.40 + 1)/2 = 2.20$.
3. At a steady speed the momentum of the body is the same at the start and at the end of each step. Forward, the air is the only other force, and it is small, so the braking and the push of the foot cancel. Vertically, the weight acts for the whole step, contact and flight, and only the ground can balance it, so the vertical impulse of the ground is $W(t_\mathrm{c} + t_\mathrm{a})$.
4. The ratio $\bar F_\mathrm{c}/W = 1 + t_\mathrm{a}/t_\mathrm{c}$ stays the same, so the mean force in newtons falls to one sixth of the force on the Earth.
:::

::: answer chk:jmp-springs
1. $\pi\sqrt{m/k} = \pi\sqrt{\qty{30}{kg}/\qty{10000}{N/m}} = \qty{0.172}{s}$. The contact is longer, because the arcsine term of @eq:jmp-contact-exact is positive when the leg also holds the weight.
2. Then $mg/(F_\mathrm{max} - mg) = 1$ and $\arcsin 1 = \pi/2$, so $t_\mathrm{c} = 2\pi\sqrt{m/k}$, a full period. The amplitude equals the sag, so the body lands with zero speed and the force falls to zero only at the top: the body bounces on the leg and never leaves the ground.
3. No. With $x = t_\mathrm{a}/t_\mathrm{c}$ the force goes from $1 + x$ to $1 + 2x$ times $(\pi/2)mg$, and $1 + 2x$ is less than $2(1 + x)$.
4. The runner with the longer legs. The sweep term $L_0 - \sqrt{L_0^2 - (v t_\mathrm{c}/2)^2}$ is smaller for a larger $L_0$, so $\Delta L$ is smaller and $k_\mathrm{leg} = F_\mathrm{max}/\Delta L$ is larger.
:::

::: answer chk:jmp-scaling
1. The total rise $d + h$ doubles, because $w\phi/g$ doubles.
2. $P/m = v_0^3/(4d)$, so the jumper with half the push distance has twice the mean power per kilogram.
3. $(\qty{4}{m/s})^2/(2\const{g}) = \qty{0.815}{m}$, more than the measured $\qty{0.70}{m}$. The air takes part of the rise of so small a body.
4. $\delta = (\qty{1.8}{m}/1.2)(1 - \sin 0.6/0.6) = \qty{1.5}{m} \times 0.05893 = \qty{0.0884}{m}$, against $\qty{0.143}{m}$ in @ex:jmp-fosbury. With less arch the centre of mass is less far below the back, so the jumper gains less from the flop.
:::

## Problems

::: answer exr:jmp-hang-time
(a) $v_0 = \qty{4.20}{m/s}$ and $t_\mathrm{f} = \qty{0.857}{s}$. (b) $t_\mathrm{top} = \qty{0.495}{s}$, a fraction of 0.577 of the flight. (c) $\qty{2.43}{m/s}$.
:::

::: solution exr:jmp-hang-time
(a) By @eq:jmp-height-speed, $v_0 = \sqrt{2\const{g} \times \qty{0.90}{m}} = \qty{4.202}{m/s}$, and $t_\mathrm{f} = 2v_0/g = \qty{0.8567}{s}$. (b) From the top the centre of mass falls $\qty{0.30}{m}$ in $\sqrt{2 \times \qty{0.30}{m}/\const{g}} = \qty{0.2473}{s}$. It rises through the same band in the same time, so $t_\mathrm{top} = \qty{0.4946}{s}$. The fraction is $0.4946/0.8567 = 0.577$. It equals $\sqrt{0.30/0.90}$, because the time to fall from the top grows as the square root of the distance. (c) At $\qty{0.60}{m}$ the body is $\qty{0.30}{m}$ below the top, so $v = \sqrt{2\const{g} \times \qty{0.30}{m}} = \qty{2.43}{m/s}$, 58 percent of $v_0$. Near the top the body moves slowly. It spends more than half of the flight in the top third of the rise, and the eye sees it hang there.
:::

::: answer exr:jmp-trapezoid
(a) $\qty{358.4}{N s}$ and $\qty{170.1}{N s}$. (b) $\qty{2.835}{m/s}$ and $\qty{0.410}{m}$. (c) $\qty{2.979}{m/s}$ at $\qty{0.2906}{s}$. (d) $1.903\,W$ over the time and $1.853\,W$ over the distance.
:::

::: solution exr:jmp-trapezoid
The weight is $W = \qty{60}{kg} \times \const{g} = \qty{588.6}{N}$. (a) The area under $F_\mathrm{N}$ has three parts: $\qty{0.10}{s} \times (\qty{588.6}{N} + \qty{1400}{N})/2 = \qty{99.43}{N s}$, then $\qty{0.15}{s} \times \qty{1400}{N} = \qty{210.0}{N s}$, then $\qty{0.07}{s} \times \qty{1400}{N}/2 = \qty{49.00}{N s}$. The sum is $J = \qty{358.4}{N s}$. The weight takes $\qty{588.6}{N} \times \qty{0.32}{s} = \qty{188.35}{N s}$, so the net impulse is $\qty{170.08}{N s}$. (b) $v_0 = \qty{170.08}{N s}/\qty{60}{kg} = \qty{2.835}{m/s}$, and $h = v_0^2/(2\const{g}) = \qty{0.4095}{m}$. (c) The speed grows while $F_\mathrm{N} > W$. In the last part $F_\mathrm{N} = \qty{1400}{N} \times (\qty{0.32}{s} - t)/\qty{0.07}{s}$, which equals $W$ at $t = \qty{0.32}{s} - \qty{0.07}{s} \times 588.6/1400 = \qty{0.2906}{s}$. Up to then the net impulse is $\qty{40.57}{N s} + \qty{121.71}{N s} + \qty{16.46}{N s} = \qty{178.74}{N s}$, so the largest speed is $\qty{2.979}{m/s}$. After it the body slows by $\qty{0.14}{m/s}$ before take-off. (d) The mean over the time is $\qty{358.4}{N s}/\qty{0.32}{s} = \qty{1120}{N} = 1.903\,W$. Over the distance, @eq:jmp-push-height gives $\bar F/(mg) = 1 + h/d = 1 + 0.4095/0.480 = 1.853$. The mean over the distance is lower: the force falls at the end of the push, when the body moves fastest and covers the most distance.
:::

::: answer exr:jmp-force-means
(a) $v = g(2t - t^2/t_\mathrm{p})$, $v_0 = g t_\mathrm{p}$, $d = \tfrac23 g t_\mathrm{p}^2$ and $h = \tfrac12 g t_\mathrm{p}^2$. (b) $2\,mg$ and $1.75\,mg$.
:::

::: hint exr:jmp-force-means
The acceleration is $F_\mathrm{N}/m - g = g(2 - 2t/t_\mathrm{p})$; integrate it twice from rest. The mean of a straight line over the time is its value at the middle. For the mean over the distance use $\bar F d = mg(d + h)$, with $h/d = 3/4$. For (c), the work is $\int F_\mathrm{N} v\,\mathrm{d}t$ and the distance is $\int v\,\mathrm{d}t$, so the mean over the distance weights each instant by the speed. A falling force gives its large values when the speed is small. Chebyshev's inequality for one function that falls and one that rises then gives $\int F_\mathrm{N} v\,\mathrm{d}t \le \frac{1}{t_\mathrm{p}}\int F_\mathrm{N}\,\mathrm{d}t \int v\,\mathrm{d}t$.
:::

::: answer exr:jmp-two-stage
(a) $\qty{1.884}{m/s}$ and $\qty{2.825}{m/s}$. (b) $d = \qty{0.490}{m}$, $h = \qty{0.407}{m}$, $\qty{616}{J}$ and $\qty{2.20}{kW}$. (c) $\qty{3.36}{kW}$, $\qty{2.07}{kW}$ and $\qty{3.10}{kW}$. (d) 1.53.
:::

::: solution exr:jmp-two-stage
The weight is $mg = \qty{686.7}{N}$. (a) In the first stage the net force is $1.6\,mg$, so $v_1 = 1.6\,\const{g} \times \qty{0.12}{s} = \qty{1.884}{m/s}$. In the second it is $0.6\,mg$, so $v_0 = \qty{1.884}{m/s} + 0.6\,\const{g} \times \qty{0.16}{s} = \qty{2.825}{m/s}$. (b) The first stage rises $\tfrac12 \times 1.6\,\const{g} \times (\qty{0.12}{s})^2 = \qty{0.1130}{m}$. The second rises $\qty{1.884}{m/s} \times \qty{0.16}{s} + \tfrac12 \times 0.6\,\const{g} \times (\qty{0.16}{s})^2 = \qty{0.3767}{m}$. So $d = \qty{0.4897}{m}$, and $h = v_0^2/(2\const{g}) = \qty{0.4068}{m}$. The energy is $mg(d + h) = \qty{686.7}{N} \times \qty{0.8966}{m} = \qty{615.7}{J}$, and the mean power is $\qty{615.7}{J}/\qty{0.28}{s} = \qty{2199}{W}$. (c) At the instant before the step $P = 2.6 \times \qty{686.7}{N} \times \qty{1.884}{m/s} = \qty{3363}{W}$. At the instant after it $P = 1.6 \times \qty{686.7}{N} \times \qty{1.884}{m/s} = \qty{2069}{W}$. At take-off $P = 1.6 \times \qty{686.7}{N} \times \qty{2.825}{m/s} = \qty{3104}{W}$. (d) The peak is at the step: $3363/2199 = 1.53$. A constant push gives 2 and the model record 1.92. A large force early in the push, while the body is slow, gives a lower ratio.
:::

::: answer exr:jmp-power-limit
(b) $h = \qty{0.463}{m}$, $\bar F/(mg) = 2.03$ and $t_\mathrm{p} = \qty{0.299}{s}$. (c) $\qty{0.376}{m}$ and $\qty{0.534}{m}$; yes. (d) $\qty{30}{W/kg}$.
:::

::: solution exr:jmp-power-limit
(a) A constant force gives a constant acceleration, so $v$ grows evenly to $v_0$ and $P = \bar F v$ is largest at take-off. By @eq:jmp-push-height, $\bar F = mg(1 + h/d)$, and $v_0 = \sqrt{2gh}$, so $P_\mathrm{peak}/m = g(1 + h/d)\sqrt{2gh}$. The limit is $0.20 \times \qty{300}{W/kg} = \qty{60}{W/kg}$ of body. (b) Solve $\const{g}\,(1 + h/\qty{0.45}{m})\sqrt{2\const{g}\,h} = \qty{60}{W/kg}$ by trial or with a computer: $h = \qty{0.463}{m}$. Then $\bar F/(mg) = 1 + 0.463/0.45 = 2.03$, $v_0 = \qty{3.014}{m/s}$ and $t_\mathrm{p} = 2d/v_0 = \qty{0.299}{s}$. (c) The same equation gives $h = \qty{0.376}{m}$ for $d = \qty{0.30}{m}$, with $\bar F = 2.25\,mg$, and $h = \qty{0.534}{m}$ for $d = \qty{0.60}{m}$. A deeper crouch helps: the same take-off speed needs a smaller force, so the same peak power allows a larger speed. (d) The mean power is $mg(d + h)/t_\mathrm{p} = \bar F d/(2d/v_0) = \bar F v_0/2$, half of the peak, so $\qty{30}{W/kg}$ for every $d$.
:::

::: answer exr:jmp-jogger-step
(a) $\qty{1.38}{m}$ and $\qty{0.345}{s}$. (b) $\qty{0.105}{s}$, 1.44 and 2.26. (c) $\qty{0.450}{s}$ and $\qty{0.96}{m}$; $1.437 \times \qty{0.96}{m} = \qty{1.38}{m}$.
:::

::: solution exr:jmp-jogger-step
(a) By @eq:jmp-step, $L_\mathrm{s} = v/f_\mathrm{s} = \qty{4.0}{m/s}/\qty{2.9}{s^{-1}} = \qty{1.379}{m}$, and the step time is $1/2.9 = \qty{0.3448}{s}$. (b) $t_\mathrm{a} = \qty{0.3448}{s} - \qty{0.24}{s} = \qty{0.1048}{s}$. By @eq:jmp-step-force, $\bar F_\mathrm{c}/W = 1 + 0.1048/0.24 = 1.437$, and the half sine has the peak $(\pi/2) \times 1.437 = 2.26$ weights. (c) By @eq:jmp-swing, $t_\mathrm{sw} = \qty{0.24}{s} + 2 \times \qty{0.1048}{s} = \qty{0.450}{s}$, longer than the $\qty{0.34}{s}$ of a sprinter. $L_\mathrm{c} = \qty{4.0}{m/s} \times \qty{0.24}{s} = \qty{0.96}{m}$, and @eq:jmp-step-length gives $1.437 \times \qty{0.96}{m} = \qty{1.379}{m}$, the step length of (a).
:::

::: answer exr:jmp-swing-shorter
(a) $\qty{10.6}{m/s}$, with $t_\mathrm{c} = \qty{0.0944}{s}$, $t_\mathrm{a} = \qty{0.123}{s}$ and 4.60 steps a second. (b) $\qty{11.25}{m/s}$, 6.25 percent faster. (c) 2.41, 4.9 percent more. (d) $L_\mathrm{s} = \qty{2.3}{m}$ in both.
:::

::: solution exr:jmp-swing-shorter
(a) By @eq:jmp-top-speed, $v = (\qty{1.0}{m}/\qty{0.34}{s}) \times (2 \times 2.3 - 1) = \qty{10.59}{m/s}$. Then $t_\mathrm{c} = L_\mathrm{c}/v = \qty{0.0944}{s}$, and @eq:jmp-swing gives $t_\mathrm{a} = (\qty{0.34}{s} - \qty{0.0944}{s})/2 = \qty{0.1228}{s}$. The step frequency is $1/\qty{0.2172}{s} = 4.60$ a second. (b) $v = 3.6 \times \qty{1.0}{m}/\qty{0.32}{s} = \qty{11.25}{m/s}$, a gain of $\qty{0.66}{m/s}$, or 6.25 percent. Now $t_\mathrm{c} = \qty{0.0889}{s}$ and $t_\mathrm{a} = \qty{0.1156}{s}$, so the frequency is 4.89 a second. (c) $2\bar F_\mathrm{c}/W - 1 = \qty{11.25}{m/s} \times \qty{0.34}{s}/\qty{1.0}{m} = 3.825$, so $\bar F_\mathrm{c}/W = 2.41$, 4.9 percent more than 2.3. (d) By @eq:jmp-step-length, $L_\mathrm{s} = 2.3 \times \qty{1.0}{m} = \qty{2.3}{m}$ in both cases. The faster swing raises the speed only through the step frequency.
:::

::: answer exr:jmp-speed-limit
(b) $r = \qty{19.3}{s^{-1}}$ and $v = \qty{9.27}{m/s}$. (c) $\qty{9.79}{m/s}$; $r = \qty{32.1}{s^{-1}}$, 1.67 times as much. (d) $\qty{11.1}{m/s}$.
:::

::: hint exr:jmp-speed-limit
Put $t_\mathrm{c} = L_\mathrm{c}/v$ into $\bar F_\mathrm{c}/W = r t_\mathrm{c}$, then into @eq:jmp-top-speed, and multiply by $v\,t_\mathrm{sw}$. With $r = 2.08/\qty{0.108}{s}$ take the positive root of $0.34 v^2 + v - 38.52 = 0$, in metres and seconds. For (c) put $v = \qty{12.35}{m/s}$ into the equation and solve for $r$.
:::

::: answer exr:jmp-pogo
(a) $\qty{13.3}{rad/s}$ and $\qty{0.236}{s}$. (b) $\qty{0.0552}{m}$, $\qty{0.160}{m}$ and $\qty{1720}{N} = 3.90\,mg$. (c) $\qty{0.288}{s}$. (d) $\qty{0.408}{s}$ and 1.44 bounces a second. (e) $\qty{0.215}{m}$ and $\qty{0.204}{m}$.
:::

::: solution exr:jmp-pogo
(a) $\omega = \sqrt{\qty{8000}{N/m}/\qty{45}{kg}} = \qty{13.33}{rad/s}$, and the half period is $\pi/\omega = \qty{0.236}{s}$. (b) $s_\mathrm{e} = mg/k = \qty{441.45}{N}/\qty{8000}{N/m} = \qty{0.0552}{m}$ and $v_\mathrm{l}/\omega = \qty{0.150}{m}$, so $A = \sqrt{(\qty{0.0552}{m})^2 + (\qty{0.150}{m})^2} = \qty{0.1598}{m}$. The peak force is $k(s_\mathrm{e} + A) = \qty{8000}{N/m} \times \qty{0.2150}{m} = \qty{1720}{N}$, or $3.90\,mg$. (c) Here $mg/(F_\mathrm{max} - mg) = s_\mathrm{e}/A = 0.345$, and @eq:jmp-contact-exact gives $t_\mathrm{c} = (\pi + 2\arcsin 0.345)/\omega = \qty{0.288}{s}$, 1.22 half periods. (d) The child leaves at $\qty{2.0}{m/s}$ and flies for $2v_\mathrm{l}/\const{g} = \qty{0.408}{s}$. One bounce lasts $\qty{0.696}{s}$, so there are 1.44 bounces a second. (e) The spring is shortest when it holds the peak force: $s_\mathrm{e} + A = \qty{0.215}{m}$. The flight rises $v_\mathrm{l}^2/(2\const{g}) = \qty{0.204}{m}$.
:::

::: answer exr:jmp-faster-run
(a) $\qty{2022}{N}$, $\qty{0.0436}{m}$ and $\qty{46.4}{kN/m}$. (b) $\qty{0.239}{m}$ and $\qty{8.46}{kN/m}$. (c) $\qty{38.5}{°}$ and $\qty{33.7}{°}$. (d) $k_\mathrm{vert}$ grows by 37 percent; $k_\mathrm{leg}$ stays nearly the same.
:::

::: solution exr:jmp-faster-run
(a) By @eq:jmp-fmax, $F_\mathrm{max} = (\pi/2)(1 + 0.14/0.16) \times \qty{686.7}{N} = 2.945 \times \qty{686.7}{N} = \qty{2022}{N}$. By @eq:jmp-drop, $\Delta y = \qty{2022}{N} \times (\qty{0.16}{s})^2/(\qty{70}{kg} \times \pi^2) - \const{g} \times (\qty{0.16}{s})^2/8 = \qty{0.07494}{m} - \qty{0.03139}{m} = \qty{0.04355}{m}$. So $k_\mathrm{vert} = \qty{2022}{N}/\qty{0.04355}{m} = \qty{46.4}{kN/m}$. (b) Half of the contact length is $\qty{7.0}{m/s} \times \qty{0.08}{s} = \qty{0.56}{m}$. By @eq:jmp-leg-shortening, $\Delta L = \qty{0.90}{m} - \sqrt{(\qty{0.90}{m})^2 - (\qty{0.56}{m})^2} + \qty{0.04355}{m} = \qty{0.19544}{m} + \qty{0.04355}{m} = \qty{0.2390}{m}$. So $k_\mathrm{leg} = \qty{2022}{N}/\qty{0.2390}{m} = \qty{8.46}{kN/m}$. (c) At touch-down the hip is half of the contact length behind the foot, so $\sin\theta_0 = 0.56/0.90$ and $\theta_0 = \qty{38.5}{°}$. At $\qty{5.0}{m/s}$, $\sin\theta_0 = 0.50/0.90$ and $\theta_0 = \qty{33.7}{°}$. (d) From 5.0 to $\qty{7.0}{m/s}$, $k_\mathrm{vert}$ grows from 33.9 to $\qty{46.4}{kN/m}$, and $k_\mathrm{leg}$ goes from 8.52 to $\qty{8.46}{kN/m}$. This is the pattern of @fig:jmp-stiffness-speed: the leg acts as the same spring, and the larger sweep at the higher speed makes the hip drop less.
:::

::: answer exr:jmp-contact-approx
(b) The errors are $-2.7$, $-1.1$ and $-0.15$ percent, and less than 0.02 percent at $n = 10$. (c) $\qty{19.7}{kN/m}$ from the exact formula and $\qty{11.1}{kN/m}$ from the half period, 44 percent low.
:::

::: hint exr:jmp-contact-approx
Divide @eq:jmp-contact-exact by $\pi\sqrt{m/k}$, and write $mg/(F_\mathrm{max} - mg) = 1/(n - 1)$. For a small $x$, $\arcsin x \approx x$. The exact factors are 1.465, 1.333, 1.161 and 1.071. In (c) the factor at $n = 3$ is $4/3$, so $\sqrt{m/k} = \qty{0.25}{s}/(4\pi/3) = \qty{0.0597}{s}$. The half period leaves out the arcsine term, the part of the contact in which the leg holds the weight with a small force.
:::

::: answer exr:jmp-cat
(a) $\qty{12.3}{J/kg}$ and $\phi = 0.25$. (b) $\qty{4.43}{m/s}$ and $\qty{0.113}{s}$. (c) $\qty{86.9}{W/kg}$, $\qty{109}{W/kg}$ with the lift and $\qty{443}{W/kg}$ of muscle. (d) 5.0.
:::

::: solution exr:jmp-cat
(a) By @eq:jmp-height-size, $w\phi = \const{g}\,(d + h) = \const{g} \times \qty{1.25}{m} = \qty{12.26}{J/kg}$, so $\phi = 12.26/50 = 0.245$, a quarter of the body. (b) $v_0 = \sqrt{2\const{g} \times \qty{1.0}{m}} = \qty{4.43}{m/s}$, and $t_\mathrm{p} = 2d/v_0 = \qty{0.113}{s}$. (c) By @eq:jmp-push-power, $P/m = (\qty{4.429}{m/s})^3/(4 \times \qty{0.25}{m}) = \qty{86.9}{W/kg}$. The lift in the push adds $g d/t_\mathrm{p} = \qty{21.7}{W/kg}$, so the total is $\qty{108.6}{W/kg}$ of body, or $\qty{108.6}{W/kg}/0.245 = \qty{443}{W/kg}$ of muscle. This is close to the $\qty{450}{W/kg}$ that locust muscle gives at most. (d) By @eq:jmp-push-height, $\bar F/(mg) = 1 + h/d = 5.0$.
:::

::: answer exr:jmp-beamon-altitude
(a) $\qty{2.8}{cm}$. (b) $\qty{3.6}{cm}$. (c) $\qty{8.84}{m}$; the two effects explain $\qty{6.4}{cm}$, about 12 percent of the gain.
:::

::: solution exr:jmp-beamon-altitude
(a) At sea level the same flight would reach $\qty{8.90}{m} \times \qty{9.779}{m/s^2}/\const{g} = \qty{8.872}{m}$, so the lower $g$ added $\qty{2.8}{cm}$. (b) In Mexico City the air took $2 \times 0.982/1.225 = 1.60$ percent of the range. At sea level it would take 2 percent, so the jump would be $\qty{8.872}{m} \times 0.98/0.9840 = \qty{8.836}{m}$. The thinner air added $\qty{3.6}{cm}$. (c) At sea level the jump would have been about $\qty{8.84}{m}$, still $\qty{0.49}{m}$ beyond the old record of $\qty{8.35}{m}$. The two effects explain $\qty{8.90}{m} - \qty{8.836}{m} = \qty{6.4}{cm}$ of the $\qty{0.55}{m}$, about 12 percent. The model leaves out the faster run-up that the thin air allows, the wind and the shape of the jumper, and the value of 2 percent is itself a model value. Most of the change in $g$ comes from the latitude, not from the height: at sea level at $19^\circ$ north the normal gravity is already $\qty{9.786}{m/s^2}$.
:::

::: answer exr:jmp-arch-trunk
(a) 0.959 for the middle half and 0.724 for the outer quarters. (b) $\delta = \qty{0.107}{m}$, against $\qty{0.143}{m}$ for the even arc. (c) $\qty{0.090}{m}$ and $\qty{0.037}{m}$.
:::

::: hint exr:jmp-arch-trunk
An even arc from the angle $-\beta$ to $\beta$ has its centre of mass $R\sin\beta/\beta$ from the centre of the circle. The middle half has $\beta = \alpha/2$. The two outer quarters together are the whole arc less the middle half, so their centre of mass is at $R(\sin\alpha - \sin(\alpha/2))/(\alpha/2)$. Take the mean of the two parts with the weights $2/3$ and $1/3$, and $\delta = R$ minus that mean. The more mass in the trunk, the closer the centre of mass is to the back. The centre of mass passes below the bar only if the back clears the bar by less than $\delta$.
:::

::: answer exr:jmp-lab-tilt
(b) $\qty{36.6}{cm}$ and $\qty{33.3}{cm}$. (c) $\qty{13.6}{°}$. (d) No. A tilted phone shows about $\qty{2.3}{m/s^2}$ on its $x$ or $z$ axis at rest, and $R_0$ would be well below $\const{g}$.
:::

::: solution exr:jmp-lab-tilt
(a) Every reading of the $y$ axis is multiplied by $\cos\theta$, so $R_0 = g\cos\theta$ for a phone that reads true. Then $R - R_0 = (F_\mathrm{N}/m - g)\cos\theta$, and each term of the sum, and so $v_0$, is multiplied by $\cos\theta$. The height $v_0^2/(2g)$ is multiplied by $\cos^2\theta$. (b) $\qty{37.7}{cm} \times \cos^2 \qty{10}{°} = \qty{37.7}{cm} \times 0.970 = \qty{36.6}{cm}$, and $\qty{37.7}{cm} \times \cos^2 \qty{20}{°} = \qty{37.7}{cm} \times 0.883 = \qty{33.3}{cm}$. (c) $\cos^2\theta = 37.7/39.9 = 0.945$, so $\theta = \qty{13.6}{°}$. (d) In the flight the readings are near zero at any tilt, so the count and the flight time do not change. At rest a tilted phone shows $g\sin\theta = \qty{2.3}{m/s^2}$ on its $x$ or $z$ axis at $\qty{13.6}{°}$. Its still reading would be $g\cos\theta = \qty{9.54}{m/s^2}$. The sample record has $R_0 = \qty{9.87}{m/s^2}$, so a tilt does not explain the difference there.
:::

::: answer exr:jmp-lab-landing
(a) $\qty{2.721}{m/s}$ and $\qty{0.5548}{s}$. (b) $\Delta h = 0.50$, 0.99, 1.49, 1.97 and $\qty{2.46}{cm}$. (c) $\qty{4.3}{cm}$. (d) $\qty{0.82}{cm}$; yes, within the uncertainty.
:::

::: solution exr:jmp-lab-landing
(a) $v_0 = \sqrt{2\const{g} \times \qty{0.3774}{m}} = \qty{2.7211}{m/s}$, and $t_\mathrm{f} = 2v_0/g = \qty{0.5548}{s}$. (b) A landing lower by $D$ needs $-D = v_0 t - \tfrac12 g t^2$, so $t_\mathrm{f} = \bigl(v_0 + \sqrt{v_0^2 + 2gD}\bigr)/g$. For $D = 1$, 2, 3, 4 and $\qty{5}{cm}$ this gives 0.5584, 0.5620, 0.5656, 0.5691 and $\qty{0.5726}{s}$. @eq:jmp-height-flight then gives 38.24, 38.73, 39.23, 39.71 and $\qty{40.20}{cm}$. The errors are 0.50, 0.99, 1.49, 1.97 and $\qty{2.46}{cm}$. For a small $D$, $\sqrt{v_0^2 + 2gD} \approx v_0 + gD/v_0$, so $t_\mathrm{f}$ grows by $D/v_0$. Then $h$ grows by $(g t_\mathrm{f}/4)(D/v_0) = D/2$. (c) Solve $\Delta h = \qty{2.14}{cm}$ in the same way: $D = \qty{4.34}{cm}$. (d) With $\delta t = \qty{6}{ms}$ the height grows by $(g/8)\bigl(2 t_\mathrm{f}\,\delta t + \delta t^2\bigr) = (\const{g}/8) \times (2 \times \qty{0.5548}{s} \times \qty{0.006}{s} + (\qty{0.006}{s})^2) = \qty{0.82}{cm}$. With the drop of $\qty{2}{cm}$ of the model, the two causes give $0.99 + 0.82 = \qty{1.81}{cm}$. This is about one uncertainty below $\qty{2.14}{cm} \pm \qty{0.33}{cm}$.
:::

::: answer exr:jmp-lab-pairs
(a) Unpaired $u = \qty{1.29}{cm}$, 1.7 uncertainties; paired $u = \qty{0.33}{cm}$, 6.5 uncertainties. (b) 0.962. (c) 17 jumps unpaired against 2 paired; 836 against 55 for $u = \qty{0.1}{cm}$.
:::

::: hint exr:jmp-lab-pairs
The standard deviations of the two columns of heights are $\qty{1.79}{cm}$ and $\qty{2.27}{cm}$, and that of the five differences is $\qty{0.740}{cm}$. Divide each by $\sqrt 5$. The variance of a difference is $s_1^2 + s_2^2 - 2\rho_{12} s_1 s_2$, so a strong correlation $\rho_{12}$ removes most of it. For (c) solve $\qty{2.14}{cm}/(s/\sqrt N) = 3$ and $s/\sqrt N = \qty{0.1}{cm}$ for $N$, with $s = \sqrt{s_1^2 + s_2^2} = \qty{2.89}{cm}$ unpaired and $s = \qty{0.740}{cm}$ paired. Two paired jumps meet the first test, but you need more of them to know the standard deviation.
:::
