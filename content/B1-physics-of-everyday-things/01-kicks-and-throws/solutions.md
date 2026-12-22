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

## Problems

::: answer exr:kck-womens-shot
(a) $v_t = \qty{129}{m/s}$ and $(v/v_t)^2 = 0.0101$. (b) About 0.8 percent. (c) Yes.
:::

::: solution exr:kck-womens-shot
(a) $A = \pi (\qty{0.10}{m})^2/4 = \qty{7.85e-3}{m^2}$. Then $v_t = \sqrt{2 \times \qty{4.0}{kg} \times \const{g}/(\qty{1.2}{kg/m^3} \times 0.5 \times \qty{7.85e-3}{m^2})} = \qty{129}{m/s}$, and $(13/129)^2 = 0.0101$. (b) At $\qty{45}{°}$ the loss is about $0.78 \times 0.0101 = 0.0079$, or 0.8 percent. (c) The ratio is far below $0.13$, so the model without air is good to better than 1 percent. The height of the release matters much more than the air.
:::

::: answer exr:kck-volleyball
(a) $L_\mathrm{D} = \qty{26.0}{m}$ and $v_t = \qty{16.0}{m/s}$. (b) $\qty{10.0}{m/s}$. (c) $(v/v_t)^2 = 1.57$; no.
:::

::: solution exr:kck-volleyball
(a) $A = \pi (\qty{0.21}{m})^2/4 = \qty{0.0346}{m^2}$, so $L_\mathrm{D} = 2 \times \qty{0.27}{kg}/(\qty{1.2}{kg/m^3} \times 0.5 \times \qty{0.0346}{m^2}) = \qty{26.0}{m}$, and $v_t = \sqrt{g L_\mathrm{D}} = \qty{16.0}{m/s}$ by @eq:kck-drag-length-vt. (b) By @eq:kck-speed-decay, $v = \qty{20}{m/s} \times e^{-18/26.0} = \qty{10.0}{m/s}$: the ball loses half its speed over the court. (c) $(20/16.0)^2 = 1.57$, far above $0.13$. The drag is larger than the weight at the serve, and the model without air fails.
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
(a) Both lengths are inversely proportional to $\rho$, so $L_\mathrm{D} = R = \qty{75.4}{m} \times 1.2/0.98 = \qty{92.3}{m}$. (b) By @eq:kck-shift, $y = (\qty{25}{m})^2/(2 \times \qty{92.3}{m}) = \qty{3.38}{m}$. (c) The ball bends $\qty{4.14}{m} - \qty{3.38}{m} = \qty{0.76}{m}$ less than the player expects, so it passes $\qty{0.76}{m}$ farther toward the line of the kick. In thin air a ball also keeps more of its speed.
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
(a) $A = \qty{1.257e-3}{m^2}$, so $R = 2 \times \qty{0.0027}{kg}/(\qty{1.2}{kg/m^3} \times 0.3 \times \qty{1.257e-3}{m^2}) = \qty{11.9}{m}$. (b) $y = (\qty{2.74}{m})^2/(2 \times \qty{11.9}{m}) = \qty{0.314}{m}$, down, since topspin pushes the ball down. The circle gives $\qty{0.319}{m}$. (c) The crossing takes $\qty{2.74}{m}/(\qty{10}{m/s}) = \qty{0.274}{s}$, and gravity gives $\tfrac12 g t^2 = \qty{0.368}{m}$. (d) The Magnus force nearly doubles the drop. A ball hit hard and flat would fly past the end of the table; with topspin it curves down and lands on it.
:::

::: answer exr:kck-bend-aim
(a) $R = \qty{66.7}{m}$ and $C_\mathrm{L} = 0.283$. (b) The circle gives $\qty{3.07}{m}$, 2 percent more. (c) $S$ near 0.2, about 7 turns a second.
:::

::: hint exr:kck-bend-aim
Solve @eq:kck-shift for $R$, then @eq:kck-curve-radius for $C_\mathrm{L}$. For (c), draw a straight line through the two wind-tunnel values of @sec:kck-magnus, $C_\mathrm{L} \approx 0.1$ at $S = 0.1$ and $0.25$ at $S \approx 0.18$, and read $S$ at your $C_\mathrm{L}$. Then $\omega = Sv/r$.
:::

::: answer exr:kck-tightening
(a) $1/R = \rho k r \omega A/(2mv)$. (b) $1/R = e^{x/L_\mathrm{D}}/R_0$, with $R_0$ the radius at the start. (c) $y = (L_\mathrm{D}^2/R_0)(e^{x/L_\mathrm{D}} - 1 - x/L_\mathrm{D})$. (d) $\qty{4.64}{m}$, 12 percent more than $\qty{4.14}{m}$.
:::

::: hint exr:kck-tightening
Put $C_\mathrm{L} = k r\omega/v$ into @eq:kck-curve-radius. For (c), integrate $e^{x/L_\mathrm{D}}/R_0$ twice and fix the two constants at $x = 0$.
:::
