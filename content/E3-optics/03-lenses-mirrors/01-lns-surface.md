---
title: One curved surface
---

A flat surface of water makes a pool look shallower, but it does not bring rays together. Curve the surface, and the rays from one point can meet again at another point. The simplest case is one spherical surface between two materials. Examples are the round end of a glass rod and the front of the eye. Every lens is two such surfaces, so we start with one.

## Refraction at a sphere

How does a curved surface bend a ray? At each point it obeys Snell's law with the local normal. For a sphere the normal at each point goes through the centre of curvature $C$. In @fig:lns-surface a point $O$ on the axis sends a ray towards the surface. The ray rises at the angle $\alpha$ and meets the surface at the height $h$, where the normal makes the angle $\varphi$ with the axis. In the glass it goes down at the angle $\beta$ and crosses the axis at $I$.

::: figure fig:lns-surface {fig=e3-03-surface width=0.85}
Refraction at a spherical surface with its centre $C$ to the right of the vertex $V$. A ray from the point $O$ on the axis rises at $\alpha$ and meets the surface at the height $h$. There the normal (dashed) goes through $C$ at the angle $\varphi$ to the axis. The ray meets the surface at $\theta_1 = \alpha + \varphi$ from the normal, goes on at $\theta_2 = \varphi - \beta$, and crosses the axis at $I$. The angles are drawn much larger than in the paraxial approximation.
:::

The angles in the figure obey two rules. The angle of incidence, from the normal, is $\theta_1 = \alpha + \varphi$. The angle of refraction is $\theta_2 = \varphi - \beta$. Snell's law, $n_1\sin\theta_1 = n_2\sin\theta_2$, then fixes $\beta$ for each $\alpha$. In general the rays from $O$ that meet the surface at different heights cross the axis at different points. So one point does not give one sharp image.

Every drawing of this chapter keeps the same signs. Light goes from left to right. The object distance $s_\mathrm{o}$ is positive for an object to the left of the surface. The image distance $s_\mathrm{i}$ is positive for an image to the right. The radius $R$ is positive when the centre of curvature lies to the right of the surface, as in @fig:lns-surface.

## The paraxial approximation

Now take only the rays that stay close to the axis and make small angles with it. For these paraxial rays each sine and each tangent is close to its angle in radians, and the surface near the axis is almost flat. This is the **paraxial approximation**. It makes Snell's law linear, $n_1\theta_1 = n_2\theta_2$, and it gives $\alpha \approx h/s_\mathrm{o}$, $\beta \approx h/s_\mathrm{i}$ and $\varphi \approx h/R$. Put these into the linear law:
$$ n_1\left(\frac{h}{s_\mathrm{o}} + \frac{h}{R}\right) = n_2\left(\frac{h}{R} - \frac{h}{s_\mathrm{i}}\right) . $$
The height $h$ appears in every term and cancels. So
$$ \frac{n_1}{s_\mathrm{o}} + \frac{n_2}{s_\mathrm{i}} = \frac{n_2 - n_1}{R} . $$ {#eq:lns-surface}
The image distance $s_\mathrm{i}$ does not depend on $h$. Every paraxial ray from $O$ crosses the axis at the same point $I$, and $I$ is the image of $O$.

How small must the angles be? The error of $\sin\theta \approx \theta$ is about $\theta^2/6$. It is 0.5 per cent at $10^\circ$ and 2 per cent at $20^\circ$. @fig:lns-paraxial shows what this does to the rays. A glass surface with $R = \qty{10}{mm}$ brings parallel paraxial rays to a point \qty{29.2}{mm} behind it. A parallel ray at the height of \qty{3}{mm} meets the surface at $17.5^\circ$ from the normal and crosses the axis \qty{0.58}{mm} short of that point. The error grows as $h^2$, so the outer rays blur the image. This is spherical aberration, and later in this chapter we find ways to make it smaller.

::: figure fig:lns-paraxial {fig=e3-03-paraxial width=0.7}
A glass surface with $n = 1.52$ and $R = \qty{10}{mm}$. The curve gives the distance from the vertex at which a ray parallel to the axis crosses the axis, against its height $h$. The paraxial approximation gives \qty{29.2}{mm} for every height (dashed). The exact rays by Snell's law cross shorter: \qty{0.58}{mm} short at $h = \qty{3}{mm}$ and \qty{1.67}{mm} short at $h = \qty{5}{mm}$.
:::

## The image of a point

@eq:lns-surface holds for every sign of its terms. What does a negative image distance mean? The rays then leave the surface spreading out, as if from a point to the left of it. That point is a virtual image, which the eye sees but which no light reaches. A flat surface tests the signs. With $R \to \infty$ the right side is zero, and $s_\mathrm{i} = -(n_2/n_1)\,s_\mathrm{o}$. From water into air, $n_2/n_1 = 1/1.333$, so a stone at \qty{2.0}{m} below the surface has its image \qty{1.50}{m} below it. This is the apparent depth of @eq:rfr-apparent-depth.

Parallel rays come from a point far away, with $s_\mathrm{o} \to \infty$. Then @eq:lns-surface gives the image at
$$ s_\mathrm{i} = \frac{n_2 R}{n_2 - n_1} . $$ {#eq:lns-surface-focus}
For the glass surface of @fig:lns-paraxial this is $1.52 \times 10/0.52 = \qty{29.2}{mm}$. The point is the focus of the surface. A second surface can meet the rays before they reach it. The rays then converge towards a point to the right of the second surface. For that surface the point is a virtual object, with a negative $s_\mathrm{o}$, and @eq:lns-surface holds with this sign too.

## A glass ball

A ball has two surfaces, and both bend a ray towards the axis. It is the strongest lens that you can make from one piece of glass, and small glass balls focus light into optical fibres.

::: example ex:lns-ball (The focus of a glass ball)
A glass ball \qty{10}{mm} in diameter, with $n = 1.52$, stands in sunlight. Where do the paraxial rays come to a focus (@fig:lns-ball)?

*Estimate.* The front surface, with $R = \qty{5}{mm}$, would bring the rays to a focus about \qty{15}{mm} behind it. That is \qty{5}{mm} past the back of the ball. The back surface bends the rays more, so the focus lies closer, a few millimetres behind the ball.

*Solution.* At the front surface $n_1 = 1$, $n_2 = 1.52$ and $R = +\qty{5}{mm}$. By @eq:lns-surface-focus the rays converge towards a point $1.52 \times 5/0.52 = \qty{14.62}{mm}$ to the right of the front. The back surface is \qty{10}{mm} from the front, so this point lies \qty{4.62}{mm} to its right. For the back surface it is a virtual object, with $s_\mathrm{o} = -\qty{4.62}{mm}$. There $n_1 = 1.52$, $n_2 = 1$ and $R = -\qty{5}{mm}$, because the centre lies to the left. @eq:lns-surface gives
$$ \frac{1}{s_\mathrm{i}} = \frac{1 - 1.52}{-5} - \frac{1.52}{-4.615} = 0.1040 + 0.3293 = \qty{0.4333}{mm^{-1}} , $$
so $s_\mathrm{i} = \qty{2.31}{mm}$. The sunlight comes to a focus \qty{2.31}{mm} behind the ball.

*Check.* The focus is $5 + 2.31 = \qty{7.31}{mm}$ from the centre. This agrees with the formula $nD/\big(4(n - 1)\big)$ for a ball of diameter $D$, which @exr:lns-ball-formula derives. The units are millimetres throughout.
:::

::: figure fig:lns-ball {fig=e3-03-ball width=0.75}
Parallel rays through a glass ball of diameter \qty{10}{mm} with $n = 1.52$, drawn with Snell's law at each surface. The paraxial rays meet at the focus $F$, \qty{2.31}{mm} behind the ball and \qty{7.31}{mm} from its centre $C$. The outer rays cross the axis closer to the ball.
:::

So a ball has a short focus. A drop of water on a leaf, or a round bottle of water in a sunny window, focuses sunlight in the same way. A ball of water focuses farther, at $D/2$ behind it, because its index is lower. A bottle of water in the sun can set paper or dry leaves on fire.

::: check chk:lns-surface
1. Light from the air meets a water surface with $R = +\qty{20}{cm}$. Where do parallel paraxial rays meet?
2. Why do all the paraxial rays from one point meet at one point, while the rays at a large angle do not?
3. Light comes from the left. Find the sign of $R$ for a surface that bulges towards the light, and for one that bulges away from it.
4. At about what angle is the error of $\sin\theta \approx \theta$ one per cent?
5. A glass ball has twice the diameter of the ball of @ex:lns-ball. How far behind it is the focus?
:::
