---
title: Conservation of mechanical energy
---

Watch a heavy bob that swings on a long string. It is fast at the bottom and stops for an instant at each end, and it climbs almost to the same height every time. Something is kept while the speed and the height change. We have the two results that we need to find it. The net work on a body changes its kinetic energy, by @thm:work-energy. The work of a conservative force is minus the change of its potential energy, by @eq:work-minus-delta-u. Put them together, and you get a quantity that does not change while the body moves.

## The energy balance

::: derivation der:energy-balance (The energy balance of a body)
Split the forces on a body into the conservative ones and the rest, the [non-conservative forces]{.idx key="non-conservative force"} such as friction, drag and the push of a hand. The net work splits in the same way: $W_\text{net} = W_\text{c} + W_\text{nc}$. The work of the conservative forces is $W_\text{c} = -\Delta U$, where $U$ is the sum of their potential energies. The work-energy theorem gives $\Delta K = -\Delta U + W_\text{nc}$, or
$$ \Delta K + \Delta U = W_\text{nc} . $$ {#eq:energy-balance}
:::

::: definition def:mechanical-energy (Mechanical energy)
The **mechanical energy** of a body is the sum of its kinetic energy and its potential energy:
$$ E = K + U . $$ {#eq:mechanical-energy}
:::

::: lean der:energy-balance
Lean checks @eq:energy-balance for a body that obeys the second law with the net force $\mathbf{F}_\text{c} + \mathbf{F}_\text{nc}$. The conservative force is $\mathbf{F}_\text{c} = -\nabla U$ at each point, and $U$ has a gradient at each point. The work $W_\text{nc}$ is the integral of the power $\mathbf{F}_\text{nc}\cdot\mathbf{v}$ from $t_A$ to $t_B$, and Lean assumes that this integral exists.
:::

::: lean def:mechanical-energy
Lean defines the mechanical energy of a body of mass $m$ at the position $\mathbf{r}$ with the velocity $\mathbf{v}$ as $\tfrac12 m v^2 + U(\mathbf{r})$, where the potential energy $U$ is a function of the position.
:::

@eq:energy-balance then reads $\Delta E = W_\text{nc}$. The non-conservative forces are the only ones that change the mechanical energy. When they do no work, $E$ stays constant.

::: theorem thm:conservation-of-mechanical-energy (Conservation of mechanical energy)
When only conservative forces do work on a body, its mechanical energy is the same at every point of its path:
$$ K_A + U_A = K_B + U_B . $$ {#eq:energy-conservation}
:::

::: lean thm:conservation-of-mechanical-energy
Lean checks @eq:energy-conservation in the model of @der:energy-balance, on the condition that the power $\mathbf{F}_\text{nc}\cdot\mathbf{v}$ of the non-conservative force is zero at each time. So a force that is perpendicular to the velocity at each time does not change $E$.
:::

We call @thm:conservation-of-mechanical-energy the law of **conservation of mechanical energy**. Other forces may act on the body too, as long as they do no work. The normal force of a fixed track is at a right angle to the motion at every point. So a car on a smooth track keeps its mechanical energy however the track bends. That is why the coaster of @fig:coaster-opening needs no engine after the first hill. The car turns its potential energy into kinetic energy on the way down, and back into potential energy on the way up. It can never climb above the height at which $K$ would become negative, and on a frictionless track that is the height of the start. @fig:coaster-track-energy follows the energy of a car along a track.

::: figure fig:coaster-track-energy {fig=m1-06-coaster-track-energy width=1 interactive=coaster-track-energy}
A car on a roller coaster track, at five points. The bars show the kinetic energy $K$, the potential energy $U$ and the internal energy that friction makes, each as a share of the mechanical energy at the start. Here a weak friction takes 12 percent of the energy over the whole track. Without friction the sum of $K$ and $U$ is the same at every point. On the site you move the car along the track and set the friction.
:::

The theorem answers the second question of "Predict". The two blocks start with the same $K$ and the same $U$, and they end at the same height, so they have the same speed at B. The first question needs more than the energy. On the curved track the block drops lower early, so it is faster at every point on the way. It covers a longer path, but at a higher speed. For the tracks of @fig:predict-two-tracks the block on the curved track arrives first. A dip that goes much lower makes the path so long that its block arrives later again. Energy tells you the speed at each point. It does not tell you the time, unless you add up the time on each piece of the path, as @sec:energy-diagrams does.

::: example ex:frictionless-track (The speed at the bottom of a track)
A coaster car crosses the top of the lift hill at \qty{45}{m} above the ground with a speed of \qty{3.0}{m/s}. It runs down to the lowest point of the track, \qty{2.0}{m} above the ground. Ignore friction and the air. How fast does it go there?

<!-- phb:allow U003 the estimate uses the numbers of g in m/s^2 and of the drop in m -->
*Estimate.* The drop is about \qty{43}{m}, and $\sqrt{2 \times 10 \times 43} \approx \qty{29}{m/s}$. The \qty{3}{m/s} at the top adds little.

*Solution.* Only the weight does work. Take the zero of $U$ at the ground. @eq:energy-conservation gives $\tfrac12 mv_A^2 + mgy_A = \tfrac12 mv_B^2 + mgy_B$, so
$$ v_B = \sqrt{v_A^2 + 2g(y_A - y_B)} = \sqrt{(\qty{3.0}{m/s})^2 + 2 \times \const{g} \times \qty{43}{m}} = \qty{29.2}{m/s} . $$

*Check.* The mass cancels again. The shape of the track does not enter, only the two heights. The \qty{3.0}{m/s} at the top adds \qty{0.15}{m/s} at the bottom, because speeds add as squares.
:::

## The loop

A coaster car or a small block slides around a [vertical loop]{.idx sub="least height for a"} of radius $R$, as in @fig:loop-least-height. At the top of the loop the car is upside down. Both the weight and the normal force of the track point down, toward the centre. The car moves in a circle, so the net force toward the centre must be $mv^2/R$ (Chapter 4):
$$ F_N + mg = \frac{mv^2}{R} . $$
The track can push but not pull, so $F_N \ge 0$. The car stays on the track only if $v^2 \ge gR$ at the top. Energy tells you how high the start must be to give that speed.

::: figure fig:loop-least-height {fig=m1-06-loop-least-height width=1}
(a) A block starts from rest at the height $h$ and slides around a loop of radius $R$ without friction. (b) The free-body diagram at the top of the loop: the weight $\mathbf{F}_g$ and the normal force $\mathbf{F}_N$ both point down, toward the centre.
:::

::: example ex:loop-least-height (The least height for a loop)
A block starts from rest at the height $h$ above the bottom of a loop of radius $R = \qty{5.0}{m}$. There is no friction. What is the least $h$ for which the block goes around the loop?

*Solution.* Take the zero of $U$ at the bottom of the loop. The top of the loop is at $2R$. @eq:energy-conservation gives $mgh = \tfrac12 mv^2 + mg(2R)$ at the top. The least speed there has $v^2 = gR$, so $mgh = \tfrac12 mgR + 2mgR$, and
$$ h_\text{min} = \tfrac52 R = \qty{12.5}{m} . $$ {#eq:loop-height}

*Check.* $h$ must exceed $2R$, the top of the loop, and it does, by $R/2$. The block needs the extra height to keep moving at the top.
:::

A real loop is not a circle. Its curve is tighter at the top than at the sides, which gives the needed force at the top with a lower speed. Then the riders feel less force at the bottom, where the speed is highest.

## When friction acts

Friction on a moving body does negative work, so it takes mechanical energy away: $\Delta E = W_\text{nc} < 0$. @fig:friction-energy-bars shows a box that slides down a rough ramp and stops on a rough floor. The bars of $K$ and $U$ shrink until both are zero. The energy has not disappeared. Friction has warmed the box and the floor a little. We call the energy that the surfaces now have in the random motion of their atoms internal energy. Chapter 7 and the volume T1 on heat take this up. For now, write the balance with all three kinds of energy:
$$ \Delta K + \Delta U + \Delta E_\text{int} = 0 , \qquad \Delta E_\text{int} = F_{f,k}\,s , $$ {#eq:energy-with-friction}
where $s$ is the distance that the box slides against the friction $F_{f,k}$. @sec:energy-of-systems looks closer at where this energy goes.

::: figure fig:friction-energy-bars {fig=m1-06-friction-energy-bars width=1}
A box of \qty{2.0}{kg} slides from rest down a ramp of height \qty{1.0}{m} at 30°, then along a floor, and stops. The coefficient of kinetic friction is 0.25 on the ramp and on the floor. The bars show $K$, $U$ and the internal energy $E_\text{int}$ at four points. The sum of the three bars is the same, \qty{19.6}{J}, at every point.
:::

::: example ex:coaster-gap (The gap below the line)
In @fig:coaster-opening, the coaster [Fury 325]{.idx} has a drop of \qty{97.5}{m} and a top speed of \qty{152.9}{km/h}, or \qty{42.47}{m/s} [@rcdb2026]. What share of the energy of the drop do friction and the air take?

*Solution.* Without friction, @eq:energy-conservation from rest gives $v = \sqrt{2gh} = \sqrt{2 \times \const{g} \times \qty{97.5}{m}} = \qty{43.7}{m/s}$. The ratio of the kinetic energy at the bottom to the drop in potential energy is
$$ \frac{\tfrac12 mv^2}{mgh} = \frac{(\qty{42.47}{m/s})^2}{2 \times \const{g} \times \qty{97.5}{m}} = 0.94 . $$
<!-- phb:allow U003,N001 the energy is for each kilogram, as the sentence says, so its unit is J/kg; g, h and v have their values from the solution before -->
So friction and the air take about 6 percent of the energy of the drop. Each kilogram of the train loses $gh - \tfrac12 v^2 \approx \qty{55}{J}$.

*Check.* For the 14 coasters of @fig:coaster-opening the same ratio lies between 0.89 and 1.00. The train crosses the top at a few metres per second, which raises the ratio a little, and the speeds are rounded. So the losses are of the order of 10 percent or less.
:::

The rule $\Delta E = W_\text{nc}$ also covers forces that add energy. When a hand pushes a cart, or a launch motor drives a coaster up its first hill, $W_\text{nc}$ is positive and the mechanical energy grows.

::: check chk:conservation
1. A pendulum bob passes its lowest point at \qty{2.0}{m/s}. How high above that point does it swing?
2. A skier of \qty{60}{kg} starts from rest on a hill \qty{30}{m} high and reaches the bottom at \qty{20}{m/s}. How much mechanical energy has she lost?
3. In @ex:loop-least-height the block starts at \qty{12.5}{m}. What is the normal force on it at the bottom of the loop, as a multiple of its weight?
4. Can the mechanical energy of a body grow when friction acts on it? Give an example.
:::
