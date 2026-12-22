---
title: Forces in circular motion
---

Swing a soft ball on a string in a circle at a steady speed. You must pull on the string all the time, although the ball goes no faster and no slower. The ball is not in equilibrium. Its velocity turns all the time, so it has an acceleration, and Newton's second law says that a net force must cause it. This section asks which of the forces of this chapter gives that net force. For the ball it is the tension of the string. For a car on a flat road it is friction, and a banked road adds a part of the normal force. At the top of a loop the weight takes its share.

## The net force toward the centre

In @sec:circular-motion you found the acceleration of a body that moves at the speed $v$ on a circle of radius $r$. It points to the centre of the circle and has the size $a = v^2/r$. Newton's second law then gives the size of the net force on the body:
$$ F_\text{net} = \frac{mv^2}{r}, \qquad \text{toward the centre}. $$ {#eq:centripetal-force}
The net force that keeps a body on a circle is the **centripetal force**. The name says where the force points, not what it is. It is not a new kind of force, and it never goes into a free-body diagram as an extra arrow. You draw the real forces (weight, normal force, friction, tension) and then you ask which of them, or which parts of them, point to the centre. Their sum must be $mv^2/r$.

For a body that moves on a horizontal circle, the method is the method of Chapter 3, with one axis toward the centre, along the acceleration, and one axis up. Along the axis to the centre the components add up to $mv^2/r$. Along the vertical axis they add up to zero, because the body does not rise or fall.

In the frame of the ground no force pushes the body outward. A passenger in a car that turns left feels pushed to the right, but no body pushes him: his body tends to go straight on, and the car turns under him. The misconceptions at the end of the chapter come back to this "centrifugal force".

## A car on a flat curve

A car drives around a flat curve of radius $r$ at the constant speed $v$. @fig:flat-curve shows the forces. The weight and the normal force are vertical, so they cannot point to the centre. The only horizontal force is the friction of the road on the tyres. So friction is the centripetal force here: $F_f = mv^2/r$.

::: figure fig:flat-curve {fig=m1-04-flat-curve width=1.0}
(a) A car on a flat curve, seen from above. The velocity $\mathbf{v}$ is along the road, and the friction $\mathbf{F}_{f,s}$ of the road points to the centre of the curve. (b) The free-body diagram in the vertical plane through the centre: the weight, the normal force, and the friction toward the centre.
:::

The friction is static. A tyre that rolls does not slip on the road, sideways or forward, so its [contact patch]{.idx} is at rest on the road for the moment it touches. Static friction can be as large as $\mu_s F_N = \mu_s mg$. The car holds the curve while $mv^2/r \le \mu_s mg$, which gives the largest speed
$$ v_\text{max} = \sqrt{\mu_s g r}. $$ {#eq:flat-curve-vmax}
The mass cancels: a truck and a small car have the same top speed on the same curve, if their tyres have the same $\mu_s$. For a curve of radius 100 m on a dry road with $\mu_s = 0.8$, $v_\text{max} = \sqrt{0.8 \times \const{g} \times \qty{100}{m}} = \qty{28}{m/s}$, about 100 km/h. On ice $\mu_s$ falls to about 0.1, and $v_\text{max}$ falls by a factor of $\sqrt{8} \approx 2.8$. A car that goes faster than $v_\text{max}$ slides, and kinetic friction, which is smaller, cannot bring it back to the curve.

## A banked curve

A road can turn the normal force toward the centre. On a [banked curve]{.idx} the road tilts toward the centre by the angle $\theta$, as in @fig:banked-curve. The normal force is perpendicular to the road, so it leans toward the centre, and its horizontal part $F_N\sin\theta$ points to the centre.

::: figure fig:banked-curve {fig=m1-04-banked-curve width=1.0 interactive=banked-curve}
A car on a curve banked at $\theta = 10°$ with the radius 200 m, seen from behind, with the centre of the curve to the left. The free-body diagrams at three speeds. (a) Below the design speed, friction points up the bank. (b) At the design speed of 18.6 m/s, no friction is needed. (c) Above it, friction points down the bank. In the moving figure you set the speed and the bank angle, and the friction changes its size and its direction.
:::

First take a road with no friction. The forces are the weight and the normal force. Vertically, $F_N\cos\theta = mg$. Toward the centre, $F_N\sin\theta = mv^2/r$. Divide the second equation by the first:
$$ \tan\theta = \frac{v^2}{gr}. $$ {#eq:banked-curve}
At this one speed, the [design speed]{.idx} $v_d = \sqrt{gr\tan\theta}$, a car can take the curve on ice. Engineers choose the bank angle so that the traffic of the road needs little friction.

At another speed, friction makes up the difference. Below the design speed the normal force by itself gives too much force toward the centre, and the car tends to slide down the bank. Static friction then points up the bank. Above the design speed the normal force gives too little, and friction points down the bank, toward the centre. Let $F_f$ be the friction down the bank. The two equations are then $F_N\sin\theta + F_f\cos\theta = mv^2/r$ toward the centre and $F_N\cos\theta - F_f\sin\theta = mg$ vertically. Their solution is
$$ F_N = m\left(g\cos\theta + \frac{v^2}{r}\sin\theta\right), \qquad F_f = m\left(\frac{v^2}{r}\cos\theta - g\sin\theta\right). $$ {#eq:banked-friction}
A negative $F_f$ points up the bank. The car stays on the curve while $|F_f| \le \mu_s F_N$, so a road with friction has a range of safe speeds around $v_d$.

::: example ex:banked-curve (The design speed of a banked curve)
A curve of a road has the radius $r = \qty{200}{m}$ and is banked at 10°. Find the design speed. Then find the friction on a car of 1200 kg at 10 m/s and at 25 m/s, and the least $\mu_s$ that each speed needs.

@fig:banked-curve gives the free-body diagrams. @eq:banked-curve gives the design speed:
$$ v_d = \sqrt{gr\tan\theta} = \sqrt{\const{g} \times \qty{200}{m} \times 0.1763} = \qty{18.6}{m/s}, $$
about 67 km/h.

At $v = \qty{10}{m/s}$, $v^2/r = \qty{0.50}{m/s^2}$. @eq:banked-friction gives $F_f = \qty{1200}{kg} \times (\qty{0.50}{m/s^2} \times 0.9848 - \const{g} \times 0.1736) = \qty{-1450}{N}$, so the friction of 1450 N points up the bank. The normal force is $F_N = \qty{11700}{N}$, and the car needs $\mu_s \ge 1450/11\,700 = 0.12$.

At $v = \qty{25}{m/s}$, $v^2/r = \qty{3.125}{m/s^2}$, and $F_f = \qty{1200}{kg} \times (\qty{3.125}{m/s^2} \times 0.9848 - \const{g} \times 0.1736) = \qty{+1650}{N}$, down the bank. Now $F_N = \qty{12200}{N}$, and the car needs $\mu_s \ge 0.13$.

A check: at $v = v_d$, $F_f = m(g\tan\theta\cos\theta - g\sin\theta) = 0$, as it must be. A dry road has a coefficient of about 0.7, so all three speeds are safe there. On ice the coefficient can be as small as 0.10. Then a car is safe only between 44 km/h and 85 km/h. A slower car slides down the bank, and a faster car slides up and off the curve.
:::

## The conical pendulum

Tie a small ball to a string of length $L$, and swing it in a horizontal circle, so that the string sweeps out a cone at the angle $\alpha$ from the vertical. @fig:conical-pendulum shows this [conical pendulum]{.idx}. Two forces act on the ball: the weight and the tension of the string. The tension is the only force with a horizontal part, $F_T\sin\alpha$, and it points to the centre of the circle, which has the radius $r = L\sin\alpha$.

::: figure fig:conical-pendulum {fig=m1-04-conical-pendulum width=1.0}
(a) A conical pendulum: a ball on a string of length $L$ moves on a horizontal circle of radius $r = L\sin\alpha$. (b) The free-body diagram of the ball: the weight and the tension, whose horizontal part $F_T\sin\alpha$ points to the centre and whose vertical part $F_T\cos\alpha$ holds the weight.
:::

Vertically, $F_T\cos\alpha = mg$. Toward the centre, $F_T\sin\alpha = mv^2/r$. As for the banked curve, the ratio gives $\tan\alpha = v^2/(gr)$. With $v = 2\pi r/T$ and $r = L\sin\alpha$, the period of one turn is
$$ T = 2\pi\sqrt{\frac{L\cos\alpha}{g}}. $$ {#eq:conical-pendulum}
The period does not depend on the mass. For $L = \qty{1.0}{m}$ and $\alpha = 30°$, $T = \qty{1.87}{s}$, and the tension is $mg/\cos 30° = 1.15\,mg$. A faster swing has a larger angle and a shorter period. The string can never be horizontal: its vertical part must hold the weight, so $\cos\alpha$ cannot be zero.

## The top of a loop

A cart on a roller coaster goes around a [vertical loop]{.idx} of radius $r$, on the inside of the track. At the top, as in @fig:loop-top, the cart is upside down and the centre of the loop is below it. Both the weight and the normal force of the track point down, toward the centre:
$$ F_N + mg = \frac{mv^2}{r}. $$ {#eq:loop-top}
The track can only push, so $F_N \ge 0$. The cart stays on the track while $mv^2/r \ge mg$, that is $v \ge \sqrt{gr}$. At this least speed the track exerts no force, and the weight by itself is the centripetal force. A slower cart leaves the track and falls inward.

::: figure fig:loop-top {fig=m1-04-loop-top width=1.0}
(a) A cart on the inside of a vertical loop of radius $r$, at the top. (b) Its free-body diagram there: the weight and the normal force of the track both point down, toward the centre of the loop.
:::

For a loop of radius 5.0 m, the least speed at the top is $\sqrt{\const{g} \times \qty{5.0}{m}} = \qty{7.0}{m/s}$. At 10 m/s, @eq:loop-top gives $F_N = m(v^2/r - g) = 1.04\,mg$. The seat pushes a rider down with about his own weight, so upside down he feels as heavy as at rest. Chapter 6 finds the speed at the top from the energy.

::: check chk:forces-in-circles
1. A car goes around a flat curve at a constant speed. Which force points to the centre of the curve, and is it static or kinetic?
2. The car doubles its speed on the same curve. By what factor does the force toward the centre change?
3. You swing a bucket of water in a vertical circle of radius 0.90 m. What is the least speed at the top that keeps the water in the bucket?
4. Two conical pendulums have the same string length and the same angle, but one ball has twice the mass of the other. Compare their periods and their tensions.
:::
