---
title: Impulse and momentum
---

A truck and a bicycle roll toward you at the same speed. Both are hard to stop, but the truck is much harder: you need a larger force, or the same force for a longer time. A tennis ball and a cricket ball come at you with the same mass, and the faster one is harder to stop. The quantity that measures "how hard to stop" grows with the mass and with the velocity. Newton called it the quantity of motion [@newton1999, Definition 2]. We call it momentum.

::: definition def:momentum (Momentum)
The **momentum** of a body of mass $m$ that moves with velocity $\mathbf{v}$ is the vector
$$ \mathbf{p} = m\mathbf{v}. $$ {#eq:momentum}
Its SI unit is the kilogram metre per second, kg m/s. The total momentum of a system of bodies is the vector sum $\mathbf{p}_\text{tot} = \sum_i m_i\mathbf{v}_i$ of the momenta of its bodies.
:::

Momentum is a vector, with the direction of the velocity. A car of $1200\ \mathrm{kg}$ at $20\ \mathrm{m/s}$ due east has a momentum of $24\,000\ \mathrm{kg\,m/s}$ due east. The same car at the same speed due west has the opposite momentum, and the sum of the two is zero. In one dimension we write $p = mv$, and the sign of $p$ gives the direction.

## The second law in terms of momentum

The second law says $\mathbf{F}_\text{net} = m\mathbf{a} = m\,\mathrm{d}\mathbf{v}/\mathrm{d}t$. When the mass of the body does not change, we can move $m$ inside the derivative:
$$ \mathbf{F}_\text{net} = \frac{\mathrm{d}(m\mathbf{v})}{\mathrm{d}t} = \frac{\mathrm{d}\mathbf{p}}{\mathrm{d}t}. $$ {#eq:second-law-momentum}
The net force on a body is the rate of change of its momentum. This is the form in which Newton stated the law [@newton1999, Law 2]. For a body of fixed mass it says nothing new, but it points to a new question. A force acts for a time. What does it do to the momentum in that time, if we do not know its value at each instant?

## Impulse

Integrate @eq:second-law-momentum over the time from $t_1$ to $t_2$. The left side gives the integral of the force over the time, and the right side gives the change of momentum. The integral on the left has its own name.

::: definition def:impulse (Impulse)
The **impulse** of a force $\mathbf{F}(t)$ that acts from the time $t_1$ to the time $t_2$ is
$$ \mathbf{J} = \int_{t_1}^{t_2} \mathbf{F}(t)\,\mathrm{d}t. $$ {#eq:impulse}
Its SI unit is the newton second, N s, which is the same unit as kg m/s.
:::

::: derivation der:impulse-momentum (Impulse and momentum)
Let $\mathbf{F}_\text{net}(t)$ be the net force on a body of fixed mass from $t_1$ to $t_2$. Then the change of the momentum of the body is the impulse of the net force:
$$ \mathbf{p}(t_2) - \mathbf{p}(t_1) = \int_{t_1}^{t_2} \mathbf{F}_\text{net}(t)\,\mathrm{d}t. $$ {#eq:impulse-momentum}
:::

::: proof
By @eq:second-law-momentum, $\mathbf{p}(t)$ is a function whose derivative is $\mathbf{F}_\text{net}(t)$. Take one component, say $p_x$, with $\mathrm{d}p_x/\mathrm{d}t = F_{\text{net},x}$. The fundamental theorem of calculus (math3:N1, Chapter 11) gives $\int_{t_1}^{t_2} F_{\text{net},x}\,\mathrm{d}t = p_x(t_2) - p_x(t_1)$. The same step holds for the $y$ and the $z$ components, and the three equations together are @eq:impulse-momentum.
:::

In one dimension the impulse is the area under the graph of $F_x$ against $t$, with the area below the axis counted as negative. The force in a collision rises and falls in a few milliseconds, and we seldom know its shape. The theorem says that the shape does not matter for the momentum: only the area does. A tall narrow pulse and a low wide pulse with the same area give the same change of momentum. @fig:force-time-crash shows the pulse of a seat belt in a car crash.

::: figure fig:force-time-crash {fig=m1-05-force-time-crash width=1}
The force of a seat belt on a person of $75\ \mathrm{kg}$ in a crash at $50\ \mathrm{km/h}$, as a smooth pulse of $0.10\ \mathrm{s}$. The shaded area is the impulse, $1042\ \mathrm{N\,s}$. The dashed rectangle has the same area and the same base; its height is the average force, $10.4\ \mathrm{kN}$.
:::

The *average force* of a pulse is the constant force that gives the same impulse in the same time:
$$ \mathbf{F}_\text{avg} = \frac{\mathbf{J}}{\Delta t} = \frac{\Delta\mathbf{p}}{\Delta t}. $$ {#eq:average-force}
In @fig:force-time-crash it is the height of the rectangle with the same area as the pulse. The peak of the pulse is higher than the average. For the smooth pulse of the figure, half a period of a sine, the peak is $\pi/2$ times the average.

::: example ex:kick-impulse (The force of a kick)
A football of mass $0.43\ \mathrm{kg}$ lies at rest. A kick sends it off at $25\ \mathrm{m/s}$, and the foot touches the ball for $8.0\ \mathrm{ms}$. The change of momentum is $\Delta p = m v = (0.43\ \mathrm{kg})(25\ \mathrm{m/s}) = 10.75\ \mathrm{kg\,m/s}$, so the impulse of the foot is $J = 10.8\ \mathrm{N\,s}$. The average force is
$$ F_\text{avg} = \frac{J}{\Delta t}. $$
With the numbers, $F_\text{avg} = 10.75\ \mathrm{N\,s}/0.0080\ \mathrm{s} = 1.3\ \mathrm{kN}$. The weight of the ball is $(0.43\ \mathrm{kg})(9.81\ \mathrm{m/s^2}) = 4.2\ \mathrm{N}$, so the foot pushes with about 320 times the weight of the ball. The impulse of the weight during the contact is $(4.2\ \mathrm{N})(0.0080\ \mathrm{s}) = 0.034\ \mathrm{N\,s}$, which is 0.3 percent of $J$, so we can leave the weight out.
:::

A force plate measures a force-time curve as a list of samples. @fig:impulse-area shows such a record of the kick, with one sample each $\Delta t = 0.5\ \mathrm{ms}$. To find the impulse we add the areas of the trapezoids between the samples (math3:N1, Chapter 10):
$$ J \approx \sum_k \frac{F_k + F_{k+1}}{2}\,\Delta t. $$ {#eq:trapezoid-impulse}
Each sample has a standard uncertainty of $60\ \mathrm{N}$. The 15 inner samples each enter the sum with the weight $\Delta t$, and their errors are independent, so the uncertainty of $J$ is $\Delta t \cdot 60\ \mathrm{N} \cdot \sqrt{15} = 0.12\ \mathrm{N\,s}$. The record gives $J = (10.8 \pm 0.1)\,\mathrm{N\,s}$, in agreement with $m v = 10.75\ \mathrm{N\,s}$.

::: figure fig:impulse-area {fig=m1-05-impulse-area width=1}
A force-time record of the kick of @ex:kick-impulse, one sample each $0.5\ \mathrm{ms}$, with error bars of one standard uncertainty. The trapezoids under the samples add to the impulse, $(10.8 \pm 0.1)\,\mathrm{N\,s}$. The dashed curve is the model from which the record is computed; the dashed line is the average force. A force plate in a sports laboratory records curves of this shape.
:::

## Impulse is a vector

When a force changes the direction of motion, the impulse points along the change of momentum, which can differ from both velocities. Draw the momenta before and after from one point; the impulse is the arrow from the tip of the first to the tip of the second.

::: example ex:bat-impulse (A ball off a bat)
A baseball of mass $0.145\ \mathrm{kg}$ arrives horizontally at $40\ \mathrm{m/s}$ and leaves the bat at $45\ \mathrm{m/s}$, back toward the pitcher and $30^\circ$ above the horizontal. Take $x$ toward the pitcher and $y$ up. Before the hit, $\mathbf{p}_1 = (-5.80\ \mathrm{kg\,m/s}, 0)$. After it,
$$ \mathbf{p}_2 = m v_2\,(\cos 30^\circ, \sin 30^\circ). $$
With $m v_2 = (0.145\ \mathrm{kg})(45\ \mathrm{m/s}) = 6.53\ \mathrm{kg\,m/s}$, this is $\mathbf{p}_2 = (5.65\ \mathrm{kg\,m/s}, 3.26\ \mathrm{kg\,m/s})$. The impulse of the bat is $\mathbf{J} = \mathbf{p}_2 - \mathbf{p}_1 = (11.45\ \mathrm{N\,s}, 3.26\ \mathrm{N\,s})$. Its size is $\sqrt{11.45^2 + 3.26^2}\,\mathrm{N\,s} = 11.9\ \mathrm{N\,s}$, and it points $\arctan(3.26/11.45) = 15.9^\circ$ above the horizontal. The bat touches the ball for about $1\ \mathrm{ms}$, so the average force is about $12\ \mathrm{kN}$, the weight of a small car.
:::

@fig:bat-impulse draws the momenta of @ex:bat-impulse in this way.

::: figure fig:bat-impulse {fig=m1-05-bat-impulse width=1}
A ball off a bat. (a) The velocities before and after the hit. (b) The momenta drawn from one point. The impulse of the bat is the arrow from the tip of $\mathbf{p}_1$ to the tip of $\mathbf{p}_2$; it points neither along the old velocity nor along the new one.
:::

## Crashes and airbags

A car at $50\ \mathrm{km/h}$, which is $13.9\ \mathrm{m/s}$, hits a wall. A person of $75\ \mathrm{kg}$ inside must lose a momentum of $(75\ \mathrm{kg})(13.9\ \mathrm{m/s}) = 1042\ \mathrm{kg\,m/s}$, whatever the car and the belts do. The impulse is fixed. The only choice is the time over which it acts, and by @eq:average-force a longer time means a smaller force.

The car is built to make that time long. Its front crushes by more than half a metre (a crumple zone), and the belt stretches a little. Together they stop the body in about $0.10\ \mathrm{s}$, as in @fig:force-time-crash. The average force is then $1042\ \mathrm{N\,s}/0.10\ \mathrm{s} = 10.4\ \mathrm{kN}$, about 14 times the weight of the person, spread over the chest and the hips by a wide belt.

The head is not held by the belt. Its mass is about $5\ \mathrm{kg}$, so it must lose $69\ \mathrm{kg\,m/s}$. If it hits the steering wheel, it stops in about $6\ \mathrm{ms}$, and the average force is $11.6\ \mathrm{kN}$. An airbag stops the head over about $60\ \mathrm{ms}$, and the average force falls to $1.16\ \mathrm{kN}$. @fig:airbag-curves shows the two pulses. They have equal areas, and the airbag pulse is ten times lower and ten times longer. The same idea makes you bend your knees when you land from a jump.

::: figure fig:airbag-curves {fig=m1-05-airbag-curves width=1}
The force on the head of a person in a crash at $50\ \mathrm{km/h}$: on a steering wheel (solid) and on an airbag (dashed). The two pulses have the same area, $69\ \mathrm{N\,s}$, so they give the head the same change of momentum. The airbag stretches the time by a factor of 10 and divides the force by 10.
:::

The result @der:impulse-momentum is exact for a body of fixed mass in Newtonian mechanics. The average force, though, hides the peak, and the peak and the area of contact decide an injury. A model with a smooth pulse gives the peak only to a factor of about 2. The pulse of a real crash test has sharp spikes, and the next chapter reads one from data.

::: check chk:impulse-momentum
1. A hockey puck of mass $0.16\ \mathrm{kg}$ at rest receives an impulse of $4.0\ \mathrm{N\,s}$. How fast does it move?
2. A tennis ball of mass $0.057\ \mathrm{kg}$ hits a wall at $20\ \mathrm{m/s}$ and bounces straight back at $15\ \mathrm{m/s}$. Find the impulse of the wall on the ball, with its direction.
3. A glass falls from a table. It breaks on tiles but not on a thick carpet. Explain why with the impulse.
:::
