---
title: Solutions
---

## Check yourself

::: answer chk:kck-ready
1. $R_0 = v_0^2/g = (\qty{20}{m/s})^2/\const{g} = \qty{40.8}{m}$.
2. At the terminal speed the drag equals the weight: $\qty{0.43}{kg} \times \const{g} = \qty{4.22}{N}$.
3. $\hat x \times \hat y = \hat z$ and $\hat z \times \hat x = \hat y$.
4. $v = v_0 e^{-x/L}$.
5. $a = v^2/r = (\qty{10}{m/s})^2/\qty{50}{m} = \qty{2.0}{m/s^2}$, toward the centre of the circle.
:::

::: answer chk:kck-flight
1. For the chip shot $(10/32.4)^2 = 0.095$, less than $0.13$: the model without air is good to about 7 percent. For the drive $(70/32.4)^2 = 4.7$, and the model fails. Both answers use the model value $C_\mathrm{D} = 0.5$ of M1.
2. $v_t$ grows as $\sqrt m$, so the heavier ball has twice the terminal speed.
3. At the top the ball moves only horizontally, and its speed is least there. The drag grows as $v^2$, so it is least at the top.
:::

::: answer chk:kck-drag
1. $A = \qty{3.42e-3}{m^2}$ and $L_\mathrm{D} = \qty{55.5}{m}$. Over $\qty{24}{m}$ the ball keeps $e^{-24/55.5} = 0.65$ of its speed.
2. $\mathrm{Re} = \qty{1.47e5}{}$, below the band of $\qty{2.2e5}{}$ to $\qty{3.0e5}{}$: the ball is below the crisis.
3. A rough surface makes the boundary layer turbulent at a lower Reynolds number. It lowers the drag only between the crisis of the rough ball and the crisis of the smooth ball. Below both crises the two layers are laminar, and above both they are turbulent; there the roughness only adds friction.
:::

::: answer chk:kck-magnus
1. Down. With the motion along $x$ and $z$ up, topspin has $\vec\omega$ along $+y$, and $\hat y \times \hat x = -\hat z$.
2. $R = L_\mathrm{D}\,C_\mathrm{D}/C_\mathrm{L} = \qty{40}{m} \times 0.5/0.25 = \qty{80}{m}$.
3. $y \approx (\qty{12}{m})^2/(2 \times \qty{60}{m}) = \qty{1.2}{m}$. The circle gives $\qty{1.21}{m}$.
:::

::: answer chk:kck-spinning-paths
1. $\hat z \times \vec v = (-v_y, v_x, 0)$, so the Magnus term is $(v/R)\,(-v_y, v_x, 0)$. It has no vertical part, and it turns the ball to the left of its motion.
2. With RK4 the error falls by $2^4 = 16$ when the step is halved. The second value then has the error $(\qty{40.130}{m} - \qty{40.112}{m})/15 = \qty{0.0012}{m}$.
3. $\theta = e^{10/75.4} - 1 = \qty{0.142}{rad}$, or $\qty{8.1}{°}$. The circle gives $10/75.4 = \qty{0.133}{rad}$, or $\qty{7.6}{°}$.
:::

::: answer chk:kck-sports
1. With no air the path at a given speed is a parabola that is still high at the goal: it can clear the wall and stay under the bar only in a narrow band of angles. The drag slows the ball after the wall, so its path bends down sooner, and a wider band of angles clears the wall and falls under the bar.
2. The swing grows as $l^2$, so $y = \qty{0.5}{m} \times (20/15)^2 = \qty{0.89}{m}$.
3. $v^2 + 2gh = \qty{100}{m^2/s^2} + 2 \times \const{g} \times \qty{2.0}{m} = \qty{139.2}{m^2/s^2}$, and $\tan\theta^* = 10/11.80 = 0.8475$, so $\theta^* = \qty{40.3}{°}$.
:::

## Problems

::: answer exr:kck-womens-shot
(a) $v_t = \qty{129}{m/s}$ and $(v/v_t)^2 = 0.0102$. (b) About 0.8 percent. (c) Yes.
:::

::: solution exr:kck-womens-shot
(a) $A = \pi (\qty{0.10}{m})^2/4 = \qty{7.85e-3}{m^2}$. Then $v_t = \sqrt{2 \times \qty{4.0}{kg} \times \const{g}/(\qty{1.2}{kg/m^3} \times 0.5 \times \qty{7.85e-3}{m^2})} = \qty{129}{m/s}$, and $(13/129)^2 = 0.0102$. (b) At $\qty{45}{°}$ the loss is about $0.78 \times 0.0102 = 0.0080$, or 0.8 percent. (c) The ratio is far below $0.13$, so the model without air is good to better than 1 percent. The height of the release matters much more than the air.
:::

::: answer exr:kck-volleyball
(a) $L_\mathrm{D} = \qty{26.0}{m}$ and $v_t = \qty{16.0}{m/s}$. (b) $\qty{10.0}{m/s}$. (c) $(v/v_t)^2 = 1.57$; no.
:::

::: solution exr:kck-volleyball
(a) $A = \pi (\qty{0.21}{m})^2/4 = \qty{0.03464}{m^2}$, so $L_\mathrm{D} = 2 \times \qty{0.27}{kg}/(\qty{1.2}{kg/m^3} \times 0.5 \times \qty{0.03464}{m^2}) = \qty{25.98}{m}$, and $v_t = \sqrt{g L_\mathrm{D}} = \qty{15.96}{m/s}$ by @eq:kck-drag-length-vt. (b) By @eq:kck-speed-decay, $v = \qty{20}{m/s} \times e^{-18/25.98} = \qty{10.0}{m/s}$: the ball loses half its speed over the court. (c) $(20/15.96)^2 = 1.57$, far above $0.13$. The drag is larger than the weight at the serve, and the model without air fails.
:::

::: answer exr:kck-linear-decay
(a) $\mathrm{d}v/\mathrm{d}x = -b/m$. (b) $v = v_0 - bx/m$; the ball stops at $x = m v_0/b$. (c) Under quadratic drag $v$ stays positive for every $x$, so the ball never stops on a level path.
:::

::: solution exr:kck-linear-decay
(a) Newton's second law along the path is $m\,\mathrm{d}v/\mathrm{d}t = -bv$. With $\mathrm{d}v/\mathrm{d}t = v\,\mathrm{d}v/\mathrm{d}x$, it becomes $mv\,\mathrm{d}v/\mathrm{d}x = -bv$, so $\mathrm{d}v/\mathrm{d}x = -b/m$. (b) The slope is constant, so $v = v_0 - bx/m$, and $v = 0$ at $x = m v_0/b$. (c) Under quadratic drag $v = v_0 e^{-x/L_\mathrm{D}}$ is positive for every $x$: the speed falls by the same factor over each drag length, and never reaches zero. Neither model holds over the whole range. As the ball slows, its Reynolds number falls, and below $\mathrm{Re}$ near 1 the drag becomes linear (M1, @mod:drag). The quadratic law describes the fast part of the flight, and the linear law the last, slow part.
:::

::: answer exr:kck-crisis-speeds
(a) $\qty{131}{m/s}$, $\qty{43.8}{m/s}$ and $\qty{13.1}{m/s}$. (b) None of them at the speeds of the table; the beach ball only when it is thrown faster than $\qty{13.1}{m/s}$. (c) Its $C_\mathrm{D}$ starts low and jumps up when the ball slows below about $\qty{13}{m/s}$.
:::

::: solution exr:kck-crisis-speeds
(a) $v = \mathrm{Re}\,\eta/(\rho d)$. For $d = \qty{0.040}{m}$, $v = \qty{3.5e5}{} \times \qty{1.8e-5}{Pa.s}/(\qty{1.2}{kg/m^3} \times \qty{0.040}{m}) = \qty{131}{m/s}$. For $\qty{0.12}{m}$ it is $\qty{43.8}{m/s}$, and for $\qty{0.40}{m}$ it is $\qty{13.1}{m/s}$. (b) The ping-pong ball at $\qty{10}{m/s}$ and the shot at $\qty{13}{m/s}$ stay far below the crisis. The beach ball at $\qty{8}{m/s}$ is below it too, but a hard throw takes it above $\qty{13.1}{m/s}$. (c) At $\qty{16}{m/s}$ the ball is above the crisis, with a low $C_\mathrm{D}$, near 0.1 on the curve of @fig:kck-drag-crisis. Its drag length is short, so it slows fast. When its speed falls below about $\qty{13}{m/s}$, $C_\mathrm{D}$ rises toward 0.4, and the ball slows still faster. The model of @eq:kck-speed-decay with one $C_\mathrm{D}$ does not describe this flight; a model that takes $C_\mathrm{D}$ from the Reynolds number at each step does.
:::

::: answer exr:kck-altitude
(a) $L_\mathrm{D} = R = \qty{92.3}{m}$. (b) $\qty{3.38}{m}$, against $\qty{4.14}{m}$ at sea level. (c) By about $\qty{0.76}{m}$, on the side of the straight line of the kick.
:::

::: solution exr:kck-altitude
(a) Both lengths are inversely proportional to $\rho$, so $L_\mathrm{D} = R = \qty{75.4}{m} \times 1.2/0.98 = \qty{92.33}{m}$. (b) By @eq:kck-shift, $y = (\qty{25}{m})^2/(2 \times \qty{92.33}{m}) = \qty{3.38}{m}$. (c) The ball bends $\qty{4.14}{m} - \qty{3.38}{m} = \qty{0.76}{m}$ less than the player expects, so it passes $\qty{0.76}{m}$ farther toward the line of the kick. In thin air a ball also keeps more of its speed.
:::

::: answer exr:kck-spin-direction
(a) $\hat\omega = (0, -0.6, 0.8)$ and $\hat\omega \times \hat v = (0, 0.8, 0.6)$. (b) The part $-30$ along $y$ is backspin; the part $40$ along $z$ turns the ball to the left. (c) To the left and up; the upward part is 0.6 of the force.
:::

::: solution exr:kck-spin-direction
(a) $|\vec\omega| = \sqrt{30^2 + 40^2}\ \mathrm{rad/s} = \qty{50}{rad/s}$, so $\hat\omega = (0, -0.6, 0.8)$, and $\hat v = (1, 0, 0)$. The cross product is $(\omega_y v_z - \omega_z v_y,\ \omega_z v_x - \omega_x v_z,\ \omega_x v_y - \omega_y v_x) = (0, 0.8, 0.6)$. (b) The spin along $-y$ moves the top of the ball backward: this is backspin, and $(-\hat y) \times \hat x = \hat z$ lifts the ball. The spin along $+z$ turns the front of the ball to the left, and $\hat z \times \hat x = \hat y$ pushes it to the left. (c) The force has the direction $(0, 0.8, 0.6)$: 0.8 of its size acts to the left and 0.6 acts up. The axis is at right angles to $\vec v$, so $|\hat\omega \times \hat v| = 1$.
:::

::: answer exr:kck-topspin
(a) $R = \qty{11.9}{m}$. (b) $\qty{0.314}{m}$. (c) $\qty{0.368}{m}$. (d) Topspin pulls a fast ball down onto the table.
:::

::: solution exr:kck-topspin
(a) $A = \qty{1.2566e-3}{m^2}$, so $R = 2 \times \qty{0.0027}{kg}/(\qty{1.2}{kg/m^3} \times 0.3 \times \qty{1.2566e-3}{m^2}) = \qty{11.94}{m}$. (b) $y = (\qty{2.74}{m})^2/(2 \times \qty{11.94}{m}) = \qty{0.314}{m}$, down, since topspin pushes the ball down. The circle gives $\qty{0.319}{m}$. (c) The crossing takes $\qty{2.74}{m}/(\qty{10}{m/s}) = \qty{0.274}{s}$, and gravity gives $\tfrac12 g t^2 = \qty{0.368}{m}$. (d) The Magnus force nearly doubles the drop. A ball hit hard and flat would fly past the end of the table; with topspin it curves down and lands on it.
:::

::: answer exr:kck-bend-aim
(a) $R = \qty{66.7}{m}$ and $C_\mathrm{L} = 0.283$. (b) The circle gives $\qty{3.07}{m}$, 2 percent more. (c) $S$ near 0.2, about 7 turns a second.
:::

::: hint exr:kck-bend-aim
Solve @eq:kck-shift for $R$, then @eq:kck-curve-radius for $C_\mathrm{L}$. For (c), draw a straight line through the two wind-tunnel values of @sec:kck-magnus, $C_\mathrm{L} \approx 0.1$ at $S = 0.1$ and $0.25$ at $S \approx 0.18$, and read $S$ at your $C_\mathrm{L}$. Then $\omega = Sv/r$.
:::

::: answer exr:kck-tightening
(a) $1/R = \rho k r \omega A/(2mv)$. (b) $1/R = e^{x/L_\mathrm{D}}/R_\mathrm{k}$, with $R_\mathrm{k}$ the radius at the start. (c) $y = (L_\mathrm{D}^2/R_\mathrm{k})(e^{x/L_\mathrm{D}} - 1 - x/L_\mathrm{D})$. (d) $\qty{4.64}{m}$, 12 percent more than $\qty{4.14}{m}$.
:::

::: hint exr:kck-tightening
Put $C_\mathrm{L} = k r\omega/v$ into @eq:kck-curve-radius. For (c), integrate $e^{x/L_\mathrm{D}}/R_\mathrm{k}$ twice and fix the two constants at $x = 0$.
:::

::: answer exr:kck-rk4-simpson
(a) $a_2 = a_3 = f(t_n + h/2)$, and the weights give Simpson's rule. (b) It gives $h$, $h^2/2$, $h^3/3$ and $h^4/4$, the exact areas. (c) $h^5/120$, too large. (d) The total error grows as $h^4$, the slope 4 of the RK4 line.
:::

::: solution exr:kck-rk4-simpson
(a) The slope does not depend on $v$, so $a_2 = f(t_n + h/2)$ and $a_3 = f(t_n + h/2)$ are the same number, whatever speed each one is reached with. Then $a_1 + 2a_2 + 2a_3 + a_4 = f(t_n) + 4 f(t_n + h/2) + f(t_n + h)$, and @eq:kck-rk4 becomes Simpson's rule. (b) With $t_n = 0$, Simpson's rule gives $(h/6)\,[f(0) + 4f(h/2) + f(h)]$. For $f = 1$ this is $(h/6) \times 6 = h$. For $f = t$ it is $(h/6)(2h + h) = h^2/2$. For $f = t^2$ it is $(h/6)(h^2 + h^2) = h^3/3$. For $f = t^3$ it is $(h/6)(h^3/2 + h^3) = h^4/4$. These are the integrals from $0$ to $h$, so the rule is exact for every cubic. (c) For $f = t^4$ the rule gives $(h/6)(h^4/4 + h^4) = 5h^5/24$, and the integral is $h^5/5$. The error is $5h^5/24 - h^5/5 = h^5/120$. (d) Each step has an error of the order of $h^5$, and there are $T/h$ steps, so the total error is of the order of $T h^4$. Halving $h$ divides it by 16. On the logarithmic axes of @fig:kck-step-error this is a line of slope 4, as the RK4 line shows.
:::

::: answer exr:kck-wall-height
(a) $z = Tx - ux^2$. (b) $v_x \le \qty{25.3}{m/s}$. (c) $\theta = \qty{16.1}{°}$, $v_0 = \qty{26.4}{m/s}$, and $\qty{0.99}{s}$. (d) $\qty{2.13}{m}$ at the wall and $\qty{3.48}{m}$ at the goal line, over the bar.
:::

::: solution exr:kck-wall-height
(a) With $t = x/v_x$, $z = x\tan\theta - g x^2/(2v_x^2) = Tx - ux^2$. (b) Over the wall, $9.15\,T - 83.72\,u \ge 2.0$, and under the bar, $25\,T - 625\,u \le 2.44$, with lengths in metres. Multiply the first by $25/9.15$: $25\,T \ge 5.464 + 228.8\,u$. Both hold only if $5.464 + 228.8\,u \le 2.44 + 625\,u$, so $u \ge \qty{7.633e-3}{m^{-1}}$. Then $v_x^2 = g/(2u) \le \qty{642.4}{m^2/s^2}$, and $v_x \le \qty{25.3}{m/s}$. (c) At the largest $v_x$ both conditions are equalities: $u = \qty{7.633e-3}{m^{-1}}$ and $T = (2.0 + 83.72\,u)/9.15 = 0.2884$, so $\theta = \qty{16.1}{°}$ and $v_0 = v_x/\cos\theta = \qty{26.4}{m/s}$. The ball reaches the goal line after $\qty{25}{m}/(\qty{25.3}{m/s}) = \qty{0.99}{s}$. (d) Here $T = 0.2867$ and $v_x = \qty{28.84}{m/s}$, so $u = \qty{5.896e-3}{m^{-1}}$. At the wall $z = \qty{2.624}{m} - \qty{0.494}{m} = \qty{2.13}{m}$, and at the goal line $z = \qty{7.169}{m} - \qty{3.685}{m} = \qty{3.48}{m}$, over the bar. With no air a fast kick that clears the wall also clears the bar. The drag slows the ball after the wall and bends its path down. So with air, the kick at $\qty{25}{m/s}$ of @sec:kck-sports passes in a band of elevations about 12 times wider than with no air.
:::

::: answer exr:kck-net-clear
(a) $\qty{89.8}{m/s}$; the ball lands $\qty{40.5}{m}$ away, out of the court. (b) $\qty{52.6}{m/s}$; the ball is $\qty{0.750}{m}$ up at the net, below its top. (c) No. The player must hit upward, or use topspin as well.
:::

::: solution exr:kck-net-clear
(a) The ball may fall $\qty{1.0}{m} - \qty{0.914}{m} = \qty{0.086}{m}$ before the net. This takes $t = \sqrt{2 \times \qty{0.086}{m}/\const{g}} = \qty{0.1324}{s}$, so $v = \qty{11.89}{m}/\qty{0.1324}{s} = \qty{89.8}{m/s}$. The fall of $\qty{1.0}{m}$ to the ground takes $\sqrt{2 \times \qty{1.0}{m}/\const{g}} = \qty{0.4516}{s}$. The fall grows as the square of the distance, so the ball lands at $\qty{11.89}{m} \times \sqrt{\qty{1.0}{m}/\qty{0.086}{m}} = \qty{40.5}{m}$, far beyond the end of the court. (b) To land within $\qty{23.77}{m}$, $v \le \qty{23.77}{m}/\qty{0.4516}{s} = \qty{52.6}{m/s}$. At this speed the ball has fallen $(11.89/23.77)^2 \times \qty{1.0}{m} = \qty{0.250}{m}$ at the net, so it is $\qty{0.750}{m}$ up, below the top of the net. (c) At $\qty{40}{m/s}$ the ball meets the net $\qty{0.567}{m}$ up. A level shot needs at least $\qty{89.8}{m/s}$ to clear the net and at most $\qty{52.6}{m/s}$ to land in, so no level shot works. The player must hit the ball upward, as the drives of @fig:kck-tennis at 5 and $\qty{9}{°}$, so that the ball rises over the net and then falls into the court. Topspin bends the path down and lets the drive leave at a higher angle.
:::

::: answer exr:kck-reverse-swing
(a) The flow leaves the seam side first, and the wake turns toward the seam side. (b) Toward the smooth side: reverse swing. (c) $\qty{0.226}{m}$ toward the smooth side, against $\qty{0.679}{m}$ toward the seam side.
:::

::: solution exr:kck-reverse-swing
(a) The dot on the seam side is nearer the front, so the flow leaves that side first. The wake leaves the ball between the two dots, so it is turned toward the seam side. (b) The air in the wake is pushed toward the seam side, so by the third law the ball is pushed the other way, toward the smooth side. This is reverse swing, the opposite of @fig:kck-cricket. (c) By @eq:kck-swing with $\rho A/(4m) = \qty{7.83e-3}{m^{-1}}$ from @sec:kck-sports, $y = \qty{7.83e-3}{m^{-1}} \times (-0.1) \times (\qty{17}{m})^2 = \qty{-0.226}{m}$, toward the smooth side. With $C_\mathrm{S} = 0.3$, $y = \qty{0.679}{m}$ toward the seam side, three times as large.
:::

::: answer exr:kck-swing-drag
(a) $\mathrm{d}v_x/\mathrm{d}t = -(v/L_\mathrm{D})\,v_x - (v/R)\,v_y$ and $\mathrm{d}v_y/\mathrm{d}t = -(v/L_\mathrm{D})\,v_y + (v/R)\,v_x$. (c) A circle of radius $R$; for small $p$, $y = x^2/(2R)$, which is @eq:kck-swing. (d) $C_\mathrm{S}$ depends on the Reynolds number, so it changes as the ball slows.
:::

::: hint exr:kck-swing-drag
The unit vector at right angles to $\vec v$, toward $+y$, is $(-v_y, v_x)/v$. For (b), use $\mathrm{d}p/\mathrm{d}t = (v_x\,\mathrm{d}v_y/\mathrm{d}t - v_y\,\mathrm{d}v_x/\mathrm{d}t)/v_x^2$; the two drag terms cancel. Then divide by $v_x = \mathrm{d}x/\mathrm{d}t$, and use $v/v_x = \sqrt{1 + p^2}$. For (c), compare with the curvature $y''/(1 + y'^2)^{3/2}$ of a curve $y(x)$. For (d), look at the sign of $C_\mathrm{S}$ on the two sides of the critical Reynolds number.
:::

::: answer exr:kck-lab-sidespin
(a) $R = \qty{17.2}{m}$. (b) $y = \qty{0.262}{m} \pm \qty{0.005}{m}$. (c) The circle gives $\qty{0.264}{m}$, 0.8 percent more. (d) $L_\mathrm{D} = \qty{8.66}{m}$ and $v/v_0 = 0.707$; the shift is larger.
:::

::: solution exr:kck-lab-sidespin
With the sample record, $m = \qty{0.010}{kg}$ and $A = \qty{3.848e-3}{m^2}$. (a) By @eq:kck-curve-radius, $R = 2 \times \qty{0.010}{kg}/(\qty{1.2}{kg/m^3} \times 0.252 \times \qty{3.848e-3}{m^2}) = \qty{17.19}{m}$. (b) By @eq:kck-shift, $y = (\qty{3}{m})^2/(2 \times \qty{17.19}{m}) = \qty{0.262}{m}$. The shift is proportional to $C_\mathrm{L}$, so its relative uncertainty is $0.005/0.252 = 2.0$ percent, and $y = \qty{0.262}{m} \pm \qty{0.005}{m}$. (c) The circle gives $R - \sqrt{R^2 - x^2} = \qty{0.264}{m}$, 0.8 percent more, well inside the 6 percent of @sec:kck-magnus for $x < R/3$. (d) By @eq:kck-drag-length, $L_\mathrm{D} = 2 \times \qty{0.010}{kg}/(\qty{1.2}{kg/m^3} \times 0.5 \times \qty{3.848e-3}{m^2}) = \qty{8.66}{m}$, so by @eq:kck-speed-decay the ball keeps $e^{-3/8.66} = 0.707$ of its speed over $\qty{3}{m}$. At a fixed spin, $S = \omega r/v$ grows as the ball slows, so $C_\mathrm{L}$ grows and $R$ shrinks, and the shift is larger than $\qty{0.262}{m}$, as for the spiral of @sec:kck-spinning-paths. For this light ball the speed falls by almost a third, so the effect is not small.
:::
