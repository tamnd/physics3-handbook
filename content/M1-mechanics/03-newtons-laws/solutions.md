---
title: Solutions
---

## Are you ready?

::: answer chk:ready-newtons-laws
1. Two forces: the weight $\mathbf{F}_g$ down, from the Earth, and the normal force $\mathbf{F}_N$ up, from the table. They are equal in size, because the book does not accelerate.
2. $\sqrt{3^2 + 4^2}\ \mathrm{N} = \qty{5}{N}$, at \qty{53}{\degree} to the \qty{3}{N} force.
3. $v = \mathrm{d}x/\mathrm{d}t = 4t - 1$, so $v = \qty{3}{m/s}$ at $t = \qty{1}{s}$. $a = \mathrm{d}v/\mathrm{d}t = \qty{4}{m/s^2}$ at all times.
4. Separate the variables: $\mathrm{d}v/v = -\mathrm{d}t/\tau$, so $\ln(v/v_0) = -t/\tau$ and $v = v_0 e^{-t/\tau}$.
:::

## Checks

::: answer chk:first-law
1. Yes. The velocity changes, so the net force is not zero. The ice and the air exert it, against the motion: its size is $m \times 0.2$ m/s².
2. No. The ball has no new horizontal force on it, but it speeds up relative to the bus. In the frame of the ground the ball keeps its velocity and the bus slows down under it.
3. The train moves at a constant velocity relative to the ground, so it measures the same accelerations as the ground (Chapter 2). It is inertial to the same 3 parts in 1000 of $g$.
:::

::: answer chk:force-and-mass
1. $2.5 \times 3.0$ cm = \qty{7.5}{cm}.
2. $m = \qty{2.0}{kg} \times 0.90/0.30 = \qty{6.0}{kg}$.
3. \qty{5.0}{N} at \qty{60}{\degree} to the $x$ axis. The two forces and their sum form an equilateral triangle.
:::

::: answer chk:second-law
1. $a = 12/4.0 = \qty{3.0}{m/s^2}$. The force is $4.0 \times 0.50 = \qty{2.0}{N}$.
2. The acceleration is $\mathbf{g}$, \const[3]{g_n} down, and the net force is the weight $m\mathbf{g}$. The velocity is zero for an instant, but the acceleration is not.
3. At a constant speed $a_y = 0$, so $F_N = mg$ and the scale reads \qty{60}{kg}.
:::

::: answer chk:third-law
1. The two forces have the same size, by the third law. The small car has the smaller mass, so it has the larger acceleration.
2. The push of the book on the table. It has the same size as the normal force and points down, and it acts on the table.
3. With \qty{1.5}{N}, up, on the Earth.
:::

::: answer chk:free-body-diagrams
1. Only the weight $m\mathbf{g}$, down. No force acts along the velocity: the ball keeps its horizontal velocity because no force changes it.
2. \qty{2.0}{N}, toward the hand. It is the pair of the push of block 1 on block 2.
3. $a = (1.0/5.0) \times \const[3]{g_n} = \qty{1.96}{m/s^2}$, and $F_T = (2 \times \qty{2.0}{kg} \times \qty{3.0}{kg}/\qty{5.0}{kg}) \times \const[3]{g_n} = \qty{23.5}{N}$.
:::

::: answer chk:equations-of-motion
1. $a = \qty{3.0}{m/s^2}$, so $v = \qty{9.0}{m/s}$ and $x = \tfrac{1}{2} \times 3.0 \times 3.0^2\ \mathrm{m} = \qty{13.5}{m}$.
2. $1 - e^{-1} = 0.632$, or 63 percent of $v_\text{max}$.
3. $x = 1.0 + 2.0 \times 0.2 = \qty{1.4}{m}$ and $v = 2.0 - 3.0 \times 0.2 = \qty{1.4}{m/s}$.
:::

## Problems

::: answer exr:frames-inertial
(a) \qty{0.5}{m/s^2}, or 5 percent of $g$: not inertial to 1 percent. (b) \qty{5}{m/s^2}, half of $g$: not inertial. (c) Zero relative to the ground: inertial to the precision of the ground, about 0.35 percent of $g$.
:::

::: solution exr:frames-inertial
(a) $a = \Delta v/\Delta t = 30/60 = \qty{0.50}{m/s^2}$, which is $\qty{0.50}{m/s^2}/g = 0.051$, or 5.1 percent of $g$. (b) The car moves on a circle, so $a = v^2/r = 100/20 = \qty{5.0}{m/s^2}$ toward the centre (Chapter 2), which is 51 percent of $g$. (c) A constant velocity relative to the ground gives zero acceleration relative to the ground. The frame of the aircraft is as inertial as the ground, to about 0.35 percent of $g$ (@est:ground-frame-error).
:::

::: answer exr:air-track-limit
(a) \qty{0.0021}{m/s^2}. (b) About 0.85 mN. (c) Run for longer: the uncertainty of the slope falls as the run time to the power $-3/2$ at a fixed frame rate.
:::

::: hint exr:air-track-limit
For a straight-line fit with equal uncertainties $u$, the uncertainty of the slope is $u/\sqrt{\sum_i (t_i - \bar t)^2}$ (volume F2). Here $\sum_i (t_i - \bar t)^2 = \qty{11.2}{s^2}$. For (b), a slope of two standard uncertainties times the mass gives the force. For (c), see how the sum grows with the number of points and with their spread in time.
:::

::: answer exr:mass-comparison
(a) \qty{2.0}{kg}. (b) \qty{0.24}{m/s^2}.
:::

::: solution exr:mass-comparison
(a) By @eq:mass-ratio, $m = \qty{0.50}{kg} \times 1.2/0.30 = \qty{2.0}{kg}$. (b) Masses add, so the pair has \qty{2.5}{kg}. The same force gives the standard body \qty{1.2}{m/s^2}, so it gives the pair $1.2 \times 0.50/2.5 = \qty{0.24}{m/s^2}$.
:::

::: answer exr:two-forces-angle
\qty{12.2}{N} at \qty{34.7}{\degree} to $x$; $a = \qty{6.1}{m/s^2}$ in the same direction.
:::

::: solution exr:two-forces-angle
Components: $F_{\text{net},x} = 6.0 + 8.0\cos 60^\circ = \qty{10.0}{N}$ and $F_{\text{net},y} = 8.0\sin 60^\circ = \qty{6.93}{N}$. The size is $\sqrt{10.0^2 + 6.93^2}\ \mathrm{N} = \qty{12.2}{N}$, at $\arctan(6.93/10.0) = 34.7^\circ$ to $x$. The weight and the normal force of the table cancel, so $a = 12.2/2.0 = \qty{6.1}{m/s^2}$ along the net force.
:::

::: answer exr:kibble-power
(a) $UI = mgv = \qty{0.0196}{W}$. (b) About 20 mA. (c) To about 1 part in $10^8$ as well, since $m$ is in proportion to $1/v$.
:::

::: solution exr:kibble-power
(a) $UI = mgv = \qty{1}{kg} \times \const[3]{g_n} \times \qty{0.002}{m/s} = \qty{0.0196}{W}$. (b) $I = 0.0196/1 = 0.0196$ A, about 20 mA. (c) From $m = UI/(gv)$, a relative error in $v$ gives the same relative error in $m$. So $v$, and $g$ too, must be known to about 1 part in $10^8$. The balance measures $v$ with a laser interferometer and $g$ with an absolute gravimeter.
:::

::: answer exr:stop-car
\qty{6.25}{m/s^2}, \qty{4.0}{s}, \qty{9.4}{kN}.
:::

::: solution exr:stop-car
From $v^2 = v_0^2 + 2a_x\Delta x$ with $v = 0$: $a_x = -25^2/(2 \times 50) = \qty{-6.25}{m/s^2}$. The time is $t = 25/6.25 = \qty{4.0}{s}$. The free-body diagram is that of @fig:car-braking-fbd: the friction is the net force, $F_f = 1500 \times 6.25 = \qty{9375}{N}$, or \qty{9.4}{kN}.
:::

::: answer exr:block-pulled-angle
(a) \qty{3.5}{m/s^2}. (b) \qty{39}{N}. (c) \qty{98}{N}.
:::

::: solution exr:block-pulled-angle
The forces on the block are the weight $mg = \qty{49.1}{N}$ down, the normal force $F_N$ up and the pull of the rope, with components $20\cos 30^\circ = \qty{17.3}{N}$ along $x$ and $20\sin 30^\circ = \qty{10.0}{N}$ up. (a) $a_x = 17.3/5.0 = \qty{3.46}{m/s^2}$. (b) The block stays on the floor, so $a_y = 0$ and $F_N = 49.1 - 10.0 = \qty{39.1}{N}$. (c) The block leaves the floor when $F_N = 0$, that is when $F\sin 30^\circ = mg$, or $F = 49.1/0.5 = \qty{98.1}{N}$.
:::

::: answer exr:lift-scale-rope
(a) \qty{1.19}{m/s^2} up. (b) \qty{660}{N}, a reading of \qty{67.3}{kg}. (c) \qty{4.91}{kN}.
:::

::: solution exr:lift-scale-rope
(a) The car and the person, \qty{500}{kg}, have two forces on them: the cable, \qty{5500}{N} up, and the weight, $\qty{500}{kg} \times \const[3]{g_n} = \qty{4905}{N}$ down. So $a_y = (5500 - 4905)/500 = \qty{1.19}{m/s^2}$. (b) On the person act the weight, \qty{589}{N} down, and the normal force of the scale up. Then $F_N = \qty{60}{kg} \times (\const[3]{g_n} + \qty{1.19}{m/s^2}) = \qty{660}{N}$, and the scale reads $\qty{660}{N}/\const[3]{g_n} = \qty{67.3}{kg}$. (c) The scale reads \qty{60}{kg} when $a_y = 0$, so when the tension equals the total weight, \qty{4905}{N}.
:::

::: answer exr:jump-force
About twice the weight: for \qty{70}{kg}, a crouch of \qty{0.4}{m} and a jump of \qty{0.4}{m}, about \qty{1.4}{kN}.
:::

::: solution exr:jump-force
Assume a mass of \qty{70}{kg}, a crouch of \qty{0.40}{m}, and a rise of the centre of mass of \qty{0.40}{m} after the feet leave the floor. At take-off the speed is $v = \sqrt{2gh} = \sqrt{2 \times \const[3]{g_n} \times \qty{0.40}{m}} = \qty{2.8}{m/s}$. During the push the centre of mass speeds up from 0 to \qty{2.8}{m/s} over \qty{0.40}{m}, so its mean acceleration is $v^2/(2d) = \qty{9.8}{m/s^2}$ up. The second law for the body, with the weight down and the floor force up, gives $F = m(g + a) = 70 \times 19.6 = \qty{1.4}{kN}$, twice the weight. A shallow crouch gives a larger force for the same jump.
:::

::: answer exr:book-pairs
(a) \qty{16.8}{N}. (b) Three pairs: the book pulls the Earth up with \qty{11.8}{N}, the book pushes the hand up with \qty{5.0}{N}, and the book pushes the table down with \qty{16.8}{N}.
:::

::: solution exr:book-pairs
(a) Three bodies act on the book: the Earth (the weight, $\qty{1.2}{kg} \times \const[3]{g_n} = \qty{11.8}{N}$ down), the hand (\qty{5.0}{N} down) and the table (the normal force $F_N$ up). The book does not accelerate, so $F_N = 11.8 + 5.0 = \qty{16.8}{N}$. (b) The pair of each force acts on the body that exerts it. The weight pairs with the pull of the book on the Earth, \qty{11.8}{N} up. The push of the hand pairs with the push of the book on the hand, \qty{5.0}{N} up. The normal force pairs with the push of the book on the table, \qty{16.8}{N} down.
:::

::: answer exr:three-blocks
(a) \qty{2.0}{m/s^2}; the string between the \qty{1.0}{kg} and the \qty{2.0}{kg} blocks has \qty{2.0}{N}, and the string between the \qty{2.0}{kg} and the \qty{3.0}{kg} blocks has \qty{6.0}{N}. (b) \qty{10}{N} and \qty{6.0}{N}.
:::

::: solution exr:three-blocks
(a) The whole system has \qty{6.0}{kg} and one horizontal external force, so $a = 12/6.0 = \qty{2.0}{m/s^2}$. The free-body diagram of the \qty{1.0}{kg} block has one horizontal force, the first string, so $F_{T1} = 1.0 \times 2.0 = \qty{2.0}{N}$. The second string pulls the \qty{1.0}{kg} and the \qty{2.0}{kg} blocks, so $F_{T2} = 3.0 \times 2.0 = \qty{6.0}{N}$. Check with the \qty{3.0}{kg} block: $12 - 6.0 = 3.0 \times 2.0$. (b) The acceleration is the same. Now the first string pulls the \qty{2.0}{kg} and the \qty{3.0}{kg} blocks: $F_{T1} = 5.0 \times 2.0 = \qty{10}{N}$. The second string pulls the \qty{3.0}{kg} block: $F_{T2} = \qty{6.0}{N}$. A string near the hand pulls more mass, so it has more tension.
:::

::: answer exr:atwood-rider
(a) \qty{0.467}{m/s^2} and \qty{10.28}{N}. (b) \qty{0.934}{N}. (c) \qty{0.61}{m/s}; after the ring, the masses move at a constant speed.
:::

::: solution exr:atwood-rider
(a) By @eq:atwood-a with $m_1 = \qty{1.0}{kg}$ and $m_2 = \qty{1.10}{kg}$, $a = (0.10/2.10) \times \const[3]{g_n} = \qty{0.467}{m/s^2}$. The left mass gives $F_T = m_1(g + a) = 1.0 \times 10.28 = \qty{10.28}{N}$. (b) The rider has its weight \qty{0.981}{N} down and the push $N$ of the mass up, and it goes down with $a$: $0.981 - N = 0.10 \times 0.467$, so $N = \qty{0.934}{N}$. (c) $v = \sqrt{2ad} = \sqrt{2 \times 0.467 \times 0.40} = \qty{0.61}{m/s}$. Then the two masses are equal, the net force on each is zero, and they move on at \qty{0.61}{m/s} by the first law. Atwood used this to test the first law and to measure the speed.
:::

::: answer exr:atwood-table
$a = m_2g/(m_1 + m_2)$ and $F_T = m_1m_2g/(m_1 + m_2)$; for (d), \qty{1.96}{m/s^2} and \qty{3.92}{N}.
:::

::: solution exr:atwood-table
(a) On $m_1$: the weight and the normal force cancel, and the tension $F_T$ pulls it toward the pulley. On $m_2$: $F_T$ up and $m_2g$ down. The string does not stretch, so the two accelerations have the same size $a$: $m_1$ toward the edge and $m_2$ down. (b) $F_T = m_1a$ and $m_2g - F_T = m_2a$. Add them: $m_2 g = (m_1 + m_2)a$. Then $F_T = m_1a$. (c) For $m_1 = 0$, $a = g$ and $F_T = 0$: $m_2$ falls freely. For $m_2 = 0$, $a = 0$: nothing pulls. For $m_1 \gg m_2$, $a \approx (m_2/m_1)g$ is small and $F_T \approx m_2g$: the hanging mass hardly moves and the string holds its weight. (d) $a = 0.50 \times \const[3]{g_n}/2.50 = \qty{1.96}{m/s^2}$ and $F_T = 2.0 \times 1.96 = \qty{3.92}{N}$.
:::

::: answer exr:chain-table
$y = y_0\cosh(t\sqrt{g/L})$; the chain leaves after \qty{0.73}{s} at \qty{3.1}{m/s}.
:::

::: hint exr:chain-table
Treat the whole chain as one body of mass $m$. All its links move with the same speed. The part on the table has its weight balanced by the table. The tension at the edge is an internal force. So the net force along the chain is the weight of the hanging part, $(y/L)mg$. Try $y = A\cosh(\omega t) + B\sinh(\omega t)$.
:::

::: solution exr:chain-table
(a) The second law along the chain gives $m\ddot{y} = (y/L)mg$. (b) With $\omega = \sqrt{g/L} = \qty{3.13}{s^-1}$, the solution with $y(0) = y_0 = \qty{0.20}{m}$ and $\dot{y}(0) = 0$ is $y = y_0\cosh\omega t$. (c) The chain leaves when $y = L$: $t = \text{arcosh}(L/y_0)/\omega = \text{arcosh}(5)/3.13\ \mathrm{s} = \qty{0.73}{s}$. Then $\dot{y} = y_0\omega\sinh\omega t = \omega\sqrt{L^2 - y_0^2} = 3.13 \times 0.98\ \mathrm{m/s} = \qty{3.1}{m/s}$.
:::

::: answer exr:quadratic-drag
$v = v_0/(1 + t/T)$ and $x = (m/b)\ln(1 + t/T)$ with $T = m/(bv_0) = \qty{40}{s}$; the speed halves after \qty{40}{s} and \qty{277}{m}; the cyclist never stops, and the distance has no limit.
:::

::: hint exr:quadratic-drag
Separate the variables: $\mathrm{d}v/v^2 = -(b/m)\,\mathrm{d}t$. Write the time constant $T = m/(bv_0)$. Integrate $v(t)$ once more for $x(t)$.
:::

::: solution exr:quadratic-drag
(a) Integration gives $1/v - 1/v_0 = bt/m$, so $v = v_0/(1 + t/T)$. Then $x = \int_0^t v\,\mathrm{d}t' = v_0T\ln(1 + t/T) = (m/b)\ln(1 + t/T)$. (b) $T = 80/(0.20 \times 10)\ \mathrm{s} = \qty{40}{s}$. At $t = T$, $v = \qty{5.0}{m/s}$ and $x = 400\ln 2\ \mathrm{m} = \qty{277}{m}$. (c) $v$ is never zero, and $x$ grows without limit, but only as a logarithm. In a real coast the rolling friction of the tyres, which does not fall with the speed, stops the bicycle.
:::

::: answer exr:euler-midpoint
(a) \qty{6.51}{m/s} against \qty{6.32}{m/s}. (b) Euler needs $\Delta t = \qty{0.00625}{s}$, and the midpoint method $\Delta t = \qty{0.1}{s}$. (c) Euler 320 times, the midpoint method 40 times.
:::

::: solution exr:euler-midpoint
(a) Each Euler step multiplies $10 - v$ by $0.9$, so $v_{10} = 10(1 - 0.9^{10}) = \qty{6.51}{m/s}$. The exact value is $10(1 - e^{-1}) = \qty{6.32}{m/s}$, so Euler is 3 percent high. (b) The Euler errors at \qty{2.0}{s} are 0.138, 0.068, 0.034, 0.017 and \qty{0.0085}{m/s} for $\Delta t$ = 0.1, 0.05, 0.025, 0.0125 and \qty{0.00625}{s}. The midpoint error is \qty{0.0049}{m/s} at $\Delta t = \qty{0.1}{s}$, and \qty{0.021}{m/s} at \qty{0.2}{s}. (c) Euler makes 320 steps with one force each. The midpoint method makes 20 steps with two forces each. For a smaller error the gap grows, because the Euler error falls as $\Delta t$ and the midpoint error as $(\Delta t)^2$.
:::

::: answer exr:bolt-splits
(a) \qty{10.0}{m/s} and \qty{11.1}{m/s}. (b) \qty{1.17}{m/s^2}, so \qty{1.17}{N/kg}. (c) The model gives \qty{1.1}{N/kg}, about 6 percent less. (d) About \qty{0.6}{m/s^2}, half the value.
:::

::: solution exr:bolt-splits
(a) The two intervals take $2.88 - 1.88 = \qty{1.00}{s}$ and $3.78 - 2.88 = \qty{0.90}{s}$. The mean speeds are $\qty{10}{m}/\qty{1.00}{s} = \qty{10.0}{m/s}$ and $\qty{10}{m}/\qty{0.90}{s} = \qty{11.1}{m/s}$.

(b) From the start of the motion, the middle times are $(1.88 + 2.88)/2 - 0.146 = \qty{2.234}{s}$ and $(2.88 + 3.78)/2 - 0.146 = \qty{3.184}{s}$, \qty{0.95}{s} apart. The mean acceleration is $(11.11 - 10.00)\ \text{m/s} / \qty{0.95}{s} = \qty{1.17}{m/s^2}$. By the second law the net force per kilogram is \qty{1.17}{N/kg}.

(c) Halfway between the middle times, at $t = \qty{2.71}{s}$, the model gives $(12.21/1.24)\ \text{m/s}^2 \times e^{-2.71/1.24} = \qty{1.1}{N/kg}$. The value of (b) is about 6 percent more.

(d) The result of (b) is $a = [10/(t_{30} - t_{20}) - 10/(t_{20} - t_{10})] / [(t_{30} - t_{10})/2]$, with the distances in metres. A change of \qty{0.02}{s} in $t_{10}$, $t_{20}$ or $t_{30}$ changes $a$ by 0.20, 0.47 or \qty{0.27}{m/s^2}. The three errors are independent, so they add in quadrature to \qty{0.58}{m/s^2}. Thus $a = \qty{1.2}{m/s^2} \pm \qty{0.6}{m/s^2}$, and the uncertainty is half the value. An acceleration from split times is a difference of differences, and this makes small errors of the times large. The fit of @ex:sprinter uses all ten times at once, and gives the force at the start to 1.4 percent.
:::

::: answer exr:tow-rope
The pull is about \qty{3.5}{kN}, so the rope holds if the start is smooth. A jerk on a slack rope can give a force several times larger than \qty{5}{kN}.
:::

::: solution exr:tow-rope
The free-body diagram of the car has the weight, the normal force of the road, the rolling friction (down the road) and the pull of the rope (up the road). Take $x$ up the road. The acceleration is $1.4/3 = \qty{0.47}{m/s^2}$. Along $x$: $F_T - mg\sin 10^\circ - 0.015\,mg\cos 10^\circ = ma$. The three terms are \qty{2.56}{kN}, \qty{0.22}{kN} and \qty{0.70}{kN}, so $F_T = \qty{3.5}{kN}$, about 70 percent of the rating. The driver must start with the rope already tight. If the rope is slack and the tow car moves at \qty{1}{m/s} when it goes tight, the rope must give the car this speed in the few centimetres that it stretches. For \qty{5}{cm} the mean acceleration is $v^2/(2d) = \qty{10}{m/s^2}$, which needs about \qty{15}{kN}.
:::

::: answer exr:cart-lab-predict
(a) $\qty{3.18}{m/s^2} \pm \qty{0.06}{m/s^2}$. (b) The uncertainty of $M$: \qty{0.055}{m/s^2}, against \qty{0.025}{m/s^2} from $F_f$. (c) \qty{2.65}{N}, less than the weight of \qty{3.92}{N}.
:::

::: solution exr:cart-lab-predict
(a) By @eq:lab-cart, $a = (m_h g - F_f)/M = (\qty{0.400}{kg} \times \const[3]{g_n} - \qty{0.09}{N}) / \qty{1.207}{kg} = \qty{3.834}{N} / \qty{1.207}{kg} = \qty{3.18}{m/s^2}$.

(b) The uncertainty of $M$ is 1.7 percent of $M$, and it gives $3.18 \times 0.017 = \qty{0.055}{m/s^2}$. The uncertainty of $F_f$ gives $\qty{0.03}{N} / \qty{1.207}{kg} = \qty{0.025}{m/s^2}$. Added in quadrature, the two give \qty{0.06}{m/s^2}, and most of it comes from $M$. The two results of the fit are not independent: a fit with a steeper line also has a lower intercept. With this correlation the fit gives \qty{0.035}{m/s^2}. The prediction is also outside the range of the data, which ends at \qty{0.300}{kg}, so it tests the straight line.

(c) The second law for the bag, with the axis down, is $m_h g - F_T = m_h a$. So $F_T = m_h (g - a) = \qty{0.400}{kg} \times (\const[3]{g_n} - \qty{3.18}{m/s^2}) = \qty{2.65}{N}$. The weight of the bag is \qty{3.92}{N}. The tension is smaller, because the bag accelerates down: if $F_T$ were equal to its weight, the net force on the bag would be zero.
:::
