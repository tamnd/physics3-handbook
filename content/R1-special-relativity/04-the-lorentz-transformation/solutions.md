---
title: Solutions
---

## Check yourself

::: answer chk:lrt-ready
1. $x' = x - vt$, $y' = y$, $z' = z$ and $t' = t$. The inverse is $x = x' + vt'$, $y = y'$, $z = z'$ and $t = t'$.
2. $\gamma = 1/0.8 = 1.25$ at $\beta = 0.6$, and $1/0.6 = 1.67$ at $\beta = 0.8$.
3. $10 \times 0.6 = \qty{6.0}{\micro s}$.
4. $1.00 \times 0.6 = \qty{0.60}{m}$.
5. The product is $(2 \times 1 + 1 \times 3, 1 \times 1 + 1 \times 3) = (5, 4)$, and the determinant is $2 \times 1 - 1 \times 1 = 1$.
:::

::: answer chk:lrt-derivation
1. $\gamma = 5/3 = 1.67$. With $vt = 0.8 \times 299.79 \times 1.00 = \qty{239.8}{m}$, $x' = 1.667 \times (0 - 239.8) = \qty{-400}{m}$ and $t' = 1.667 \times (1.00 - 0) = \qty{1.67}{\micro s}$.
2. Put $x = ct$ into @eq:lrt-boost. Then $x' = \gamma(c - v)t$ and $t' = \gamma(1 - v/c)t = \gamma(c - v)t/c$. So $ct' = \gamma(c - v)t = x'$.
3. Put $x = ct$ into the map. Then $x' = (c - v)t = (c - v)t'$, so light moves at $c - v$ in $S'$. With one time for both frames the speeds subtract, and no choice of $x'$ of this form can keep $c$.
4. In $S$, $c^2t^2 - x^2 = (\qty{299.79}{m})^2$. In $S'$, $ct' = \tfrac{5}{3} \times \qty{299.79}{m}$ and $x' = -\tfrac{4}{3} \times \qty{299.79}{m}$. So $c^2t'^2 - x'^2 = \tfrac{25 - 16}{9} \times (\qty{299.79}{m})^2 = (\qty{299.79}{m})^2$, the same.
:::

::: answer chk:lrt-consequences
1. $\Delta t = \gamma\,\Delta t' = \qty{1.67}{s}$ and $\Delta x = \gamma v\,\Delta t' = \tfrac{5}{3} \times 0.8 \times \qty{2.998e8}{m} = \qty{4.0e8}{m}$.
2. $\Delta x' = \gamma\,\Delta x = 1.25 \times 3.0 = \qty{3.75}{m}$ and $\Delta t' = -\gamma v\,\Delta x/c^2 = -1.25 \times 0.6 \times 3.0/(2.998 \times 10^8) = \qty{-7.5}{ns}$.
3. $\Delta t'$ is negative, so the event with the larger $x$ comes first in $S'$.
4. Contraction is about the two ends of a rod marked at once in the frame that measures. The two events here happen at once in $S$, not in $S'$. In $S'$ they are \qty{7.5}{ns} apart, so their distance there is not the length of anything at rest in $S$.
:::

::: answer chk:lrt-matrix
1. $\Lambda(0.8)$ has the rows $(5/3, -4/3)$ and $(-4/3, 5/3)$. Its determinant is $25/9 - 16/9 = 1$.
2. $\tfrac{1}{3}(1, 1)$ and $3\,(1, -1)$.
3. $\beta = 1.2/1.36 = 0.882$ and $\gamma = 1.25^2 \times 1.36 = 2.125$.
4. $\Lambda(-\beta)$ takes the coordinates of $S'$ back to $S$, since $S$ moves at $-v$ along $S'$. A trip to $S'$ and back gives every event its own coordinates again, and the matrix that does that is the unit matrix.
:::

## Exercises

::: answer exr:lrt-coordinates
(a) $x' = \qty{-199}{m}$ and $t' = \qty{2.33}{\micro s}$. (b) $c^2t^2 - x^2 = \qty{4.49e5}{m^2}$ in both frames.
:::

::: solution exr:lrt-coordinates
(a) In metres $ct = 299.79 \times 3.00 = \qty{899.4}{m}$, so $vt = 0.8 \times 899.4 = \qty{719.5}{m}$. With $\gamma = 5/3$, $x' = \tfrac{5}{3}(600 - 719.5) = \qty{-199}{m}$. Next $vx/c^2 = 0.8 \times 600/299.79 = \qty{1.601}{\micro s}$, and $t' = \tfrac{5}{3}(3.00 - 1.601) = \qty{2.33}{\micro s}$. (b) In $S$, $899.4^2 - 600^2 = \qty{4.49e5}{m^2}$. In $S'$, $ct' = 299.79 \times 2.3316 = \qty{699.0}{m}$, and $699.0^2 - 199.2^2 = \qty{4.49e5}{m^2}$.
:::

::: answer exr:lrt-inverse
$x = \gamma(x' + vt')$ and $t = \gamma(t' + vx'/c^2)$, which is @eq:lrt-inverse.
:::

::: solution exr:lrt-inverse
Form $x' + vt'$ from the two lines: $\gamma(x - vt + vt - v^2x/c^2) = \gamma x(1 - v^2/c^2) = x/\gamma$. So $x = \gamma(x' + vt')$. Form $t' + vx'/c^2$ in the same way: $\gamma(t - vx/c^2 + vx/c^2 - v^2t/c^2) = \gamma t(1 - v^2/c^2) = t/\gamma$. So $t = \gamma(t' + vx'/c^2)$. The lines for $y$ and $z$ invert at once.
:::

::: answer exr:lrt-slow
(a) About \qty{14}{ns}. (b) About \qty{1.7}{\micro m}. (c) The term $vx/c^2$ in the time.
:::

::: solution exr:lrt-slow
(a) $vx/c^2 = 250 \times 5.0 \times 10^6/(2.998 \times 10^8)^2 = \qty{1.39e-8}{s}$, about \qty{14}{ns}. (b) By @eq:pst-gamma-small, $\gamma - 1 = \beta^2/2 = (250/2.998 \times 10^8)^2/2 = 3.5 \times 10^{-13}$. Then $x(\gamma - 1) = 5.0 \times 10^6 \times 3.5 \times 10^{-13} = \qty{1.7e-6}{m}$. (c) A clock good to a nanosecond sees the \qty{14}{ns}, so the time term is within reach. A change of \qty{1.7}{\micro m} in \qty{5000}{km} is not. The time term is of first order in $v/c$, and the factor $\gamma$ only of second order.
:::

::: answer exr:lrt-sideways-light
(a) $x' = -ct'$. (b) $x' = -\gamma vt$, $y' = ct$ and $t' = \gamma t$. (c) The speed is $c$.
:::

::: solution exr:lrt-sideways-light
(a) Put $x = -ct$ into @eq:lrt-boost: $x' = \gamma(-ct - vt) = -\gamma(c + v)t$ and $t' = \gamma(t + vt/c) = \gamma(c + v)t/c$. So $x' = -ct'$. (b) With $x = 0$, $x' = -\gamma vt$ and $t' = \gamma t$, and $y' = y = ct$. (c) In $S'$ the front is at the distance $\sqrt{x'^2 + y'^2} = t\sqrt{\gamma^2v^2 + c^2}$ from the origin at the time $\gamma t$. Its speed squared is $(\gamma^2v^2 + c^2)/\gamma^2 = v^2 + c^2(1 - v^2/c^2) = c^2$. The light moves at $-v$ along $x'$ and at $c/\gamma$ along $y'$, and the two make $c$ together.
:::

::: answer exr:lrt-two-lamps
(a) The front lamp, \qty{2.25}{\micro s} earlier. (b) \qty{1125}{m}. (c) The lamps move \qty{405}{m} backward between the two flashes, and $720 + 405 = 1125$.
:::

::: solution exr:lrt-two-lamps
(a) Take the rear lamp at $x = 0$ and the front lamp at $x = \qty{900}{m}$, with $\Delta t = 0$. By @eq:lrt-differences, $\Delta t' = -\gamma v\,\Delta x/c^2 = -1.25 \times 0.6 \times 900/299.79 = \qty{-2.25}{\micro s}$. The front lamp, at the larger $x$, flashes first. (b) $\Delta x' = \gamma(\Delta x - v \times 0) = 1.25 \times 900 = \qty{1125}{m}$. (c) In the frame of the rocket the lamps move backward at $0.6c$. Between the front flash and the rear flash they move $0.6 \times 299.79 \times 2.25 = \qty{405}{m}$. When the rear lamp flashes, it is \qty{720}{m} behind the front lamp. The front lamp has moved \qty{405}{m} back from the place of its own flash. So the flashes are $720 + 405 = \qty{1125}{m}$ apart. The distance of two flashes at different times is not the length of the line of lamps.
:::

::: answer exr:lrt-rod-marks
(a) At $x = 0$ and $x = \qty{1.20}{m}$. (b) $t' = \qty{-5.34}{ns}$. (c) At $x' = \qty{0.72}{m}$. (d) The marks are \qty{1.20}{m} apart on the moving ruler, and $1.20/\gamma = \qty{0.72}{m}$.
:::

::: hint exr:lrt-rod-marks
For (a) and (b), the marks are made at $t = 0$, so put $t = 0$ into the two lines of @eq:lrt-boost. For (c), the mark moves with the ruler from the moment it is made.
:::

::: solution exr:lrt-rod-marks
(a) With $t = 0$, $x' = \gamma x$, so $x = x'/\gamma$. At $0.8c$, $\gamma = 5/3$, so the marks are at $x = 0$ and $x = 2.00 \times 0.6 = \qty{1.20}{m}$. (b) The time line gives $t' = \gamma(0 - vx/c^2) = -\tfrac{5}{3} \times 0.8 \times 1.20/(2.998 \times 10^8) = \qty{-5.34e-9}{s}$. The front mark is made \qty{5.34}{ns} before $t' = 0$. (c) Light covers \qty{0.2998}{m} in a nanosecond, so in \qty{5.34}{ns} the ruler moves $0.8 \times 0.2998 \times 5.34 = \qty{1.28}{m}$ backward. The front mark was made at $x' = \qty{2.00}{m}$, so at $t' = 0$ it is at $2.00 - 1.28 = \qty{0.72}{m}$. (d) The rear mark is made at $x' = 0$ at $t' = 0$. So at one time of $S'$ the marks are \qty{0.72}{m} apart. They are \qty{1.20}{m} apart on the ruler, which moves at $0.8c$ in $S'$, so for $S'$ their distance is contracted to $1.20 \times 0.6 = \qty{0.72}{m}$. Each frame finds the other's lengths short, and the lag of the marks makes the two accounts agree.
:::

::: answer exr:lrt-rocket-flash
(a) $t = \qty{1.25}{\micro s}$ and $x = \qty{225}{m}$. (b) At $t = \qty{2.00}{\micro s}$. (c) Every \qty{2.00}{\micro s}, the factor $\gamma(1 + \beta) = 2$ of @eq:lrt-light-rays times the period on the rocket.
:::

::: solution exr:lrt-rocket-flash
(a) The lamp is at $x' = 0$, so @eq:lrt-inverse gives $t = \gamma t' = 1.25 \times 1.00 = \qty{1.25}{\micro s}$ and $x = \gamma vt' = 1.25 \times 0.6 \times 299.79 \times 1.00 = \qty{225}{m}$. (b) The light goes back \qty{225}{m} at \qty{299.79}{m} per microsecond, which takes \qty{0.75}{\micro s}. It arrives at $1.25 + 0.75 = \qty{2.00}{\micro s}$. (c) The first flash, at the passing, reaches the Earth at $t = 0$. Each later flash comes from \qty{225}{m} further out and \qty{1.25}{\micro s} later, so the flashes arrive every \qty{2.00}{\micro s}. That is $\gamma(1 + \beta) = 1.25 \times 1.6 = 2$ times the period on the rocket, the factor of the backward ray. The light comes back toward the Earth along $x = -ct$.
:::

::: answer exr:lrt-matrix-numbers
(a) $ct' = \tfrac{13}{3}\,\mathrm{m}$ and $x' = -\tfrac{5}{3}\,\mathrm{m}$. (b) $\qty{16}{m^2}$ in both frames.
:::

::: solution exr:lrt-matrix-numbers
(a) $\Lambda(0.8)$ has the rows $(5/3, -4/3)$ and $(-4/3, 5/3)$. So $ct' = \tfrac{5}{3} \times 5 - \tfrac{4}{3} \times 3 = \tfrac{13}{3}\,\mathrm{m}$ and $x' = -\tfrac{4}{3} \times 5 + \tfrac{5}{3} \times 3 = -\tfrac{5}{3}\,\mathrm{m}$. (b) In $S$, $25 - 9 = \qty{16}{m^2}$. In $S'$, $(169 - 25)/9 = 144/9 = \qty{16}{m^2}$.
:::

::: answer exr:lrt-boost-pair
(a) $0.929c$. (b) $\gamma = 2.69$ by both formulas. (c) The product depends only on $\beta_1 + \beta_2$ and $\beta_1\beta_2$.
:::

::: solution exr:lrt-boost-pair
(a) $\beta = (0.5 + 0.8)/(1 + 0.4) = 1.3/1.4 = 0.929$. (b) $\gamma_1 = 1.1547$ and $\gamma_2 = 1.6667$, so $\gamma = 1.1547 \times 1.6667 \times 1.4 = 2.69$. And $1/\sqrt{1 - 0.9286^2} = 1/0.3711 = 2.69$. (c) By @der:lrt-two-boosts the product is $\gamma_1\gamma_2$ times a matrix with the entries $1 + \beta_1\beta_2$ and $-(\beta_1 + \beta_2)$. Swapping $\beta_1$ and $\beta_2$ changes none of these, so $\Lambda(\beta_1)\Lambda(\beta_2) = \Lambda(\beta_2)\Lambda(\beta_1)$.
:::

::: answer exr:lrt-galilean-matrix
(a) The matrix has the rows $(1, 0)$ and $(-\beta, 1)$. Its determinant is 1, and its inverse has $+\beta$ in place of $-\beta$. (b) The product has $-(\beta_1 + \beta_2)$, so the combined speed is $(\beta_1 + \beta_2)c$. (c) The result is $(1, 1 - \beta)$, not on a light ray; light moves at $c - v$.
:::

::: solution exr:lrt-galilean-matrix
(a) In metres the rule reads $ct' = ct$ and $x' = x - \beta ct$. So the matrix has the rows $(1, 0)$ and $(-\beta, 1)$. Its determinant is $1 \times 1 - 0 \times (-\beta) = 1$. The inverse is the same matrix with $+\beta$, the Galilean rule at the speed $-v$. (b) Row by column, the product of the matrices for $\beta_2$ and $\beta_1$ has the rows $(1, 0)$ and $(-\beta_1 - \beta_2, 1)$. That is the rule for the speed $(\beta_1 + \beta_2)c$, with no limit. (c) The column $(1, 1)$ goes to $(1, 1 - \beta)$, so $x' = (1 - \beta)\,ct'$. The light moves at $(1 - \beta)c = c - v$ in $S'$. The Galilean matrix keeps areas, as a boost does, but it does not keep light.
:::
