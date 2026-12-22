---
title: Adding vectors
---

Walk \qty{300}{m} to the north and then \qty{400}{m} to the east. You have walked \qty{700}{m}, but you stand \qty{500}{m} from your start. Push a box with \qty{10}{N} to the left while a friend pushes with \qty{10}{N} to the right, and together you give no force at all. Masses never behave like this: two masses on one scale add as numbers. A mass of \qty{2.0}{kg}, a temperature of \qty{20}{°C} and an energy of \qty{5.0}{J} are each fixed by one number and a unit. A displacement and a force need a direction as well. A **vector quantity** is a physical quantity that has a size and a direction, and that adds by the head-to-tail rule of this section. Displacement, velocity, acceleration, force, momentum and the electric field are vector quantities. The mathematical object behind them is the vector of math3:S23, Chapter 1.

The last part of the definition matters. A direction is not enough: the quantity must also add like a displacement. Turn a book by $90^\circ$ about one axis and then by $90^\circ$ about a second axis. Now start again and make the two turns in the opposite order: the book ends in a different position. Each turn has a size and an axis, but large turns do not add as vectors. Small turns and angular velocities do, and @sec:vec-three-dimensions uses this.

The text writes a vector in bold upright type, as $\mathbf{F}$ or $\mathbf{v}$. By hand, write an arrow over the letter, $\vec{F}$. The size of the vector, its length, is $\lvert \mathbf{F} \rvert$, or $F$ in normal type when no other meaning is near. A length is never negative.

## The head-to-tail rule

Draw each vector as an arrow. Its length on the page is in proportion to its size, as \qty{1}{cm} for \qty{10}{N}, and it points in its direction. An arrow keeps its meaning when you move it on the page without a turn, because only its length and its direction carry information. To add $\mathbf{a}$ and $\mathbf{b}$, put the tail of $\mathbf{b}$ at the tip of $\mathbf{a}$. The sum $\mathbf{a} + \mathbf{b}$ is the arrow from the tail of $\mathbf{a}$ to the tip of $\mathbf{b}$ (@fig:vec-head-tail a).

::: figure fig:vec-head-tail {fig=f3-01-head-tail width=1 interactive=vector-sum}
(a) The head-to-tail rule: the tail of $\mathbf{b}$ goes to the tip of $\mathbf{a}$, and $\mathbf{a} + \mathbf{b}$ goes from the first tail to the last tip. (b) The parallelogram rule: both arrows start at one point, and the sum is the diagonal. (c) The difference $\mathbf{a} - \mathbf{b}$ is the arrow from the tip of $\mathbf{b}$ to the tip of $\mathbf{a}$.
:::

Put the two arrows tail to tail instead, and complete the parallelogram. The diagonal from the common tail is the same sum (@fig:vec-head-tail b). The two sides of the parallelogram show that $\mathbf{a} + \mathbf{b} = \mathbf{b} + \mathbf{a}$. The parallelogram rule suits two forces on one point, because both forces start at the point. The head-to-tail rule suits many vectors: put them all tail to tip in any order, and the sum goes from the first tail to the last tip.

The vector $-\mathbf{b}$ has the length of $\mathbf{b}$ and the opposite direction. The difference $\mathbf{a} - \mathbf{b}$ is $\mathbf{a} + (-\mathbf{b})$. With both arrows from one point, it is the arrow from the tip of $\mathbf{b}$ to the tip of $\mathbf{a}$ (@fig:vec-head-tail c). A number $c$ times a vector, $c\mathbf{a}$, has the length $\lvert c \rvert a$; it points along $\mathbf{a}$ when $c > 0$ and against it when $c < 0$.

The length of a sum is at most the sum of the lengths:
$$ \lvert \mathbf{a} + \mathbf{b} \rvert \le \lvert \mathbf{a} \rvert + \lvert \mathbf{b} \rvert . $$ {#eq:vec-triangle}
The two sides are equal only when the two arrows point in the same direction. In every other case the path along the two arrows is longer than the straight line from its start to its end. @fig:vec-predict showed four pulls of \qty{30}{N} each. At $0^\circ$ the sum is \qty{60}{N}, and at $180^\circ$ it is zero. At $120^\circ$ the two arrows and their sum make a triangle with three equal sides, so the sum is \qty{30}{N}. No angle gives more than \qty{60}{N}.

## Components

A drawing gives the sum to about 2 percent. For a better answer, compute it. Choose two axes at a right angle, $x$ and $y$, and write each vector as the sum of a vector along $x$ and a vector along $y$. The unit vectors $\hat{\mathbf{x}}$ and $\hat{\mathbf{y}}$ have the length 1 and point along the axes. A vector $\mathbf{a}$ in the plane is then
$$ \mathbf{a} = a_x \hat{\mathbf{x}} + a_y \hat{\mathbf{y}} , \qquad a_x = a\cos\theta , \quad a_y = a\sin\theta , $$ {#eq:vec-components}
where $\theta$ is the angle from the $+x$ axis to $\mathbf{a}$, counted counterclockwise (@fig:vec-components). The numbers $a_x$ and $a_y$ are the components of $\mathbf{a}$. A component can be negative: a vector that points to the left has $a_x < 0$. The text writes the unit vectors as $\hat{\mathbf{x}}$, $\hat{\mathbf{y}}$ and $\hat{\mathbf{z}}$, and not as $\mathbf{i}$, $\mathbf{j}$ and $\mathbf{k}$, because @sec:vec-complex needs $i$ for the square root of $-1$.

::: figure fig:vec-components {fig=f3-01-components width=0.8}
A vector $\mathbf{a}$ at the angle $\theta$ to the $x$ axis, and its components $a_x$ and $a_y$. The unit vectors $\hat{\mathbf{x}}$ and $\hat{\mathbf{y}}$ have the length 1. The vector, its components and the dashed lines make a right triangle.
:::

The vector and its two components make a right triangle, so Pythagoras' theorem gives the length, and the components give the angle:
$$ a = \sqrt{a_x^2 + a_y^2} , \qquad \tan\theta = \frac{a_y}{a_x} . $$ {#eq:vec-length}
Take care with the angle. The tangent has the same value for $\theta$ and for $\theta + 180^\circ$, so a calculator that gives $\arctan(a_y/a_x)$ can be wrong by $180^\circ$. The signs of $a_x$ and $a_y$ tell you the quarter of the plane. In a program, the function $\operatorname{atan2}(a_y, a_x)$ looks at the signs for you.

With components, you add vectors by adding numbers. Add the $x$ components, and add the $y$ components:
$$ \mathbf{a} + \mathbf{b} = (a_x + b_x)\,\hat{\mathbf{x}} + (a_y + b_y)\,\hat{\mathbf{y}} . $$ {#eq:vec-sum-components}
This is the head-to-tail rule in numbers: the steps along $x$ add, and the steps along $y$ add. Write a vector in short as the list of its components, $\mathbf{a} = (a_x, a_y)$. The list has a meaning only together with the axes. Turn the axes, and the components change, but the arrow stays the same.

## Choosing the axes

The axes are your choice, and a good choice saves work. For a block on a slope, take $x$ down the slope and $y$ at a right angle to it. Then the normal force has only a $y$ component, the friction has only an $x$ component, and only the weight has two components (@fig:vec-slope). The weight $m\mathbf{g}$ makes the angle $\alpha$ of the slope with the $-y$ axis, so its components are
$$ W_x = mg\sin\alpha , \qquad W_y = -mg\cos\alpha . $$ {#eq:vec-slope}
Check the two limits. On a level floor, $\alpha = 0$, all of the weight pushes into the floor. On a vertical wall, $\alpha = 90^\circ$, all of it pulls along the wall. For a box of \qty{5.0}{kg} on a slope of $25^\circ$, with $g = \const{g}$, the weight is \qty{49.05}{N}. Its component along the slope is \qty{20.7}{N}, and its component into the slope is \qty{44.5}{N}. Check: $20.7^2 + 44.5^2 = 2409$, and $\sqrt{2409} = 49.1$.

::: figure fig:vec-slope {fig=f3-01-slope width=0.85}
A box on a slope of angle $\alpha$. The axes are along the slope ($x$) and at a right angle to it ($y$). The weight $m\mathbf{g}$ splits into $mg\sin\alpha$ down the slope and $mg\cos\alpha$ into the slope. The angle between $m\mathbf{g}$ and the $-y$ axis is $\alpha$.
:::

## A ring at rest

A body is at rest, and stays at rest, only when the sum of the forces on it is zero. Each component of the sum must then be zero:
$$ \sum_k \mathbf{F}_k = \mathbf{0} \quad\Longleftrightarrow\quad \sum_k F_{k,x} = 0 \ \text{ and } \ \sum_k F_{k,y} = 0 . $$ {#eq:vec-equilibrium}
In a drawing, the arrows of the forces, put head to tail, end where they started: they make a closed polygon. One vector equation gives two equations of numbers in the plane, and three in space.

::: example ex:vec-third-rope (The third rope)
The ring of @fig:vec-opening has two pulls: $\mathbf{F}_1$ of \qty{40}{N} at $0^\circ$ and $\mathbf{F}_2$ of \qty{30}{N} at $120^\circ$. Find the pull $\mathbf{F}_3$ of the third rope that keeps the ring at rest.

*Estimate.* The two pulls are at more than a right angle, so their sum is less than $\sqrt{40^2 + 30^2}\ \mathrm{N} = \qty{50}{N}$. It points between the two ropes, nearer to the larger pull. The third rope pulls the other way.

*Components.* By @eq:vec-components (@fig:vec-ring-sum),
$$ \mathbf{F}_1 = (40,\ 0)\ \mathrm{N} , \qquad \mathbf{F}_2 = (30\cos 120^\circ,\ 30\sin 120^\circ)\ \mathrm{N} = (-15.0,\ 25.98)\ \mathrm{N} . $$
The sum is $\mathbf{F}_1 + \mathbf{F}_2 = (25.0,\ 25.98)\ \mathrm{N}$, and @eq:vec-equilibrium asks for $\mathbf{F}_3 = -(\mathbf{F}_1 + \mathbf{F}_2) = (-25.0,\ -25.98)\ \mathrm{N}$.

*Size and direction.* By @eq:vec-length,
$$ F_3 = \sqrt{25.0^2 + 25.98^2}\ \mathrm{N} = \qty{36.1}{N} . $$
Both components are negative, so $\mathbf{F}_3$ is in the third quarter of the plane: $\arctan(25.98/25.0) = 46.1^\circ$, and the angle is $180^\circ + 46.1^\circ = 226.1^\circ$ from the $+x$ axis.

*Check.* The size is less than \qty{50}{N}, as the estimate said. The law of cosines on the triangle of @fig:vec-opening b gives the same size. The angle between its sides $\mathbf{F}_1$ and $\mathbf{F}_2$ is $180^\circ - 120^\circ = 60^\circ$, and $40^2 + 30^2 - 2(40)(30)\cos 60^\circ = 1300$, with $\sqrt{1300} = 36.1$. The units are newtons in each step.
:::

::: figure fig:vec-ring-sum {fig=f3-01-ring-sum width=0.85}
The components of @ex:vec-third-rope. $\mathbf{F}_1$ and $\mathbf{F}_2$ start at the ring, and $\mathbf{F}_3$ is the arrow that cancels their sum. The dashed lines show the components of $\mathbf{F}_1 + \mathbf{F}_2$: \qty{25.0}{N} along $x$ and \qty{25.98}{N} along $y$.
:::

## Velocities add too

A velocity is a vector quantity. A boat moves through the water, and the water moves over the river bed. The velocity of the boat over the bed is the sum of the two:
$$ \mathbf{v}_\text{boat, bed} = \mathbf{v}_\text{boat, water} + \mathbf{v}_\text{water, bed} . $$ {#eq:vec-relative-velocity}
The same rule holds for an aircraft in a wind and for a swimmer in a current. It is the head-to-tail rule for displacements, divided by the time. For more on velocities in two frames, see M1, Chapter 2.

::: example ex:vec-boat (A boat that crosses a river straight)
A river is \qty{80}{m} wide and flows at \qty{1.2}{m/s}. A boat moves at \qty{2.0}{m/s} through the water. (a) The boat points straight across. Where does it land, and when? (b) In which direction must the boat point to cross straight, and how long does it take then?

*Axes.* Take $x$ downstream along the bank and $y$ across the river. The water has $\mathbf{u} = (1.2,\ 0)\ \mathrm{m/s}$.

(a) The boat points across: its velocity through the water is $(0,\ 2.0)\ \mathrm{m/s}$, and its velocity over the bed is $(1.2,\ 2.0)\ \mathrm{m/s}$. The crossing takes $\qty{80}{m} / (\qty{2.0}{m/s}) = \qty{40}{s}$. In that time the current carries the boat $(\qty{1.2}{m/s})(\qty{40}{s}) = \qty{48}{m}$ downstream.

(b) Point the boat upstream at the angle $\beta$ from the $y$ axis. Its velocity through the water is $(-2.0\sin\beta,\ 2.0\cos\beta)\ \mathrm{m/s}$. The $x$ component of the sum must be zero, so $\sin\beta = (\qty{1.2}{m/s}) / (\qty{2.0}{m/s}) = 0.60$ and $\beta = 36.9^\circ$. The speed across is $(\qty{2.0}{m/s})\cos\beta = \qty{1.6}{m/s}$, and the crossing takes $\qty{80}{m} / (\qty{1.6}{m/s}) = \qty{50}{s}$.

*Check.* The three speeds 1.2, 1.6 and 2.0 make a right triangle with the sides in the ratio $3 : 4 : 5$ (@fig:vec-boat b). The straight crossing takes longer, because a part of the speed of the boat goes to cancel the current. A boat that is slower than the current, $v < u$, cannot cross straight: $\sin\beta = u/v$ has no solution.
:::

::: figure fig:vec-boat {fig=f3-01-boat width=1}
A boat crosses a river \qty{80}{m} wide that flows at \qty{1.2}{m/s}. (a) The boat points straight across at \qty{2.0}{m/s} through the water and lands \qty{48}{m} downstream. (b) The boat points $36.9^\circ$ upstream; the sum of its velocity through the water and the velocity of the water points straight across, at \qty{1.6}{m/s}.
:::

::: check chk:vec-adding
1. A walker goes \qty{3.0}{km} to the east and then \qty{4.0}{km} at $60^\circ$ north of east. Find the size and the direction of her displacement, with components.
2. Two forces of \qty{5.0}{N} each act on a point. What is the angle between them when their sum is \qty{5.0}{N}? When it is \qty{7.07}{N}?
3. A vector has the components $(-3,\ -4)$. A calculator gives $\arctan(-4/-3) = 53.1^\circ$. Give the right angle from the $+x$ axis.
:::
