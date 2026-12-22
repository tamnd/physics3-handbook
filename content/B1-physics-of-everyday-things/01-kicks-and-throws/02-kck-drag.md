---
title: Drag on a ball
---

@sec:kck-flight-without-air showed that the air takes more than a third of the range of a kick. In this section we look at the drag more closely. We find the distance over which the air slows a ball, and we see why the drag coefficient of a ball is not a fixed number.

## The drag length

Take a ball that moves on a nearly level path, fast enough that the drag is the main force along the path. Gravity acts at right angles to a level path, so at first it does not change the speed. Only the drag does.

::: derivation der:kck-drag-length (The speed falls exponentially with the distance)
Let $x$ be the distance along the path and $v$ the speed. With quadratic drag and a constant $C_\mathrm{D}$, Newton's second law along the path is
$$ m\frac{\mathrm{d}v}{\mathrm{d}t} = -\tfrac12 \rho C_\mathrm{D} A v^2 . $$
The ball covers $\mathrm{d}x = v\,\mathrm{d}t$, so $\mathrm{d}v/\mathrm{d}t = v\,\mathrm{d}v/\mathrm{d}x$. Divide both sides by $mv$:
$$ \frac{\mathrm{d}v}{\mathrm{d}x} = -\frac{v}{L_\mathrm{D}}, \qquad L_\mathrm{D} = \frac{2m}{\rho C_\mathrm{D} A} . $$ {#eq:kck-drag-length}
This is a separable equation with a constant $L_\mathrm{D}$. With $v = v_0$ at $x = 0$ its solution is
$$ v = v_0\, e^{-x/L_\mathrm{D}} . $$ {#eq:kck-speed-decay}
:::

The length $L_\mathrm{D}$ is the **drag length** of the ball. Over one drag length the speed falls by the factor $e$, to 37 percent of its first value. The speed falls with the distance, not with the time, and the fall is the same fraction over each equal stretch of the path. The result holds on a level path with a constant $C_\mathrm{D}$; a path that climbs or falls also loses or gains speed to gravity.

The drag length is linked to the terminal speed. From @eq:terminal-speed, $v_t^2 = 2mg/(\rho C_\mathrm{D} A) = g L_\mathrm{D}$, so
$$ L_\mathrm{D} = \frac{v_t^2}{g} . $$ {#eq:kck-drag-length-vt}
A ball with a high terminal speed also has a long drag length. The drag length is the better number for a flat kick or a smash, where the ball moves fast along a nearly straight line.

::: example ex:kck-drag-lengths (The drag lengths of a football and a shot)
Find the drag length of a kicked football and of a shot, with the values of the table of @sec:kck-flight-without-air. How much speed does the football keep after $\qty{25}{m}$?

The football has $m = \qty{0.43}{kg}$, $A = \qty{0.0380}{m^2}$ and $C_\mathrm{D} = 0.25$:
$$ L_\mathrm{D} = \frac{2 \times \qty{0.43}{kg}}{\qty{1.2}{kg/m^3} \times 0.25 \times \qty{0.0380}{m^2}} = \qty{75.4}{m} . $$
The shot has $m = \qty{7.26}{kg}$, $A = \pi (\qty{0.12}{m})^2/4 = \qty{0.0113}{m^2}$ and $C_\mathrm{D} = 0.5$, so $L_\mathrm{D} = \qty{2140}{m}$. The drag length of the shot is 28 times that of the football. A throw of $\qty{20}{m}$ is less than 1 percent of it, and the shot keeps 99 percent of its speed.

After $\qty{25}{m}$ the football keeps the fraction $e^{-25/75.4} = 0.718$ of its speed. A kick at $\qty{25}{m/s}$ reaches the goal at about $\qty{17.9}{m/s}$.
:::

@fig:kck-speed-decay shows @eq:kck-speed-decay for the four balls. The ping-pong ball has $L_\mathrm{D} = \qty{7.16}{m}$. Over the length of the table, $\qty{2.74}{m}$ [@ittf2022], it keeps only 68 percent of its speed. The beach ball, with $L_\mathrm{D} = \qty{2.65}{m}$, loses most of its speed in a few metres.

::: figure fig:kck-speed-decay {fig=b1-01-speed-decay width=0.9}
The speed of four balls on a level path, as a fraction of the first speed, against the distance, from @eq:kck-speed-decay. The drag lengths are $\qty{2140}{m}$ for the shot, $\qty{75.4}{m}$ for the football, $\qty{7.16}{m}$ for the ping-pong ball and $\qty{2.65}{m}$ for the beach ball. The dashed line is the level $1/e$, which each ball reaches at one drag length.
:::

## The Reynolds number

The drag coefficient depends on the way the air flows round the ball. A single number decides the kind of flow: the Reynolds number of M1,
$$ \mathrm{Re} = \frac{\rho v d}{\eta} , $$ {#eq:kck-reynolds}
where $\eta$ is the viscosity of the air, about $\qty{1.8e-5}{Pa.s}$ near $\qty{20}{°C}$. The number has no unit. It compares the inertia of the air that the ball pushes aside with the friction inside the air. Two balls of different sizes at different speeds have the same flow pattern, and the same $C_\mathrm{D}$, when they have the same $\mathrm{Re}$, the same surface and no spin.

::: example ex:kck-reynolds (The Reynolds numbers of a football and a ping-pong ball)
For a football of $d = \qty{0.22}{m}$ at $\qty{25}{m/s}$,
$$ \mathrm{Re} = \frac{\qty{1.2}{kg/m^3} \times \qty{25}{m/s} \times \qty{0.22}{m}}{\qty{1.8e-5}{Pa.s}} = \qty{3.67e5}{} . $$
For a ping-pong ball of $d = \qty{0.040}{m}$ at $\qty{10}{m/s}$, $\mathrm{Re} = \qty{2.67e4}{}$. The football is 5.5 times larger and 2.5 times faster, so its Reynolds number is 14 times larger.
:::

## The drag crisis

@fig:kck-drag-crisis shows the drag coefficient of a smooth sphere against the Reynolds number. The curve is the fit of Morrison to wind-tunnel data for spheres [@morrison2016]. From $\mathrm{Re} = 10^3$ to about $2 \times 10^5$ the coefficient changes little, from about 0.4 to 0.5. This is the range where the quadratic drag law of M1 holds with one $C_\mathrm{D}$. Then, between about $2 \times 10^5$ and $4 \times 10^5$, the coefficient falls to about a quarter of its value. At a higher speed the ball feels less drag than at a lower one. This sudden fall is the **drag crisis**.

::: figure fig:kck-drag-crisis {fig=b1-01-drag-crisis width=1 interactive=kck-drag-crisis}
The drag coefficient of a smooth sphere against the Reynolds number on a logarithmic axis, from the fit of Morrison to wind-tunnel data. The coefficient falls sharply near $\mathrm{Re} = 3 \times 10^5$, the drag crisis. The shaded band is the range of the critical Reynolds number of footballs, $\qty{2.2e5}{}$ to $\qty{3.0e5}{}$, measured by Asai and his colleagues. The marks on the axis are the four balls of @sec:kck-flight-without-air at the speeds of their games. In the moving figure a slider sets the speed of a football, and the point on the curve and the wake behind the ball change.
:::

The cause is in the thin layer of air next to the surface of the ball, the boundary layer. @fig:kck-wakes draws the two cases. At the lower speeds the boundary layer is laminar: the air in it slides in smooth sheets. A laminar layer has little momentum near the wall, and it leaves the surface early, near the widest part of the ball. Behind the ball a wide wake of slow, swirling air forms, and the pressure there stays low. The front of the ball has a high pressure and the back a low one, and this difference is most of the drag.

At a higher Reynolds number the boundary layer becomes turbulent before it leaves the surface. Its eddies carry fast air from outside down to the wall, so the layer stays on the ball longer. It leaves the surface farther back, and the wake is narrower. The pressure behind the ball recovers in part, and the drag falls. For a smooth sphere the separation moves from about $\qty{75}{°}$ from the front point to about $\qty{135}{°}$ across the crisis [@asai2007].

::: figure fig:kck-wakes {fig=b1-01-wakes width=1}
The flow past a ball, drawn, not computed. (a) Below the drag crisis the laminar boundary layer leaves the surface near $\qty{75}{°}$ from the front, and the wake is wide. (b) Above the crisis the turbulent boundary layer leaves near $\qty{135}{°}$, and the wake is narrower. The dots mark the points where the flow leaves the surface.
:::

For a football the crisis comes earlier. Asai and his colleagues measured footballs in a wind tunnel [@asai2007]. With no spin, $C_\mathrm{D}$ was about 0.43 below the crisis and about 0.15 above it. The critical Reynolds number was between $\qty{2.2e5}{}$ and $\qty{3.0e5}{}$, lower than the $\qty{3.5e5}{}$ to $\qty{4.0e5}{}$ that they give for smooth spheres. With our values of $\rho$ and $\eta$ this is a speed of $\qty{15.0}{m/s}$ to $\qty{20.5}{m/s}$ for a ball of $\qty{0.22}{m}$. For a spinning ball at speeds of 22 to 30 m/s, with the spin parameter of @sec:kck-magnus near 0.18, they estimated $C_\mathrm{D}$ near 0.25. This is the model value that we use for a kicked football.

A hard shot or a free kick leaves the foot at about 25 to 35 m/s, above the crisis. Asai and his colleagues expect it to reach the goal before it slows into the crisis [@asai2007]. By @eq:kck-speed-decay, over $\qty{25}{m}$ a football slows by 28 percent. A kick at $\qty{35}{m/s}$ still has $\qty{25.1}{m/s}$ at the goal. A kick at $\qty{25}{m/s}$ has $\qty{17.9}{m/s}$, inside the band, near the end of its flight. A long kick is different. Over $\qty{40}{m}$ a ball kicked at $\qty{30}{m/s}$ slows to about $\qty{17.6}{m/s}$, by @eq:kck-speed-decay, which is inside the band. Its drag coefficient then rises near the end of the flight, and the ball slows faster. A model with one $C_\mathrm{D}$ misses this; a model that takes $C_\mathrm{D}$ from the speed at each step can include it.

## Dimples and seams

The drag crisis comes when the boundary layer turns turbulent. A rough surface trips the layer into turbulence at a lower speed, so it moves the crisis to a lower Reynolds number. The panels and the seams of a football do this, and this is why its crisis comes before that of a smooth sphere. Asai and his colleagues found the football to lie between a smooth sphere and a golf ball [@asai2007]. The dimples of a golf ball move the crisis lower still.

A golf drive leaves the club at about $\qty{70}{m/s}$. For a ball of $\qty{42.67}{mm}$ this is $\mathrm{Re} = \qty{2.0e5}{}$, below the crisis of a smooth sphere. A smooth golf ball would fly in the high-drag range. The dimples put the drive above the crisis of the dimpled ball, in the low-drag range, and the ball goes farther. A rough surface does add friction drag, but at these speeds the friction is a small part of the drag. The narrow wake wins.

::: check chk:kck-drag
1. A tennis ball has $m = \qty{0.057}{kg}$ and $d = \qty{0.066}{m}$. With $C_\mathrm{D} = 0.5$, find its drag length. Over a court of $\qty{24}{m}$, what fraction of its speed does a flat shot keep?
2. Find the Reynolds number of a football at $\qty{10}{m/s}$. Is it above or below the crisis?
3. Why does a rough surface lower the drag of a ball at some speeds and not at others?
:::
