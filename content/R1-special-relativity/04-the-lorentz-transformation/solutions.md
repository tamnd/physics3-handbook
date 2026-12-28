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

::: answer chk:lrt-velocities
1. By @eq:lrt-add, $u = (-0.5c + 0.5c)/(1 - 0.25) = 0$. The probe is at rest for the Earth.
2. $u = (c + 0.8c)/(1 + 0.8) = 1.8c/1.8 = c$.
3. $1 - \beta_u = 0.1 \times 0.1/(1 + 0.81) = 0.01/1.81 = 0.0055$, so $\beta_u = 0.9945$.
4. $u_x = (0 + 0.8c)/(1 + 0) = 0.8c$ and $u_y = 0$. The stone keeps the velocity of the rocket.
:::

::: answer chk:lrt-rapidity
1. $\phi = \tfrac12 \ln(1.8/0.2) = \tfrac12 \ln 9 = \ln 3 = 1.099$.
2. The rapidity is 2, so $\beta = \tanh 2 = (e^4 - 1)/(e^4 + 1) = 53.60/55.60 = 0.964$.
3. The series gives $\phi = \beta + \beta^3/3 + \dots$, and $\beta^3/3 = 3.3 \times 10^{-7}$ at $\beta = 0.01$.
4. $g\tau/c = 0.5 \times 1.0326 = 0.5163$, so $\beta = \tanh 0.5163 = 0.475$.
:::

::: answer chk:lrt-fizeau
1. $f = 1 - 1/1.50^2 = 1 - 0.444 = 0.556$.
2. By @eq:lrt-fizeau-shift both shifts carry the same factor $8Ln^2w/(\lambda c)$. Their ratio is $f/1 = f$, and the wavelength cancels.
3. The shift is proportional to $w$, so $0.40 \times 4/7.059 = 0.23$ fringe.
4. $f = 1 - 1/1.0003^2 = 0.0006$. The shift is that fraction of the shift for the full drag, far below a tenth of a fringe.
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

::: answer exr:lrt-add-numbers
(a) $0.966c$. (b) $0.727c$, still forward. (c) $1.4c$ and $0.4c$.
:::

::: solution exr:lrt-add-numbers
(a) By @eq:lrt-add with $u' = 0.5c$ and $v = 0.9c$, $u = (0.5 + 0.9)c/(1 + 0.45) = 1.4c/1.45 = 0.966c$. (b) Now $u' = -0.5c$, so $u = (-0.5 + 0.9)c/(1 - 0.45) = 0.4c/0.55 = 0.727c$. The probe still moves forward for the Earth. (c) The Galilean sums are $1.4c$ and $0.4c$. The first exceeds $c$, and the second is too small, since the denominator $1 - 0.45$ enlarges the result.
:::

::: answer exr:lrt-closing
(a) $0.9945c$. (b) $1.8c$. (c) No body and no signal moves at that rate.
:::

::: solution exr:lrt-closing
(a) Let rocket A move at $v = 0.9c$, and rocket B at $u = -0.9c$ in the frame of the Earth. By @eq:lrt-add-inverse, B moves in the frame of A at $u' = (-0.9 - 0.9)c/(1 + 0.81) = -1.8c/1.81 = -0.9945c$. (b) In the frame of the Earth each rocket covers $0.9c$ each second toward the other, so the gap shrinks at $1.8c$. (c) The rate in (b) is the change of a distance between two bodies, both measured in the frame of the Earth. It is not the velocity of any body in any frame, and nothing travels across the gap at that rate. The postulates limit the speed of bodies and signals, so a rate of $1.8c$ breaks no rule.
:::

::: answer exr:lrt-across-numbers
(a) $u_x = 0.8c$ and $u_y = 0.36c$. (b) $0.877c$ at $24.2^\circ$. (c) $1.00c$.
:::

::: solution exr:lrt-across-numbers
(a) Here $u'_x = 0$, $u'_y = 0.6c$ and $\gamma = 5/3$. By @eq:lrt-add-across, $u_x = 0.8c$ and $u_y = 0.6c/(5/3) = 0.36c$. (b) The speed is $\sqrt{0.64 + 0.1296}\,c = \sqrt{0.7696}\,c = 0.877c$. The angle is $\arctan(0.36/0.8) = 24.2^\circ$. (c) The Galilean rule keeps $u_y = 0.6c$, so its speed is $\sqrt{0.64 + 0.36}\,c = 1.00c$, as fast as light.
:::

::: answer exr:lrt-light-any-angle
(a) The square of the speed comes out as $c^2$. (b) $\cos\theta = u_x/c$. (c) $53.1^\circ$.
:::

::: hint exr:lrt-light-any-angle
In (a), use $1 - \beta^2 = 1/\gamma^2$ and $\sin^2\theta' = 1 - \cos^2\theta'$ in the numerator.
:::

::: solution exr:lrt-light-any-angle
(a) By @eq:lrt-add-across with $v = \beta c$,

$$
u_x = c\,\frac{\cos\theta' + \beta}{1 + \beta\cos\theta'} , \qquad u_y = c\,\frac{\sin\theta'}{\gamma\,(1 + \beta\cos\theta')} .
$$

The sum of the squares has the denominator $(1 + \beta\cos\theta')^2$. With $1/\gamma^2 = 1 - \beta^2$ its numerator is $c^2$ times

$$
(\cos\theta' + \beta)^2 + (1 - \beta^2)\sin^2\theta' = 1 + 2\beta\cos\theta' + \beta^2\cos^2\theta' = (1 + \beta\cos\theta')^2 .
$$

The middle step uses $\cos^2\theta' + \sin^2\theta' = 1$ and $\beta^2 - \beta^2\sin^2\theta' = \beta^2\cos^2\theta'$. So $u_x^2 + u_y^2 = c^2$. (b) The speed is $c$, so $\cos\theta = u_x/c$, which is the formula. (c) At $\theta' = 90^\circ$, $\cos\theta = 0.6$ and $\theta = 53.1^\circ$. The light leans forward in $S$. Chapter 10 meets this shift of directions as the aberration of light.
:::

::: answer exr:lrt-rapidity-numbers
(a) $\ln 2 = 0.693$ and $\ln 3 = 1.099$. (b) $\ln 6$, and $\beta = 35/37 = 0.9459$. (c) The same.
:::

::: solution exr:lrt-rapidity-numbers
(a) By @eq:lrt-rapidity, $\tfrac12 \ln(1.6/0.4) = \tfrac12 \ln 4 = \ln 2$ and $\tfrac12 \ln(1.8/0.2) = \tfrac12 \ln 9 = \ln 3$. (b) The sum is $\ln 2 + \ln 3 = \ln 6$. Then $e^{2\phi} = 36$ and $\beta = (36 - 1)/(36 + 1) = 35/37 = 0.9459$. (c) By @eq:lrt-two-boosts, $\beta = (0.6 + 0.8)/(1 + 0.48) = 1.4/1.48 = 0.9459$.
:::

::: answer exr:lrt-ten-boosts
(a) $0.763c$. (b) 27 boosts. (c) $1.0c$.
:::

::: solution exr:lrt-ten-boosts
(a) One boost has the rapidity $\tfrac12 \ln(1.1/0.9) = 0.10034$. Ten have $1.0034$, so $\beta = \tanh 1.0034 = 0.763$. (b) The rapidity of $0.99c$ is $\tfrac12 \ln(1.99/0.01) = \tfrac12 \ln 199 = 2.6467$. Then $2.6467/0.10034 = 26.4$, so 26 boosts fall short and 27 boosts pass $0.99c$. (c) The Galilean rule adds ten times $0.1c$ and gives $1.0c$, the speed of light.
:::

::: answer exr:lrt-doppler-rapidity
(a) Both equal $\sqrt{(1 \pm \beta)/(1 \mp \beta)}$. (b) The factor of two boosts is $e^{\phi_1}e^{\phi_2}$, which must equal $e^{\phi}$.
:::

::: solution exr:lrt-doppler-rapidity
(a) Since $\gamma = 1/\sqrt{(1 - \beta)(1 + \beta)}$, the product $\gamma(1 + \beta)$ is $\sqrt{(1 + \beta)/(1 - \beta)}$. By @eq:lrt-rapidity that root is $e^\phi$. In the same way $\gamma(1 - \beta) = \sqrt{(1 - \beta)/(1 + \beta)} = e^{-\phi}$. (b) By @eq:lrt-light-rays the first boost multiplies the column $(1, -1)$ by $e^{\phi_1}$, and the second multiplies the result by $e^{\phi_2}$. The combined boost multiplies it by $e^{\phi}$, by the same equation. So $e^{\phi} = e^{\phi_1}e^{\phi_2} = e^{\phi_1 + \phi_2}$, and $\phi = \phi_1 + \phi_2$.
:::

::: answer exr:lrt-rocket-trip
(a) $0.950c$. (b) 3.54 years. (c) 5.87 years.
:::

::: hint exr:lrt-rocket-trip
Use the second line of @eq:lrt-rocket to find $g\tau/c$ at the middle of the trip. The second half mirrors the first.
:::

::: solution exr:lrt-rocket-trip
(a) At the middle $x = 2.12$ light years. By @eq:lrt-rocket, $\cosh(g\tau/c) = 1 + 2.12/0.9684 = 3.1892$. Then $\sinh(g\tau/c) = \sqrt{3.1892^2 - 1} = 3.0284$, and the top speed is $\beta = \sinh/\cosh = 3.0284/3.1892 = 0.950$. (b) The rapidity is $g\tau/c = \ln(3.1892 + 3.0284) = \ln 6.2176 = 1.8274$. So the first half takes $\tau = 1.8274 \times 0.9684 = 1.7697$ years of the crew. The second half is the mirror image and takes as long, 3.54 years in all. (c) For the Earth the first half takes $t = 0.9684 \times 3.0284 = 2.9327$ years, so the trip lasts 5.87 years. Light needs 4.24 years, so the rocket arrives later than light, as it must.
:::

::: answer exr:lrt-drag-second-order
(a) The series of $1/(1 + w/(nc))$ to the second order gives the result. (b) \qty{5.5e-8}{m/s}, about $2 \times 10^{-8}$ of $fw$.
:::

::: hint exr:lrt-drag-second-order
Write $\epsilon = w/(nc)$, and use $1/(1 + \epsilon) = 1 - \epsilon + \epsilon^2$ to the second order.
:::

::: solution exr:lrt-drag-second-order
(a) Write $\epsilon = w/(nc)$. To the second order $1/(1 + \epsilon) = 1 - \epsilon + \epsilon^2$. Then

$$
u = \left(\frac{c}{n} + w\right)\left(1 - \frac{w}{nc} + \frac{w^2}{n^2c^2}\right) = \frac{c}{n} + w - \frac{w}{n^2} - \frac{w^2}{nc} + \frac{w^2}{n^3c} ,
$$

with a term of the third order dropped. The last two terms make $-(w^2/(nc))(1 - 1/n^2) = -fw^2/(nc)$. (b) With $f = 0.4372$, $fw^2/(nc) = 0.4372 \times 7.059^2/(1.333 \times 2.998 \times 10^8) = 21.79/(3.996 \times 10^8) = \qty{5.45e-8}{m/s}$. The first-order gain is $fw = \qty{3.086}{m/s}$, so the ratio is $1.8 \times 10^{-8}$.
:::

::: answer exr:lrt-fizeau-air
(a) $f = 0.00058$. (b) 0.00048 fringe. (c) No.
:::

::: solution exr:lrt-fizeau-air
(a) $f = 1 - 1/1.00029^2 = 1 - 0.99942 = 0.00058$. For $n$ near 1, $f$ is close to $2(n - 1)$. (b) The double shift is proportional to $f$, so it is $0.82 \times 0.00058 = 0.00048$ fringe. Fizeau printed 0.000465, from a slightly different index of air. (c) A tenth of a fringe is about 200 times larger, so the shift was far too small to see. A full drag would have given 0.82 fringe, which he would have seen at once.
:::

::: answer exr:lrt-fizeau-wavelength
(a) \qty{541}{nm}. (b) Green.
:::

::: solution exr:lrt-fizeau-wavelength
(a) Solve @eq:lrt-fizeau-shift for the wavelength: $\lambda = 8Ln^2fw/(c\,\Delta N)$. With $f = 1$ and $n^2 = 1.7769$, $\lambda = 8 \times 1.487 \times 1.7769 \times 7.059/(2.998 \times 10^8 \times 0.92) = 149.21/(2.758 \times 10^8) = \qty{5.41e-7}{m}$, or \qty{541}{nm}. (b) Light of \qty{541}{nm} is green, near the middle of the visible range and near the peak of sunlight. A different wavelength would change both of Fizeau's predictions by the same factor, and their ratio not at all.
:::
