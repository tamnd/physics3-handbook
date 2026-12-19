---
title: Rolling
---

A wheel, a ball and a can on a slope do two things at once. The centre moves along the ground, and the body turns about the centre. In this section the two motions are tied together by one condition: the body does not slide on the ground. With this condition we can find the speed of a rolling body, the energy in its turn, and the order of the race of @fig:rolling-race-opening.

## Rolling without slipping

A round body of radius $R$ rolls on a flat surface. If the point of the body that touches the surface does not slide on it, then in one turn the centre moves forward by the length of the rim, $2\pi R$. In a small turn $\mathrm{d}\theta$ the centre moves $R\,\mathrm{d}\theta$.

::: definition def:rolling-without-slipping (Rolling without slipping)
**Rolling without slipping** is a motion of a body on a surface in which the point of the body in contact with the surface is at rest relative to the surface at each instant. For a round body of radius $R$ on a fixed surface, the speed and the acceleration of the centre are
$$ v_\mathrm{cm} = \omega R , \qquad a_\mathrm{cm} = \alpha R . $$ {#eq:rolling-condition}
:::

@eq:rolling-condition looks like @eq:v-omega-r, but it says something different. In @eq:v-omega-r the axis is fixed and $v$ is the speed of a point of the rim. Here the axis moves, and $v_\mathrm{cm}$ is the speed of the axis. A wheel that spins on ice, or a car that skids with its wheels locked, does not obey @eq:rolling-condition.

The velocity of each point of a rolling body is the sum of two parts, as @fig:rolling-contact-point shows. The first part is the velocity $\mathbf{v}_\mathrm{cm}$ of the centre, the same for all points. The second part is the velocity of the turn about the centre: its size is $\omega r'$ at the distance $r'$ from the centre, and it is at right angles to the radius. At the bottom of the body the two parts are opposite, and they cancel: $v_\mathrm{cm} - \omega R = 0$. At the top they are in the same direction, and the speed is $2v_\mathrm{cm}$. The top of the wheel of a bicycle moves twice as fast as the bicycle, which is why the top spokes look blurred in a photo while the bottom spokes are sharp.

::: figure fig:rolling-contact-point {fig=m1-08-rolling-contact-point width=1 interactive=rolling-contact-point}
The velocities of four points of the rim of a rolling wheel. (a) The motion of the centre: all points move with $\mathbf{v}_\mathrm{cm}$. (b) The turn about the centre: each point of the rim moves with the speed $\omega R = v_\mathrm{cm}$ along the rim. (c) The sum: the contact point P is at rest, the top moves at $2v_\mathrm{cm}$, and each velocity is at right angles to the line from P.
:::

There is a shorter way to see the same result. At each instant, the body turns about the contact point P with the angular velocity $\omega$. Each point moves at right angles to the line from P, with the speed $\omega$ times its distance from P. The point P changes from instant to instant, but at each instant it is at rest.

A point of the rim draws a curve called a cycloid, shown in @fig:cycloid. Let $\phi = \omega t$ be the angle through which the wheel has turned since the point was at the bottom. The centre is then at $x = R\phi$, and the point is at
$$ x = R(\phi - \sin\phi) , \qquad y = R(1 - \cos\phi) . $$
At the bottom the point stops for an instant, and it leaves the ground straight up. It does not slide along the ground at any time.

::: figure fig:cycloid {fig=m1-08-cycloid width=1}
The path of a point on the rim of a rolling wheel, a cycloid. The wheel is drawn at five positions in one turn, with the point marked. The point stops at each contact with the ground and leaves it straight up. The highest point of the path is at the height $2R$.
:::

## The kinetic energy of a rolling body

At each instant the body turns about the contact point P, so its kinetic energy is $K = \tfrac12 I_P\omega^2$, with the moment of inertia $I_P$ about the axis through P. The axis through P is parallel to the axis through the centre of mass, at the distance $R$. By the parallel-axis theorem, @thm:parallel-axis, $I_P = I_\mathrm{cm} + MR^2$. So
$$ K = \tfrac12(I_\mathrm{cm} + MR^2)\omega^2 = \tfrac12 Mv_\mathrm{cm}^2 + \tfrac12 I_\mathrm{cm}\omega^2 , $$ {#eq:rolling-energy}
with $\omega R = v_\mathrm{cm}$. The kinetic energy of a rolling body is the energy of the motion of its centre plus the energy of the turn about its centre. @sec:translation-and-rotation shows that this split holds for any motion of a rigid body, not only for rolling.

With $\omega = v_\mathrm{cm}/R$, the energy is
$$ K = \tfrac12 Mv_\mathrm{cm}^2\left(1 + \frac{I_\mathrm{cm}}{MR^2}\right) . $$
The ratio $I_\mathrm{cm}/MR^2$ depends only on the shape of the body, not on its mass or its size. It is $\tfrac25$ for a solid ball, $\tfrac12$ for a solid cylinder and 1 for a thin ring. The part of the energy in the turn is $(I_\mathrm{cm}/MR^2)/(1 + I_\mathrm{cm}/MR^2)$: $\tfrac27$ for a ball and $\tfrac12$ for a ring. @fig:rolling-energy-split shows the split for the four racers of the opening.

::: figure fig:rolling-energy-split {fig=m1-08-rolling-energy-split width=1}
The kinetic energy of the four racers at the end of the board, split into the energy of the motion of the centre (dark) and the energy of the turn (light). All four bodies have the same total energy per unit of mass, $gh$. The turn of the full can takes 9 percent, that of the ball 29 percent, that of the empty can 47 percent and that of the ring 50 percent.
:::

## Down a slope

A body rolls without slipping from rest down a slope at the angle $\theta$. Three forces act on it: the weight $M\mathbf{g}$, the normal force $\mathbf{F}_N$ and the friction $\mathbf{F}_f$ of the slope, as @fig:rolling-slope-fbd shows. The normal force and the friction act at the contact point. This point does not move while the force acts on it, so neither force does work on the body. Only the weight does work. The body is rigid, so the mechanical energy does not change.

::: figure fig:rolling-slope-fbd {fig=m1-08-rolling-slope-fbd width=0.8}
A body that rolls down a slope at the angle $\theta$, with the three forces on it. The weight $M\mathbf{g}$ acts at the centre. The normal force $\mathbf{F}_N$ and the friction $\mathbf{F}_f$ up the slope act at the contact point P. The friction has a torque about the centre, and this torque speeds up the turn.
:::

::: derivation der:rolling-acceleration (The acceleration of a rolling body on a slope)
The body starts from rest and rolls the distance $s$ along the slope, so its centre falls the height $h = s\sin\theta$. The weight does the work $Mgh$, and with @eq:rolling-energy
$$ Mgs\sin\theta = \tfrac12 Mv_\mathrm{cm}^2\left(1 + \frac{I_\mathrm{cm}}{MR^2}\right) . $$
Take the derivative with respect to time. On the left, $\mathrm{d}s/\mathrm{d}t = v_\mathrm{cm}$. On the right, $\mathrm{d}(v_\mathrm{cm}^2)/\mathrm{d}t = 2v_\mathrm{cm}a_\mathrm{cm}$. Divide by $Mv_\mathrm{cm}$:
$$ a_\mathrm{cm} = \frac{g\sin\theta}{1 + I_\mathrm{cm}/MR^2} . $$ {#eq:rolling-acceleration}
:::

::: lean der:rolling-acceleration
Lean checks this derivation from the energy at each time. The body has the mass $M > 0$, the radius $R \neq 0$ and the moment of inertia $I_\mathrm{cm} \ge 0$. The distance $s$, the speed $v_\mathrm{cm}$ and the acceleration $a_\mathrm{cm}$ of its centre come from one motion along the slope. Lean assumes that $Mgs\sin\theta = \tfrac12 Mv_\mathrm{cm}^2 + \tfrac12 I_\mathrm{cm}(v_\mathrm{cm}/R)^2$ at each time. It shows that @eq:rolling-acceleration holds at each time where $v_\mathrm{cm} \neq 0$. This is the condition of the step above where we divide by $Mv_\mathrm{cm}$.
:::

The acceleration is constant, and it is smaller than the acceleration $g\sin\theta$ of a block that slides without friction. The mass and the radius drop out. Only the shape counts, through the ratio $I_\mathrm{cm}/MR^2$. A body with its mass near the axis rolls fast, and a body with its mass at the rim rolls slowly, as @fig:rolling-a-vs-shape shows. Of all round bodies, a thin ring is the slowest, with $a = \tfrac12 g\sin\theta$. A solid ball of lead and a solid ball of wood reach the bottom together, and a large ring and a small ring do too.

::: figure fig:rolling-a-vs-shape {fig=m1-08-rolling-a-vs-shape width=1 interactive=rolling-a-vs-shape}
The acceleration of a body that rolls down a slope, as a fraction of $g\sin\theta$, against the ratio $I_\mathrm{cm}/MR^2$ of its shape. The four racers of the opening lie on the curve. A block that slides without friction is at the left end, at 1.
:::

This answers the question of the opening. The full can wins because the soup in it does not turn with the can. The soup is a liquid, and the wall of the can slides past it with little friction. In the short time of the race the wall cannot get the soup to turn, so the soup moves down the slope without a turn, like a block that slides without friction. Only the steel of the can turns. For a can of $\qty{0.45}{kg}$ with $\qty{0.05}{kg}$ of steel, $I_\mathrm{cm}/MR^2$ is only about 0.10, smaller than for a ball. The empty can is all steel, and most of the steel is in its wall, at the radius $R$: its ratio is about 0.87, close to that of a ring. A can of frozen soup turns as one body, close to a solid cylinder with the ratio 0.5, and it comes in after the ball.

::: example ex:ball-ring-race (A ball and a ring on a board)
A solid ball and a thin ring roll from rest down a board of length $L = \qty{1.0}{m}$ at the angle $\theta = \qty{10}{°}$ to the horizontal, as in @fig:predict-ball-ring. Find the time that each one takes and its speed at the end. Compare with a block that slides without friction.

*Solution.* Here $g\sin\theta = \const{g} \times \sin\qty{10}{°} = \qty{1.70}{m/s^2}$. With @eq:rolling-acceleration, the ball has $a = \const{g}\sin\qty{10}{°}/1.4 = \qty{1.22}{m/s^2}$, and the ring has $a = \const{g}\sin\qty{10}{°}/2 = \qty{0.852}{m/s^2}$. From rest, $L = \tfrac12 at^2$, so $t = \sqrt{2L/a}$:
$$ t_\text{ball} = \sqrt{\frac{2 \times \qty{1.0}{m}}{\qty{1.217}{m/s^2}}} = \qty{1.28}{s} , \qquad t_\text{ring} = \sqrt{\frac{2 \times \qty{1.0}{m}}{\qty{0.852}{m/s^2}}} = \qty{1.53}{s} . $$
The speeds at the end are $v = at$: $\qty{1.56}{m/s}$ for the ball and $\qty{1.31}{m/s}$ for the ring. The block has the full acceleration of $\qty{1.70}{m/s^2}$ found above, so $t = \qty{1.08}{s}$ and $v = \qty{1.85}{m/s}$.

*Check.* The answer to the Predict question of the opening: the ball wins by a quarter of a second, whatever the materials of the two bodies. The squares of the speeds are in the ratio $2 : 1.4 : 1$ for the block, the ball and the ring, the inverse of $1 + I_\mathrm{cm}/MR^2$. The ring has as much energy in its turn as in the motion of its centre, so its centre moves slowest.
:::

## The friction that rolling needs

What makes the body turn faster as it rolls down? The weight acts at the centre and has no torque about it. The normal force points at the centre, so it has no torque about it either. The friction is the only force with a torque about the centre, so a body on a slope without friction cannot start to turn. The friction must point up the slope, so that its torque speeds up the turn.

The second law along the slope, @eq:cm-motion, gives $Mg\sin\theta - F_f = Ma_\mathrm{cm}$. With @eq:rolling-acceleration,
$$ F_f = Mg\sin\theta - Ma_\mathrm{cm} = \frac{I_\mathrm{cm}/MR^2}{1 + I_\mathrm{cm}/MR^2}\,Mg\sin\theta . $$ {#eq:rolling-friction}
For a ball the friction is $\tfrac27$ of the part of the weight along the slope, and for a ring it is $\tfrac12$. The torque of the friction about the centre is $F_fR = I_\mathrm{cm}a_\mathrm{cm}/R = I_\mathrm{cm}\alpha$. This is the law of rotation $\tau = I\alpha$ about the centre of mass, which @sec:translation-and-rotation derives for a body whose centre moves.

The friction is static friction, because the contact point does not slide. Static friction can be at most $\mu_sF_N = \mu_sMg\cos\theta$, by @eq:static-friction. So the body rolls without slipping only if $F_f \le \mu_sMg\cos\theta$, that is if
$$ \tan\theta \le \mu_s\,\frac{1 + I_\mathrm{cm}/MR^2}{I_\mathrm{cm}/MR^2} . $$ {#eq:rolling-limit}
On a steeper slope the body slides and turns at the same time. A ring needs more friction than a ball on the same slope. On a board at $\qty{10}{°}$, a ball needs $\mu_s \ge 0.050$ and a ring needs $\mu_s \ge 0.088$. Wood, rubber and steel easily give that. On ice, a ball on a steep slope slides.

The static friction does no work on the rolling body, because its point of action does not move. It takes no energy away. It only moves energy from the motion of the centre into the turn: it slows the centre and speeds up the turn by the same amount of energy. This is why the energy method of @der:rolling-acceleration gives the right answer.

Real bodies lose a little energy as they roll. The body and the surface bend a little at the contact, and the bend uses some energy. This loss is called rolling resistance. For hard bodies on a hard board it is small, and @lab:rolling-race finds that it makes each time 1 to 3 percent longer.

::: check chk:rolling
1. A car moves at $\qty{20}{m/s}$. How fast does the top of a tyre move relative to the road? The bottom of the tyre?
2. A wheel of radius $\qty{0.30}{m}$ rolls without slipping at $\qty{6.0}{m/s}$. Find its angular velocity.
3. What part of the kinetic energy of a rolling solid cylinder is in its turn?
4. A solid cylinder and a thin pipe of the same mass and radius roll down the same slope from rest. Which one arrives first? What is the ratio of their accelerations?
5. A ball rolls down a slope without slipping. Does the friction of the slope do work on the ball? In which direction does the friction point?
:::
