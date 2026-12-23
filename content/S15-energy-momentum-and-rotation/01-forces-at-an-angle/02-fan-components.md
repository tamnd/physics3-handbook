---
title: Components of a force
---

A rope that pulls a sledge at an angle does two jobs: it drags the sledge forward and lifts its front a little. In @sec:tdm-pythagoras you split a velocity into perpendicular parts by counting squares on a grid. Now the sine and the cosine give these parts from the size of a force and its angle, with no scale drawing.

## A force and its two components

Draw the axes first, $x$ to the right and $y$ up, @fig:fan-components. A force of size $F$ acts at the angle $\theta$, measured from the positive $x$ axis and turned towards the positive $y$ axis. Draw a line from the tip of the force straight across to each axis. The force is now the hypotenuse of a right triangle. Its side along $x$ is adjacent to $\theta$, and its side along $y$ is opposite $\theta$. Each of these sides is a **component** of the force, a number with a sign, as the parts of a velocity were. By @eq:fan-ratios, $F_x / F = \cos\theta$ and $F_y / F = \sin\theta$, so
$$ F_x = F\cos\theta , \qquad F_y = F\sin\theta . $$ {#eq:fan-components}

The rule holds when $\theta$ is measured from the positive $x$ axis. Take an angle from the vertical instead, and the sine and the cosine change places. So always ask which component lies next to the angle that you know: that one gets the cosine.

::: figure fig:fan-components {fig=s15-01-components width=0.9 interactive=fan-components}
A force $F$ at the angle $\theta$ from the positive $x$ axis, drawn solid, and its components $F_x$ and $F_y$, drawn dashed. The components replace the force and do not act together with it. Look at which component lies next to the angle.
:::

The two components together do the same job as the force. They replace the force, and they are not two more forces that act with it. We draw them as dashed arrows. In a sum of forces, count either the force or its two components, never all three. In the moving version of @fig:fan-components, two sliders set the size and the angle of the force. The components, $\cos\theta$, $\sin\theta$ and the check of @eq:fan-size change with them.

::: example ex:fan-pull (The pull of a sledge rope)
A child pulls a sledge with a rope at \qty{30}{°} above the level snow, with a pull of \qty{120}{N}. Find the forward and the upward components of the pull.

Inputs: $F = \qty{120}{N}$; $\theta = \qty{30}{°}$.

Estimate: from the set square, $\cos\qty{30}{°}$ is a little less than 0.9 and $\sin\qty{30}{°}$ is a half. So the forward component is a little more than \qty{100}{N}, and the upward component is about \qty{60}{N}.

Take $x$ forward along the snow and $y$ up. Then @eq:fan-components gives
$$ F_x = F\cos\theta = \qty{103.9}{N} , \qquad F_y = F\sin\theta = \qty{60.0}{N} . $$
The forward component is 0.866 of the pull, so it is more than half of the pull. The upward component is half of the pull.

Units: the sine and the cosine have no unit, so each component is in newtons.

Check: $\sqrt{F_x^2 + F_y^2} = \qty{120}{N}$, the pull. On squared paper with one square for \qty{20}{N}, the rope arrow is 6 squares long, @fig:fan-ex-pull. Its components are 5.2 squares across and 3.0 squares up. A rope along the snow, at \qty{0}{°}, would give all of its pull forward and none up.
:::

::: figure fig:fan-ex-pull {fig=s15-01-ex-pull width=0.9}
The pull of the rope of @ex:fan-pull drawn to scale on squared paper, with its forward and upward components dashed. Count the squares along each component.
:::

## Signs in four directions

What happens to a component when the force points to the left or down? It becomes negative. As in @sec:tdm-pythagoras, a component is positive along its axis and negative against it, @fig:fan-quadrants. There are two ways to get the signs right. Measure $\theta$ all the way round from the positive $x$ axis, up to \qty{360}{°}, and the calculator gives the signs by itself: $\cos\qty{120}{°} = -0.5$. Or use the sharp angle between the force and the $x$ axis for the sizes of the components, and take each sign from the drawing. Both ways give the same components.

::: figure fig:fan-quadrants {fig=s15-01-quadrants width=0.9}
Four forces of the same size, each at the same sharp angle to the $x$ axis, with the signs of their components. Look at the force that points down and to the left: both of its components are negative.
:::

## Back to the size and the angle

What if you know the components and want the force? This happens when two helpers pull a box along two edges. The components are the two short sides of a right triangle, and the force is its hypotenuse. Pythagoras gives the size, as in @eq:tdm-pythagoras, and the tangent gives the angle:
$$ F = \sqrt{F_x^2 + F_y^2} , \qquad \tan\theta = \frac{F_y}{F_x} . $$ {#eq:fan-size-angle}
The button $\tan^{-1}$ then gives $\theta$ when $F_x$ is positive. For a force that points to the left, the button gives an angle on the wrong side, so read the direction from your drawing.

::: derivation der:fan-components (The components rebuild the force)
A force of size $F$ acts at the angle $\theta$ from the positive $x$ axis, with the components $F_x = F\cos\theta$ and $F_y = F\sin\theta$ of @eq:fan-components. Square each component and add:
$$ F_x^2 + F_y^2 = F^2\cos^2\theta + F^2\sin^2\theta = F^2\left(\cos^2\theta + \sin^2\theta\right) . $$
By @eq:fan-sin2-cos2 the bracket is 1, so
$$ F_x^2 + F_y^2 = F^2 . $$ {#eq:fan-size}
:::

The squares remove the signs, so the result also holds for a force that points to the left or down. It is a check that you can use each time: square the two components, add them, and you must get the square of the force. Each component is never larger than the force, and it equals the force when the other component is zero.

::: example ex:fan-size (A force from its components)
A force has the components $F_x = \qty{30}{N}$ and $F_y = \qty{40}{N}$. Find its size and its angle from the positive $x$ axis.

Inputs: $F_x = \qty{30}{N}$; $F_y = \qty{40}{N}$.

Estimate: $F_y$ is larger than $F_x$, so the force points closer to $y$ than to $x$, and the angle is more than \qty{45}{°}. The size is more than \qty{40}{N}, and less than $\qty{30}{N} + \qty{40}{N}$.

By @eq:fan-size-angle,
$$ F = \sqrt{F_x^2 + F_y^2} = \qty{50}{N} , \qquad \tan\theta = \frac{F_y}{F_x} = 1.333 . $$
In degree mode, the button $\tan^{-1}$ turns 1.333 into $\theta = \qty{53.13}{°}$, so the force is \qty{50}{N} at \qty{53.1}{°}.

Units: a square root of newtons squared is in newtons, and the ratio of two forces has no unit.

Check: the triangle has the sides 3, 4 and 5 of @ex:fan-345, ten times larger, with $\theta$ at its other sharp angle. So $\theta = \qty{90}{°} - \qty{36.87}{°} = \qty{53.13}{°}$. If $F_y$ went to zero, the size would go to \qty{30}{N} and the angle to zero, @fig:fan-ex-size.
:::

::: figure fig:fan-ex-size {fig=s15-01-ex-size width=0.6}
The force of @ex:fan-size, drawn solid, with its two components dashed and its angle from the $x$ axis. Look at the dotted lines: with the two components, they make a rectangle.
:::

## Adding forces by components

When two or more forces act on a body, the components make the sum easy. Each force is the sum of its components, and vectors can be added in any order. So the $x$ components add up to the $x$ component of the net force, and the $y$ components to its $y$ component:
$$ F_{\text{net},x} = F_{1x} + F_{2x} + \dots , \qquad F_{\text{net},y} = F_{1y} + F_{2y} + \dots $$ {#eq:fan-sum}
Then @eq:fan-size-angle gives the size and the angle of the net force. A table keeps the work in order.

::: example ex:fan-two-forces (Two ropes on a box)
Two ropes are tied to the same hook on a box that stands on a floor, @fig:fan-two-forces. Seen from above, rope 1 pulls with \qty{50}{N} along the positive $x$ axis, and rope 2 pulls with \qty{30}{N} at \qty{120}{°} from it. Find the single force that has the same effect as the two pulls.

Inputs: $F_1 = \qty{50}{N}$ at \qty{0}{°}; $F_2 = \qty{30}{N}$ at \qty{120}{°}.

Estimate: the two pulls are more than a right angle apart, so they partly work against each other. The net force is less than \qty{50}{N}, and more than $\qty{50}{N} - \qty{30}{N}$.

Put each force in the table with @eq:fan-components, then add the columns.

| force | $x$ component (N) | $y$ component (N) |
| --- | --- | --- |
| $F_1$ | $50\cos\qty{0}{°} = 50.0$ | $50\sin\qty{0}{°} = 0$ |
| $F_2$ | $30\cos\qty{120}{°} = -15.0$ | $30\sin\qty{120}{°} = 26.0$ |
| sum | 35.0 | 26.0 |

So $F_{\text{net},x} = \qty{35.0}{N}$ and $F_{\text{net},y} = \qty{25.98}{N}$. By @eq:fan-size-angle,
$$ F_\text{net} = \sqrt{F_{\text{net},x}^2 + F_{\text{net},y}^2} = \qty{43.6}{N} , \qquad \tan\theta = \frac{F_{\text{net},y}}{F_{\text{net},x}} = 0.742 . $$
The button $\tan^{-1}$ turns 0.742 into \qty{36.6}{°}. The two ropes act like one rope that pulls with \qty{43.6}{N} at \qty{36.6}{°} from rope 1.

Units: each entry of the table is in newtons, and so is the net force.

Check: the net force is less than \qty{50}{N}, as estimated, and it points between the two ropes, closer to the stronger one. If rope 2 pulled along rope 1, the sum would be \qty{80}{N}; if it pulled straight back, \qty{20}{N}.
:::

::: figure fig:fan-two-forces {fig=s15-01-two-forces width=1}
(a) A box on a floor seen from above, with the pulls of two ropes from the hook. (b) The same two pulls drawn head to tail, with the components of rope 2 dashed. The net force runs from the start of the first pull to the end of the second. Look at the component of rope 2 along $x$: it points back.
:::

## Balance in two directions

A body at rest, or one that moves at a steady velocity, has no net force on it (@sec:inr-equilibrium). With components, this one condition becomes two, one for each axis:
$$ F_{\text{net},x} = 0 , \qquad F_{\text{net},y} = 0 . $$ {#eq:fan-balance}
Two equations can give two unknowns, such as the tensions in two strings. In @sec:spr-tension you found such tensions from the rise and the run of each rope. Now the angle of the rope is enough.

::: example ex:fan-picture (A picture on two strings)
A picture of \qty{2.0}{kg} hangs at rest from one nail by two strings, tied at its top corners. Each string rises to the nail at \qty{20}{°} above the horizontal, @fig:fan-picture. Find the tension in each string.

Inputs: $m = \qty{2.0}{kg}$; $g = \const{g}$; $\theta = \qty{20}{°}$.

Estimate: $\sin\qty{20}{°}$ is about a third, so the upward component of each pull is about a third of the pull. The two strings share the weight of about \qty{20}{N}, so each string pulls with about $3 \times \qty{10}{N} = \qty{30}{N}$.

Three forces act on the picture: its weight $F_g = m g = \qty{19.62}{N}$ down and the two tensions, each along its string. Take $x$ to the right and $y$ up. Along $x$, the left string pulls to the right with $F_{T,1}\cos\theta$ and the right string pulls to the left with $F_{T,2}\cos\theta$. These cancel by @eq:fan-balance, so the two tensions are equal, $F_{T,1} = F_{T,2} = F_T$. Along $y$, the two upward components hold up the weight, $2 F_T \sin\theta = F_g$, so
$$ F_T = \frac{F_g}{2\sin\theta} = \qty{28.7}{N} . $$
The horizontal component of each pull is $F_T\cos\theta = \qty{27.0}{N}$, and the two horizontal components cancel.

Units: a force over a sine, which has no unit, is in newtons.

Check: why is each tension larger than half the weight, \qty{9.81}{N}? Each string holds up half the weight with its upward component, and only $\sin\qty{20}{°} = 0.342$ of its pull points up. Most of the pull is sideways, and the two sideways pulls cancel. Strings that hang straight down, at \qty{90}{°}, would each pull with half the weight. Flatter strings pull harder, as in @eq:spr-two-ropes, where $h/L$ is the sine of the angle of the rope.
:::

::: figure fig:fan-picture {fig=s15-01-picture width=1}
(a) A picture that hangs from one nail by two strings, with the angle of each string to the horizontal. (b) The free-body diagram of the picture: its weight and the two tensions, with the components of each tension dashed. Look at the upward component of each tension: it is half as long as the weight.
:::

The components turn a problem in two directions into two problems along a line, which you solved in S14. The next section uses them on a slope, where the two axes are along the slope and across it.

::: check chk:fan-components
1. A force of \qty{50}{N} acts at \qty{60}{°} from the positive $x$ axis. Find $F_x$ and $F_y$.
2. A force has $F_x = \qty{-6.0}{N}$ and $F_y = \qty{8.0}{N}$. Find its size, and say which way it points.
3. A student draws a force and its two components as three solid arrows on one free-body diagram. What is wrong?
4. Two forces of \qty{20}{N} act on a body, one along the positive $x$ axis and one along the positive $y$ axis. Find the size and the angle of the net force.
5. A lamp of weight \qty{10}{N} hangs from two cords, each at \qty{30}{°} above the horizontal. Find the tension in each cord.
:::
