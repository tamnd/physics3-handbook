---
title: The axes of a moving frame
---

The diagram of @sec:std-world-lines uses the rulers and clocks of one frame, $S$. A frame $S'$ that moves along $x$ at the speed $v$ has rulers and clocks of its own. Its observers give each event the coordinates $x'$ and $ct'$ of @eq:lrt-boost. Both sets of coordinates describe the same events, so they belong on the same sheet of paper. This section finds where the axes of $S'$ lie on the diagram of $S$, and how far apart their marks are.

## The two axes of $S'$

Each axis of a frame is a line of events. The time axis of $S'$ holds the events with $x' = 0$, and its space axis holds the events with $ct' = 0$. Both lines follow from the transformation.

::: derivation der:std-axes (The axes of $S'$ on the diagram of $S$)
*The time axis.* The events with $x' = 0$ are the events at the origin $O'$ of $S'$. They form the world line of $O'$, which moves at $v$ and passes the origin of $S$ at the time zero. With $\beta = v/c$, the space line of @eq:lrt-boost reads $x' = \gamma(x - \beta\,ct)$. It is zero when $x = \beta\,ct$.

*The space axis.* The events with $ct' = 0$ happen at the time zero of $S'$. The time line of @eq:lrt-boost, multiplied by $c$, reads $ct' = \gamma(ct - \beta x)$. It is zero when $ct = \beta x$.

*The angles.* The line $x = \beta\,ct$ leans away from the $ct$ axis by the angle $\theta$ with $\tan\theta = \beta$. The line $ct = \beta x$ rises from the $x$ axis by the same angle. So on the diagram of $S$ the axes of $S'$ are

$$
ct' \text{ axis:}\ x = \beta\,ct , \qquad x' \text{ axis:}\ ct = \beta x , \qquad \tan\theta = \beta .
$$ {#eq:std-axes}
:::

The two axes of $S'$ turn toward each other, like the blades of scissors that close (@fig:std-axes). The ray of light $x = ct$ lies halfway between them. At $0.6c$ each axis turns by $\arctan 0.6 = 31.0^\circ$, and the axes of $S'$ meet at $90^\circ - 2 \times 31.0^\circ = 28.1^\circ$. At $0.9c$ they meet at $6.0^\circ$. As $\beta$ nears 1, both axes fold onto the ray of light. For a frame that moves to $-x$, $\beta$ is negative, and the axes turn toward the other ray, $x = -ct$.

The ray of light halves the angle between the axes of $S$ and the angle between the axes of $S'$. So the ray has $x = ct$ in $S$ and $x' = ct'$ in $S'$, and light moves at $c$ in both frames. The second postulate is built into the drawing.

## Reading the coordinates of $S'$

The axes of $S'$ are not perpendicular on the paper, so the coordinates of an event in $S'$ do not come from dropping perpendiculars. They come from lines parallel to the axes. A line of one time in $S'$ has $ct' = \gamma(ct - \beta x)$ fixed, so it is a line $ct - \beta x = \text{constant}$, parallel to the $x'$ axis. A line of one place in $S'$ is parallel to the $ct'$ axis in the same way. To read the time of an event in $S'$, draw through it the line parallel to the $x'$ axis, and see where it crosses the $ct'$ axis. To read its place, draw the line parallel to the $ct'$ axis, and see where it crosses the $x'$ axis. The diagram of $S$ has a square grid, and the grid of $S'$ is made of thin diamonds.

::: figure fig:std-axes {fig=r1-05-axes width=1 interactive=std-axes}
The axes of a frame $S'$ that moves at $0.6c$, drawn on the diagram of $S$ with $x$ and $ct$ in kilometres. (a) The $ct'$ axis is the world line of the origin of $S'$, and the $x'$ axis holds the events at the time zero of $S'$. Each turns by $31.0^\circ$ toward the dashed ray of light, which halves the angle between them. (b) The flash of @ex:lrt-flash, at $x = \qty{1.20}{km}$ and $ct = \qty{3.00}{km}$. The dashed lines through it, parallel to the axes of $S'$, cross them at $ct' = \qty{2.85}{km}$ and $x' = \qty{-0.75}{km}$. The marks on the axes of $S'$ are its kilometres.
:::

## The scale on the tilted axes

The marks of $S'$ need a scale. The unit event of the time axis of $S'$ has $x' = 0$ and $ct' = \qty{1}{m}$. The inverse transformation @eq:lrt-inverse gives its coordinates in $S$, $x = \beta\gamma$ and $ct = \gamma$ in metres. At $0.6c$ that is the event $x = \qty{0.75}{m}$, $ct = \qty{1.25}{m}$. On the paper it lies $\sqrt{1.25^2 + 0.75^2} = 1.46$ times as far from the origin as the unit event of $S$. This is the stretch that the years of the ship showed in @fig:std-chase.

There is a curve through the unit marks of all frames at once. The unit event of the time axis of $S'$ has $c^2t'^2 - x'^2 = \qty{1}{m^2}$. Both frames agree on this quantity, by @eq:lrt-invariant. So the event lies on the curve

$$
c^2t^2 - x^2 = \qty{1}{m^2}
$$ {#eq:std-hyperbola}

of the diagram of $S$, whatever the speed of $S'$. This curve is a hyperbola, with the two rays of light as its asymptotes. The unit event of the space axis of $S'$ has $x' = \qty{1}{m}$ and $ct' = 0$, so it lies on the hyperbola $x^2 - c^2t^2 = \qty{1}{m^2}$. The marks at \qty{2}{m} lie on the hyperbolas with \qty{4}{m^2}, and so on. These curves calibrate the axes of every frame (@fig:std-hyperbolas). Hermann Minkowski drew them in 1908, in the lecture that brought in the spacetime diagram [@minkowski1909].

The unit event of the time axis of $S'$ is the event $(x, ct) = (\beta\gamma, \gamma)$. With the rapidity $\phi$ of @sec:lrt-rapidity this is $(\sinh\phi, \cosh\phi)$. The rapidity is the parameter that moves the unit mark along the hyperbola, as the angle moves a point around a circle.

One more property of the hyperbola is useful in @sec:std-reading. Its tangent at the unit event of the time axis of $S'$ is parallel to the space axis of $S'$.

::: derivation der:std-tangent (The tangent at a unit mark)
Take the hyperbola of @eq:std-hyperbola, $c^2t^2 - x^2 = 1$ in metres. Take a small step along it from the event $(x, ct)$ to $(x + dx, ct + d(ct))$. The left side stays 1, so to first order $2\,ct\,d(ct) - 2x\,dx = 0$. The slope of the hyperbola is therefore

$$
\frac{d(ct)}{dx} = \frac{x}{ct} .
$$

At the unit event of the time axis of $S'$, $x/ct = \beta\gamma/\gamma = \beta$. The space axis of $S'$, $ct = \beta x$, has the slope $\beta$ too. So the tangent at the unit event is parallel to the $x'$ axis. It is the line $ct' = \qty{1}{m}$ of $S'$.
:::

The hyperbola touches the line of each time of $S'$ at the mark where that line meets the $ct'$ axis. For $S$ the same holds: the hyperbola touches the horizontal line $ct = \qty{1}{m}$ at the event $x = 0$. The figure looks the same from every frame, as the principle of relativity demands.

::: figure fig:std-hyperbolas {fig=r1-05-hyperbolas width=1}
The hyperbolas that calibrate the axes, on the diagram of $S$ with $x$ and $ct$ in metres. The upper curve, $c^2t^2 - x^2 = \qty{1}{m^2}$, crosses each time axis at its first metre. It crosses the $ct$ axis of $S$, the $ct'$ axis of a frame at $0.6c$ at $x = 0.75$, $ct = 1.25$, and the axis of a frame at $-0.6c$. The side curves, $x^2 - c^2t^2 = \qty{1}{m^2}$, cross the space axes at their first metre. The dashed rays of light are the asymptotes of all four branches. At the mark of the $ct'$ axis, the tangent to the hyperbola runs parallel to the $x'$ axis.
:::

## The flash on the diagram

The flash of Chapter 4 makes a test of the method.

::: example ex:std-flash-diagram (The coordinates of the flash read off the diagram)
*Problem.* The flash of @ex:lrt-flash happens at $x = \qty{1.20}{km}$ and $t = \qty{10.0}{\micro s}$ in the frame $S$ of the Earth. A rocket moves at $0.6c$ along $x$. Find the place and the time of the flash in the frame of the rocket from a diagram, and compare with the transformation.

*Solution.* In kilometres, $ct = 0.29979 \times 10.0 = \qty{3.00}{km}$. Draw the axes of $S'$ by @eq:std-axes: the $ct'$ axis through $(x, ct) = (0.6, 1)$ and the $x'$ axis through $(1, 0.6)$. Mark them in kilometres with the hyperbolas: the first kilometre of the $ct'$ axis is at $(0.75, 1.25)$, and the first kilometre of the $x'$ axis at $(1.25, 0.75)$. Draw through the flash the line parallel to the $x'$ axis. It crosses the $ct'$ axis a little before the third mark, at about $ct' = \qty{2.85}{km}$. The line parallel to the $ct'$ axis crosses the $x'$ axis behind the origin, three quarters of the way to the mark at $-1$, so $x' = \qty{-0.75}{km}$ (@fig:std-axes b). The transformation gives

$$
ct' = 1.25\,(3.00 - 0.6 \times 1.20) = \qty{2.85}{km} , \qquad x' = 1.25\,(1.20 - 0.6 \times 3.00) = \qty{-0.75}{km} .
$$

*Check.* @ex:lrt-flash found $t' = \qty{9.50}{\micro s}$, so $ct' = 0.29979 \times 9.50 = \qty{2.85}{km}$, and $x' = \qty{-748}{m}$. The diagram gives two digits, which is all that a drawing can give. Its use is to show at a glance that the flash is behind the rocket and later than $t' = 0$.
:::

::: check chk:std-moving-axes
1. Find the angle by which each axis of $S'$ turns at $0.8c$, and the angle between the two axes.
2. Where are the unit events of the two axes of $S'$ at $0.8c$, on the diagram of $S$? Check that each lies on its hyperbola.
3. A line on the diagram of $S$ is parallel to the $x'$ axis of $S'$. What do the events on it have in common?
4. Why are the axes of $S'$ not perpendicular on the paper, although $S'$ is as good a frame as $S$?
:::
