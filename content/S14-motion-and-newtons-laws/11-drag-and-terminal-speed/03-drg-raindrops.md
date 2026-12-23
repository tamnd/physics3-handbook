---
title: Raindrops and parachutes
---

The chapter opening asked how fast a raindrop falls. With no air, a drop from a cloud \qty{1}{km} up would land at about \qty{140}{m/s}. Real drops land at less than \qty{10}{m/s}, at their terminal speeds. This section uses the model of @sec:drg-terminal on three falls: a stack of paper cases, real raindrops, and a skydiver whose parachute opens.

## Four cases against one

Go back to the Predict of the chapter opening. A stack of four nested cases has the same size and shape as one case, because the cases fit inside each other. The air meets the same outline, so the stack has the same drag factor $b$, but four times the mass and four times the weight.

So how fast does the stack fall? At its terminal speed each body falls with the drag equal to its weight. The stack needs four times the drag, and by @eq:drg-quadratic twice the speed gives four times the drag. So the stack falls at twice the speed of one case, not four times as fast and not at the same speed. @fig:drg-stacked shows the forces at the terminal speed.

::: figure fig:drg-stacked {fig=s14-11-stacked width=0.9}
One paper case and a stack of four at their terminal speeds, with the forces to one scale. On each body the drag of the air equals the weight. Look at the forces on the stack: they are four times as long, but its velocity arrow is only twice as long.
:::

::: example ex:drg-stacked (Four cases against one)
One paper case has the mass $m = \qty{0.50}{g}$ and the drag factor $b = \qty{0.0050}{kg/m}$. A stack of four nested cases has the same drag factor. Find the terminal speeds of one case and of the stack.

Inputs: $m = \qty{0.50}{g}$, $b = \qty{0.0050}{kg/m}$, $g = \const{g}$. The stack has the mass $4m$. The air is still.

Estimate: the weight of one case is about \qty{0.005}{N}, and 0.005 divided by 0.005 is 1. So one case falls at about \qty{1}{m/s}, and the stack at about \qty{2}{m/s}.

By @eq:drg-terminal, one case falls at
$$ v_1 = \sqrt{\frac{m g}{b}} = \qty{0.990}{m/s} , $$
and the stack of four falls at
$$ v_4 = \sqrt{\frac{4 m g}{b}} = \qty{1.98}{m/s} . $$
The ratio is $\sqrt{4} = 2$.

Units: $\mathrm{kg} \times \mathrm{m/s^2} / (\mathrm{kg/m}) = \mathrm{m^2/s^2}$, and its square root is $\mathrm{m/s}$.

Check: the results lie close to the estimate. The simulated readings of the lab in @sec:drg-cases-lab give \qty{0.996}{m/s} and \qty{1.970}{m/s}, close to twice.
:::

## Raindrops

A falling raindrop is not shaped like a teardrop. A small drop is a round ball of water, and a large drop is flattened at its base, as @fig:drg-drop-shapes shows. Take a small drop as a ball: a drop twice as wide has eight times the volume, and so eight times the mass. Its cross-section, the circle that faces the air, has only four times the area.

::: figure fig:drg-drop-shapes {fig=s14-11-drop-shapes width=0.9}
The shapes of falling raindrops of three sizes, drawn to one scale. Look at how the base of the drop flattens as the drop gets larger.
:::

The drag factor of a small ball grows with its cross-section. For a ball in air, $b$ is about \qty{0.30}{kg/m^3} times the area of the cross-section. Volume M1 explains this value in its Chapter 4. So the drop twice as wide has four times the drag factor and eight times the weight. Its terminal speed is $\sqrt{8/4} = \sqrt{2}$ times larger, so in this model larger drops fall faster.

::: example ex:drg-raindrop (The terminal speed of a raindrop)
A raindrop is a ball of water of radius $r = \qty{1.0}{mm}$. Water has a mass of \qty{1000}{kg} for each cubic metre. Find the terminal speed of the drop in the model of a ball.

Inputs: $r = \qty{1.0}{mm}$, $g = \const{g}$. The air is still, and the drop stays round.

Estimate: the drop holds about 4 cubic millimetres of water, so its weight is about \qty{4e-5}{N}. Its cross-section is about 3 square millimetres, so $b$ is about \qty{1e-6}{kg/m}. The square root of 40 is about 6, so the drop falls at about \qty{6}{m/s}.

The volume and the mass of the drop are
$$ V = \frac{4}{3} \pi r^3 = \qty{4.19e-9}{m^3} , \qquad m = \qty{1000}{kg/m^3} \times V = \qty{4.19e-6}{kg} . $$
The area of its cross-section and its drag factor are
$$ A = \pi r^2 = \qty{3.14e-6}{m^2} , \qquad b = \qty{0.30}{kg/m^3} \times A = \qty{9.42e-7}{kg/m} . $$
By @eq:drg-terminal,
$$ v_t = \sqrt{\frac{m g}{b}} = \qty{6.60}{m/s} . $$

Units: $\mathrm{kg/m^3} \times \mathrm{m^2} = \mathrm{kg/m}$, the unit of $b$; and $\sqrt{\mathrm{N}/(\mathrm{kg/m})} = \mathrm{m/s}$.

Check: Gunn and Kinzer measured \qty{6.49}{m/s} for drops \qty{2.0}{mm} across [@gunn1949], so the model is 1.7 percent too high.
:::

In 1949 Ross Gunn and Gilbert Kinzer let single drops of water fall through still air and timed them [@gunn1949]. They measured drops from \qty{0.1}{mm} to \qty{5.8}{mm} across, with an uncertainty below 0.7 percent. @fig:drg-raindrops plots their terminal speeds with the model of a ball.

::: figure fig:drg-raindrops {fig=s14-11-raindrops width=1}
The terminal speed of raindrops against their diameter: the measurements of Gunn and Kinzer [@gunn1949] and the model of a ball with $F_D = b v^2$. The error bars of the measurements are smaller than the dots. Look at where the points leave the curve, at the small drops and at the large drops.
:::

Where does the model of a ball work, and where does it fail? It fits the drops from about \qty{2}{mm} to \qty{3}{mm} across within a few percent. Large drops fall more slowly than the model says. A large drop flattens into the shape of a bun, which has a larger cross-section than a ball of the same water. So the drag factor grows faster than the model says, and the terminal speed levels off near \qty{9}{m/s}. Drops of more than about \qty{6}{mm} break up in their fall.

Small drops also fall more slowly than the model. A drizzle drop \qty{0.5}{mm} across falls at \qty{2.06}{m/s}, while the model gives \qty{3.30}{m/s}. The model $F_D = b v^2$ fails here, as @sec:drg-air-pushes warned: it holds only for bodies that move fast enough.

## Slow and small bodies

For a slow, small body, such as a drop of fog, a grain of dust or a grain of pollen, the drag follows another rule. It grows in proportion to the speed: twice the speed gives twice the drag, not four times. This drag also points against the velocity and grows with the speed. Does such a body also reach a terminal speed? It does, but a tiny one. A drop of fog falls so slowly that the air holds it up for a long time, and a light breeze carries it along. Volume M1 treats this linear drag in its Chapter 4 and shows where each of the two rules holds.

## A skydiver and a parachute

Go back to the skydiver of @ex:drg-skydiver, with $m = \qty{80}{kg}$ and $b = \qty{0.25}{kg/m}$. She jumps from an aircraft and speeds up for about \qty{15}{s}, until she falls within one percent of her terminal speed of \qty{56.0}{m/s}. At $t = \qty{30}{s}$ she opens her parachute, and the canopy fills with air in about \qty{3}{s}.

The open canopy has a large area that faces the air, and it catches the air in its dome. Take $b = \qty{30}{kg/m}$ for the skydiver with the open parachute, more than a hundred times as large as before. By @eq:drg-terminal her new terminal speed is \qty{5.11}{m/s}, close to the steady speed of the parachutist of @ex:inr-parachute. @fig:drg-parachute shows the whole fall, computed step by step as in @sec:drg-terminal.

::: figure fig:drg-parachute {fig=s14-11-parachute width=1 interactive=drg-parachute}
The velocity-time graph of a skydiver who opens her parachute at \qty{30}{s}, computed step by step. The dashed lines are the terminal speeds before and after the parachute opens. Look at how fast the speed drops when the canopy fills.
:::

What happens to the forces when the canopy opens? At the old speed of \qty{56}{m/s}, the drag on the open canopy is far larger than her weight. So the net force on her points up, as @fig:drg-parachute-fbd shows. In this model the drag reaches about 7.6 times the weight for a moment, while the canopy fills.

::: figure fig:drg-parachute-fbd {fig=s14-11-parachute-fbd width=1}
The forces on the skydiver with her parachute, to one scale. (a) Before the parachute opens, at her terminal speed. (b) While the canopy fills: the drag of the air is far larger than the weight. (c) At the new terminal speed. Look at the velocity: it points down in all three panels.
:::

The net force up does not make her move up. Her velocity still points down, and the net force against it makes her speed smaller, as brakes slow a car. As she slows down, the drag shrinks, until it again equals her weight at \qty{5.11}{m/s}. From then on she falls at this steady speed and lands as after a jump from about \qty{1.3}{m}. The moving version of the figure lets you choose when to open the parachute.

::: check chk:drg-raindrops
1. A ball has nine times the mass of another ball of the same size and shape. Compare their terminal speeds.
2. Why do large raindrops fall more slowly than the model of a ball says?
3. A skydiver falls at her terminal speed and opens her parachute. A moment after it opens, which way does the net force on her point, and which way does she move?
4. A skydiver of \qty{60}{kg} has $b = \qty{25}{kg/m}$ with her parachute open. Find her terminal speed.
5. A grain of dust falls slowly through air. Its speed doubles. By what factor does the drag on it grow?
:::
