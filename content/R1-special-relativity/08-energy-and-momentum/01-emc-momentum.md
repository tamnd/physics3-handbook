---
title: Momentum that is conserved in every frame
---

In Newton's mechanics the momentum of a body is $m\mathbf{u}$, and the total momentum of bodies that only push on each other stays the same. The law holds in every frame of Galileo, because velocities add by simple sums. In relativity velocities add by @eq:lrt-add-across, and the sums no longer match. @sec:fvc-four-momentum took the space part of the four-momentum as the momentum, because a law written with four-vectors holds in every frame. This section lets a collision choose the momentum instead. The argument is that of Lewis and Tolman [@lewis1909].

## A glancing collision

Alice rests in the frame $S$, and Bob rests in the frame $S'$, which moves at the speed $v$ along the $x$ axis of $S$. Each has a ball, and the two balls are equal. Alice throws her ball $A$ along $+y$ at the speed $u$. Bob throws his ball $B$ along $-y'$ at the same speed $u$, by his own clocks and rods. The balls meet, touch and bounce back. Alice sees her ball come straight back along $-y$ at the speed $u$.

The setup is symmetric. Turn the picture of $S$ by half a turn, and it becomes the picture of $S'$, with the roles of the balls swapped. So Bob sees his ball come straight back along $+y'$ at the speed $u$. Each ball keeps the $x$ part of its velocity, since the push between the balls acts along $y$.

Alice measures the velocity of Bob's ball with @eq:lrt-add-across. In $S'$ ball $B$ has $u'_x = 0$ and $u'_y = \mp u$, so in $S$ it has

$$
u_x = v, \qquad u_y = \mp \frac{u}{\gamma_v} ,
$$ {#eq:emc-ball-b}

with $\gamma_v = 1/\sqrt{1 - v^2/c^2}$. Ball $B$ moves across more slowly than ball $A$, by the factor $1/\gamma_v$, because Bob's clocks run slow in $S$. @fig:emc-collision shows the velocities for $u = 0.5c$ and $v = 0.6c$. Ball $A$ has the velocity $(0, 0.5c)$ before the collision, and ball $B$ has $(0.6c, -0.4c)$.

::: figure fig:emc-collision {fig=r1-08-collision width=1 interactive=emc-collision}
The velocities of two equal balls in a glancing collision, with $u = 0.5c$ and $v = 0.6c$, drawn from one point, in units of $c$. Solid arrows are before the collision, dashed arrows after it. (a) In Alice's frame $S$, ball $A$ goes up at $0.5c$ and comes back down. Ball $B$ moves at $(0.6, -0.4)$ and leaves at $(0.6, 0.4)$. (b) In Bob's frame $S'$, the same collision turned by half a turn, with the roles of $A$ and $B$ swapped.
:::

Count the momentum of Newton along $y$ in $S$. Ball $A$ changes it by $m(-0.5c) - m(0.5c) = -1.0\,mc$. Ball $B$ changes it by $m(0.4c) - m(-0.4c) = +0.8\,mc$. The total changes by $-0.2\,mc$. In $S$ the momentum of Newton is not conserved, and by the symmetry it is not conserved in $S'$ either. Some other momentum must take its place.

## The momentum that works

Let the momentum of a body that moves at the velocity $\mathbf{u}$ be $f(u)\,m\mathbf{u}$. The factor $f$ depends on the speed $u$ but not on the direction, since space has no preferred direction. At low speed the momentum must be Newton's, so $f(0) = 1$.

::: derivation der:emc-momentum (The momentum from the collision)
Let $w$ be the speed of ball $B$ in $S$. By @eq:emc-ball-b, $w^2 = v^2 + u^2/\gamma_v^2$, before and after the collision. In $S$ ball $A$ changes its momentum along $y$ by $-2f(u)\,mu$. Ball $B$ changes it by $+2f(w)\,mu/\gamma_v$. The total must not change, so

$$
f(u) = \frac{f(w)}{\gamma_v} .
$$

This holds for every $u$. Let $u$ go to zero. Then $f(u)$ goes to 1, and $w$ goes to $v$, so $1 = f(v)/\gamma_v$. The factor is the Lorentz factor of the speed, $f(v) = \gamma_v$.

Check it at any $u$. With $f = \gamma$, the condition reads $\gamma_u = \gamma_w/\gamma_v$. The speed of $B$ gives

$$
1 - \frac{w^2}{c^2} = 1 - \frac{v^2}{c^2} - \frac{u^2}{c^2}\left( 1 - \frac{v^2}{c^2} \right) = \left( 1 - \frac{v^2}{c^2} \right)\left( 1 - \frac{u^2}{c^2} \right) .
$$

Take the square root and invert it, and $\gamma_w = \gamma_v \gamma_u$. This is @eq:fvc-gamma-product with $u'_x = 0$. So $\gamma_w/\gamma_v = \gamma_u$, and the condition holds at every speed.
:::

The momentum of a body of mass $m$ that moves at the velocity $\mathbf{u}$ is therefore

$$
\mathbf{p} = \gamma_u m\mathbf{u} = \frac{m\mathbf{u}}{\sqrt{1 - u^2/c^2}} .
$$ {#eq:emc-momentum}

This is the relativistic momentum of Q1 Chapter 2, and the space part of the four-momentum of @eq:fvc-four-momentum. For the balls of @fig:emc-collision, $\gamma_u = 1/\sqrt{0.75} = 1.1547$ and $\gamma_w = 1.25 \times 1.1547 = 1.4434$. Ball $A$ changes its momentum along $y$ by $-2 \times 1.1547 \times 0.5\,mc = -1.1547\,mc$. Ball $B$ changes it by $+2 \times 1.4434 \times 0.4\,mc = +1.1547\,mc$. The total is conserved. Since @eq:emc-momentum is the space part of a four-vector, a sum that is conserved in one frame is conserved in all of them (@sec:fvc-four-momentum).

The factor $\gamma_u$ belongs to the momentum. The mass $m$ is the same number at every speed. @fig:emc-curves shows that $p/mc = \beta_u\gamma_u$, with $\beta_u = u/c$, follows Newton's $\beta_u$ at low speed and grows without bound as $u$ nears $c$.

## Newton's momentum and the middle frame

In a frame that moves at the speed $c/3$ along $x$, the two balls move at $c/3$ in opposite directions along $x$. The two velocities of $0.333c$ add to $0.6c$ by @eq:lrt-add, as they should. In that middle frame the two balls are mirror images of each other. Their velocities along $y$ are equal and opposite, before and after. So the momentum of Newton is conserved there, by the symmetry. In any other frame along $x$ it fails. In the moving figure of @fig:emc-collision you can slide the frame from $S$ to $S'$ and watch the sum of Newton's momenta change sign at $c/3$. The sum of $\gamma_u m u_y$ stays zero all the way.

## Force and momentum

Newton wrote his second law as the rate of change of the momentum, $\mathbf{F} = d\mathbf{p}/dt$. In relativity the law keeps this form, with the momentum of @eq:emc-momentum. A constant force then makes the momentum grow in proportion to the time, $p = Ft$ from rest. The speed follows by solving @eq:emc-momentum for $u$:

$$
\frac{u}{c} = \frac{p}{\sqrt{p^2 + m^2c^2}} = \frac{Ft}{\sqrt{F^2t^2 + m^2c^2}} .
$$ {#eq:emc-constant-force}

The momentum grows without limit, while the speed stays below $c$.

::: example ex:emc-push (An electron pushed by a field)
An electric field of \qty{1}{MV/m} pushes an electron along $x$ from rest. Find its speed after \qty{1}{ns} and after \qty{10}{ns}, and compare with Newton.

*Solution.* The force is $eE$, which raises the energy of the electron by \qty{1}{MeV} for each metre. In the time $t$ the product $pc$ grows by $Fct = \qty{1}{MeV/m} \times \qty{0.29979}{m/ns} \times t$. After \qty{1}{ns}, $pc = \qty{0.29979}{MeV}$. The electron has $mc^2 = \qty{0.51100}{MeV}$, so by @eq:emc-constant-force $u/c = 0.29979/\sqrt{0.29979^2 + 0.51100^2} = 0.29979/0.59245 = 0.50602$. Newton gives $u/c = p/mc = 0.29979/0.51100 = 0.58668$. After \qty{10}{ns}, $pc = \qty{2.9979}{MeV}$ and $u/c = 2.9979/3.0412 = 0.98578$, while Newton gives $5.8668$.

*Check.* At first the two speeds agree. After one nanosecond Newton is already 16% too fast, and after ten he is faster than light. The momentum is the same in both theories, $Ft$; the speed that goes with it is not.
:::

::: check chk:emc-momentum
1. In the collision of @fig:emc-collision, Bob throws his ball at $0.3c$ instead, with $v = 0.6c$ as before. Find the velocity of ball $B$ in $S$ before the collision.
2. Find the momentum of a proton at $0.6c$ in MeV/$c$, and the momentum Newton would give it.
3. Why does the derivation let $u$ go to zero, and why is the result still good at large $u$?
4. A constant force acts on a body from rest. Does its momentum have an upper limit? Does its speed?
:::
