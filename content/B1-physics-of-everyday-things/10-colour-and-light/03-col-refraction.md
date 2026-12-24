---
title: Light bends in water
---

Stand a straw in a glass of water and look from the side. The straw seems to break at the surface, and the part under water looks shifted. Look down into a clear pool, and the bottom seems closer than it is. Nothing has moved, so the light must change its path as it leaves the water. By how much does it bend, and does every colour bend by the same angle?

## The bending at a surface

Light travels more slowly in water than in air. The [refractive index]{.idx} $n$ of a material is the speed of light in empty space divided by its speed in the material. For water $n = 1.333$ for yellow light, so light in water moves at $\qty{2.25e8}{m/s}$, three quarters of its speed in air. Air has $n = 1.0003$, and here we take it as 1.

A slower wave bends when it meets the surface at a slant. Think of a line of people walking arm in arm from a road onto sand. The first one to reach the sand slows down first, and the line turns toward the side that slowed. E3 turns this picture into the law of refraction, @eq:rfr-snell (@sec:rfr-snell):
$$ n_1 \sin\theta_1 = n_2 \sin\theta_2 . $$
The angles are measured from the normal, the line at a right angle to the surface. Going from air into water, the ray bends toward the normal. Coming out of water into air, it bends away from it. @fig:col-snell shows both cases.

::: figure fig:col-snell {fig=b1-10-snell width=1}
A ray of light at a flat surface between air (top) and water (bottom). The dashed line is the normal. (a) A ray in air at $\qty{50}{°}$ from the normal enters the water and goes on at $\qty{35.1}{°}$, bent toward the normal. (b) A ray from under the water at $\qty{35.1}{°}$ leaves at $\qty{50}{°}$, bent away from the normal. Part of the light is reflected at each surface, drawn as a thin ray.
:::

::: example ex:col-snell (A ray into a pond)
Sunlight meets the flat surface of a pond at $\qty{50}{°}$ from the normal. At what angle does it go on in the water, with $n = 1.333$?

*Estimate.* The ray bends toward the normal, so the angle is less than $50^\circ$. The sine falls by a quarter, from about 0.77 to about 0.57, which is a little above $30^\circ$.

*Solution.* By @eq:rfr-snell with $n_1 = 1$ and $n_2 = 1.333$,
$$ \sin\theta_2 = \frac{\sin 50^\circ}{1.333} = \frac{0.7660}{1.333} = 0.5747 , \qquad \theta_2 = 35.1^\circ . $$

*Check.* The angle in the water is smaller than in the air, as it must be when the ray enters the slower material. Both sines are numbers with no unit.
:::

The pool that looks shallow follows from the same law. Rays from a stone on the bottom leave the water bent away from the normal. Your eye follows them back in straight lines, and they seem to come from a point higher up. For a view from straight above, E3 shows that the depth seems divided by $n$ (@eq:rfr-apparent-depth). A pool with a depth of $\qty{2}{m}$ seems to have a depth of $\qty{1.5}{m}$, since $2/1.333 = 1.50$. Children who jump in where it looks shallow can find the water over their heads.

## The coin in the mug

The coin of the opening shows the same effect. Put a coin at the bottom of an empty mug, and lower your head until the rim hides it. Light from the coin travels in a straight line, and the rim blocks the line to your eye. @fig:col-coin shows what happens when a friend pours water in slowly. A ray from the coin now meets the surface and bends away from the normal, so it leaves at a flatter slant. This flatter ray clears the rim and reaches your eye. The coin comes back into view, though neither you nor the coin has moved.

::: figure fig:col-coin {fig=b1-10-coin width=1}
A coin on the bottom of a mug, seen by an eye a little below the line of the rim. (a) The mug is empty: the straight line from the coin to the eye is blocked by the rim. (b) The mug is full of water. A ray from the coin bends away from the normal at the surface, passes over the rim and reaches the eye. The dashed line shows where the eye sees the coin, higher than it lies.
:::

## Each colour bends differently

The index of water is a little different for each colour. Light of short wavelength moves a little more slowly in water, so violet bends a little more than red. This spread of the index with the wavelength is called [dispersion]{.idx}. @fig:col-index plots the index of water at $\qty{20}{°C}$ from the data set `refractive-index`. It uses the formula that Daimon and Masumura fitted to their measurements [@daimon2007].

::: figure fig:col-index {fig=b1-10-index width=1}
The refractive index of water at $\qty{20}{°C}$ against the wavelength, across the visible band, from the data set `refractive-index`. The index falls from 1.3436 at $\qty{400}{nm}$ to 1.3305 at $\qty{700}{nm}$. The points mark violet at $\qty{400}{nm}$, yellow at $\qty{589}{nm}$ and red at $\qty{700}{nm}$.
:::

The change is small, about one percent across the band, but it is enough to split the colours. Take the ray of @ex:col-snell again. For red light at $\qty{700}{nm}$, $n = 1.3305$, and the ray goes on at $\qty{35.15}{°}$. For violet at $\qty{400}{nm}$, $n = 1.3436$, and it goes on at $\qty{34.76}{°}$. The two colours leave the surface $\qty{0.39}{°}$ apart. That is less than the width of the full Moon, which is about $\qty{0.5}{°}$. So a single flat surface spreads white light only a little, and you seldom see colours in a pond.

A glass prism makes the spread larger. The light bends twice in the same sense, once on the way in and once on the way out. Newton used a prism in 1666 to split sunlight into its colours [@newton1704]. E3 gives the least angle by which a prism turns a ray, @eq:rfr-min-deviation. For a common glass, BK7, in a prism with a $60^\circ$ top, red light at $\qty{700}{nm}$ has $n = 1.5131$ and is turned by $\qty{38.3}{°}$. Violet at $\qty{405}{nm}$ has $n = 1.5302$ and is turned by $\qty{39.8}{°}$. The colours now fan out over $\qty{1.5}{°}$, three times the width of the Moon. @fig:col-prism draws the fan.

::: figure fig:col-prism {fig=b1-10-prism width=1}
A narrow beam of white light through a glass prism with a $60^\circ$ top, at the angle of least turning. The beam is split into a fan of colours. Red at $\qty{700}{nm}$ is turned by $\qty{38.3}{°}$ and violet at $\qty{405}{nm}$ by $\qty{39.8}{°}$. The spread is drawn larger than to scale so that the colours can be told apart.
:::

## Light trapped in the water

Swim under water and look up. Above you is a bright round window, and outside it the surface shines like a mirror. Light that comes out of the water bends away from the normal, and the angle in the air is larger than in the water. At some angle in the water the ray in the air lies flat along the surface, at $90^\circ$. Beyond that angle no light can leave. All of it is reflected back into the water. This is [total internal reflection]{.idx}, and the angle where it starts is the [critical angle]{.idx} $\theta_\mathrm{c}$. From @eq:rfr-critical (@sec:rfr-tir), with $n_2 = 1$ for air,
$$ \sin\theta_\mathrm{c} = \frac{1}{n} . $$ {#eq:col-critical}

::: example ex:col-critical (The window of the swimmer)
Find the critical angle for water with $n = 1.333$. Through what full angle does a swimmer see the sky?

*Estimate.* $1/1.333$ is $0.75$, and $\sin 45^\circ$ is about 0.71, so the angle is a little above $45^\circ$.

*Solution.* By @eq:col-critical,
$$ \sin\theta_\mathrm{c} = \frac{1}{1.333} = 0.7502 , \qquad \theta_\mathrm{c} = 48.6^\circ . $$
Rays from the whole sky, from horizon to horizon, come down inside a cone of half angle $48.6^\circ$. The full angle of the cone is $2 \times 48.6^\circ = 97.2^\circ$.

*Check.* The sky spans $180^\circ$ from horizon to horizon. It is squeezed into a cone of $97^\circ$, since a ray that enters the water bends toward the normal. The angle depends only on $n$, not on the depth of the swimmer.
:::

@fig:col-window shows the cone. A swimmer lower down sees the same angle, so the round window looks larger on the surface. Outside it, the surface reflects the bottom of the pool. The critical angle also changes a little with the colour, from $\qty{48.1}{°}$ for violet to $\qty{48.7}{°}$ for red. So the edge of the window has a thin rim of colour.

::: figure fig:col-window {fig=b1-10-window width=1}
A swimmer under water looks up. Rays from the whole sky reach the eye inside a cone with a half angle of $\qty{48.6}{°}$, the critical angle. Its full angle is $\qty{97.2}{°}$. The ray at the edge of the cone comes from the horizon and grazes the surface. A ray from the bottom that meets the surface beyond the critical angle is reflected back down.
:::

Total internal reflection carries the internet. A glass fibre holds the light inside it by reflection at its walls, over many kilometres. In a raindrop, light can also reflect off the back of the drop, though only part of it, as the next section shows. Bending, splitting of the colours and reflection inside a drop are the three parts of a rainbow.

::: check chk:col-refraction
1. A ray in air meets glass with $n = 1.50$ at $\qty{30}{°}$ from the normal. At what angle does it go on in the glass?
2. Seen from straight above, the bottom of a river seems $\qty{0.9}{m}$ below the surface. What is the true depth?
3. Find the critical angle for glass with $n = 1.50$. Is it larger or smaller than for water?
:::
