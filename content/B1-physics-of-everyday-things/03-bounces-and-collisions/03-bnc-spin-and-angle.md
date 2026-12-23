---
title: Spin and angle
---

A ball in a game seldom hits the ground straight down. A tennis ball lands at a small angle to the court, and it often spins. The coefficient of restitution tells us what happens to the speed along the normal, the line at right angles to the ground. It says nothing about the speed along the ground or about the spin. For these we need the friction at the contact.

## A bounce at an angle

Take a ball of mass $m$ and radius $R$ that hits a flat floor. Let $x$ point along the floor in the direction of motion and $y$ point up. Immediately before the contact the ball has the speed $v_x$ along the floor, the speed $v_y$ down, and the angular velocity $\omega$. We count $\omega$ as positive for topspin, the spin of a ball that rolls forward, and as negative for backspin. Write $a = R\omega$ for the speed of a point of the rim relative to the centre. The bottom of the ball then moves along the floor at the speed
$$ u = v_x - a . $$ {#eq:bnc-slip-speed}
A ball that rolls has $u = 0$, by @eq:rolling-condition. A ball with $u > 0$ slides forward over the floor, and a ball with $u < 0$ slides backward.

::: figure fig:bnc-oblique {fig=b1-03-oblique width=0.8}
A ball that hits the floor at an angle, with no spin. The normal force $N$ acts up through the centre. The friction force $f$ acts at the contact point, along the floor and against the sliding of the bottom of the ball. It slows the centre and makes the ball spin forward.
:::

During the contact the floor gives two impulses (@fig:bnc-oblique). The normal impulse $J_y$ turns the speed $v_y$ down into the speed $e v_y$ up, so $J_y = m(1 + e)v_y$ by @eq:impulse-momentum. The friction impulse $J_x$ acts at the contact point, against the sliding. If the ball slides through the whole contact, the friction is $\mu N$ at each moment, where $\mu$ is the coefficient of sliding friction, so $J_x = \mu J_y$. If the bottom of the ball stops sliding during the contact, the friction stops there too.

Friction does two things at once. It slows the centre of the ball, and through its torque about the centre it changes the spin. The sum of the two effects has a simple form. Both the normal force and the friction act at the contact point, so neither has a torque about that point. The gravity of the ball also acts, but in a contact of a few milliseconds its impulse is small next to that of the floor. So the angular momentum of the ball about the contact point is the same after the contact as before it (@eq:l-conservation). For a solid ball, with $I = \frac25 mR^2$ by @eq:i-ball, this angular momentum is $mR\,(v_x + \frac25 a)$.

::: derivation der:bnc-roll-speed (The speed of a ball that rolls when it leaves)
Suppose the ball rolls when it leaves the floor, so that $v_x' = a'$, where the primes mark the values after the bounce. The angular momentum about the contact point is the same before and after:
$$ v_x + \tfrac25 a = v_x' + \tfrac25 a' = \tfrac75 v_x' . $$
So
$$ v_x' = a' = \frac{5v_x + 2a}{7} . $$ {#eq:bnc-roll-speed}
For a ball with no spin, $a = 0$, this is $v_x' = \frac57 v_x$. The friction impulse that this needs is $J_x = m(v_x - v_x') = \frac27 m(v_x - a) = \frac27 m u$.
:::

The result for a ball with no spin is the 5/7 rule: a solid ball that arrives with no spin and rolls when it leaves keeps $5/7$ of its speed along the floor. The rule does not depend on $\mu$ or on $e$. A ball with a larger $\mu$ stops sliding sooner, but its final state is the same.

The rule holds only if the ball does start to roll before it leaves. The floor can give at most the friction impulse $\mu J_y = \mu m(1 + e)v_y$. The ball rolls when it leaves if the needed impulse $\frac27 m |u|$ is not larger:
$$ |u| \le \frac72\,\mu\,(1 + e)\,v_y . $$ {#eq:bnc-roll-condition}
This holds for a steep bounce, where $v_y$ is large, and for a ball with $u$ near zero. A ball that hits the floor at a small angle, with a large $u$, slides through the whole contact. It then leaves with
$$ v_x' = v_x - \mu(1 + e)v_y , \qquad a' = a + \tfrac52\,\mu(1 + e)v_y , $$ {#eq:bnc-slide}
for $u > 0$; for $u < 0$ change the signs of the friction terms.

A ball that is not solid has a different number in place of $5/7$. Write $I = \kappa mR^2$. The same argument gives $v_x' = (v_x + \kappa a)/(1 + \kappa)$, so a ball with no spin keeps the fraction $1/(1 + \kappa)$. For a solid ball $\kappa = 0.4$ and the fraction is $0.714$. A hollow ball with a thin wall has $\kappa = 2/3$ and keeps $0.6$. A ping-pong ball is close to this case.

## Topspin, backspin and the kick

The spin that a ball brings to the floor changes $u$, and so it changes the bounce. @fig:bnc-three-spins shows three balls that arrive at the same velocity, $v_x = \qty{20}{m/s}$ and $v_y = \qty{6}{m/s}$, with no spin, with topspin and with backspin. The model ball is solid, with $e = 0.75$ and $\mu = 0.6$. These are model values, not measurements of one ball. By @eq:bnc-roll-condition the ball rolls when it leaves if $|u| \le \frac72 \times 0.6 \times 1.75 \times \qty{6}{m/s} = \qty{22.05}{m/s}$.

::: figure fig:bnc-three-spins {fig=b1-03-three-spins width=1 interactive=bnc-oblique}
Three bounces of a model solid ball with $e = 0.75$ and $\mu = 0.6$, all arriving at $v_x = \qty{20}{m/s}$ and $v_y = \qty{6}{m/s}$, an angle of $16.7^\circ$ to the floor. Left: no spin; it leaves at $\qty{14.29}{m/s}$ along the floor, at $17.5^\circ$. Middle: topspin with $a = \qty{30}{m/s}$; it leaves at $\qty{22.86}{m/s}$, at $11.1^\circ$, faster and lower. Right: backspin with $a = \qty{-20}{m/s}$; it slides through the contact and leaves at $\qty{13.70}{m/s}$, at $18.2^\circ$. The arrows round each ball show the spin before and after. In the moving figure, sliders set the speed down, and with it the angle, the spin and the coefficient of friction. The bounce changes with them.
:::

- *No spin.* Here $u = \qty{20}{m/s}$, so the ball rolls when it leaves, and @eq:bnc-roll-speed gives $v_x' = \qty{14.29}{m/s}$. The speed up is $0.75 \times \qty{6}{m/s} = \qty{4.5}{m/s}$, so the ball leaves at $17.5^\circ$ to the floor, a little steeper than it came.
- *Topspin.* With $a = \qty{30}{m/s}$ the bottom of the ball moves backward over the floor, $u = \qty{-10}{m/s}$. The friction now pushes the ball forward. It rolls when it leaves, at $v_x' = (5 \times 20 + 2 \times 30)/7\ \mathrm{m/s} = \qty{22.86}{m/s}$. The ball leaves faster along the floor than it came, at only $11.1^\circ$. Players call this the kick of a topspin shot.
- *Backspin.* With $a = \qty{-20}{m/s}$, $u = \qty{40}{m/s}$, and this is more than $\qty{22.05}{m/s}$. The ball slides through the whole contact. By @eq:bnc-slide it loses $0.6 \times 1.75 \times \qty{6}{m/s} = \qty{6.3}{m/s}$ along the floor and leaves at $\qty{13.70}{m/s}$, with less backspin, $a' = \qty{-4.25}{m/s}$.

A real ball does not follow this model exactly. The bottom of a ball bends during the contact. It can grip the floor, store some energy in the bent rubber along the floor, and then spring back. Measurements on balls of several kinds show that a ball can leave with more topspin than a rolling ball, so that its bottom moves backward as it leaves the floor [@cross2002]. The rolling model of @eq:bnc-roll-speed gives the main effect, and the grip changes the numbers by some percent.

## The superball

A superball is a small ball of hard, elastic rubber. It grips the floor well and loses little energy. Garwin made a model of it [@garwin1969]. In his model the ball loses no energy. At the end of the contact the bottom of the ball moves along the floor at the speed it had before, but in the opposite direction: $u' = -u$. The bent rubber at the contact stores the energy of the sliding and gives it back.

::: derivation der:bnc-superball (The bounce of a superball with no spin)
The angular momentum about the contact point gives $v_x + \frac25 a = v_x' + \frac25 a'$, as before. Garwin's rule gives $v_x' - a' = -(v_x - a)$. For a ball with no spin, $a = 0$:
$$ v_x' + \tfrac25 a' = v_x , \qquad v_x' - a' = -v_x . $$
Subtract the second equation from the first: $\frac75 a' = 2v_x$. So
$$ a' = \frac{10}{7}\,v_x , \qquad v_x' = \frac37\,v_x . $$ {#eq:bnc-superball}
:::

The ball keeps only $3/7$ of its speed along the floor, and it leaves with a fast topspin. No energy is lost: the kinetic energy along the floor goes into the spin. Check it: $\frac12 m v_x^2 \left(\frac{9}{49} + \frac25 \times \frac{100}{49}\right) = \frac12 m v_x^2$.

::: figure fig:bnc-superball {fig=b1-03-superball width=0.9}
A superball thrown with no spin under a table, in the model of Garwin. It bounces from the floor, from the underside of the table and from the floor again. After the first bounce it moves forward at $\frac37$ of its speed along the floor, with topspin. The table reverses its motion: it moves back at $\frac{31}{49}$ of the first speed. After the third bounce it comes out toward the thrower at $\frac{333}{343}$, or $0.97$, of the first speed.
:::

The spin makes a game of the superball. Throw it with no spin, down and forward, under a table (@fig:bnc-superball). After the floor it spins forward. At the underside of the table the top of the ball touches, and there the spin moves the rubber forward at a speed larger than that of the centre. The rule $u' = -u$ applied at the table sends the ball back. After one more bounce from the floor it comes out from under the table toward you. A real superball loses some energy and grips less than the model, but it does come back [@garwin1969].

::: example ex:bnc-skid (The skid of a snooker ball)
A player hits a snooker ball at its centre height, so that it starts along the cloth at $v_0 = \qty{2.0}{m/s}$ with no spin. The ball has a radius of $R = \qty{26.25}{mm}$ [@wpbsa2022], and the coefficient of sliding friction on the cloth is $\mu = 0.2$, inside the range that Mathavan and his colleagues measured [@mathavan2009]. How fast does the ball move when it starts to roll, how fast does it spin, and how far does it skid?

*Estimate.* The ball rolls at the end, so the 5/7 rule should hold: about $\qty{1.4}{m/s}$. The friction slows it at $\mu g \approx \qty{2}{m/s^2}$, and it loses $\qty{0.6}{m/s}$, so it skids for about $\qty{0.3}{s}$ and about half a metre.

*Solution.* On the table the friction acts for a long time, not for a short contact, but the argument is the same. The normal force and the friction act at the contact point, and gravity acts through the centre, straight above that point, so none of them has a torque about the contact point. By @eq:bnc-roll-speed with $a = 0$, the ball rolls at
$$ v = \frac57\,v_0 = \qty{1.429}{m/s} , \qquad \omega = \frac{v}{R} = \frac{\qty{1.429}{m/s}}{\qty{0.02625}{m}} = \qty{54.4}{rad/s} . $$
While it skids, the friction $\mu mg$ slows the centre at $\mu g = \qty{1.962}{m/s^2}$. The ball loses $\frac27 v_0$, so the skid lasts
$$ t = \frac{2v_0}{7\mu g} = \frac{2 \times \qty{2.0}{m/s}}{7 \times \qty{1.962}{m/s^2}} = \qty{0.2912}{s} , $$
and the ball moves $v_0 t - \frac12 \mu g t^2 = \qty{0.5825}{m} - \qty{0.0832}{m} = \qty{0.499}{m}$.

*Check.* The mean speed of the skid is $\frac12(2.0 + 1.429)\ \mathrm{m/s} = \qty{1.714}{m/s}$, and $\qty{1.714}{m/s} \times \qty{0.2912}{s} = \qty{0.499}{m}$. The answer does not depend on the mass of the ball.
:::

@fig:bnc-skid-roll shows the speed of the centre and the speed of the rim during the skid of @ex:bnc-skid. The two lines meet at the moment the ball starts to roll.

::: figure fig:bnc-skid-roll {fig=b1-03-skid-roll width=0.7}
The skid of @ex:bnc-skid. The speed $v$ of the centre falls and the rim speed $R\omega$ grows, both at a constant rate, until they meet at $t = \qty{0.291}{s}$ at $\qty{1.43}{m/s}$, which is $5/7$ of the start speed. From then on the ball rolls.
:::

::: check chk:bnc-spin-and-angle
1. A solid ball with no spin hits the floor at $v_x = \qty{7.0}{m/s}$ along the floor, steeply enough to roll when it leaves. How fast does it leave along the floor, and what is its spin if $R = \qty{3.0}{cm}$?
2. Why does the 5/7 rule not depend on the coefficient of friction?
3. A ball arrives with topspin and $u = 0$. What does the friction do during the bounce?
4. In the model of Garwin, a superball with no spin hits the floor at $\qty{3.5}{m/s}$ along it. How fast does it leave along the floor?
:::
