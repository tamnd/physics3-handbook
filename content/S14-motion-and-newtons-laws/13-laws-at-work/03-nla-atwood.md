---
title: The Atwood machine
---

Drop a ball from a height of one metre, and it hits the floor in less than half a second. That is too fast to time with a pendulum that beats seconds. George Atwood met this problem in 1784. He wrote that over a small height the time of a free fall is too short to observe with care. A ball that rolls down a slope is slower, but its rolling and rubbing spoil the test [@atwood1784, pages 295 to 297]. His answer was a machine that slows the fall down without changing its kind. This section finds the acceleration of his machine and the tension in its string from the method of @sec:nla-method.

## Two masses over a pulley

An **Atwood machine** is two masses that hang from the two ends of one string over a pulley. In @fig:nla-atwood the masses are two bottles of water, of \qty{0.50}{kg} and \qty{0.60}{kg}. The heavier bottle goes down and pulls the lighter one up. The string does not stretch and stays tight, so in any time the two bottles move the same distance, one up and one down. They have the same speed at each moment and the same size of acceleration. The string and the pulley are light, and the pulley is smooth, so the tension is the same at both ends (@sec:spr-tension).

::: figure fig:nla-atwood {fig=s14-13-atwood width=1 interactive=nla-atwood}
The Atwood machine of @ex:nla-atwood-bottles. (a) Two bottles hang from a light string over a light smooth pulley; the heavier one speeds up downward. (b) The free-body diagram of the lighter bottle, with its axis up. (c) The free-body diagram of the heavier bottle, with its axis down. Compare the pull of the string with the weight in each diagram.
:::

In the moving version of the figure, you set the two masses. The bottles move, the arrows of the forces change, and the values of $a$ and $F_T$ follow.

Follow the method. *The bodies:* the two bottles, because each has its own acceleration. *The diagrams:* each bottle has two forces on it, the pull of the string $F_T$ up and its weight down. *The axes:* the lighter bottle rises, so its axis points up; the heavier bottle falls, so its axis points down. With these axes both bottles have the same positive acceleration $a$.

## The acceleration and the tension

::: derivation der:nla-atwood (The acceleration and the tension of an Atwood machine)
Two bodies of masses $m_1$ and $m_2$ hang from the two ends of a light string that does not stretch. The body $m_2$ is the heavier one, or the two are equal. The string runs over a light smooth pulley, and the air drag is too small to count. Then the tension $F_T$ is the same at both ends. The two bodies have accelerations of the same size $a$, $m_1$ up and $m_2$ down. Take the axis of $m_1$ up and the axis of $m_2$ down. By @eq:snd-second-law for each body,
$$ F_T - m_1 g = m_1 a , \qquad m_2 g - F_T = m_2 a . $$ {#eq:nla-atwood-pair}
Add the two equations. The tension drops out, and $m_2 g - m_1 g = (m_1 + m_2)\,a$. Divide by $m_1 + m_2$:
$$ a = \frac{(m_2 - m_1)\,g}{m_1 + m_2} . $$ {#eq:nla-atwood-a}
The first equation gives $F_T = m_1 g + m_1 a$. Put in $a$, and write $m_1 g$ over the same denominator:
$$ F_T = \frac{m_1 g\,(m_1 + m_2) + m_1 (m_2 - m_1)\,g}{m_1 + m_2} = \frac{2 m_1 m_2\, g}{m_1 + m_2} . $$ {#eq:nla-atwood-t}
:::

The two results need all the conditions of the derivation: a light string that does not stretch, a light smooth pulley, and no air drag. A real pulley has some mass and some friction at its axle, and both make the acceleration smaller. The lab at the end of this chapter measures this gap with two bottles over a broom handle.

@eq:nla-atwood-a reads like the second law for the whole system. The net pull on the system is the difference of the two weights, $(m_2 - m_1)g$. The mass that this pull must speed up is the whole mass, $m_1 + m_2$, because both bottles move. Atwood used the same two words: the moving force and the mass moved [@atwood1784, pages 303 to 305].

The tension lies between the two weights. The lighter bottle speeds up upward, so the string pulls it with more than its weight: $F_T = m_1 g + m_1 a$. The heavier bottle speeds up downward, so the string pulls it with less than its weight: $F_T = m_2 g - m_2 a$. A string that held up the full weight of the heavier bottle would stop it from falling.

## Two limiting cases

Do the formulas pass the tests of @sec:nla-method? Try two limiting cases. First, let the two masses be equal, $m_1 = m_2 = m$. Then @eq:nla-atwood-a gives $a = 0$, and @eq:nla-atwood-t gives $F_T = 2m^2 g/(2m) = mg$. The bottles balance, as two equal masses on a pan balance do, and the string holds up each weight. Both results are right.

Second, let $m_2$ be much larger than $m_1$, a full bottle against a bottle cap. Then $m_2 - m_1$ and $m_1 + m_2$ are both close to $m_2$, so $a$ comes close to $g$: the heavy bottle falls almost freely. The tension comes close to $2 m_1 g$, twice the weight of the light body. This pull gives the light body an acceleration of nearly $g$ upward, the same as that of the heavy one. Again both results make sense.

@fig:nla-atwood-graph shows both formulas between these two limits. The acceleration depends only on the ratio $m_2/m_1$: divide the top and the bottom of @eq:nla-atwood-a by $m_1$. It never reaches $g$, because $m_2 - m_1$ is always less than $m_1 + m_2$. An answer with $a > g$ for an Atwood machine is wrong.

::: figure fig:nla-atwood-graph {fig=s14-13-atwood-graph width=1}
The two results of @der:nla-atwood against the ratio of the masses. (a) The acceleration rises from zero for equal masses toward the dashed line $a = g$. (b) The tension for $m_1 = \qty{0.50}{kg}$ rises from $m_1 g$ toward the dashed line $2 m_1 g$. The dot in each panel is the pair of bottles of @ex:nla-atwood-bottles.
:::

## Two bottles

::: example ex:nla-atwood-bottles (Two bottles over a pulley)
Two bottles of water hang from a light string over a light smooth pulley, @fig:nla-atwood. Their masses are $m_1 = \qty{0.50}{kg}$ and $m_2 = \qty{0.60}{kg}$. Find the acceleration, the tension in the string, and the time the heavier bottle takes to fall \qty{1.0}{m} from rest.

Inputs: $m_1 = \qty{0.50}{kg}$, $m_2 = \qty{0.60}{kg}$, the fall $\Delta x = \qty{1.0}{m}$, $g = \const{g}$. The string is light and does not stretch, the pulley is light and smooth, and the air drag is too small to count.

Estimate: the difference of the masses, \qty{0.1}{kg}, is about a tenth of the whole mass, \qty{1.1}{kg}. So $a$ is about a tenth of $g$, near \qty{1}{m/s^2}. The tension lies between the two weights, about \qty{5}{N} and \qty{6}{N}.

By @eq:nla-atwood-a,
$$ a = \frac{(\qty{0.60}{kg} - \qty{0.50}{kg}) \times \const{g}}{\qty{1.10}{kg}} = \qty{0.8918}{m/s^2} \approx \qty{0.89}{m/s^2} . $$
By @eq:nla-atwood-t,
$$ F_T = \frac{2 \times \qty{0.50}{kg} \times \qty{0.60}{kg} \times \const{g}}{\qty{1.10}{kg}} = \qty{5.351}{N} \approx \qty{5.4}{N} . $$
The heavier bottle starts from rest, so @eq:acc-x gives $\Delta x = \frac{1}{2} a t^2$, and
$$ t = \sqrt{\frac{2\,\Delta x}{a}} = \qty{1.498}{s} \approx \qty{1.5}{s} . $$

Units: $\mathrm{kg} \times \mathrm{m/s^2} / \mathrm{kg} = \mathrm{m/s^2}$; $\mathrm{kg} \times \mathrm{kg} \times \mathrm{m/s^2} / \mathrm{kg} = \mathrm{kg\,m/s^2} = \mathrm{N}$; and the time comes out in seconds, as in @ex:nla-bucket.

Check: the tension, \qty{5.351}{N}, lies between the weights $m_1 g = \qty{4.905}{N}$ and $m_2 g = \qty{5.886}{N}$. Each bottle obeys its own equation: for the lighter one, $\qty{5.351}{N} - \qty{4.905}{N} = \qty{0.446}{N}$, and $m_1 a = \qty{0.50}{kg} \times \qty{0.8918}{m/s^2} = \qty{0.446}{N}$. The masses are close to equal, the first limiting case, so $a$ is small. A free fall of \qty{1.0}{m} takes \qty{0.452}{s}, so the machine makes the fall more than three times as long.
:::

## Atwood's own machine

Atwood built his machine to test the laws of motion by experiment, @fig:nla-atwood-1784. Two equal boxes, A and B, hang from a fine silk line over a wheel. The axle of the wheel rests on four friction wheels, so that it turns with almost no friction [@atwood1784, page 299]. With the boxes balanced, he laid a small weight on box A as the moving force. He also measured how hard the wheels are to set turning. He counted them as an extra mass in the mass moved [@atwood1784, pages 301 and 302].

::: figure fig:nla-atwood-1784 {fig=s14-13-atwood-1784 width=0.9}
Atwood's machine, redrawn as plain lines from the plate at the end of his book [@atwood1784]. Box A falls beside a tall scale, and box B rises. The stage stops box A, and the ring can lift a small rod off it on the way down. A pendulum that hangs from the top beats seconds.
:::

In one of his trials, the moving force is one small weight and the mass moved is 64 of these weights, so $a = g/64$. Box A then falls 3 inches in the first second, 12 inches in two seconds and 27 inches in three seconds [@atwood1784, page 318]. The distances grow as the square of the time, as @eq:acc-x says for a fall from rest. Check them with @eq:nla-atwood-a: $a = \const{g}/64 = \qty{0.1533}{m/s^2}$, and in one second box A falls $\frac{1}{2} a t^2 = \qty{0.0766}{m}$, which is 3.02 inches.

How do you time a fall of a few seconds with no stopwatch? Atwood timed each fall by ear. A stage on the scale stops box A at a chosen mark. He listened for the stroke of the box on the stage and the beat of the pendulum at the same moment [@atwood1784, pages 307 and 308]. He could also take the moving force away partway down. The weight on box A was then a flat rod, and a ring on the scale lifted it off as box A passed. With no net force left, box A moved on at a steady speed, as the first law says. The distance in the next few seconds gave the speed that it had reached [@atwood1784, pages 309 to 311].

::: check chk:nla-atwood
1. Why do the two bottles of an Atwood machine have accelerations of the same size?
2. Why is the tension the same at both ends of the string?
3. What do $a$ and $F_T$ become when the two masses are equal?
4. Can an Atwood machine give an acceleration larger than $g$? Give the reason.
5. In @ex:nla-atwood-bottles, why is the tension less than the weight of the heavier bottle?
:::
