---
title: Five sports
---

Each ball game uses the drag and the Magnus force in its own way. In this section we take five of them: the free kick in football, the topspin drive in tennis, the swing of a cricket ball, the golf drive and the shot put. For the first four we compute paths with the equations of motion of @sec:kck-spinning-paths. For the shot the air is negligible, and the question is the best angle of the throw.

## The free kick

The wall stands $\qty{9.15}{m}$ from the ball [@ifab2026], and the crossbar is $\qty{2.44}{m}$ above the ground [@ifab2026]. A free kick from $\qty{25}{m}$ must rise over the wall and come down under the bar. We take a wall of jumping players $\qty{2.0}{m}$ high, a model value. The centre of the ball, $\qty{0.11}{m}$ from its surface, must then pass the wall at $\qty{2.11}{m}$ or more and the goal line at $\qty{2.33}{m}$ or less.

We kick the football of @sec:kck-magnus at $\qty{25}{m/s}$ with $C_\mathrm{D} = C_\mathrm{L} = 0.25$ and spin about a vertical axis, and we solve @eq:kck-motion by RK4 for each elevation. The kick goes in for elevations from $\qty{16.9}{°}$ to $\qty{20.8}{°}$, a window of $\qty{3.9}{°}$. With no air, the same kick goes in only from $\qty{16.5}{°}$ to $\qty{16.9}{°}$, a window of $\qty{0.33}{°}$. The drag makes the window 12 times wider.

The reason is in @fig:kck-free-kick. With no air the path is a parabola, symmetric about its top. A parabola that rises $\qty{2}{m}$ over the first $\qty{9.15}{m}$ comes down too little by $\qty{25}{m}$, except in a narrow band of angles. The drag slows the ball, by 28 percent over $\qty{25}{m}$ on a level path (@sec:kck-drag), so the second half of the flight takes longer and the ball has more time to fall. The path dips. At $\qty{19}{°}$ the ball with air passes the goal line $\qty{1.6}{m}$ up, and the ball with no air passes $\qty{3.2}{m}$ up, over the bar. The top view of the figure shows the side force at work too: the ball curves $\qty{4.4}{m}$ to the side by the goal line, near the $\qty{4.26}{m}$ of the circle in @ex:kck-curve-radius.

::: figure fig:kck-free-kick {fig=b1-01-free-kick width=1 interactive=kck-free-kick}
A free kick at $\qty{25}{m/s}$ and $\qty{19}{°}$, computed with drag and spin (solid) and with no air (dashed). (a) The side view, with the wall of $\qty{2.0}{m}$ at $\qty{9.15}{m}$ and the bar of $\qty{2.44}{m}$ at $\qty{25}{m}$. (b) The top view: the sideways shift. In the moving figure, sliders set the speed, the elevation and the spin.
:::

## Topspin in tennis

A tennis drive must pass over the net, $\qty{0.914}{m}$ high at the centre and $\qty{11.89}{m}$ from the baseline, and land inside the court, which is $\qty{23.77}{m}$ long [@itf2024court]. For a drive at $\qty{30}{m/s}$ there is little room between the two limits. Topspin helps. The top of the ball moves forward, so by @eq:kck-magnus the Magnus force points down. With $C_\mathrm{L} = 0.2$, a model value, the force at $\qty{30}{m/s}$ is 0.66 times the weight of the ball. The ball falls faster than a ball with no spin, and a drive aimed higher still lands in the court.

We hit the ball of @sec:kck-drag at $\qty{30}{m/s}$ from $\qty{1.0}{m}$ above the baseline, with $C_\mathrm{D} = 0.5$, and solve for the elevations that clear the net and land in. A flat drive with no spin is in from $\qty{4.1}{°}$ to $\qty{7.8}{°}$. A topspin drive is in from $\qty{6.5}{°}$ to $\qty{12.9}{°}$. The window grows from $\qty{3.8}{°}$ to $\qty{6.4}{°}$, so a player has more room for error. @fig:kck-tennis shows one drive of each kind. The two land at nearly the same point, but the topspin drive passes the net $\qty{1.46}{m}$ up, against $\qty{1.14}{m}$ for the flat drive.

::: figure fig:kck-tennis {fig=b1-01-tennis width=0.9}
A flat drive at $\qty{5}{°}$ (dashed) and a topspin drive at $\qty{9}{°}$ (solid), both hit at $\qty{30}{m/s}$ from $\qty{1.0}{m}$ above the baseline, seen from the side. The net is $\qty{0.914}{m}$ high at $\qty{11.89}{m}$ and the court ends at $\qty{23.77}{m}$.
:::

## Swing in cricket

A cricket ball can curve in the air without the Magnus force. The bowler releases the ball with its seam upright and tilted at a small angle to the direction of flight, and spins it about an axis at right angles to the seam. The two sides of the ball then meet the air differently. @fig:kck-cricket draws the flow, after the review of Grimshaw and his colleagues [@grimshaw2024]. On the smooth side the boundary layer stays laminar and leaves the ball at about $\qty{80}{°}$ from the front. On the seam side it leaves later, at about $\qty{120}{°}$. The wake is turned toward the smooth side, and the ball is pushed toward the seam side. This is **conventional swing**.

::: figure fig:kck-cricket {fig=b1-01-cricket width=0.65}
A drawing of conventional swing, seen from above, with the air coming from the left. The flow leaves the smooth side at about $\qty{80}{°}$ from the front and the seam side at about $\qty{120}{°}$. The wake turns toward the smooth side and the swing force points toward the seam side.
:::

The side force has the form of @eq:kck-magnus, $F_\mathrm{S} = \tfrac12 \rho C_\mathrm{S} A v^2$, with a **swing coefficient** $C_\mathrm{S}$ in place of $C_\mathrm{L}$. The sideways shift then follows from @eq:kck-shift with $R = 2m/(\rho C_\mathrm{S} A)$. Over a length $l$,
$$ y = \frac{\rho A}{4m}\, C_\mathrm{S}\, l^2 . $$ {#eq:kck-swing}
The speed cancels: a faster ball feels a larger force, but for a shorter time. The drag slows the ball and changes this result only a little, because the shift depends on the length of the path and not on the time.

For new balls, Grimshaw and his colleagues report $C_\mathrm{S}$ between 0.25 and 0.35 below a critical Reynolds number, and a smaller negative value, between $-0.05$ and $-0.12$, above it [@grimshaw2024]. The negative values are **reverse swing**: the ball moves toward the smooth side. A ball has $m = \qty{0.156}{kg}$ [@grimshaw2024] and $d = \qty{0.072}{m}$ [@texier2016], so $A = \qty{4.07e-3}{m^2}$ and $\rho A/(4m) = \qty{7.83e-3}{m^{-1}}$. With $C_\mathrm{S} = 0.3$ and a ball that bounces $\qty{15}{m}$ from the release, @eq:kck-swing gives $y = \qty{0.53}{m}$, close to the $\qty{0.52}{m}$ that Grimshaw and his colleagues give [@grimshaw2024].

## The golf drive

A golf ball has dimples. They make the boundary layer turbulent at a low Reynolds number, so the drag crisis of a golf ball comes near $\mathrm{Re} = 5 \times 10^4$ to $8 \times 10^4$ [@crabill2018], or 17.6 to $\qty{28.1}{m/s}$ in our air. A drive at $\qty{70}{m/s}$ stays above the crisis for all of its flight, and its drag coefficient stays near 0.25. A driver also gives the ball backspin, and the Magnus force then lifts the ball.

::: example ex:kck-golf-lift (The lift on a golf drive)
A golf ball has $m = \qty{45.9}{g}$ and $d = \qty{42.67}{mm}$. Crabill and his colleagues computed the flow round a spinning ball at the spin parameter $S = 0.15$ and found $C_\mathrm{L} = 0.164$ and $C_\mathrm{D} = 0.256$ at $\mathrm{Re} = 1.5 \times 10^5$ [@crabill2018]. Find the spin and the lift for a drive at $\qty{70}{m/s}$, and compare the lift with the weight.

The area is $A = \pi (\qty{0.04267}{m})^2/4 = \qty{1.430e-3}{m^2}$. By @eq:kck-spin-parameter the spin is $\omega = S v/(d/2) = 0.15 \times \qty{70}{m/s}/\qty{0.02134}{m} = \qty{492}{rad/s}$, or 78.3 turns per second. By @eq:kck-magnus the lift is
$$ F_\mathrm{L} = \tfrac12 \times \qty{1.2}{kg/m^3} \times 0.164 \times \qty{1.430e-3}{m^2} \times (\qty{70}{m/s})^2 = \qty{0.689}{N} . $$
The weight is $m\const{g} = \qty{0.0459}{kg} \times \const{g} = \qty{0.450}{N}$. The lift is 1.53 times the weight. At the start of the drive the ball does not only resist gravity: it is pushed upward, and its path curves up. The Reynolds number of the drive is $\mathrm{Re} = 1.99 \times 10^5$, above that of the computation, so the values are a model.
:::

@fig:kck-golf shows the effect on the range. With the coefficients held fixed, a drive at $\qty{10}{°}$ with backspin climbs to $\qty{20.5}{m}$ and carries $\qty{206}{m}$. The same drive with no spin, and $C_\mathrm{D} = 0.247$, rises to $\qty{6.1}{m}$ and carries $\qty{116}{m}$. Spin almost doubles the carry. A real drive slows, its spin parameter grows and its coefficients change along the path, so these numbers show the size of the effect, not a measured carry.

::: figure fig:kck-golf {fig=b1-01-golf width=0.9}
A golf drive at $\qty{70}{m/s}$ and $\qty{10}{°}$, computed with backspin ($C_\mathrm{L} = 0.164$, solid) and with no spin (dashed), with the coefficients of @ex:kck-golf-lift held fixed.
:::

## The best angle of the shot put

For the shot, the ratio $(v_0/v_t)^2$ of @sec:kck-flight-without-air is $0.008$, and we leave the air out. The shot leaves the hand a height $h$ above the point where it lands. A ball launched from the ground goes farthest at $\qty{45}{°}$, but a shot launched from a height goes farthest at a lower angle.

::: derivation der:kck-best-angle (The best angle from a height)
A shot leaves at the speed $v$ and the angle $\theta$, and lands at the distance $R$ and the height $-h$ below the release point. With no air, $x = v t \cos\theta$ and $z = v t \sin\theta - \tfrac12 g t^2$. Put $t = x/(v\cos\theta)$ into $z$, use $1/\cos^2\theta = 1 + \tan^2\theta$, and set $x = R$, $z = -h$:
$$ -h = R \tan\theta - \frac{g R^2}{2v^2}\,(1 + \tan^2\theta) . $$
This is a quadratic in $T = \tan\theta$: $a T^2 - R T + (a - h) = 0$, with $a = g R^2/(2v^2)$. An angle exists only if the discriminant is not negative, $R^2 - 4a(a - h) \ge 0$, which gives
$$ R^2 \le \frac{v^2}{g^2}\,(v^2 + 2gh) . $$
At the largest distance the discriminant is zero, and the quadratic has the double root $T = R/(2a) = v^2/(gR)$. With $R = R_\mathrm{max}$,
$$ R_\mathrm{max} = \frac{v}{g}\sqrt{v^2 + 2gh} , \qquad \tan\theta^* = \frac{v}{\sqrt{v^2 + 2gh}} . $$ {#eq:kck-best-angle}
:::

For $h = 0$, @eq:kck-best-angle gives $\tan\theta^* = 1$ and $\theta^* = \qty{45}{°}$. For $h > 0$, $\tan\theta^* < 1$ and the best angle is less than $\qty{45}{°}$. The higher the release and the slower the throw, the lower the best angle.

::: example ex:kck-shot-best (The best angle at a fixed speed)
A shot leaves at $\qty{13}{m/s}$ from $\qty{2.1}{m}$ above its landing height. Find the best angle and the largest distance, and compare with a throw at $\qty{45}{°}$.

Here $v^2 + 2gh = \qty{169}{m^2/s^2} + 2 \times \const{g} \times \qty{2.1}{m} = \qty{210.2}{m^2/s^2}$, and its square root is $\qty{14.498}{m/s}$. By @eq:kck-best-angle, $\tan\theta^* = 13/14.498 = 0.8967$, so $\theta^* = \qty{41.9}{°}$, and $R_\mathrm{max} = (\qty{13}{m/s}/\const{g}) \times \qty{14.498}{m/s} = \qty{19.21}{m}$. At $\qty{45}{°}$ the distance is $\qty{19.12}{m}$, only $\qty{9}{cm}$ less. Near the best angle the distance changes slowly with the angle.
:::

The five college shot-putters of Linthorne's study released the shot at 31 to $\qty{36}{°}$ on average, well below $\qty{42}{°}$ [@linthorne2001]. Linthorne explained why: an athlete cannot throw as fast at a high angle as at a low one [@linthorne2001]. At a high angle, more of the push of the arm goes into lifting the shot against its weight, and the force that the athlete exerts on the shot is smaller [@linthorne2001]. He fitted a model of the release speed to the throws of five athletes. For his Athlete 1 the model gives $\qty{14.6}{m/s}$ at $\qty{0}{°}$ and $\qty{10.0}{m/s}$ at $\qty{60}{°}$. The release height grows with the angle too, because the arm points higher [@linthorne2001].

@fig:kck-shot puts the speed and the height of Athlete 1 into the flight distance. The best angle is then $\qty{31.2}{°}$, with $\qty{16.54}{m}$, close to the $\qty{31.3}{°}$ that Linthorne found with this method [@linthorne2001]. Athlete 1 threw at $\qty{34.1}{°}$ [@linthorne2001], where the model gives $\qty{16.46}{m}$, only $\qty{8}{cm}$ less. A throw at the $\qty{41.9}{°}$ of a fixed speed would give $\qty{15.47}{m}$. The best angle for a real thrower comes from the athlete, not from the shot.

::: figure fig:kck-shot {fig=b1-01-shot width=1 interactive=kck-shot-put}
(a) The release speed against the release angle for Athlete 1 of Linthorne [@linthorne2001], from his model. (b) The flight distance against the angle, for this athlete with his speed and release height (solid), and for a fixed speed of $\qty{13}{m/s}$ from $\qty{2.1}{m}$ (dashed). The dots mark the best angles. In the moving figure, sliders set the release speed, the height and the rate at which the speed falls with the angle.
:::

::: check chk:kck-sports
1. Why does a free kick with drag have a wider window of elevations than the same kick with no air?
2. A cricket ball swings $\qty{0.5}{m}$ over $\qty{15}{m}$. By @eq:kck-swing, how far does it swing over $\qty{20}{m}$ with the same $C_\mathrm{S}$?
3. By @eq:kck-best-angle, what is the best angle for a throw at $\qty{10}{m/s}$ from $\qty{2.0}{m}$?
:::
