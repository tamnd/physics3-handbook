---
title: Equations of rate
---

Put one hand round a mug that you have filled this minute, and the other round a mug that you filled half an hour ago. The first one is losing heat fast, the second slowly. A law of physics often tells you no more than this: how fast a thing changes now, given how it is now. In this section you write such a law as an equation and draw the slopes that it gives at each point. Then you ask when the slopes fix one curve.

## A rule for the rate

**Newton's law of cooling** says that the rate at which a body loses heat is in proportion to its excess of temperature over the air round it. For a mug of coffee with the temperature $T$ in a room at $T_\mathrm{a}$, the rate of the temperature is
$$ \frac{\mathrm{d}T}{\mathrm{d}t} = -\frac{T - T_\mathrm{a}}{\tau} . $$ {#eq:fod-cooling}
The constant $\tau$ has the unit of a time, so that both sides are in \unit{°C/min}. It is the *time constant* of the mug, and it holds what the rule leaves out: the mass of the coffee, the heat it takes per degree, the area of the mug, and how well heat passes to the air. The minus sign makes a hot mug cool and a cold one warm.

The rule has conditions. The coffee must have one temperature, so it must be mixed, or small enough to even out. The room must stay at $T_\mathrm{a}$. The heat must leave by contact with the air and by radiation. For an excess of a few tens of degrees, both are close to proportional to $T - T_\mathrm{a}$. Steam that leaves an open cup carries heat in a way that the rule does not include. @sec:fod-limits shows how much that matters.

The same shape holds for other laws. Radon atoms decay at random, each with the same chance per second, so a sample loses atoms at a rate in proportion to the number left: $\mathrm{d}N/\mathrm{d}t = -N/\tau$. The charge on a capacitor grows at a rate set by the voltage still missing. The speed of a falling body grows at a rate set by its weight less its drag. Each of these is a *first-order differential equation*: it ties a function to its first derivative and to no higher one. The general form is
$$ \frac{\mathrm{d}y}{\mathrm{d}t} = f(t, y) , $$ {#eq:fod-general}
and a *solution* on an interval of time is a function $y(t)$ with $y'(t) = f\bigl(t, y(t)\bigr)$ at every $t$ of the interval. The equation of a mass on a spring, $\mathrm{d}^2x/\mathrm{d}t^2 = -\omega^2 x$, has a second derivative. It is of second order, and waits for Chapter 13.

## The direction field

Equation @eq:fod-general gives a slope at each point $(t, y)$, before you solve anything. At each point of a grid, draw a short segment with that slope. The picture is the *direction field* of the equation (@fig:fod-direction-field). Take the coffee of the opening, with $T_\mathrm{a} = \qty{20}{°C}$ and the time constant $\tau = \qty{24.66}{min}$ that @ex:fod-coffee finds. The slope at \qty{80}{°C} is $-60/24.66 = \qty{-2.43}{°C/min}$, and at \qty{50}{°C} it is \qty{-1.22}{°C/min}. At \qty{5}{°C} it is $+\qty{0.61}{°C/min}$: a cold drink warms. On the line $T = \qty{20}{°C}$ the slope is zero.

::: figure fig:fod-direction-field {fig=f3-12-direction-field width=1 interactive=direction-field}
The direction field of the cooling law @eq:fod-cooling with $T_\mathrm{a} = \qty{20}{°C}$ and $\tau = \qty{24.66}{min}$: at each point of a grid a short segment has the slope that the law gives there. Four solutions start at the dots, \qty{80}{°C}, \qty{45}{°C} and \qty{5}{°C} at the start and \qty{85}{°C} at twenty minutes; the room, $T = \qty{20}{°C}$ (dashed), is a solution too.
:::

A solution is a curve that is tangent to the segments at every point it passes. You can sketch one by eye: start at a point and follow the segments. The four curves of the figure do this, and they show three things without a formula. Every curve bends toward the room line. The curves fall above this line and rise below it, and the closer they come to it, the flatter they get. And the segments along each level line are all the same, because the slope $f$ depends on $T$ and not on $t$. So the curve that starts at \qty{85}{°C} at twenty minutes is the curve from the start, moved along in time. An equation whose $f$ does not contain $t$ is called *autonomous*.

The level line $T = T_\mathrm{a}$ is a solution of its own: a drink at the temperature of the room stays there. Such a constant solution is an *equilibrium*, or a steady state. Here every other solution tends to it, so it is stable.

## An initial value

The equation by itself has many solutions, one through each point of the plane, and a reading picks one of them. The equation together with a value $y(t_0) = y_0$ at one time is an *initial value problem*. For the mug, the reading \qty{80}{°C} at $t = 0$ picks the curve drawn in the accent colour. The second reading, \qty{60}{°C} at ten minutes, is then a test of the rule. If you do not know $\tau$ yet, it is the way to find $\tau$.

You can always test a proposed solution by putting it back into the equation. That takes a derivative and no cleverness, and every solution in this chapter gets this check.

::: example ex:fod-check (Putting a solution back)
A mug in a room at \qty{20}{°C} has the time constant $\tau = \qty{25}{min}$ and starts at \qty{80}{°C}. A friend proposes $T(t) = 20 + 60\,e^{-t/(\qty{25}{min})}$, in \unit{°C}. A second friend proposes the straight line $T(t) = 80 - 2.40\,t$, with $t$ in minutes, which has the right slope at the start. Which of them solves @eq:fod-cooling?

*Estimate.* The straight line keeps the slope of the start, while the law asks for a slope that shrinks with the excess. The line can be right only at the start.

*First proposal.* By the chain rule, $\mathrm{d}T/\mathrm{d}t = 60 \cdot (-1/25)\,e^{-t/25} = -\tfrac{1}{25} \cdot 60\,e^{-t/25}$. The factor $60\,e^{-t/25}$ is $T - 20$, so $\mathrm{d}T/\mathrm{d}t = -(T - 20)/25$ at every $t$: the equation holds. At $t = 0$ the formula gives $T = 80$, the initial value. At $t = \qty{25}{min}$, $T = 20 + 60\,e^{-1} = \qty{42.0728}{°C}$, the derivative is $-(60/25)\,e^{-1} = \qty{-0.88291}{°C/min}$, and the right side of the law is $-(42.0728 - 20)/25 = \qty{-0.88291}{°C/min}$, the same.

*Second proposal.* Its slope is \qty{-2.40}{°C/min} at every $t$. At $t = \qty{10}{min}$ it gives $T = \qty{56.0}{°C}$, where the law asks for the slope $-(56.0 - 20)/25 = \qty{-1.44}{°C/min}$. The equation fails at every $t$ but the start.

*Check.* At $t = 0$ both proposals have the slope $-60/25 = \qty{-2.40}{°C/min}$, which the law gives at \qty{80}{°C}. The line reaches \qty{20}{°C} at \qty{25}{min} and goes on below the temperature of the room, which no cooling mug does.
:::

## One solution through each point

Suppose that two solutions of one equation started at the same point and then parted. For a law of physics that would be bad news: the same state now would lead to two futures. A theorem rules it out, under a condition. If $f$ and its partial derivative $\partial f/\partial y$ are continuous in a region round the point $(t_0, y_0)$, then the initial value problem has exactly one solution near $t_0$. This is the theorem of existence and uniqueness, and its proof is in math3:N4, Chapter 3.

For the cooling law, $f = -(T - T_\mathrm{a})/\tau$ and $\partial f/\partial T = -1/\tau$, both continuous everywhere. So two solutions never cross or touch, as the curves of @fig:fod-direction-field show. This has a consequence for the mug. The room line is itself a solution, so no other solution can ever reach it. By the rule, the coffee comes as close to the temperature of the room as you like, and never gets there.

A tank of water shows why the theorem needs its condition. Water drains from a hole in the floor of the tank at a speed $\sqrt{2gh}$, by Torricelli's law, so the depth $h$ falls as
$$ \frac{\mathrm{d}h}{\mathrm{d}t} = -k\sqrt{h} , $$ {#eq:fod-torricelli}
with a constant $k$ set by the areas of the hole and the tank. Here $\partial f/\partial h = -k/(2\sqrt{h})$ grows without bound as the tank empties. The solution that starts at the depth $h_0$ is $h = (\sqrt{h_0} - kt/2)^2$ up to the time when it reaches zero, and $h = 0$ after that. Put it back, and you will see that it fits. Every tank empties at some moment and then stays empty (@fig:fod-uniqueness). Forward in time each state still has one future, but an empty tank has many pasts: if $h = 0$ now, you cannot tell when it emptied. The square root breaks the condition at $h = 0$, and there the uniqueness is lost.

::: figure fig:fod-uniqueness {fig=f3-12-uniqueness width=0.5}
The depth of three tanks that drain by @eq:fod-torricelli with $k = \qty{0.010}{m^{1/2}/s}$. Each curve meets the axis at its own time and then runs along it. At the dot all three are at $h = 0$, and the equation cannot tell which of them led there.
:::

::: check chk:fod-rates
1. Which of these are first-order equations: $\mathrm{d}y/\mathrm{d}t = y^2$, $\mathrm{d}^2x/\mathrm{d}t^2 = -x$, $\mathrm{d}v/\mathrm{d}t = g - cv^2/m$?
2. Find the slope of the direction field of @eq:fod-cooling at $T = \qty{50}{°C}$ for a mug with $\tau = \qty{25}{min}$ in a room at \qty{20}{°C}.
3. Show that $y = C\,e^{2t}$ solves $\mathrm{d}y/\mathrm{d}t = 2y$ for every constant $C$, and find the $C$ with $y(0) = 3$.
4. Why can two solutions of the cooling law not cross?
:::
