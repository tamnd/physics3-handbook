---
title: Solutions
---

## Check yourself

::: answer chk:ssm-ready
1. The left side has the unit of $u$ over seconds, and $\partial^{2} u/\partial x^{2}$ has the unit of $u$ over square metres. So $D$ has the unit $\unit{m^2/s}$.
2. $\partial u/\partial t = x^{2}$ and $\partial^{2} u/\partial x^{2} = 2t$.
3. $32^{2/5} = (2^{5})^{2/5} = 2^{2} = 4$.
:::

::: answer chk:ssm-similarity-variable
1. The height grows as $\sqrt{t}$, so twice the height needs four times the time, 8 hours.
2. $\eta = x/\sqrt{Dt}$, with $x$ along the bar from the hot end. A long bar gives no length, as the tall glass did.
3. The height $H$ of the glass is a length of the problem. Once the sugar reaches the top, it piles up there, and the profile depends on $Dt/H^{2}$ as well as on $\eta$.
:::

::: answer chk:ssm-diffusion
1. Four times the time gives $\sqrt{4} = 2$ times the width, so $\sigma = \qty{2}{mm}$.
2. Twice the thickness needs four times the time, $4 \times 10 = 40$ minutes.
3. $D = a^{2}/(2\tau) = (10^{-3})^{2}/2\ \unit{m^2/s} = \qty{5e-7}{m^2/s}$. After 3600 steps the root mean square distance is $a\sqrt{3600} = \qty{60}{mm}$.
:::

::: answer chk:ssm-blast
1. $U = \frac{2}{5} \times 130/0.025\ \unit{m/s} = \qty{2080}{m/s}$. By @eq:ssm-jump, $\rho_2 = 6 \times 1.2 = \qty{7.2}{kg/m^3}$ and $p_2 = 2 \times 1.2 \times 2080^{2}/2.4\ \unit{Pa} = \qty{4.33e6}{Pa}$.
2. The energy goes as $\xi_0^{-5}$, so it grows by the factor $(1.033/0.974)^{5} = 1.34$.
3. A stronger front pushes the air harder, but it also heats the air more. The hotter air pushes back harder, so the density behind the front tends to a limit. The jump conditions give this limit, and $U$ cancels from the ratio $\rho_2/\rho_0$.
:::

::: answer chk:ssm-rising-liquids
1. The time grows as $h^{2}$, so 3 cm takes $3^{2} = 9$ times as long, 0.45 s.
2. By @eq:ssm-jurin, $h_\text{J} = 2 \times 0.072/(998 \times 9.81 \times 2 \times 10^{-5})\ \unit{m} = \qty{0.735}{m}$, about 74 cm.
3. The time grows as $R^{10}$, so twice the radius takes $2^{10} = 1024$ times as long from the start.
:::

::: answer chk:ssm-limits
1. $R_0 = (4 \times 10^{9}/10^{5})^{1/3}\ \unit{m} = \qty{34}{m}$.
2. $t/\tau_\text{J} = -0.5 - \ln 0.5 = 0.193$.
3. The late points lie outside the window. A scale of the problem has come back there and slows the growth, so they pull the slope of the line down.
:::

::: answer chk:ssm-wicking-lab
1. $t = (4/0.5)^{2}\ \unit{s} = \qty{64}{s}$.
2. The late points lie outside the window of @eq:ssm-window. Near $h_\text{J}$ the front slows more than the root law, so these points lie below the line and pull its slope down.
3. $h^{2}/t = (0.02)^{2}/25\ \unit{m^2/s} = \qty{1.6e-5}{m^2/s}$.
:::

## Exercises

::: answer exr:ssm-which-scale
(a) Yes, $x/\sqrt{Dt}$. (b) No, the length of the rod is a scale. (c) No, the period is a scale of time. (d) Yes, $r/\sqrt{Dt}$.
:::

::: solution exr:ssm-which-scale
(a) The rod is long and the end is held at one temperature, so the list holds only $x$, $t$ and $D$. The similarity variable is $x/\sqrt{Dt}$, as in @sec:ssm-similarity-variable.

(b) The length $L = \qty{10}{cm}$ comes into the list, so the temperature depends on $x/L$ and $Dt/L^{2}$. After a time of order $L^{2}/D$ the bar holds a steady straight profile from the hot end to the cold end.

(c) The period $P$ comes into the list. The wave of heat goes into the ground to a depth of order $\sqrt{DP}$, and that depth does not grow with the time.

(d) The walls are far away, and the drop is a point release. The list holds $r$, $t$, $D$ and the amount of dye, so the similarity variable is $r/\sqrt{Dt}$, as in @eq:ssm-point-form.
:::

::: answer exr:ssm-level-times
(a) After 18.75 hours. (b) 5.7 mm. (c) 8 mm.
:::

::: solution exr:ssm-level-times
Each level moves as $x = \eta\sqrt{Dt}$, so $x^{2}/t$ is the same at all times.

(a) $t = 3 \times (5/2)^{2}$ hours $= 18.75$ hours.

(b) One day is 8 times 3 hours, so $x = 2\sqrt{8}$ mm $= 5.7$ mm.

(c) 12 hours is 4 times 3 hours, so $x = 4\sqrt{4}$ mm $= 8$ mm. The level that starts twice as high stays twice as high.
:::

::: answer exr:ssm-find-exponent
(a) Half widths 0.83, 1.67 and 3.33; peaks 1, 0.5 and 0.25. (b) $\beta = 1/3$. (c) $-1/3$. (d) Height times width is the same. (e) $x/t^{1/3}$.
:::

::: solution exr:ssm-find-exponent
(a) The dotted lines cross the profiles at $x = 0.83$, 1.67 and 3.33. The peaks are 1, 0.5 and 0.25.

(b) Each factor 8 in the time doubles the width. So $8^{\beta} = 2$ and $\beta = \ln 2/\ln 8 = 1/3$.

(c) Each factor 8 in the time halves the height, so the height goes as $t^{-1/3}$.

(d) The profiles have one shape, so the area is a fixed number times the height times the width. That product is $t^{-1/3} t^{1/3} = 1$ at all times.

(e) $x/t^{1/3}$. Plot the height times $t^{1/3}$ against $x/t^{1/3}$, and the three profiles fall on one curve. The quantity does not obey the diffusion equation, which would give $\beta = 1/2$.
:::

::: answer exr:ssm-gauss-solves
(a) Both sides equal $u \left( x^{2}/(4Dt^{2}) - 1/(2t) \right)$. (b) Both sides get the factor $\lambda^{2}$. (c) The width grows as $\sqrt{t}$.
:::

::: solution exr:ssm-gauss-solves
(a) Write $u = M (4\pi D t)^{-1/2} e^{-x^{2}/(4Dt)}$. Then
$$ \frac{\partial u}{\partial t} = u \left( -\frac{1}{2t} + \frac{x^{2}}{4 D t^{2}} \right) , \qquad \frac{\partial u}{\partial x} = -\frac{x}{2 D t}\, u , $$
$$ \frac{\partial^{2} u}{\partial x^{2}} = u \left( -\frac{1}{2 D t} + \frac{x^{2}}{4 D^{2} t^{2}} \right) . $$
$D$ times the second derivative is the first expression, so @eq:ssm-diffusion holds.

(b) By the chain rule, $\partial v/\partial t = \lambda^{2}\, \partial u/\partial t$ and $\partial^{2} v/\partial x^{2} = \lambda^{2}\, \partial^{2} u/\partial x^{2}$, both at $(\lambda x, \lambda^{2} t)$. Since $u$ solves the equation there, so does $v$.

(c) By (b) with $\lambda = 1/2$, the cloud at the time $4t$ is the cloud at the time $t$ stretched by the factor 2. So the width doubles from $t$ to $4t$, and the extra time is $3t$.
:::

::: answer exr:ssm-dye-centimetre
(a) 35 hours. (b) 2.5 s. (c) Currents of the air carry the smell.
:::

::: solution exr:ssm-dye-centimetre
(a) $t = \sigma^{2}/(2D) = 10^{-4}/(8 \times 10^{-10})\ \unit{s} = \qty{1.25e5}{s}$, or 35 hours.

(b) $t = 10^{-4}/(4 \times 10^{-5})\ \unit{s} = \qty{2.5}{s}$.

(c) Diffusion over 5 m in air would need $25/(4 \times 10^{-5})$ s, about 7 days. The smell crosses a room in seconds because the air moves. Small currents from warm bodies, doors and windows carry it, and diffusion only mixes it over the last millimetres.
:::

::: answer exr:ssm-thick-steak
(a) 4.5 minutes. (b) 1.9 hours. (c) Twice as thick, four times as long.
:::

::: solution exr:ssm-thick-steak
The time for half of the step at the middle is $(L/2)^{2}/(D\eta^{2})$ with $\eta = 1.627$, so it goes as $L^{2}$.

(a) $607 \times (2/3)^{2}$ s $= \qty{270}{s}$, or 4.5 minutes.

(b) $607 \times (10/3)^{2}$ s $= \qty{6740}{s}$, or 1.9 hours.

(c) The time goes as the square of the thickness. A roast twice as thick needs four times as long.
:::

::: answer exr:ssm-walk-numbers
(a) $\qty{2.5e-6}{s}$. (b) $\qty{0.63}{\mu m}$ and $\qty{38}{\mu m}$. (c) Yes, within a factor of 2.
:::

::: solution exr:ssm-walk-numbers
(a) $\tau = a^{2}/(2D) = 10^{-18}/(4 \times 10^{-13})\ \unit{s} = \qty{2.5e-6}{s}$.

(b) $\sqrt{2Dt} = \sqrt{4 \times 10^{-13}}\ \unit{m} = \qty{0.63}{\mu m}$ after one second. One hour is 3600 times longer, so the distance is 60 times larger, $\qty{38}{\mu m}$.

(c) The walk gives $\qty{0.63}{\mu m}$ along one direction, and the microscope sees about $\qty{1}{\mu m}$ in the plane of the picture. Two directions give $\sqrt{2}$ times more, $\qty{0.9}{\mu m}$. The two agree.
:::

::: answer exr:ssm-front-numbers
(a) $\qty{7240}{m/s}$. (b) $\qty{7.2}{kg/m^3}$, $\qty{6030}{m/s}$ and $\qty{5.24e7}{Pa}$. (c) About 520 times.
:::

::: solution exr:ssm-front-numbers
(a) $U = \frac{2}{5} \times 59.0/0.00326\ \unit{m/s} = \qty{7240}{m/s}$.

(b) By @eq:ssm-jump, $\rho_2 = 6 \times 1.2 = \qty{7.2}{kg/m^3}$, $u_2 = 2U/2.4 = \qty{6030}{m/s}$ and $p_2 = 2 \times 1.2 \times 7240^{2}/2.4\ \unit{Pa} = \qty{5.24e7}{Pa}$.

(c) $p_2/p_0 = 524$. The shock is strong, and the law holds well at this time.
:::

::: answer exr:ssm-gamma-energy
(a) 33.4, 22.3, 16.6 and 9.6 kt. (b) $\gamma = 1.27$. (c) 10 % less.
:::

::: solution exr:ssm-gamma-energy
(a) $E = 19.47/\xi_0^{5}$ kt, with the unrounded 19.47 of the fit. With 0.898, 0.974, 1.033 and 1.152 this gives 33.4, 22.3, 16.6 and 9.6 kt.

(b) $\xi_0 = (19.47/24.8)^{1/5} = 0.953$. This lies between 0.898 at 1.2 and 0.974 at 1.3, at the fraction $(0.953 - 0.898)/(0.974 - 0.898) = 0.72$ of the step. So $\gamma = 1.2 + 0.072 = 1.27$.

(c) $E$ goes as $\rho_0$ by @eq:ssm-alpha, so the energy is 10 % less.
:::

::: answer exr:ssm-small-blast
(a) 0.40. (b) About 1.0 kg. (c) 45, 20, 6.4 and 2.8 times $p_0$; only the first two points.
:::

::: solution exr:ssm-small-blast
(a) $\log_{10}(1.33/0.53)/\log_{10}(1.0/0.1) = 0.3996/1 = 0.40$.

(b) The mean of $\log_{10} R - \frac{2}{5}\log_{10} t$, with $t$ in seconds, is $A = 1.3233$. Then $E = 1.2 \times 10^{5A}/1.175\ \unit{J} = \qty{4.2e6}{J}$, about 1.0 kg of TNT.

(c) $U = \frac{2}{5} R/t$ is 2120, 1400, 800 and 532 m/s. Then $p_2 = 2\rho_0 U^{2}/2.4$ for $\gamma = 1.4$, which is 45, 20, 6.4 and 2.8 times $p_0$. Only the first two points have a strong shock. The made-up readings follow the law at all four points, because they were made from it. A real front would leave the law at the last two points.
:::

::: answer exr:ssm-energy-shell
(a) $E = \frac{2}{3}\pi \rho_0 R^{3} U^{2}$. (b) $\beta = 2/5$ and $K = 1.244\,(E/\rho_0)^{1/5}$. (c) The number 1.244 is 20 % larger than 1.033.
:::

::: hint exr:ssm-energy-shell
The kinetic energy is half the mass times the square of the speed. Put the power law into $E$, and find the exponent of $t$ that makes $E$ the same at all times. For (c), compare the number $\alpha$ of the model with 0.851 of @eq:ssm-alpha.
:::

::: solution exr:ssm-energy-shell
(a) The swept mass is $\frac{4}{3}\pi R^{3}\rho_0$, so $E = \frac{1}{2} \times \frac{4}{3}\pi R^{3}\rho_0 U^{2} = \frac{2}{3}\pi\rho_0 R^{3} U^{2}$.

(b) With $R = K t^{\beta}$ and $U = \beta K t^{\beta - 1}$, $E = \frac{2}{3}\pi\rho_0 \beta^{2} K^{5} t^{5\beta - 2}$. $E$ does not change with the time, so $\beta = 2/5$. Then $E = \frac{8\pi}{75}\rho_0 K^{5}$, and $K = (75/(8\pi))^{1/5} (E/\rho_0)^{1/5} = 1.244\,(E/\rho_0)^{1/5}$.

(c) The number of the model, 1.244, is 20 % larger than $\xi_0 = 1.033$. The model has $\alpha = 8\pi/75 = 0.335$ in place of 0.851. In the real flow much of the energy is internal energy of the hot air. The air in the shell also moves at $0.83\,U$, not at $U$. So the real blast needs more energy for the same radius, and its front runs out more slowly.
:::

::: answer exr:ssm-strip-time
(a) 120 s and 270 s. (b) The time for 4 cm. The true times are longer, about 134 s and 340 s.
:::

::: solution exr:ssm-strip-time
(a) By @eq:ssm-washburn, the time goes as $h^{2}$. So 4 cm takes $30 \times 2^{2} = 120$ s, and 6 cm takes $30 \times 3^{2} = 270$ s.

(b) The front at 4 cm is at 27 % of $h_\text{J}$, and the front at 6 cm is at 40 %. The weight of the column matters more at 6 cm, so the time for 4 cm is more reliable. The weight slows the front, so the true times are longer. @eq:ssm-rise-full with $\tau_\text{J} = \qty{3070}{s}$, which puts the front at 2 cm after 30 s, gives 134 s and 340 s.
:::

::: answer exr:ssm-tanner-wait
(a) After 178 minutes, about 3.0 hours. (b) 2.4 mm. (c) By 1024.
:::

::: solution exr:ssm-tanner-wait
By @eq:ssm-tanner, the time goes as $R^{10}$.

(a) $t = 10 \times (4/3)^{10}$ minutes $= 10 \times 17.8$ minutes, or 178 minutes. That is about 3.0 hours.

(b) $R = 3.0 \times 0.1^{1/10}$ mm $= 3.0 \times 0.794$ mm $= 2.38$ mm.

(c) $2^{10} = 1024$. The radius grows by 33 % from 10 minutes to 3 hours, and it needs a week to double.
:::

::: answer exr:ssm-tube-data
(a) About $\qty{1.8e-3}{m^2/s}$. (b) 0.050 mm. (c) $h_\text{J} = \qty{29}{cm}$ and $\tau_\text{J} = \qty{96}{s}$. (d) Yes.
:::

::: solution exr:ssm-tube-data
(a) The points lie on a line through the origin. The point at 0.5 s has $h^{2} = \qty{8.88}{cm^2}$, so the slope is $\qty{17.8}{cm^2/s}$. A fit through the origin of all five points gives $\qty{1.79e-3}{m^2/s}$.

(b) @eq:ssm-washburn gives $h^{2}/t = \gamma_\mathrm{s} r_\text{t}/(2\mu)$. So $r_\text{t} = 2 \times 10^{-3} \times 1.79 \times 10^{-3}/0.072\ \unit{m} = \qty{5.0e-5}{m}$, or 0.050 mm.

(c) By @eq:ssm-jurin, $h_\text{J} = 2 \times 0.072/(998 \times 9.81 \times 5 \times 10^{-5})\ \unit{m} = \qty{0.294}{m}$. By @eq:ssm-tau-jurin, $\tau_\text{J} = 8 \times 10^{-3} \times 0.294/(9790 \times 2.5 \times 10^{-9})\ \unit{s} = \qty{96}{s}$.

(d) The flow of Poiseuille sets up in the start time $\rho r_\text{t}^{2}/(8\mu) = \qty{0.31}{ms}$, far below the first reading at 0.1 s. The last reading is 29.8 mm at 0.5 s. That is 10 % of $h_\text{J}$, and 0.5 % of $\tau_\text{J}$. So the readings lie inside the window. At the last point the weight lengthens the time by about 7 %, so a real tube would give a slightly lower point there.
:::

::: answer exr:ssm-drop-data
(a) $n = 0.10$. (b) It agrees with $1/10$. (c) 2.9 mm, as in @fig:ssm-tanner.
:::

::: solution exr:ssm-drop-data
(a) $n = \log_{10}(4.01/2.27)/\log_{10}(3000/10) = 0.2472/2.4771 = 0.0998$. A fit of all six points gives 0.099.

(b) @eq:ssm-tanner has the exponent $1/10$. The data agree with it.

(c) At a fixed time, $R$ goes as $V^{3/10}$. Half the volume gives the factor $0.5^{0.3} = 0.812$, so $R = 3.57 \times 0.812$ mm $= 2.90$ mm. @fig:ssm-tanner gives 2.93 mm at 1000 s. The two agree to 1 %, so the oil of the readings has about the same $\gamma_\mathrm{s}/\mu$ as the oil of the figure.
:::

::: answer exr:ssm-chromatography
(a) After 25 minutes. (b) Near its height of Jurin the front slows down far more, and it never stops in a time that you can wait.
:::

::: solution exr:ssm-chromatography
(a) The time goes as $h^{2}$, so 10 cm takes $1 \times 5^{2} = 25$ minutes.

(b) The front slows as it rises, first as the root law says, and then more as it comes near $h_\text{J}$. By @eq:ssm-rise-full the last few per cent of $h_\text{J}$ take many times $\tau_\text{J}$, so the front never comes to a clear stop. The solvent also evaporates from the wet paper, and the spots spread. A run to about 10 cm gives a good separation in a time of less than an hour.
:::

::: answer exr:ssm-blast-window
(a) 0.58 m. (b) 3.5 m. (c) A factor of 3, more than 10 times smaller than for Trinity. (d) 0.13 ms and 2.0 ms. The camera needs about $10^{5}$ frames per second.
:::

::: solution exr:ssm-blast-window
(a) $\frac{4}{3}\pi R^{3} \times 1.2 = 1$, so $R = (3/(4\pi \times 1.2))^{1/3}\ \unit{m} = \qty{0.58}{m}$.

(b) $R_0 = (4.2 \times 10^{6}/10^{5})^{1/3}\ \unit{m} = 42^{1/3}\ \unit{m} = \qty{3.48}{m}$.

(c) The window goes from 0.58 m to 1.74 m, a factor of 3. For Trinity the factor is about 40. Both ends of the window go as the cube root of the energy, so their ratio does not depend on the energy. It depends on the energy per mass of the charge, because the window opens when the front has swept up the mass of the charge. For Trinity that is the whole bomb of about 5 t. Its 16.6 kt from 5 t is about 3000 times the energy per mass of TNT. The ratio of the ends goes as the cube root, and $3000^{1/3} = 14$ turns the factor 3 into about 40. A factor of $10^{6}$ would give 300.

(d) @eq:ssm-blast gives $t = (R/\xi_0)^{5/2} (\rho_0/E)^{1/2}$, with $(\rho_0/E)^{1/2} = \qty{5.35e-4}{s/m^{5/2}}$. At 0.58 m, $t = \qty{1.3e-4}{s}$, and at 1.74 m, $t = \qty{2.0e-3}{s}$. The window lasts less than 2 ms. A camera with $10^{5}$ frames per second takes about 13 frames before the window opens and about 200 in it.
:::

::: answer exr:ssm-guderley-data
(a) $\beta = 0.708$. (b) 1 % below 0.717. (c) About 3600 m/s. (d) $U \propto R^{1 - 1/\beta} = R^{-0.41}$.
:::

::: solution exr:ssm-guderley-data
(a) $\beta = \log_{10}(15.32/0.96)/\log_{10}(5/0.1) = 1.203/1.699 = 0.708$.

(b) It lies 1 % below 0.717. A fit of all six points gives 0.716.

(c) Write $\tau = t_\text{c} - t$, so $R = K\tau^{\beta}$. The front moves inward, and its speed is $U = -\mathrm{d}R/\mathrm{d}t = \beta K \tau^{\beta - 1} = \beta R/\tau$. At $\qty{1}{\mu s}$, $U = 0.708 \times \qty{5.05}{mm}/\qty{1}{\mu s} = \qty{3580}{m/s}$. If the gas ahead is air at 20 °C, that is 10 times the speed of sound, and at $\qty{5}{\mu s}$ it is still 6 times. So the shock is strong, as @eq:ssm-jump needs.

(d) From $R = K\tau^{\beta}$, $\tau = (R/K)^{1/\beta}$. So $U = \beta R/\tau = \beta K^{1/\beta} R^{1 - 1/\beta}$. With $\beta = 0.708$, the exponent is $1 - 1/0.708 = -0.41$. The speed grows as the radius gets smaller, and it has no limit at $R = 0$.
:::

::: answer exr:ssm-rise-full
(a) See the solution. (b) $s = -x - \ln(1 - x)$. (c) $s = x^{2}/2$. (d) $s = 1.40$ and $s = 3.61$.
:::

::: hint exr:ssm-rise-full
Use $\Delta p = w h_\text{J}$, which is @eq:ssm-jurin. For (b), write $x/(1 - x)$ as $-1 + 1/(1 - x)$. For (c), use $\ln(1 - x) = -x - x^{2}/2 - x^{3}/3$, plus terms of higher order, and keep the first term that does not cancel.
:::

::: solution exr:ssm-rise-full
(a) By @eq:ssm-jurin, $\Delta p = w h_\text{J}$. Put $h = h_\text{J} x$ and $t = \tau_\text{J} s$ into the equation:
$$ \frac{8\mu h_\text{J}^{2}}{r_\text{t}^{2}\tau_\text{J}}\, x \frac{\mathrm{d}x}{\mathrm{d}s} = w h_\text{J} (1 - x) . $$
By @eq:ssm-tau-jurin, $8\mu h_\text{J}/(r_\text{t}^{2}\tau_\text{J}) = w$. Divide by $w h_\text{J}$, and $x\, \mathrm{d}x/\mathrm{d}s = 1 - x$.

(b) $\mathrm{d}s = x\, \mathrm{d}x/(1 - x) = \left(-1 + 1/(1 - x)\right) \mathrm{d}x$. Integrate from 0, and $s = -x - \ln(1 - x)$. This is @eq:ssm-rise-full.

(c) For small $x$, $-\ln(1 - x) = x + x^{2}/2$, plus terms of higher order. So $s = x^{2}/2$, or $h^{2} = 2 h_\text{J}^{2} t/\tau_\text{J}$. With @eq:ssm-jurin and @eq:ssm-tau-jurin, $2 h_\text{J}^{2}/\tau_\text{J} = 2 h_\text{J} w r_\text{t}^{2}/(8\mu) = \gamma_\mathrm{s} r_\text{t}\cos\theta/(2\mu)$. This is @eq:ssm-washburn.

(d) At 90 %, $s = -0.9 - \ln 0.1 = 1.40$. At 99 %, $s = -0.99 - \ln 0.01 = 3.61$. Each further factor of 10 nearer to $h_\text{J}$ adds about $2.3\,\tau_\text{J}$.
:::
