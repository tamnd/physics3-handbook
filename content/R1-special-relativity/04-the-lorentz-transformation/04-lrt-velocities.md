---
title: Adding velocities
---

How fast does a body move in one frame, if we know its velocity in another? @sec:lrt-matrix answered for a body that carries a frame with it, such as the probe of @fig:lrt-opening. Many bodies carry none. A bullet, a pulse of light or the water in a pipe has a velocity, and we want the rule for it. This section reads that rule off the transformation of differences.

## The velocity of a body in two frames

Let the frame $S'$ move along the $x$ axis of $S$ at the speed $v$, as in @sec:lrt-derivation. A body moves along the same axis at the constant velocity $u'$, measured by the rulers and clocks of $S'$. We want its velocity $u$ in $S$.

::: derivation der:lrt-add (The velocity of a body in $S$)
Take two events on the path of the body, for example two ticks of a clock that it carries. In $S'$ they are $\Delta x'$ apart in place and $\Delta t'$ apart in time. The body covers the distance in that time, so

$$
\Delta x' = u'\,\Delta t' .
$$

The rule back to $S$ is @eq:lrt-differences with $v$ replaced by $-v$. Put $\Delta x' = u'\,\Delta t'$ into both lines:

$$
\Delta x = \gamma\,(\Delta x' + v\,\Delta t') = \gamma\,(u' + v)\,\Delta t' ,
$$

$$
\Delta t = \gamma\left(\Delta t' + \frac{v\,\Delta x'}{c^2}\right) = \gamma\left(1 + \frac{u'v}{c^2}\right)\Delta t' .
$$

The velocity in $S$ is the ratio $\Delta x/\Delta t$. The factor $\gamma\,\Delta t'$ appears in both lines and cancels:

$$
u = \frac{u' + v}{1 + u'v/c^2} .
$$ {#eq:lrt-add}
:::

This rule is called **relativistic velocity addition**. The numerator is the Galilean sum of @eq:gal-velocity. The denominator comes from the second term of the time line, the lag of the clocks of $S'$ seen from $S$. The factors $\gamma$ of dilation and contraction cancel; the lag does not.

To go the other way, solve @eq:lrt-add for $u'$. The result is

$$
u' = \frac{u - v}{1 - uv/c^2} ,
$$ {#eq:lrt-add-inverse}

the same rule with $-v$ in place of $v$, as the principle of relativity demands.

With speeds in units of $c$ the rule reads $\beta_u = (\beta_{u'} + \beta)/(1 + \beta_{u'}\beta)$. It is @eq:lrt-two-boosts with new names. A body that moves at a constant velocity is at rest in some inertial frame, so the two rules must agree. The new derivation needs no frame of the body, and it holds for a pulse of light, which has no rest frame.

At everyday speeds the denominator is 1 to many digits. A passenger walks forward at \qty{1.5}{m/s} in an airliner that flies at \qty{250}{m/s}. Then $u'v/c^2 = 1.5 \times 250/(2.998 \times 10^8)^2 = 4.2 \times 10^{-15}$. The Galilean sum of \qty{251.5}{m/s} is too large by about four parts in $10^{15}$, far below anything a speedometer can show. @fig:lrt-add compares the two rules at all speeds.

::: figure fig:lrt-add {fig=r1-04-add width=1 interactive=lrt-add}
Relativistic velocity addition against the Galilean sum. (a) Two equal speeds $\beta_1 = \beta_2$ added. The Galilean sum (dashed) crosses $c$ at $\beta_1 = 0.5$; the relativistic sum stays below $c$. (b) A body moves at $u'$ in a rocket that moves at $0.6c$. Its velocity $u$ for the Earth runs from $-c$ to $c$ as $u'$ runs from $-c$ to $c$.
:::

## The speed of light is a limit

Light has the speed $c$ in every frame, by the second postulate. The rule must keep this property, and it does. Put $u' = c$ in @eq:lrt-add:

$$
u = \frac{c + v}{1 + v/c} = \frac{c\,(1 + v/c)}{1 + v/c} = c .
$$

A pulse of light sent forward from the rocket moves at $c$ for the Earth too, at any $v$. Backward, with $u' = -c$, the same algebra gives $u = -c$.

Two speeds below $c$ add up to a speed below $c$. Write $\beta_1 = u'/c$ and $\beta_2 = v/c$, both between $-1$ and $1$, and let $\beta_u = u/c$. Then

$$
1 - \beta_u = \frac{1 + \beta_1\beta_2 - \beta_1 - \beta_2}{1 + \beta_1\beta_2} = \frac{(1 - \beta_1)(1 - \beta_2)}{1 + \beta_1\beta_2} .
$$ {#eq:lrt-add-limit}

Each factor in the numerator is positive, and so is the denominator, since $|\beta_1\beta_2| < 1$. So $\beta_u < 1$. The same steps with $1 + \beta_u$ give $(1 + \beta_1)(1 + \beta_2)/(1 + \beta_1\beta_2)$, which is positive too, so $\beta_u > -1$. However many times we add speeds below $c$, the result stays below $c$ (@fig:lrt-add).

::: example ex:lrt-probe (The probe and a second probe)
*Problem.* The rocket of @fig:lrt-opening moves at $0.6c$ for the Earth and fires a probe forward at $0.6c$. The probe then fires a second probe forward at $0.6c$, measured by the first probe. How fast does each probe move for the Earth?

*Solution.* By @eq:lrt-add with $u' = 0.6c$ and $v = 0.6c$, the first probe moves at

$$
u_1 = \frac{0.6c + 0.6c}{1 + 0.36} = \frac{1.2c}{1.36} = 0.882c .
$$

For the second probe the first probe plays the part of the rocket, so $v = 0.882c$ and $u' = 0.6c$:

$$
u_2 = \frac{0.6c + 0.882c}{1 + 0.6 \times 0.8824} = \frac{1.482c}{1.529} = 0.969c .
$$

The Galilean rule would give $1.2c$ and $1.8c$.

*Check.* By @eq:lrt-add-limit, $1 - 0.882 = 0.4 \times 0.4/1.36 = 0.118$, which matches the first answer.
:::

## Velocities across the line of motion

A body need not move along the line of the boost. Let it move in $S'$ with the components $u'_x$ along $x'$ and $u'_y$ along $y'$. The sideways distance is the same in both frames, by @eq:lrt-boost. The time between two events on the path is not.

::: derivation der:lrt-add-across (The sideways component)
Take two events on the path of the body, with $\Delta x' = u'_x\,\Delta t'$ and $\Delta y' = u'_y\,\Delta t'$. The line along the motion is as in @der:lrt-add, and it gives @eq:lrt-add for $u_x$ with $u'_x$ in place of $u'$. The time line gives

$$
\Delta t = \gamma\left(1 + \frac{u'_x v}{c^2}\right)\Delta t' .
$$

The sideways line is $\Delta y = \Delta y' = u'_y\,\Delta t'$. Divide it by $\Delta t$:

$$
u_x = \frac{u'_x + v}{1 + u'_x v/c^2}, \qquad u_y = \frac{u'_y}{\gamma\,(1 + u'_x v/c^2)} .
$$ {#eq:lrt-add-across}
:::

The sideways velocity changes although the sideways distance does not. The body covers the same $\Delta y$ in both frames, but the time between the two events is longer in $S$. At $u'_x = 0$ this is time dilation, and the sideways velocity shrinks by $\gamma$.

The light clock of @sec:pst-light-clock is a test. In its own frame the light goes straight up, with $u'_x = 0$ and $u'_y = c$. By @eq:lrt-add-across it has $u_x = v$ and $u_y = c/\gamma$ on the platform. Its speed there is

$$
\sqrt{u_x^2 + u_y^2} = \sqrt{v^2 + c^2\left(1 - \frac{v^2}{c^2}\right)} = c ,
$$

as the second postulate demands. The slanted path of @sec:pst-light-clock comes out of the rule.

::: example ex:lrt-sideways-probe (A probe fired sideways)
*Problem.* The rocket of @fig:lrt-opening, at $0.6c$, fires a probe at $0.6c$ at a right angle to its motion, in its own frame. Find the velocity of the probe for the Earth.

*Solution.* Here $u'_x = 0$, $u'_y = 0.6c$ and $\gamma = 1.25$. By @eq:lrt-add-across, $u_x = 0.6c$ and $u_y = 0.6c/1.25 = 0.48c$ (@fig:lrt-across). The speed is $\sqrt{0.36 + 0.2304}\,c = \sqrt{0.5904}\,c = 0.768c$. The path makes the angle $\arctan(0.48/0.6) = 38.7^\circ$ with the line of the rocket.

*Check.* The Galilean rule keeps $u_y = 0.6c$ and gives the speed $0.849c$ at $45^\circ$. Both answers lie below $c$ here, but only the relativistic one passes the light clock test.
:::

::: figure fig:lrt-across {fig=r1-04-across width=1}
The probe of @ex:lrt-sideways-probe. (a) In the frame of the rocket the probe leaves at $0.6c$ at a right angle. (b) For the Earth it has $0.6c$ along the line and $0.48c$ across it, so it moves at $0.768c$ at $38.7^\circ$. The Galilean rule (dashed) keeps $0.6c$ across it.
:::

::: check chk:lrt-velocities
1. A rocket at $0.5c$ fires a probe backward at $0.5c$ in its own frame. How fast does the probe move for the Earth?
2. A ship at $0.8c$ sends a pulse of light forward. Find its speed for the Earth from @eq:lrt-add.
3. Use @eq:lrt-add-limit to find $1 - \beta_u$ for two speeds of $0.9c$.
4. A rocket at $0.8c$ drops a stone at rest in its own frame, so $u'_x = u'_y = 0$. Find $u_x$ and $u_y$.
:::
