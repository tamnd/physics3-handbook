---
title: Work from a graph
---

Stretch a spring, and its pull on your hand grows as it gets longer. Which force goes into $W = F d$, the small one at the start or the large one at the end? Neither of them gives the right answer, and this section finds the work of a changing force from the area under a graph. S14 found a distance in the same way, from the area under a velocity graph (@sec:acc-area).

## The area under the graph

Plot the force along the displacement against the distance moved, @fig:wrk-areas. A constant force gives a level line at the height $F$. Over the distance $d$, the region under the line is a rectangle, $F$ high and $d$ wide. Its area is $F d$, the work of @eq:wrk-along. So for a constant force, the work is the area under the **force against distance graph**.

::: figure fig:wrk-areas {fig=s15-02-areas width=1}
Force against distance. (a) A constant force $F$ over the distance $d$: the shaded rectangle has the area $F d$, the work. (b) A force that changes, cut into thin strips. Over each strip the force is nearly constant, so each strip is a small rectangle, and the strips together fill the area under the curve.
:::

A force that changes can be cut into thin strips, as in @fig:wrk-areas (b). Over a narrow strip the force hardly changes, so its work is close to the area of a thin rectangle. The work of the whole push is the sum of the strips. The thinner the strips, the closer their sum comes to the area under the curve. So for any force along the motion,
$$ W = \text{the area under the force against distance graph} . $$ {#eq:wrk-area}

The rule holds when the graph shows the component of the force along the displacement. An area below the axis, where that component is negative, counts as negative work. The area has the unit of the force times the unit of the distance. So a graph in newtons and metres gives the work in joules.

## The work to stretch a spring

A hand stretches a spring slowly from its natural length, @fig:wrk-spring. By Hooke's law, @eq:spr-hooke, the hand pulls with $F = k x$ when the extension is $x$. The graph of $F$ against $x$ is a straight line through the origin. The region under it, up to the extension $x$, is a triangle with the base $x$ and the height $k x$. Its area is half the base times the height:
$$ W = \tfrac12 \times x \times k x = \tfrac12 k x^2 . $$ {#eq:wrk-spring}

This is the work of the hand on the spring. The rule holds for a spring that obeys Hooke's law over the whole stretch, stretched slowly from its natural length. By the third law, the spring pulls back on the hand with a force of the same size. It does the work $-\tfrac12 k x^2$ on the hand.

::: figure fig:wrk-spring {fig=s15-02-spring width=0.9 interactive=wrk-area}
(a) A hand stretches a spring by the extension $x$. (b) The pull of the hand against the extension: a straight line, $F = k x$. The shaded triangle under the line has the area $\tfrac12 k x^2$, the work of the hand.
:::

In the moving version of @fig:wrk-spring, one slider sets the stiffness $k$ and another stretches the spring. The pull and the shaded triangle grow as the spring stretches, and the work is the area of the triangle. At zero extension the triangle and the work vanish.

::: example ex:wrk-spring (Stretching a spring)
A spring has $k = \qty{200}{N/m}$. (a) Find the work to stretch it slowly from its natural length by \qty{0.10}{m}. (b) Find the work to stretch it on, from \qty{0.10}{m} to \qty{0.20}{m}.

Inputs: $k = \qty{200}{N/m}$; $x_1 = \qty{0.10}{m}$; $x_2 = \qty{0.20}{m}$.

Estimate: the pull grows from 0 to \qty{20}{N} over the first \qty{0.10}{m}, about \qty{10}{N} on average, so the work is about \qty{1}{J}.

(a) By @eq:wrk-spring,
$$ W_1 = \tfrac12 k x_1^2 = \tfrac12 \times \qty{200}{N/m} \times (\qty{0.10}{m})^2 = \qty{1.0}{J} . $$

(b) The pull grows from $k x_1 = \qty{20}{N}$ to $k x_2 = \qty{40}{N}$, @fig:wrk-ex-spring. The region under the line is a trapezoid, so its area is the mean of the two heights times the width:
$$ W_2 = \frac{\qty{20}{N} + \qty{40}{N}}{2} \times \qty{0.10}{m} = \qty{3.0}{J} . $$

Units: newtons per metre times metres squared give newton metres, that is joules.

Check: the whole stretch to \qty{0.20}{m} takes $\tfrac12 \times \qty{200}{N/m} \times (\qty{0.20}{m})^2 = \qty{4.0}{J}$. This is $\qty{1.0}{J} + \qty{3.0}{J}$, as it should be. The second \qty{0.10}{m} takes three times the work of the first, because the pull is larger all the way.
:::

::: figure fig:wrk-ex-spring {fig=s15-02-ex-spring width=0.9}
The pull of the hand on the spring of @ex:wrk-spring against the extension. The triangle from 0 to \qty{0.10}{m} has the area \qty{1.0}{J}. The trapezoid from \qty{0.10}{m} to \qty{0.20}{m} has the area \qty{3.0}{J}.
:::

Each new centimetre of stretch takes more work than the one before, since the pull grows as the spring stretches. What happens to the work when the extension doubles? It grows four times, because $x$ is squared in @eq:wrk-spring. Chapter 3 returns to this work, stored in the spring as elastic energy.

## A push that changes

How do you find the area under a graph with a corner in it? The area rule works for any graph that you can cut into shapes with known areas. Triangles, rectangles and trapezoids are enough for the graphs of this book (math3:S7, Chapter 7).

::: example ex:wrk-push (A push that builds up)
A shopper starts to push a heavy trolley from rest. The push along the floor grows steadily from 0 to \qty{40}{N} over the first \qty{0.50}{m}, then stays at \qty{40}{N} up to \qty{2.00}{m}, @fig:wrk-ex-push. Find the work of the push over the \qty{2.00}{m}.

Inputs: the graph of @fig:wrk-ex-push.

Estimate: a steady \qty{40}{N} over the whole \qty{2.00}{m} would do \qty{80}{J}. The slow start removes a little, so the work is somewhat less than \qty{80}{J}.

*The triangle.* From 0 to \qty{0.50}{m}, the area is $\tfrac12 \times \qty{0.50}{m} \times \qty{40}{N} = \qty{10}{J}$.

*The rectangle.* From \qty{0.50}{m} to \qty{2.00}{m}, the area is $\qty{1.50}{m} \times \qty{40}{N} = \qty{60}{J}$.

*The work.* The whole area is
$$ W = \qty{10}{J} + \qty{60}{J} = \qty{70}{J} . $$

Units: metres times newtons give joules.

Check: the work is less than the \qty{80}{J} of a steady push, by \qty{10}{J}. The missing part is the triangle above the slope of the graph, with the same area as the triangle below it.
:::

::: figure fig:wrk-ex-push {fig=s15-02-ex-push width=0.9}
The push on the trolley of @ex:wrk-push against the distance. The shaded triangle, from 0 to \qty{0.50}{m}, has the area \qty{10}{J}. The shaded rectangle, from \qty{0.50}{m} to \qty{2.00}{m}, has the area \qty{60}{J}.
:::

::: check chk:wrk-graphs
1. A force of \qty{25}{N} acts along the motion over \qty{3.0}{m}. Sketch its graph, and find the work from the area.
2. Find the work to stretch a spring of $k = \qty{500}{N/m}$ by \qty{0.040}{m} from its natural length.
3. The extension of a spring doubles. By what factor does the work to stretch it grow?
4. A push grows steadily from \qty{10}{N} to \qty{30}{N} over \qty{2.0}{m}. Find its work.
5. In a force against distance graph, what does an area below the axis mean?
:::
