---
title: Impulse and momentum
---

A truck and a bicycle roll toward you at the same speed. Both are hard to stop, but the truck is much harder: you need a larger force, or the same force for a longer time. Now two equal balls fly toward you, one fast and one slow. The fast one is harder to stop. So a quantity that measures "how hard to stop" must grow with the mass and with the velocity, and the simplest one is their product. Newton called it the quantity of motion [@newton1999, Definition 2]. We call it momentum.

::: definition def:momentum (Momentum)
The **momentum** of a body of mass $m$ that moves with velocity $\mathbf{v}$ is the vector
$$ \mathbf{p} = m\mathbf{v}. $$ {#eq:momentum}
Its SI unit is the kilogram metre per second, kg m/s. The [total momentum]{.idx} of a system of bodies is the vector sum $\mathbf{p}_\text{tot} = \sum_i m_i\mathbf{v}_i$ of the momenta of its bodies.
:::

::: lean def:momentum
Lean defines the momentum of a body of mass $m$ with the velocity $\mathbf{v}$ as $m\mathbf{v}$, as in @eq:momentum. The velocity is a vector in a space of any dimension, so the same definition is good on a line, in a plane and in space.
:::

Momentum is a vector, with the direction of the velocity, and the direction matters as soon as we add. A car of $\qty{1200}{kg}$ at $\qty{20}{m/s}$ due east has a momentum of $\qty{24000}{kg m/s}$ due east. The same car at the same speed due west has the opposite momentum. The sum of the two is zero, although neither car is at rest. In one dimension we write $p = mv$, and the sign of $p$ gives the direction.

## The second law in terms of momentum

A force changes the velocity of a body, so it changes the momentum too. The second law tells us how fast. It says $\mathbf{F}_\text{net} = m\mathbf{a} = m\,\mathrm{d}\mathbf{v}/\mathrm{d}t$, and when the mass of the body does not change, we can move $m$ inside the derivative:
$$ \mathbf{F}_\text{net} = \frac{\mathrm{d}(m\mathbf{v})}{\mathrm{d}t} = \frac{\mathrm{d}\mathbf{p}}{\mathrm{d}t}. $$ {#eq:second-law-momentum}
The net force on a body is the rate of change of its momentum. Newton stated the law in this form [@newton1999, Law 2]. For a body of fixed mass it says nothing new, but it points to a new question. A force acts for a time. What does it do to the momentum in that time, if we do not know its value at each instant?

## Impulse

The question is about a whole stretch of time, not one instant. So we add up the changes of all the short times in it: we integrate @eq:second-law-momentum from $t_1$ to $t_2$. The left side gives the integral of the force over the time, and the right side gives the change of momentum. The integral on the left has its own name.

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

::: lean def:impulse
Lean defines the impulse as the integral @eq:impulse of the force from $t_1$ to $t_2$. The force is a vector function of the time, in a space of any dimension.
:::

::: lean der:impulse-momentum
Lean checks @eq:impulse-momentum for a body of fixed mass $m$ that obeys the second law, $\mathbf{F}_\text{net} = m\mathbf{a}$ at each time. It assumes that the net force has an integral from $t_1$ to $t_2$.
:::

In one dimension the impulse is the area under the graph of $F_x$ against $t$, with the area below the axis counted as negative. This answers our question. The force in a collision rises and falls in a few milliseconds, and we seldom know its shape. But the shape does not matter for the momentum: only the area does. A tall narrow pulse and a low wide pulse with the same area give the same change of momentum. @fig:force-time-crash shows the pulse of a seat belt in a car crash.

::: figure fig:force-time-crash {fig=m1-05-force-time-crash width=1}
The force of a seat belt on a person of $\qty{75}{kg}$ in a crash at $\qty{50}{km/h}$, as a smooth pulse of $\qty{0.10}{s}$. The shaded area is the impulse, $\qty{1042}{N s}$. The dashed rectangle has the same area and the same base; its height is the average force, $\qty{10.4}{kN}$.
:::

Often we want one number for the force, not a whole curve. The *[average force]{.idx}* of a pulse is the constant force that gives the same impulse in the same time:
$$ \mathbf{F}_\text{avg} = \frac{\mathbf{J}}{\Delta t} = \frac{\Delta\mathbf{p}}{\Delta t}. $$ {#eq:average-force}
In @fig:force-time-crash it is the height of the rectangle with the same area as the pulse. The peak of the pulse is higher than the average. For the smooth pulse of the figure, half a period of a sine, the peak is $\pi/2$ times the average.

::: example ex:kick-impulse (The force of a kick)
A football of mass $\qty{0.43}{kg}$ lies at rest. A kick sends it off at $\qty{25}{m/s}$, and the foot touches the ball for $\qty{8.0}{ms}$. The change of momentum is $\Delta p = m v = (\qty{0.43}{kg})(\qty{25}{m/s}) = \qty{10.75}{kg m/s}$, so the impulse of the foot is $J = \qty{10.8}{N s}$. The average force is
$$ F_\text{avg} = \frac{J}{\Delta t}. $$
With the numbers, $F_\text{avg} = \qty{10.75}{N s}/\qty{0.0080}{s} = \qty{1.3}{kN}$. The weight of the ball is $(\qty{0.43}{kg})(\const{g}) = \qty{4.2}{N}$, so the foot pushes with about 320 times the weight of the ball. The impulse of the weight during the contact is $(\qty{4.2}{N})(\qty{0.0080}{s}) = \qty{0.034}{N s}$, which is 0.3 percent of $J$, so we can leave the weight out.
:::

In the example we found the impulse from the momentum. We can also find it from the force, with a [force plate]{.idx}, which measures a force-time curve as a list of samples. @fig:impulse-area shows such a record of the kick, with one sample each $\Delta t = \qty{0.5}{ms}$. We add the areas of the trapezoids between the samples (math3:N1, Chapter 10):
$$ J \approx \sum_k \frac{F_k + F_{k+1}}{2}\,\Delta t. $$ {#eq:trapezoid-impulse}
Each sample has a standard uncertainty of $\qty{60}{N}$. The 15 inner samples each enter the sum with the weight $\Delta t$, and their errors are independent, so the uncertainty of $J$ is $\Delta t \cdot \qty{60}{N} \cdot \sqrt{15} = \qty{0.12}{N s}$. The record gives $J = (10.8 \pm 0.1)\,\mathrm{N\,s}$, in agreement with $m v = \qty{10.75}{N s}$.

::: figure fig:impulse-area {fig=m1-05-impulse-area width=1}
A force-time record of the kick of @ex:kick-impulse, one sample each $\qty{0.5}{ms}$, with error bars of one standard uncertainty. The trapezoids under the samples add to the impulse, $(10.8 \pm 0.1)\,\mathrm{N\,s}$. The dashed curve is the model from which the record is computed; the dashed line is the average force. A force plate in a sports laboratory records curves of this shape.
:::

## Impulse is a vector

The bat in baseball does more than stop the ball: it sends the ball back and upward. In such a case the impulse points along the change of momentum, and this direction can differ from both velocities. To find it, draw the momenta before and after from one point. The impulse is the arrow from the tip of the first to the tip of the second.

::: example ex:bat-impulse (A ball off a bat)
A baseball of mass $\qty{0.145}{kg}$ arrives horizontally at $\qty{40}{m/s}$ and leaves the bat at $\qty{45}{m/s}$, back toward the pitcher and $30^\circ$ above the horizontal. Take $x$ toward the pitcher and $y$ up. Before the hit, $\mathbf{p}_1 = (-\qty{5.80}{kg m/s}, 0)$. After it,
$$ \mathbf{p}_2 = m v_2\,(\cos 30^\circ, \sin 30^\circ). $$
With $m v_2 = (\qty{0.145}{kg})(\qty{45}{m/s}) = \qty{6.53}{kg m/s}$, this is $\mathbf{p}_2 = (\qty{5.65}{kg m/s}, \qty{3.26}{kg m/s})$. The impulse of the bat is $\mathbf{J} = \mathbf{p}_2 - \mathbf{p}_1 = (\qty{11.45}{N s}, \qty{3.26}{N s})$. Its size is $\sqrt{11.45^2 + 3.26^2}\,\mathrm{N\,s} = \qty{11.9}{N s}$, and it points $\arctan(3.26/11.45) = 15.9^\circ$ above the horizontal. The bat touches the ball for about $\qty{1}{ms}$, so the average force is about $\qty{12}{kN}$, the weight of a small car.
:::

@fig:bat-impulse draws the momenta of @ex:bat-impulse in this way.

::: figure fig:bat-impulse {fig=m1-05-bat-impulse width=1}
A ball off a bat. (a) The velocities before and after the hit. (b) The momenta drawn from one point. The impulse of the bat is the arrow from the tip of $\mathbf{p}_1$ to the tip of $\mathbf{p}_2$; it points neither along the old velocity nor along the new one.
:::

## Crashes and airbags

A car at $\qty{50}{km/h}$, which is $\qty{13.9}{m/s}$, hits a wall. A person of $\qty{75}{kg}$ inside must lose a momentum of $(\qty{75}{kg})(\qty{13.9}{m/s}) = \qty{1042}{kg m/s}$, whatever the car and the belts do. So the impulse is fixed. The only thing that the engineer can choose is the time over which it acts. By @eq:average-force, a longer time means a smaller force.

The whole front of a car is built to make that time long. It crushes by more than half a metre (a [crumple zone]{.idx}), and the belt stretches a little. Together they stop the body in about $\qty{0.10}{s}$, as in @fig:force-time-crash. The average force is then $\qty{1042}{N s}/\qty{0.10}{s} = \qty{10.4}{kN}$, about 14 times the weight of the person. A wide belt spreads this force over the chest and the hips.

The belt does not hold the head. Its mass is about $\qty{5}{kg}$, so it must lose $\qty{69}{kg m/s}$. If it hits the steering wheel, it stops in about $\qty{6}{ms}$, and the average force is $\qty{11.6}{kN}$. An [airbag]{.idx} stops the head over about $\qty{60}{ms}$, and the average force falls to $\qty{1.16}{kN}$. @fig:airbag-curves shows the two pulses. They have equal areas, and the airbag pulse is ten times lower and ten times longer. You use the same idea when you bend your knees as you land from a jump.

::: figure fig:airbag-curves {fig=m1-05-airbag-curves width=1}
The force on the head of a person in a crash at $\qty{50}{km/h}$: on a steering wheel (solid) and on an airbag (dashed). The two pulses have the same area, $\qty{69}{N s}$, so they give the head the same change of momentum. The airbag stretches the time by a factor of 10 and divides the force by 10.
:::

The result @der:impulse-momentum is exact for a body of fixed mass in Newtonian mechanics. But the average force hides the peak, and the peak and the area of contact decide an injury. A model with a smooth pulse gives the peak only to a factor of about 2. The pulse of a real crash test has sharp spikes, and the next chapter reads one from data.

::: check chk:impulse-momentum
1. A hockey puck of mass $\qty{0.16}{kg}$ at rest receives an impulse of $\qty{4.0}{N s}$. How fast does it move?
2. A tennis ball of mass $\qty{0.057}{kg}$ hits a wall at $\qty{20}{m/s}$ and bounces straight back at $\qty{15}{m/s}$. Find the impulse of the wall on the ball, with its direction.
3. A glass falls from a table. It breaks on tiles but not on a thick carpet. Explain why with the impulse.
:::
