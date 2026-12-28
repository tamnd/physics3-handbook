---
title: Solutions
---

## Check yourself

::: answer chk:twn-ready
1. $\sqrt{1 - 0.36} = 0.8$, so it reads $10 \times 0.8 = 8$ years.
2. $s^2 = 5^2 - 3^2 = 16$ square years, so $s = 4$ years. The clock reads 4 years.
3. The line is $ct = 0.8x$, so it reaches $x = 4$ light years at $ct = 3.2$ years.
4. The rate of a clock depends on its speed and not on its acceleration. The muons of the storage ring keep time at $10^{18}\,g$ as their speed predicts.
:::

::: answer chk:twn-proper-time
1. $5 \times 0.8 + 5 = 9$ years.
2. Each piece has $c\,\Delta t = 5$ and $|\Delta x| = 3$, so each has $\sqrt{25 - 9} = 4$ years. The world line has 8 years, against 10 for the straight line.
3. The slowing down is the speeding up with the order of the speeds reversed, so it adds the same 4.40 years. The clock reads 8.80 years.
4. Zero, since $ds = 0$ on every piece of a ray of light.
:::

::: answer chk:twn-twins
1. At home $2 \times 3/0.6 = 10$ years. The traveller reads $10 \times 0.8 = 8$ years.
2. The distance is contracted to $3 \times 0.8 = 2.4$ light years, and the star arrives after $2.4/0.6 = 4$ years.
3. The time at home is $2 \times 6/0.6 = 20$ years, and the inbound clock reads $20 \times 0.8 = 16$ years.
4. Light takes 4 years to cover 4 light years, so a trip there and back at less than $c$ takes more than 8 years.
:::

::: answer chk:twn-not-symmetric
1. By @eq:twn-jump the jump is $2 \times 0.6 \times 3 = 3.6$ years. The slow readings add up to $2 \times 3 \times (1 - 0.36)/0.6 = 6.4$ years. The sum is 10 years, which is $2 \times 3/0.6$.
2. The traveller. At the turn the traveller feels a push and sees loose things slide, while the twin at home feels nothing.
3. The clock of the traveller, which moves at $0.976c$ and runs slow by 4.556. The clock at home moves at $0.8c$ and runs slow by only $5/3$.
4. At rest at the star the traveller shares the frame of the Earth, in which the stop at $(4, 5)$ happens at 5 years. The clock at home reads 5 years "now", a jump of $3.2$ years from the 1.8 years before the stop.
:::

## Exercises

::: answer exr:twn-taxi
(a) About \qty{0.36}{\micro s}. (b) No.
:::

::: solution exr:twn-taxi
(a) The clock of the driver loses the fraction $v^2/2c^2 = 15^2/(2 \times (2.998 \times 10^8)^2) = 1.25 \times 10^{-15}$ of the time it spends driving. The driving time is $40 \times 250 \times 8 \times 3600 = \qty{2.88e8}{s}$. The loss is $1.25 \times 10^{-15} \times 2.88 \times 10^8 = \qty{3.6e-7}{s}$, about \qty{0.36}{\micro s}. (b) No. A third of a millionth of a second over a working life is far less than one beat of the heart. Atomic clocks can measure a lag of this size, as the flights of clocks later in this chapter show.
:::

::: answer exr:twn-pieces
(a) $0.5c$, at rest, and $0.667c$ back toward $x = 0$. (b) 3.46, 2 and 2.24 years, 7.70 years in all. (c) The straight line has 9 years, 1.30 years more.
:::

::: solution exr:twn-pieces
(a) The first piece covers 2 light years in 4 years, so $\beta = 0.5$. The second stays at $x = 2$. The third covers 2 light years in 3 years, so $\beta = 0.667$, toward $x = 0$. (b) By @eq:std-interval-time the first piece has $\sqrt{4^2 - 2^2} = \sqrt{12} = 3.46$ years. The second is at rest for 2 years and has 2 years. The third has $\sqrt{3^2 - 2^2} = \sqrt{5} = 2.24$ years. The sum is $3.46 + 2 + 2.24 = 7.70$ years. (c) The straight world line rests at $x = 0$ for 9 years and has 9 years. It has $9 - 7.70 = 1.30$ years more, as @der:twn-longest demands.
:::

::: answer exr:twn-probe-sum
(a) 4.401 years. (b) The errors are 0.0136 and 0.0034 year; the error falls by a factor of 4. (c) The curve bends downward, so it lies below its tangent at the middle of each piece, and each step holds more area than the curve.
:::

::: solution exr:twn-probe-sum
(a) In the middle of the eight pieces $\beta$ is 0.05, 0.15, and so on up to 0.75. The rates $\sqrt{1 - \beta^2}$ are 0.9987, 0.9887, 0.9682, 0.9367, 0.8930, 0.8352, 0.7599 and 0.6614. Their sum is 7.0418, and $7.0418 \times 0.625 = 4.401$ years. (b) Four pieces gave 4.4114 years, so the errors are $4.4114 - 4.3978 = 0.0136$ year and $4.4012 - 4.3978 = 0.0034$ year. The ratio is $0.0136/0.0034 = 4.0$. Doubling the number of pieces cuts the error by 4, as for every sum with the middle values on a smooth curve. (c) The curve of @fig:twn-proper-area bends downward, so on each piece it lies below its tangent at the middle of the piece. The tangent rises on one side of the middle as much as it falls on the other. So the area under it over the piece is the width times the middle value, the area of the step. The curve lies below the tangent, so each step holds a little more area than the curve does.
:::

::: answer exr:twn-two-legs
(a) Each square root is less than $u$ or $T - u$ when $x \neq 0$. (b) Put $P$ at $u = T/2$ with $|x|$ a little below $T/2$. (c) The proper time can be made smaller than any positive number, but zero needs a clock that moves at $c$.
:::

::: hint exr:twn-two-legs
Each leg is straight, so @eq:std-interval-time gives its proper time. For (a), compare $\sqrt{u^2 - x^2}$ with $u$. For (b), put $P$ halfway up, close to the rays of light from $A$ and $B$.
:::

::: solution exr:twn-two-legs
(a) The leg from $A$ to $P$ has $c\,\Delta t = u$ and $\Delta x = x$, so its proper time is $\sqrt{u^2 - x^2}$. The leg from $P$ to $B$ has $c\,\Delta t = T - u$ and $\Delta x = -x$, so its proper time is $\sqrt{(T - u)^2 - x^2}$. If $x \neq 0$, then $x^2 > 0$, so $\sqrt{u^2 - x^2} < u$ and $\sqrt{(T - u)^2 - x^2} < T - u$. The sum is less than $u + (T - u) = T$. If $x = 0$, the sum is $T$. (b) Take $u = T/2$. Then the proper time is $2\sqrt{T^2/4 - x^2}$, which goes to zero as $|x|$ goes to $T/2$. For $x = 0.49\,T$ it is $2T\sqrt{0.25 - 0.2401} = 0.199\,T$, and for $x = 0.499\,T$ it is $0.063\,T$. (c) Each world line from $A$ to $B$ can be pushed closer to the two rays of light, and that makes its proper time smaller still. Only the rays themselves would give zero, and no clock moves at $c$. So the proper times have no least value above zero, while they do have a greatest value, the $T$ of the straight line.
:::

::: answer exr:twn-proxima
(a) 14.13 years. (b) 11.31 years. (c) 2.83 years.
:::

::: solution exr:twn-proxima
(a) By @eq:twn-trip, $t_{\text{home}} = 2 \times 4.24/0.6 = 14.13$ years. (b) $\tau = 14.13 \times 0.8 = 11.31$ years. (c) $14.13 - 11.31 = 2.83$ years, to rounding. A trip at $0.6c$ takes a long time and saves the traveller less than a fifth of it.
:::

::: answer exr:twn-one-year
(a) $0.9923c$. (b) 8.06 years. (c) By 0.0077 of $c$, about \qty{2300}{km/s}.
:::

::: solution exr:twn-one-year
(a) By @eq:twn-trip with $D = 4$ light years, $\tau = (8/\beta)\sqrt{1 - \beta^2}$ years. Set it to 1 and square: $64(1 - \beta^2) = \beta^2$, so $\beta^2 = 64/65$ and $\beta = 0.99228$. (b) $t_{\text{home}} = 8/0.99228 = 8.062$ years. The twin at home waits barely longer than the 8 years of a ray of light. (c) $1 - \beta = 0.0077$, so the speed falls short of $c$ by $0.0077c$, about \qty{2300}{km/s}.
:::

::: answer exr:twn-real-trip
(a) 0.4 light year in each part of changing speed; each cruise lasts 4 years. (b) 12 years. (c) 8.32 years. (d) 0.48 year of the 3.68 years.
:::

::: solution exr:twn-real-trip
(a) In a part of changing speed the speed rises or falls at a steady rate between zero and $0.8c$, so the mean speed is $0.4c$. In 1.00 year the ship goes 0.4 light year. The two parts of the outbound leg cover 0.8 light year, so the cruise covers 3.2 light years at $0.8c$ and lasts $3.2/0.8 = 4$ years. The inbound leg is the same. (b) Each leg takes $1 + 4 + 1 = 6$ years, so the trip takes 12 years at home. (c) By @ex:twn-probe a part of 1.00 year adds $0.8796 \times 1.00 = 0.8796$ year to the clock of the ship. A part that slows down adds the same, since it runs through the same speeds. The four parts add $4 \times 0.8796 = 3.518$ years. The two cruises last 8 years at home and add $8 \times 0.6 = 4.8$ years. The clock of the ship reads $3.518 + 4.8 = 8.318$ years. (d) The clocks differ by $12 - 8.318 = 3.682$ years. Each part of changing speed makes $1 - 0.8796 = 0.1204$ year of the difference, so the four make $4 \times 0.1204 = 0.482$ year. The cruises make the other $8 - 4.8 = 3.2$ years. Even with a year for each change of speed, most of the difference comes from the cruise.
:::

::: answer exr:twn-jump-speeds
At $0.6c$: 8.53 and 4.80 years, 13.33 in all. At $0.9c$: 1.69 and 7.20 years, 8.89 in all. At $0.99c$: 0.16 and 7.92 years, 8.08 in all.
:::

::: solution exr:twn-jump-speeds
(a) By @der:twn-jump the slow readings add up to $2D(1 - \beta^2)/\beta$. With $D = 4$ this is $8 \times 0.64/0.6 = 8.53$ years at $0.6c$, $8 \times 0.19/0.9 = 1.69$ years at $0.9c$ and $8 \times 0.0199/0.99 = 0.161$ year at $0.99c$. (b) By @eq:twn-jump the jump is $2\beta D$: $8 \times 0.6 = 4.8$, $8 \times 0.9 = 7.2$ and $8 \times 0.99 = 7.92$ years. (c) The sums are $8.53 + 4.8 = 13.33$, $1.69 + 7.2 = 8.89$ and $0.161 + 7.92 = 8.08$ years. They match $2D/\beta = 13.33$, 8.89 and 8.08 years. The faster the trip, the more of the time at home falls in the jump.
:::

::: answer exr:twn-inbound-frame
(a) The departure is $(0, 0)$, the turn $(x'', ct'') = (13.33, 13.67)$ and the meeting $(13.33, 16.67)$. (b) $+0.97561c$. (c) The clock at home reads 10 years, and the clock of the traveller 6 years.
:::

::: solution exr:twn-inbound-frame
(a) $S''$ moves at $-0.8c$, so by @eq:lrt-boost with $\beta = -0.8$ and $\gamma = 5/3$, $ct'' = \tfrac{5}{3}(ct + 0.8x)$ and $x'' = \tfrac{5}{3}(x + 0.8\,ct)$. The departure stays at $(0, 0)$. The turn $(x, ct) = (4, 5)$ goes to $ct'' = \tfrac{5}{3}(5 + 3.2) = 13.67$ and $x'' = \tfrac{5}{3}(4 + 4) = 13.33$. The meeting $(0, 10)$ goes to $ct'' = 16.67$ and $x'' = 13.33$. (b) By @eq:lrt-add, $(0.8 + 0.8)/(1 + 0.64) = 0.97561$, toward $+x''$. (c) The Earth moves at $+0.8c$ in $S''$ for 16.67 years, so the clock at home reads $16.67 \times 0.6 = 10.00$ years. The traveller moves at $0.97561c$, with $\gamma = 4.556$, for 13.67 years, which adds $13.67/4.556 = 3.000$ years. The traveller then rests at $x'' = 13.33$ from $ct'' = 13.67$ to 16.67 and adds 3 years more, 6 years in all. In this frame the outbound leg is the fast one.
:::

::: answer exr:twn-circle
(a) The speed is $v$ all the time, so the rate is $\sqrt{1 - v^2/c^2}$ all the time. (b) 10.47 and 8.38 years. (c) The traveller is never at rest in one inertial frame, so the rule "the other clock runs slow" holds only from moment to moment and the lines of simultaneity keep turning.
:::

::: hint exr:twn-circle
For (c), ask in which frame the traveller rests at each moment, and what happens to the traveller's line of simultaneity through the twin at home as the traveller goes round.
:::

::: solution exr:twn-circle
(a) A lap is $2\pi R$ long and takes $2\pi R/v$ at home. The speed $v$ is the same all the time, so @eq:twn-proper-time gives $\tau = (2\pi R/v)\sqrt{1 - v^2/c^2}$. The acceleration toward the centre does not enter, by the clock hypothesis. (b) With $R = 1$ light year and $v = 0.6c$, $2\pi/0.6 = 10.47$ years at home, and $10.47 \times 0.8 = 8.38$ years for the traveller. (c) At each moment the traveller is at rest in some inertial frame, and in that frame the clock at home runs slow. The step that fails is to join these moments as if they were one frame. The velocity of the traveller turns all the time, and so does the traveller's line of one time through the distant twin. As it turns, the reading at home that the traveller calls "now" shifts, as it jumped at the turn of @der:twn-jump. Over a lap the shifts add up to $2\pi R v/c^2$, which is 3.77 years in (b). With the slow readings, $8.38 \times 0.8 = 6.70$ years, they give the 10.47 years at home. The twin at home stays in one inertial frame, and its account holds for the whole lap.
:::
