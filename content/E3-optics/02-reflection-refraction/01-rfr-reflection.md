---
title: Reflection
---

You see a page because it sends back some of the light that falls on it. A page sends the light back in all directions, so you can read it from any side. A mirror, a still pond or a window at night sends it back in one direction only, and then you see an image. Which direction is that, and where is the image?

## The law of reflection

The page and the mirror differ only in how smooth they are. A surface that is smooth on the scale of the wavelength reflects a parallel beam as a parallel beam. This is specular reflection. Paper or a painted wall is rough, with small faces at all angles. Each face obeys the same rule, but together they send the light out in all directions. This is diffuse reflection, and it is how you see most objects.

So we need the rule for one smooth face. It uses three lines: the incident ray, the reflected ray, and the normal to the surface where the ray meets it. We measure the angles from the normal, not from the surface.

::: definition def:rfr-law-of-reflection (Law of reflection)
The **law of reflection**: the reflected ray lies in the plane of the incident ray and the normal, on the other side of the normal. The angle of reflection equals the angle of incidence,
$$ \theta_\mathrm{r} = \theta_\mathrm{i} . $$ {#eq:rfr-reflection}
:::

The same law holds for every wavelength and every smooth material, from a silver mirror to the surface of water. But it says only where the reflected light goes, not how much of it goes there. A glass window reflects about 4 percent of the light at each face, and a silver mirror about 95 percent. Chapter 6 finds these fractions from the fields.

For two or three mirrors in a row, a short form with vectors helps. Let $\hat{\mathbf{u}}$ be the direction of the incident ray and $\hat{\mathbf{n}}$ the unit normal of the mirror. The reflection keeps the part of $\hat{\mathbf{u}}$ along the surface and turns round the part along the normal:
$$ \hat{\mathbf{u}}' = \hat{\mathbf{u}} - 2(\hat{\mathbf{u}} \cdot \hat{\mathbf{n}})\,\hat{\mathbf{n}} . $$ {#eq:rfr-reflection-vector}
This is a linear map of the direction, the reflection in the plane of the mirror (math3:A1). Applied twice, it gives back $\hat{\mathbf{u}}$.

## The image in a plane mirror

Where is the face that you see in a mirror? Start with one point source $P$ in front of a plane mirror. It sends rays to the mirror in many directions. Each reflected ray, drawn back behind the mirror, passes through one point $P'$. This point lies on the normal through $P$, as far behind the mirror as $P$ is in front of it (@fig:rfr-mirror). The two right triangles of the figure share a side and have equal angles, so they are congruent.

::: figure fig:rfr-mirror {fig=e3-02-mirror width=0.9}
(a) The law of reflection: the incident ray, the normal and the reflected ray, with $\theta_\mathrm{r} = \theta_\mathrm{i}$. (b) The image in a plane mirror. Rays from the point $P$ reflect at the mirror and reach the eye. Drawn back behind the mirror (dashed lines), they all pass through the point $P'$, as far behind the mirror as $P$ is in front.
:::

To the eye, the reflected light comes from $P'$, so the eye sees an image there. But no light reaches $P'$, because the mirror has nothing behind it. A screen at $P'$ stays dark. An image that light only seems to come from is a virtual image.

Each point of an object has its image at the same distance behind the mirror. So the image has the same size as the object and the same way up. Then why does a right hand look like a left hand in a mirror? The image is reversed only in depth: a hand that points at the mirror has an image that points back at it. The mirror does not swap left and right. It swaps front and back.

::: example ex:rfr-bathroom (The bathroom mirror)
You are \qty{1.80}{m} tall, with your eyes \qty{0.10}{m} below the top of your head, and you stand \qty{1.5}{m} in front of a wall mirror. How far away is your image? How tall must the mirror be for you to see your whole body, and where must it hang? Does the answer change if you step back?

*Estimate.* The image is as far behind the mirror as you are in front, so about \qty{3}{m} from you. Each ray goes to the mirror and back to the eye, so the mirror needs about half your height.

*Solution.* The image is \qty{1.5}{m} behind the mirror, so \qty{3.0}{m} from your eyes. The ray from the top of your head reaches your eye by way of the mirror. It reflects halfway between the heights of the head and the eye, at $(1.80 + 1.70)/2 = \qty{1.75}{m}$. The ray from your feet reflects halfway between the floor and the eye, at $1.70/2 = \qty{0.85}{m}$. So the mirror must reach from \qty{0.85}{m} to \qty{1.75}{m} above the floor: it is \qty{0.90}{m} tall, half your height. The distance to the mirror does not enter. If you step back, the image moves back with you, and you still see the same part of yourself.

*Check.* The heights halfway between two points are the averages of their heights, and $0.90 = 1.80/2$. The answer is independent of the distance, as it must be. At any distance, each point of the mirror that the rays use is halfway up in height.
:::

## Two mirrors and the corner cube

What happens to the reflected ray when the mirror turns? Turn a mirror by the angle $\alpha$ about an axis in its plane. The normal turns by $\alpha$, the angle of incidence changes by $\alpha$, and the angle of reflection changes by $\alpha$ too. So the reflected ray turns by $2\alpha$. Foucault's turning mirror of Chapter 1 uses this doubling (@sec:lit-speed). So does the light lever of a sensitive balance, which turns a small twist into a large move of a spot on a wall.

Now let a ray meet two mirrors in turn. Each mirror reflects the direction, and two reflections together make a rotation. If the mirrors meet at the angle $\beta$, the ray leaves turned by $2\beta$ from its first direction, whatever its angle of incidence. Two mirrors at $90^\circ$ turn a ray by $180^\circ$: it goes back parallel to itself (@fig:rfr-corner a). In the vector form, the first mirror turns round the $x$ part of the direction and the second turns round the $y$ part.

::: figure fig:rfr-corner {fig=e3-02-corner width=1}
(a) Two mirrors at $90^\circ$. A ray that meets both of them goes back parallel to itself, at any angle of incidence. (b) A corner cube, three mirrors at right angles to one another, like the inside corner of a box. A ray that meets all three goes back parallel to itself, from any direction in front of the cube.
:::

Add a third mirror at right angles to the other two, and you have a corner cube. Each mirror turns round one of the three parts of the direction, so after all three the direction is $-\hat{\mathbf{u}}$. The ray goes back towards its source, from whatever direction it came (@fig:rfr-corner b). You prove this in @exr:rfr-corner-proof. The red reflector of a bicycle is an array of small corner cubes, so the light of a car comes back to its driver. For the same reason, the reflectors on the Moon are arrays of corner cubes of glass (@sec:lit-speed). A flat mirror there would send the pulse back only if it pointed exactly at the Earth.

::: check chk:rfr-reflection
1. A ray meets a mirror at $35^\circ$ from the normal. Find the angle between the incident and the reflected rays.
2. You walk towards a mirror at \qty{1.0}{m/s}. How fast does your image come towards you?
3. Is the image of a candle in a window at night real or virtual? Could you catch it on a sheet of paper?
4. A mirror turns by $0.50^\circ$. By how much does a spot of light reflected from it move on a wall \qty{4.0}{m} away?
5. Why does a corner cube send light back to its source, while a flat mirror does so only when it faces the source?
:::
