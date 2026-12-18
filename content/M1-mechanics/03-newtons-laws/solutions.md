---
title: Solutions
---

## Are you ready?

::: answer chk:ready-newtons-laws
1. Two forces: the weight $\mathbf{F}_g$ down, from the Earth, and the normal force $\mathbf{F}_N$ up, from the table. They are equal in size, because the book does not accelerate.
2. $\sqrt{3^2 + 4^2}$ N = 5 N, at 53° to the 3 N force.
3. $v = \mathrm{d}x/\mathrm{d}t = 4t - 1$, so $v = 3$ m/s at $t = 1$ s. $a = \mathrm{d}v/\mathrm{d}t = 4$ m/s² at all times.
4. Separate the variables: $\mathrm{d}v/v = -\mathrm{d}t/\tau$, so $\ln(v/v_0) = -t/\tau$ and $v = v_0 e^{-t/\tau}$.
:::

## Checks

::: answer chk:first-law
1. Yes. The velocity changes, so the net force is not zero. The ice and the air exert it, against the motion: its size is $m \times 0.2$ m/s².
2. No. The ball has no new horizontal force on it, but it speeds up relative to the bus. In the frame of the ground the ball keeps its velocity and the bus slows down under it.
3. The train moves at a constant velocity relative to the ground, so it measures the same accelerations as the ground (Chapter 2). It is inertial to the same 3 parts in 1000 of $g$.
:::

::: answer chk:force-and-mass
1. $2.5 \times 3.0$ cm = 7.5 cm.
2. $m = 2.0\ \text{kg} \times 0.90/0.30 = 6.0$ kg.
3. 5.0 N at 60° to the $x$ axis. The two forces and their sum form an equilateral triangle.
:::

::: answer chk:second-law
1. $a = 12/4.0 = 3.0$ m/s². The force is $4.0 \times 0.50 = 2.0$ N.
2. The acceleration is $\mathbf{g}$, 9.81 m/s² down, and the net force is the weight $m\mathbf{g}$. The velocity is zero for an instant, but the acceleration is not.
3. At a constant speed $a_y = 0$, so $F_N = mg$ and the scale reads 60 kg.
:::

::: answer chk:third-law
1. The two forces have the same size, by the third law. The small car has the smaller mass, so it has the larger acceleration.
2. The push of the book on the table. It has the same size as the normal force and points down, and it acts on the table.
3. With 1.5 N, up, on the Earth.
:::

::: answer chk:free-body-diagrams
1. Only the weight $m\mathbf{g}$, down. No force acts along the velocity: the ball keeps its horizontal velocity because no force changes it.
2. 2.0 N, toward the hand. It is the pair of the push of block 1 on block 2.
3. $a = (1.0/5.0) \times 9.81$ m/s² = 1.96 m/s², and $T = (2 \times 2.0 \times 3.0/5.0) \times 9.81$ N = 23.5 N.
:::

::: answer chk:equations-of-motion
1. $a = 3.0$ m/s², so $v = 9.0$ m/s and $x = \tfrac{1}{2} \times 3.0 \times 3.0^2$ m = 13.5 m.
2. $1 - e^{-1} = 0.632$, or 63 percent of $v_\text{max}$.
3. $x = 1.0 + 2.0 \times 0.2 = 1.4$ m and $v = 2.0 - 3.0 \times 0.2 = 1.4$ m/s.
:::

## Problems

::: answer exr:frames-inertial
(a) 0.5 m/s², or 5 percent of $g$: not inertial to 1 percent. (b) 5 m/s², half of $g$: not inertial. (c) Zero relative to the ground: inertial to the precision of the ground, about 0.35 percent of $g$.
:::

::: solution exr:frames-inertial
(a) $a = \Delta v/\Delta t = 30/60 = 0.50$ m/s², which is $0.50/9.81 = 5.1$ percent of $g$. (b) The car moves on a circle, so $a = v^2/r = 100/20 = 5.0$ m/s² toward the centre (Chapter 2), which is 51 percent of $g$. (c) A constant velocity relative to the ground gives zero acceleration relative to the ground. The frame of the aircraft is as inertial as the ground, to about 0.35 percent of $g$ (@est:ground-frame-error).
:::

::: answer exr:air-track-limit
(a) 0.0021 m/s². (b) About 0.85 mN. (c) Run for longer: the uncertainty of the slope falls as the run time to the power $-3/2$ at a fixed frame rate.
:::

::: hint exr:air-track-limit
For a straight-line fit with equal uncertainties $u$, the uncertainty of the slope is $u/\sqrt{\sum_i (t_i - \bar t)^2}$ (volume F2). Here $\sum_i (t_i - \bar t)^2 = 11.2$ s². For (b), a slope of two standard uncertainties times the mass gives the force. For (c), see how the sum grows with the number of points and with their spread in time.
:::

::: answer exr:mass-comparison
(a) 2.0 kg. (b) 0.24 m/s².
:::

::: solution exr:mass-comparison
(a) By @eq:mass-ratio, $m = 0.50\ \text{kg} \times 1.2/0.30 = 2.0$ kg. (b) Masses add, so the pair has 2.5 kg. The same force gives the standard body 1.2 m/s², so it gives the pair $1.2 \times 0.50/2.5 = 0.24$ m/s².
:::

::: answer exr:two-forces-angle
12.2 N at 34.7° to $x$; $a = 6.1$ m/s² in the same direction.
:::

::: solution exr:two-forces-angle
Components: $F_{\text{net},x} = 6.0 + 8.0\cos 60^\circ = 10.0$ N and $F_{\text{net},y} = 8.0\sin 60^\circ = 6.93$ N. The size is $\sqrt{10.0^2 + 6.93^2}$ N = 12.2 N, at $\arctan(6.93/10.0) = 34.7^\circ$ to $x$. The weight and the normal force of the table cancel, so $a = 12.2/2.0 = 6.1$ m/s² along the net force.
:::

::: answer exr:kibble-power
(a) $UI = mgv = 0.0196$ W. (b) About 20 mA. (c) To about 1 part in $10^8$ as well, since $m$ is in proportion to $1/v$.
:::

::: solution exr:kibble-power
(a) $UI = mgv = 1\ \text{kg} \times 9.81\ \text{m/s}^2 \times 0.002\ \text{m/s} = 0.0196$ W. (b) $I = 0.0196/1 = 0.0196$ A, about 20 mA. (c) From $m = UI/(gv)$, a relative error in $v$ gives the same relative error in $m$. So $v$, and $g$ too, must be known to about 1 part in $10^8$. The balance measures $v$ with a laser interferometer and $g$ with an absolute gravimeter.
:::

::: answer exr:stop-car
6.25 m/s², 4.0 s, 9.4 kN.
:::

::: solution exr:stop-car
From $v^2 = v_0^2 + 2a_x\Delta x$ with $v = 0$: $a_x = -25^2/(2 \times 50) = -6.25$ m/s². The time is $t = 25/6.25 = 4.0$ s. The free-body diagram is that of @fig:car-braking-fbd: the friction is the net force, $f = 1500 \times 6.25 = 9375$ N, or 9.4 kN.
:::

::: answer exr:block-pulled-angle
(a) 3.5 m/s². (b) 39 N. (c) 98 N.
:::

::: solution exr:block-pulled-angle
The forces on the block are the weight $mg = 49.1$ N down, the normal force $F_N$ up and the pull of the rope, with components $20\cos 30^\circ = 17.3$ N along $x$ and $20\sin 30^\circ = 10.0$ N up. (a) $a_x = 17.3/5.0 = 3.46$ m/s². (b) The block stays on the floor, so $a_y = 0$ and $F_N = 49.1 - 10.0 = 39.1$ N. (c) The block leaves the floor when $F_N = 0$, that is when $F\sin 30^\circ = mg$, or $F = 49.1/0.5 = 98.1$ N.
:::

::: answer exr:lift-scale-rope
(a) 1.19 m/s² up. (b) 660 N, a reading of 67.3 kg. (c) 4.91 kN.
:::

::: solution exr:lift-scale-rope
(a) The car and the person, 500 kg, have two forces on them: the cable, 5500 N up, and the weight, $500 \times 9.81 = 4905$ N down. So $a_y = (5500 - 4905)/500 = 1.19$ m/s². (b) On the person act the weight, 589 N down, and the normal force of the scale up. Then $F_N = 60 \times (9.81 + 1.19) = 660$ N, and the scale reads $660/9.81 = 67.3$ kg. (c) The scale reads 60 kg when $a_y = 0$, so when the tension equals the total weight, 4905 N.
:::

::: answer exr:jump-force
About twice the weight: for 70 kg, a crouch of 0.4 m and a jump of 0.4 m, about 1.4 kN.
:::

::: solution exr:jump-force
Assume a mass of 70 kg, a crouch of 0.40 m, and a rise of the centre of mass of 0.40 m after the feet leave the floor. At take-off the speed is $v = \sqrt{2gh} = \sqrt{2 \times 9.81 \times 0.40} = 2.8$ m/s. During the push the centre of mass speeds up from 0 to 2.8 m/s over 0.40 m, so its mean acceleration is $v^2/(2d) = 9.8$ m/s² up. The second law for the body, with the weight down and the floor force up, gives $F = m(g + a) = 70 \times 19.6 = 1.4$ kN, twice the weight. A shallow crouch gives a larger force for the same jump.
:::

::: answer exr:book-pairs
(a) 16.8 N. (b) Three pairs: the book pulls the Earth up with 11.8 N, the book pushes the hand up with 5.0 N, and the book pushes the table down with 16.8 N.
:::

::: solution exr:book-pairs
(a) Three bodies act on the book: the Earth (the weight, $1.2 \times 9.81 = 11.8$ N down), the hand (5.0 N down) and the table (the normal force $F_N$ up). The book does not accelerate, so $F_N = 11.8 + 5.0 = 16.8$ N. (b) The pair of each force acts on the body that exerts it. The weight pairs with the pull of the book on the Earth, 11.8 N up. The push of the hand pairs with the push of the book on the hand, 5.0 N up. The normal force pairs with the push of the book on the table, 16.8 N down.
:::

::: answer exr:three-blocks
(a) 2.0 m/s²; the string between the 1.0 kg and the 2.0 kg blocks has 2.0 N, and the string between the 2.0 kg and the 3.0 kg blocks has 6.0 N. (b) 10 N and 6.0 N.
:::

::: solution exr:three-blocks
(a) The whole system has 6.0 kg and one horizontal external force, so $a = 12/6.0 = 2.0$ m/s². The free-body diagram of the 1.0 kg block has one horizontal force, the first string, so $T_1 = 1.0 \times 2.0 = 2.0$ N. The second string pulls the 1.0 kg and the 2.0 kg blocks, so $T_2 = 3.0 \times 2.0 = 6.0$ N. Check with the 3.0 kg block: $12 - 6.0 = 3.0 \times 2.0$. (b) The acceleration is the same. Now the first string pulls the 2.0 kg and the 3.0 kg blocks: $T_1 = 5.0 \times 2.0 = 10$ N. The second string pulls the 3.0 kg block: $T_2 = 6.0$ N. A string near the hand pulls more mass, so it has more tension.
:::

::: answer exr:atwood-rider
(a) 0.467 m/s² and 10.28 N. (b) 0.934 N. (c) 0.61 m/s; after the ring, the masses move at a constant speed.
:::

::: solution exr:atwood-rider
(a) By @eq:atwood-a with $m_1 = 1.0$ kg and $m_2 = 1.10$ kg, $a = (0.10/2.10) \times 9.81 = 0.467$ m/s². The left mass gives $T = m_1(g + a) = 1.0 \times 10.28 = 10.28$ N. (b) The rider has its weight 0.981 N down and the push $N$ of the mass up, and it goes down with $a$: $0.981 - N = 0.10 \times 0.467$, so $N = 0.934$ N. (c) $v = \sqrt{2ad} = \sqrt{2 \times 0.467 \times 0.40} = 0.61$ m/s. Then the two masses are equal, the net force on each is zero, and they move on at 0.61 m/s by the first law. Atwood used this to test the first law and to measure the speed.
:::

::: answer exr:atwood-table
$a = m_2g/(m_1 + m_2)$ and $T = m_1m_2g/(m_1 + m_2)$; for (d), 1.96 m/s² and 3.92 N.
:::

::: solution exr:atwood-table
(a) On $m_1$: the weight and the normal force cancel, and the tension $T$ pulls it toward the pulley. On $m_2$: $T$ up and $m_2g$ down. The string does not stretch, so the two accelerations have the same size $a$: $m_1$ toward the edge and $m_2$ down. (b) $T = m_1a$ and $m_2g - T = m_2a$. Add them: $m_2 g = (m_1 + m_2)a$. Then $T = m_1a$. (c) For $m_1 = 0$, $a = g$ and $T = 0$: $m_2$ falls freely. For $m_2 = 0$, $a = 0$: nothing pulls. For $m_1 \gg m_2$, $a \approx (m_2/m_1)g$ is small and $T \approx m_2g$: the hanging mass hardly moves and the string holds its weight. (d) $a = 0.50 \times 9.81/2.50 = 1.96$ m/s² and $T = 2.0 \times 1.96 = 3.92$ N.
:::

::: answer exr:chain-table
$y = y_0\cosh(t\sqrt{g/L})$; the chain leaves after 0.73 s at 3.1 m/s.
:::

::: hint exr:chain-table
Treat the whole chain as one body of mass $m$. All its links move with the same speed. The part on the table has its weight balanced by the table. The tension at the edge is an internal force. So the net force along the chain is the weight of the hanging part, $(y/L)mg$. Try $y = A\cosh(\omega t) + B\sinh(\omega t)$.
:::

::: solution exr:chain-table
(a) The second law along the chain gives $m\ddot{y} = (y/L)mg$. (b) With $\omega = \sqrt{g/L} = 3.13$ s⁻¹, the solution with $y(0) = y_0 = 0.20$ m and $\dot{y}(0) = 0$ is $y = y_0\cosh\omega t$. (c) The chain leaves when $y = L$: $t = \text{arcosh}(L/y_0)/\omega = \text{arcosh}(5)/3.13$ s = 0.73 s. Then $\dot{y} = y_0\omega\sinh\omega t = \omega\sqrt{L^2 - y_0^2} = 3.13 \times 0.98$ m/s = 3.1 m/s.
:::

::: answer exr:quadratic-drag
$v = v_0/(1 + t/T)$ and $x = (m/b)\ln(1 + t/T)$ with $T = m/(bv_0) = 40$ s; the speed halves after 40 s and 277 m; the cyclist never stops, and the distance has no limit.
:::

::: hint exr:quadratic-drag
Separate the variables: $\mathrm{d}v/v^2 = -(b/m)\,\mathrm{d}t$. Write the time constant $T = m/(bv_0)$. Integrate $v(t)$ once more for $x(t)$.
:::

::: solution exr:quadratic-drag
(a) Integration gives $1/v - 1/v_0 = bt/m$, so $v = v_0/(1 + t/T)$. Then $x = \int_0^t v\,\mathrm{d}t' = v_0T\ln(1 + t/T) = (m/b)\ln(1 + t/T)$. (b) $T = 80/(0.20 \times 10)$ s = 40 s. At $t = T$, $v = 5.0$ m/s and $x = 400\ln 2$ m = 277 m. (c) $v$ is never zero, and $x$ grows without limit, but only as a logarithm. In a real coast the rolling friction of the tyres, which does not fall with the speed, stops the bicycle.
:::

::: answer exr:euler-midpoint
(a) 6.51 m/s against 6.32 m/s. (b) Euler needs $h = 0.00625$ s, and the midpoint method $h = 0.1$ s. (c) Euler 320 times, the midpoint method 40 times.
:::

::: solution exr:euler-midpoint
(a) Each Euler step multiplies $10 - v$ by $0.9$, so $v_{10} = 10(1 - 0.9^{10}) = 6.51$ m/s. The exact value is $10(1 - e^{-1}) = 6.32$ m/s, so Euler is 3 percent high. (b) The Euler errors at 2.0 s are 0.138, 0.068, 0.034, 0.017 and 0.0085 m/s for $h$ = 0.1, 0.05, 0.025, 0.0125 and 0.00625 s. The midpoint error is 0.0049 m/s at $h = 0.1$ s, and 0.021 m/s at 0.2 s. (c) Euler makes 320 steps with one force each. The midpoint method makes 20 steps with two forces each. For a smaller error the gap grows, because the Euler error falls as $h$ and the midpoint error as $h^2$.
:::

::: answer exr:bolt-splits
(a) 10.0 m/s and 11.1 m/s. (b) 1.17 m/s², so 1.17 N/kg. (c) The model gives 1.1 N/kg, about 6 percent less. (d) About 0.6 m/s², half the value.
:::

::: solution exr:bolt-splits
(a) The two intervals take $2.88 - 1.88 = 1.00$ s and $3.78 - 2.88 = 0.90$ s. The mean speeds are $10\ \text{m}/1.00\ \text{s} = 10.0$ m/s and $10\ \text{m}/0.90\ \text{s} = 11.1$ m/s.

(b) From the start of the motion, the middle times are $(1.88 + 2.88)/2 - 0.146 = 2.234$ s and $(2.88 + 3.78)/2 - 0.146 = 3.184$ s, 0.95 s apart. The mean acceleration is $(11.11 - 10.00)\ \text{m/s} / 0.95\ \text{s} = 1.17$ m/s². By the second law the net force per kilogram is 1.17 N/kg.

(c) Halfway between the middle times, at $t = 2.71$ s, the model gives $(12.21/1.24)\ \text{m/s}^2 \times e^{-2.71/1.24} = 1.1$ N/kg. The value of (b) is about 6 percent more.

(d) The result of (b) is $a = [10/(t_{30} - t_{20}) - 10/(t_{20} - t_{10})] / [(t_{30} - t_{10})/2]$, with the distances in metres. A change of 0.02 s in $t_{10}$, $t_{20}$ or $t_{30}$ changes $a$ by 0.20, 0.47 or 0.27 m/s². The three errors are independent, so they add in quadrature to 0.58 m/s². Thus $a = 1.2 \pm 0.6$ m/s², and the uncertainty is half the value. An acceleration from split times is a difference of differences, and this makes small errors of the times large. The fit of @ex:sprinter uses all ten times at once, and gives the force at the start to 1.4 percent.
:::

::: answer exr:tow-rope
The pull is about 3.5 kN, so the rope holds if the start is smooth. A jerk on a slack rope can give a force several times larger than 5 kN.
:::

::: solution exr:tow-rope
The free-body diagram of the car has the weight, the normal force of the road, the rolling friction (down the road) and the pull of the rope (up the road). Take $x$ up the road. The acceleration is $1.4/3 = 0.47$ m/s². Along $x$: $T - mg\sin 10^\circ - 0.015\,mg\cos 10^\circ = ma$. The three terms are 2.56 kN, 0.22 kN and 0.70 kN, so $T = 3.5$ kN, about 70 percent of the rating. The driver must start with the rope already tight. If the rope is slack and the tow car moves at 1 m/s when it goes tight, the rope must give the car this speed in the few centimetres that it stretches. For 5 cm the mean acceleration is $v^2/(2d) = 10$ m/s², which needs about 15 kN.
:::

::: answer exr:cart-lab-predict
(a) $3.18 \pm 0.06$ m/s². (b) The uncertainty of $M$: 0.055 m/s², against 0.025 m/s² from $f$. (c) 2.65 N, less than the weight of 3.92 N.
:::

::: solution exr:cart-lab-predict
(a) By @eq:lab-cart, $a = (m_h g - f)/M = (0.400 \times 9.81 - 0.09)\ \text{N} / 1.207\ \text{kg} = 3.834\ \text{N} / 1.207\ \text{kg} = 3.18$ m/s².

(b) The uncertainty of $M$ is 1.7 percent of $M$, and it gives $3.18 \times 0.017 = 0.055$ m/s². The uncertainty of $f$ gives $0.03\ \text{N} / 1.207\ \text{kg} = 0.025$ m/s². Added in quadrature, the two give 0.06 m/s², and most of it comes from $M$. The two results of the fit are not independent: a fit with a steeper line also has a lower intercept. With this correlation the fit gives 0.035 m/s². The prediction is also outside the range of the data, which ends at 0.300 kg, so it tests the straight line.

(c) The second law for the bag, with the axis down, is $m_h g - T = m_h a$. So $T = m_h (g - a) = 0.400\ \text{kg} \times (9.81 - 3.18)\ \text{m/s}^2 = 2.65$ N. The weight of the bag is 3.92 N. The tension is smaller, because the bag accelerates down: if $T$ were equal to its weight, the net force on the bag would be zero.
:::
