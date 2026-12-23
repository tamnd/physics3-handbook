---
title: Perpendicular parts
---

A drawing gives a vector sum to the width of a pencil line. When two vectors are at a right angle, a theorem gives their sum without a ruler. This section splits a vector into two such parts.

## Parts on a grid

Let the axis $x$ point to the right, or east, and the axis $y$ up, or north. Each vector $\mathbf{v}$ in the plane is the sum of a vector along $x$ and a vector along $y$. These two vectors are the **perpendicular parts** of $\mathbf{v}$, and we write them as numbers with a sign, $v_x$ and $v_y$. A part is positive along its axis and negative against it, as on the line of Chapter 2. On squared paper with one square for \qty{1}{m/s}, you count the squares to read the parts, @fig:tdm-grid-parts. To add two vectors, add their parts: in @fig:tdm-head-to-tail, $3 + 1 = 4$ across and $1 + 2 = 3$ up.

## The size with Pythagoras

The vector and its two parts make a right triangle, and the vector is the long side. Pythagoras' theorem (math3:S12, Chapter 9) gives the size
$$ v = \sqrt{v_x^2 + v_y^2} . $$ {#eq:tdm-pythagoras}
The rule holds only when the two parts are perpendicular.

A drone flies forward at $v_x = \qty{8}{m/s}$ and climbs at $v_y = \qty{6}{m/s}$ (made up), panel (a). Its speed is $v = \sqrt{8^2 + 6^2} = \sqrt{100} = \qty{10}{m/s}$. In panel (b) the parts are $v_x = \qty{-4}{m/s}$ and $v_y = \qty{-3}{m/s}$, but their squares are positive, so $v = \sqrt{16 + 9} = \qty{5}{m/s}$. The signs of the parts give the direction; the size is never negative. For the walk of @ex:tdm-walk, $\sqrt{3.0^2 + 4.0^2} = \qty{5.0}{km}$, the length that the ruler gave.

::: figure fig:tdm-grid-parts {fig=s14-05-grid-parts width=0.9}
A velocity and its perpendicular parts on squared paper, one square for \qty{1}{m/s}. (a) The parts \qty{8}{m/s} and \qty{6}{m/s} give the size \qty{10}{m/s}. (b) The parts \qty{-4}{m/s} and \qty{-3}{m/s} give the size \qty{5}{m/s}.
:::

## The direction as a ratio

The parts also give the direction. In @fig:tdm-direction, three right triangles have the parts 4 across and 3 up, 8 across and 6 up, and 12 across and 9 up. The ratio of the parts is the same in each, so the triangles have the same shape, and their long sides are parallel. The long sides are 5, 10 and 15, from Pythagoras. So "3 up for 4 across" names one direction, for any size. In this book we give a direction as such a ratio, or with a protractor on a scale drawing. A later course gives it as an angle, with trigonometry.

::: figure fig:tdm-direction {fig=s14-05-direction width=0.9}
Three right triangles with the parts 4 and 3, 8 and 6, and 12 and 9. Each has the ratio 3 up for 4 across, so the long sides 5, 10 and 15 point in the same direction.
:::

## From the size and the direction to the parts

Can you also go the other way, from the size and the direction to the parts? Yes: when you know the size of a vector and the ratio of its parts, a triangle of the same shape gives them.

::: example ex:tdm-climb (Parts from a size and a ratio)
A drone climbs at \qty{6.5}{m/s} along a straight line that rises 5 m for each 12 m across (made up). Find $v_x$ across and $v_y$ up.

Shape: a triangle with the parts 12 and 5 has the long side $\sqrt{12^2 + 5^2} = \sqrt{169} = 13$.

Scale: the velocity triangle has the same shape, with the long side 6.5 instead of 13. So each side is $6.5/13 = 0.5$ times as long: $v_x = 0.5 \times 12 = \qty{6.0}{m/s}$ and $v_y = 0.5 \times 5 = \qty{2.5}{m/s}$.

Check: $\sqrt{6.0^2 + 2.5^2} = \sqrt{42.25} = \qty{6.5}{m/s}$, the speed of the drone, and each part is smaller than the size, as it must be.
:::

Each part of a vector is shorter than the vector, or as long when the other part is zero. Pythagoras shows why: $v^2 = v_x^2 + v_y^2$ is at least $v_x^2$. Chapter 10 splits the weight of a body on a slope into perpendicular parts in the same way.

::: check chk:tdm-pythagoras
1. A velocity has the parts $v_x = \qty{5}{m/s}$ and $v_y = \qty{12}{m/s}$. Find its size.
2. A velocity has the size \qty{10}{m/s} and the part $v_x = \qty{6}{m/s}$. What can $v_y$ be?
3. Do "2 up for 3 across" and "4 up for 6 across" give the same direction? Do "2 up for 3 across" and "3 up for 2 across"?
4. A vector has $v_x = \qty{3}{m/s}$ and $v_y = \qty{2}{m/s}$, and a second vector has $v_x = \qty{1}{m/s}$ and $v_y = \qty{4}{m/s}$. Are the two vectors perpendicular parts of their sum? Find the size of the sum.
:::
