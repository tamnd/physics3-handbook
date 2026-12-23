---
title: Vectors
---

Some quantities need a number and a unit only, but others need a direction too. How do you add two such quantities when they point different ways? This section draws them as arrows, and adds and subtracts them.

## Scalars and vectors

A **scalar** is a quantity that has a size only: a mass of \qty{2}{kg}, a time of \qty{5}{s}, a distance of \qty{700}{m}. A **vector** is a quantity with a size and a direction: a displacement of \qty{500}{m} to the north, a velocity of \qty{10}{m/s} to the east. In print a vector has a bold upright letter, such as $\mathbf{v}$. Its size has the same letter in italic, $v$, and a size is never negative. On a line, a sign gave the direction in Chapter 2, but a plane has more than two directions, so we draw an arrow. The length of the arrow shows the size to a scale, and the arrow points in the direction.

@fig:tdm-map-walk shows why the difference matters. A walker goes \qty{200}{m} east, \qty{300}{m} north and \qty{200}{m} east along streets (made up). The distance walked is a scalar, $200 + 300 + 200 = \qty{700}{m}$, and the displacement is a vector, the arrow from the start to the end. On the map, with squares of \qty{100}{m}, it is 4 squares east and 3 squares north, and a ruler gives 5 squares, or \qty{500}{m}. The distance depends on the path, but the displacement does not.

::: figure fig:tdm-map-walk {fig=s14-05-map-walk width=0.9}
A walk along streets on a map with squares of \qty{100}{m} (made up). The path is \qty{700}{m} long, and the displacement, the arrow from the start to the end, is \qty{500}{m} long.
:::

## Adding head to tail

Two displacements, one after the other, give one displacement: their sum. To add the vectors $\mathbf{A}$ and $\mathbf{B}$ with a drawing, draw $\mathbf{A}$ to scale. Draw $\mathbf{B}$ to the same scale, with its tail at the head of $\mathbf{A}$. The **vector sum** $\mathbf{A} + \mathbf{B}$ is the arrow from the tail of $\mathbf{A}$ to the head of $\mathbf{B}$. An arrow that you move keeps its length and its direction. In @fig:tdm-head-to-tail, $\mathbf{A}$ is 3 squares across and 1 up, and $\mathbf{B}$ is 1 across and 2 up. Their sum is 4 across and 3 up.

Panel (b) draws the two arrows in the other order. The sum is the same arrow, so $\mathbf{A} + \mathbf{B} = \mathbf{B} + \mathbf{A}$. The two orders make the sides of a parallelogram, and the sum is its diagonal. The size of a sum is not the sum of the sizes. A ruler gives about 3.2 squares for $\mathbf{A}$ and 2.2 for $\mathbf{B}$, together 5.4, but the sum is 5 squares long.

::: figure fig:tdm-head-to-tail {fig=s14-05-head-to-tail width=1 interactive=tdm-add-vectors}
(a) The vector $\mathbf{B}$ drawn with its tail at the head of $\mathbf{A}$. The sum $\mathbf{A} + \mathbf{B}$ goes from the tail of $\mathbf{A}$ to the head of $\mathbf{B}$. (b) The two orders make a parallelogram, and the sum is its diagonal.
:::

## Subtracting

The vector $-\mathbf{B}$ has the size of $\mathbf{B}$ and the opposite direction. To subtract a vector, add its opposite: $\mathbf{A} - \mathbf{B} = \mathbf{A} + (-\mathbf{B})$.

A car turns a corner at a steady \qty{10}{m/s} (made up), @fig:tdm-subtract. Before the corner its velocity $\mathbf{v}_1$ points east, and after it the velocity $\mathbf{v}_2$ points north. The change of the velocity is
$$ \Delta\mathbf{v} = \mathbf{v}_2 - \mathbf{v}_1 = \mathbf{v}_2 + (-\mathbf{v}_1) . $$ {#eq:tdm-vel-change}
Draw $\mathbf{v}_2$, then draw $-\mathbf{v}_1$ from its head, pointing west. The arrow $\Delta\mathbf{v}$ points to the north-west, and a ruler gives about \qty{14}{m/s}. The speed did not change, but the velocity did, because its direction changed. In Chapter 3 a change of the velocity in a time was an acceleration. So a car that turns at a steady speed has an acceleration.

::: figure fig:tdm-subtract {fig=s14-05-subtract width=0.9}
(a) A car turns a corner at a steady \qty{10}{m/s}, with the velocity $\mathbf{v}_1$ before the corner and $\mathbf{v}_2$ after it. (b) The change $\Delta\mathbf{v} = \mathbf{v}_2 + (-\mathbf{v}_1)$ is about \qty{14}{m/s} to the north-west.
:::

::: example ex:tdm-walk (A walk with two legs)
A hiker walks \qty{3.0}{km} east and then \qty{4.0}{km} north. Find the distance walked and the displacement with a scale drawing.

Distance: the lengths of the legs are scalars, so the distance is $3.0 + 4.0 = \qty{7.0}{km}$.

Displacement: choose the scale \qty{1}{cm} for \qty{1}{km}. Draw an arrow \qty{3.0}{cm} long to the east, and from its head an arrow \qty{4.0}{cm} long to the north, @fig:tdm-walk-345. The displacement is the arrow from the start to the end. A ruler gives \qty{5.0}{cm}, so the displacement is \qty{5.0}{km}. Its direction is 4 north for 3 east, and a protractor on the drawing reads about $53^\circ$ from east toward north.

Check: the displacement is shorter than the path of \qty{7.0}{km} and longer than each leg. @sec:tdm-pythagoras gets 5.0 from 3.0 and 4.0 without a ruler.
:::

::: figure fig:tdm-walk-345 {fig=s14-05-walk-345 width=0.9}
The walk of @ex:tdm-walk drawn to scale, one square for \qty{1}{km}. The displacement is \qty{5.0}{km}, at about $53^\circ$ from east toward north.
:::

::: check chk:tdm-vectors
1. Sort into scalars and vectors: a race time, a velocity of \qty{3}{m/s} to the south, a mass, a displacement of \qty{20}{m} up, a speed.
2. A bee flies \qty{4}{m} east and then \qty{4}{m} west. Find the distance and the displacement.
3. You add two displacements of \qty{3}{m} and \qty{5}{m}. What are the largest and the smallest sizes that the sum can have? Draw the two cases.
4. A ball hits a wall at \qty{5}{m/s} toward the east and bounces back at \qty{5}{m/s} toward the west. Find $\Delta\mathbf{v}$.
:::
