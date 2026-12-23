---
title: Stacked balls
---

Hold a ping-pong ball on top of a basketball and drop the two together. The basketball bounces from the floor and at once hits the ping-pong ball, which still moves down. The small ball flies up far above the height of the drop. M1 has this experiment as an exercise for elastic collisions of points (M1, Chapter 7). In the limit of a top ball with almost no mass, it leaves at three times its speed of arrival and rises to nine times the height of the drop. Here we add the losses of real balls and the drag of the air.

::: figure fig:bnc-stack {fig=b1-03-stack width=1}
Two stacked balls in three frames. (a) The balls fall together and reach the floor at the speed $v$. (b) The large ball has bounced from the floor and moves up at $ev$; the small ball still moves down at $v$. (c) After their collision the small ball moves up fast and the large ball moves up slowly. A small gap between the balls is drawn to show the order of the collisions.
:::

## Two collisions in a row

Let the large ball have the mass $M$ and the small ball the mass $m$, and write $r = m/M$. Both fall from the height $h$ and reach the floor at the speed $v = \sqrt{2gh}$. Take the simplest model: the large ball bounces from the floor first, and only then does it hit the small ball (@fig:bnc-stack). Let both collisions have the same coefficient of restitution $e$.

::: derivation der:bnc-stack (The speed of the top ball)
After the bounce from the floor the large ball moves up at $ev$. The small ball moves down at $v$. Count up as positive and use the final velocity of @eq:collision-e for the small ball, with $v_{1\mathrm{i}} = ev$ for the large ball and $v_{2\mathrm{i}} = -v$ for the small one:
$$ v_\mathrm{top} = \frac{M\,ev - m v + eM\,(ev + v)}{M + m} . $$
Divide the top and the bottom by $M$:
$$ v_\mathrm{top} = \frac{e(2 + e) - r}{1 + r}\,v . $$ {#eq:bnc-stack}
With no air, the small ball rises above the point of the collision to the height $v_\mathrm{top}^2/(2g)$, which is
$$ H = \left(\frac{e(2 + e) - r}{1 + r}\right)^2 h . $$ {#eq:bnc-stack-height}
:::

For elastic balls, $e = 1$, @eq:bnc-stack gives $v_\mathrm{top} = (3 - r)v/(1 + r)$, and in the limit $r \to 0$ this is the $3v$ of M1. The reason is the relative speed. The small ball meets the large one at the relative speed $2v$, and an elastic collision reverses the relative velocity. The large ball hardly changes its speed, so the small ball leaves at $v + 2v = 3v$.

@fig:bnc-stack-ratio shows @eq:bnc-stack-height against the ratio of the masses for three values of $e$. The height falls fast as $e$ falls, because $e$ enters twice, once at the floor and once between the balls, and the speed is then squared.

::: figure fig:bnc-stack-ratio {fig=b1-03-stack-ratio width=0.8 interactive=bnc-stack}
The height $H$ of the top ball, as a multiple of the drop height $h$, against the mass ratio $r = m/M$, from @eq:bnc-stack-height with no air. The three curves are for $e = 1$, $0.9$ and $0.8$. At $r = 0$ they start at $9$, $6.81$ and $5.02$. At $r = 1$ the elastic top ball rises to $h$ again, as if it had bounced from the floor. In the moving figure, sliders set $r$ and $e$. The speeds after the collision and the height of the top ball change with them.
:::

::: example ex:bnc-pingpong (A ping-pong ball on a basketball)
A ping-pong ball of $\qty{2.7}{g}$ [@ittf2022] sits on a basketball of $\qty{600}{g}$, and the two fall from $h = \qty{1.00}{m}$. How high does the ping-pong ball rise if both collisions are elastic, and if both have $e = 0.8$? Neglect the air first.

*Estimate.* The ratio of the masses is small, so the elastic ball should rise to nearly $9h$, about $\qty{9}{m}$. With $e = 0.8$ the factor $3$ becomes about $0.8 \times 2.8 = 2.24$, and the height about $5h$.

*Solution.* Here $r = 2.7/600 = 0.0045$. For $e = 1$, @eq:bnc-stack gives
$$ \frac{v_\mathrm{top}}{v} = \frac{3 - 0.0045}{1.0045} = 2.982 , \qquad H = 2.982^2 \times \qty{1.00}{m} = \qty{8.89}{m} . $$
For $e = 0.8$, $e(2 + e) = 2.24$, and
$$ \frac{v_\mathrm{top}}{v} = \frac{2.24 - 0.0045}{1.0045} = 2.225 , \qquad H = 2.225^2 \times \qty{1.00}{m} = \qty{4.95}{m} . $$

*Check.* The speed at the floor is $v = \sqrt{2 \times \const{g} \times \qty{1.00}{m}} = \qty{4.43}{m/s}$, so the elastic top ball leaves at $\qty{13.2}{m/s}$, and $(\qty{13.2}{m/s})^2/(2\const{g}) = \qty{8.9}{m}$. The large ball keeps $0.982$ of its speed: the light ball takes little of its energy.
:::

## Why a real stack does less

Try the experiment outdoors and the ping-pong ball rises a few metres, not nine. The model leaves out four things.

- *Energy losses.* A basketball and a ping-pong ball each lose energy at a bounce, so $e < 1$ in both collisions. @ex:bnc-pingpong shows that $e = 0.8$ cuts the height nearly in half.
- *The air.* A ping-pong ball is light and large. Its terminal speed is only $v_t = \qty{8.38}{m/s}$ (@sec:kck-flight-without-air), and the top ball leaves faster than that. On the way up both gravity and the drag slow it.
- *The order of the collisions.* A basketball stays on the floor for some milliseconds. The ping-pong ball may hit it before it has left the floor. Then the three bodies push on each other at once, and the simple sum of two collisions does not hold.
- *The aim.* The balls must be exactly one above the other. A small offset sends the top ball off to the side, and some of its speed goes along the ground.

The height of a rise with drag is @eq:bnc-rise-drag of @sec:bnc-measuring-e, with the speed $v_0$ at the start of the rise in place of $v'$. For the elastic ping-pong ball of @ex:bnc-pingpong, $v_0 = \qty{13.21}{m/s}$ and $v_0^2/v_t^2 = 2.485$, so $H = \qty{3.579}{m} \times \ln 3.485 = \qty{4.47}{m}$. The air takes half of the height. With $e = 0.8$ and the air, $v_0 = \qty{9.86}{m/s}$ and $H = \qty{3.11}{m}$. The order of the collisions and the aim take more height still.

## Three balls

Put a third, still smaller ball on top. In the limit of mass ratios near zero and elastic balls, the middle ball leaves at $3v$, and it meets the top ball, which still moves down at $v$. Their relative speed is $4v$, so the top ball leaves at $3v + 4v = 7v$ and rises to $49h$. With $n$ balls the top one leaves at $(2^n - 1)v$. The losses of real balls grow with each collision, so a real stack of three balls does far less than $49h$.

The stack shows how a large, slow body can pass its speed to a small one. The large body moves on at nearly its old speed, and the small one leaves at the speed of the large one plus the relative speed reversed. The same rule of the relative speed sets the speed of a ball that leaves a moving bat or racket, which @sec:bnc-bats-and-rackets treats.

::: check chk:bnc-stacked-balls
1. In the elastic limit $r \to 0$, why does the top ball leave at $3v$ and not at $2v$?
2. Two balls of equal mass, $r = 1$, are dropped one on the other. With $e = 1$, how high does the top ball rise?
3. A stack of two elastic balls with $r \to 0$ falls from $\qty{0.50}{m}$. How high does the top ball rise with no air?
:::
