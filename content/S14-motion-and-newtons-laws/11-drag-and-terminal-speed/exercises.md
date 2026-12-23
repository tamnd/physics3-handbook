---
title: Problems
---

Give each answer with its unit and the number of significant figures that the data allow. On the Earth take $g = \const{g}$. The air is still unless the problem says otherwise. For each body use the drag $F_D = b v^2$ of @eq:drg-quadratic, unless the problem says otherwise. Work out each fall in time steps, with a constant acceleration in each step, as in @sec:drg-terminal. Draw each force as an arrow from the body that it acts on, and name it by the body that exerts it.

## Drag and speed

::: exercise exr:drg-wind (Head wind and tail wind) {level=1 kind=computation}
A cyclist rides crouched low at \qty{9.0}{m/s} along a level road, @fig:drg-exr-wind. Her drag factor is $b = \qty{0.20}{kg/m}$. (a) Find the drag of the air on her on a still day. (b) A head wind of \qty{3.0}{m/s} blows against her, and she keeps her speed along the road. Find her speed relative to the air and the drag on her. By what factor has the drag grown? (c) Now a tail wind of \qty{3.0}{m/s} blows from behind, at the same speed along the road. Find the drag. (d) A storm brings a tail wind of \qty{12}{m/s}, and she still rides at \qty{9.0}{m/s}. Find the size and the direction of the drag.
:::

::: figure fig:drg-exr-wind {fig=s14-11-exr-wind width=1}
A cyclist rides to the right at \qty{9.0}{m/s} along a level road (@exr:drg-wind). (a) Still air. (b) A head wind of \qty{3.0}{m/s}. (c) A tail wind of \qty{3.0}{m/s}. The open arrow is her velocity along the road, and the dashed arrow is the velocity of the wind. Draw the drag of the air on her yourself.
:::

::: exercise exr:drg-tunnel (A volleyball in a wind tunnel) {level=1 kind=data}
A volleyball of mass \qty{0.27}{kg} is fixed to the end of a thin, level rod in a wind tunnel, @fig:drg-exr-tunnel. A force probe on the rod reads the level force of the air on the ball. The air streams past the ball at \qty{15.0}{m/s}, and the probe reads \qty{1.40}{N} (made up). (a) Find the drag factor $b$ of the ball. (b) A player serves the ball through still air at \qty{25}{m/s}. Find the drag on it. (c) Find the speed at which the drag on the ball would be as large as its weight. What does this speed tell you about a ball that falls from a great height? (d) The ball in the tunnel does not move. Explain why the air still pushes on it, and why a test in the tunnel stands in for a ball that flies through still air.
:::

::: figure fig:drg-exr-tunnel {fig=s14-11-exr-tunnel width=0.9}
A volleyball on a rod in a wind tunnel (made up, @exr:drg-tunnel). The air streams to the right past the ball at \qty{15.0}{m/s}, and a force probe on the rod reads \qty{1.40}{N}. Draw the drag of the air on the ball yourself.
:::

## Terminal speed

::: exercise exr:drg-table-tennis (A table-tennis ball) {level=1 kind=computation}
A table-tennis ball has a mass of \qty{2.7}{g} and a drag factor $b = \qty{3.8e-4}{kg/m}$. (a) The ball falls from a high balcony. Find its weight and its terminal speed. (b) Find the drag, the net force and the acceleration of the ball when it falls at half its terminal speed. (c) A child throws the ball straight down at \qty{12}{m/s}. Find the drag, the net force and the acceleration of the ball as it leaves the hand. (d) Draw the free-body diagram of the ball at its terminal speed, at half its terminal speed and as it leaves the hand in (c). Keep the arrows to scale. How does the speed of the ball change after the throw of (c)?
:::

::: exercise exr:drg-steps-ball (The table-tennis ball step by step) {level=2 kind=computation}
The ball of @exr:drg-table-tennis falls from rest. (a) Work out its fall in four steps of $\Delta t = \qty{0.2}{s}$, as in @ex:drg-three-steps. For each step, give the speed at the start, the drag, the net force, the acceleration and the speed at the end. Round each force to \qty{0.01}{mN}, and each speed and acceleration to two decimal places. (b) Plot your speeds against the time on @fig:drg-exr-steps. The curve of the figure comes from steps of \qty{0.001}{s}, which give \qty{6.14}{m/s} at $t = \qty{0.8}{s}$. Steps of \qty{0.1}{s} give \qty{6.32}{m/s} at that time. Compare your speed at \qty{0.8}{s} with these two values, and explain the difference. (c) Find the speed of the ball at \qty{0.8}{s} with no air. (d) What fraction of its terminal speed has the ball reached at \qty{0.8}{s}, by the curve of the figure?
:::

::: figure fig:drg-exr-steps {fig=s14-11-exr-steps width=0.9}
The speed of the falling table-tennis ball of @exr:drg-steps-ball against the time, from steps of \qty{0.001}{s}. The dashed line is the terminal speed, and the straight grey line is a fall with no air. Plot the speeds of your four steps on the grid.
:::

::: exercise exr:drg-formation (Two skydivers side by side) {level=2 kind=context}
Two skydivers want to hold hands in free fall. A has a mass of \qty{55}{kg} with her gear, and B has a mass of \qty{85}{kg}. Belly down with arms and legs spread, each has $b = \qty{0.25}{kg/m}$. (a) Find the terminal speed of each skydiver. Can they fall side by side in this pose? (b) B puts on a loose suit that catches more air. Find the drag factor that B needs to fall at the terminal speed of A. (c) Instead, A changes her pose. Find the drag factor that she needs to fall at the terminal speed of B. Name one other way for A to fall faster. (d) With the suit of (b), the two fall together at a steady speed. Draw the free-body diagram of B, with the size of each force. (e) B then pulls the suit tight, and her drag factor falls back to \qty{0.25}{kg/m}. Find the net force on her and her acceleration at that moment. What happens to the pair?
:::

::: exercise exr:drg-descent (Coasting down a hill) {level=3 kind=derivation}
A cyclist stops pedalling at the top of a long, straight hill and coasts down it, @fig:drg-exr-descent. The road drops \qty{1.0}{m} for each \qty{20}{m} along the road, so $h/L = 0.050$. She and her bicycle have a mass of \qty{80}{kg}, and her drag factor is \qty{0.20}{kg/m} when she crouches low. Leave out the friction in the wheels and between the tyres and the road. (a) Show that her speed grows to a top speed $v = \sqrt{m g h / (b L)}$, and explain why it stops growing. Use the part of the weight along the slope of @eq:frc-parts. (b) Find her top speed in m/s and in km/h. (c) She sits upright, with $b = \qty{0.30}{kg/m}$. Find her new top speed. (d) A rider of \qty{100}{kg} with his bicycle has the same drag factor as she has when she crouches. Find his top speed. Explain why a heavy rider coasts down a hill faster than a light one, and compare with @mis:drg-same-speed.
:::

::: figure fig:drg-exr-descent {fig=s14-11-exr-descent width=1}
A cyclist coasts down a straight hill that drops \qty{1.0}{m} for each \qty{20}{m} along the road (@exr:drg-descent). The drawing makes the hill steeper than it is. The open arrow is her velocity. Draw the forces on the cyclist and her bicycle yourself.
:::

## Raindrops and parachutes

::: exercise exr:drg-rain-data (Large raindrops) {level=2 kind=data}
The table gives the terminal speeds of raindrops in still air measured by Gunn and Kinzer [@gunn1949], for five diameters $d$.

| $d$ (mm) | 1.0 | 2.0 | 3.0 | 4.0 | 5.0 |
| --- | --- | --- | --- | --- | --- |
| $v_t$ (m/s) | 4.03 | 6.49 | 8.06 | 8.83 | 9.09 |

The model of a ball gives \qty{6.60}{m/s} for a drop of \qty{2.0}{mm} (@ex:drg-raindrop). For balls of water, the mass grows as $d^3$ and the drag factor as $d^2$. So the model gives a terminal speed in proportion to $\sqrt{d}$. (a) Find the terminal speed of the model at each diameter. (b) Find by how many percent the model is too high at each diameter. Where does the model fit best? (c) From \qty{4.0}{mm} to \qty{5.0}{mm}, by what factor does the mass of a drop grow? By what factor does its measured speed grow? Explain the difference with the shape of large drops. (d) Find the time that a drop of \qty{1.0}{mm} and a drop of \qty{5.0}{mm} take to fall the last \qty{1.0}{km} at their terminal speeds.
:::

::: exercise exr:drg-drizzle (Drizzle and dust) {level=2 kind=context}
Gunn and Kinzer [@gunn1949] also measured small drops. A drop of \qty{0.1}{mm} falls at \qty{0.27}{m/s}, one of \qty{0.2}{mm} at \qty{0.72}{m/s}, and one of \qty{0.5}{mm} at \qty{2.06}{m/s}. (a) Use the model of @exr:drg-rain-data to find the terminal speed of a ball at each of these diameters. Give each measured speed as a fraction of the model. (b) The diameter doubles from \qty{0.1}{mm} to \qty{0.2}{mm}. By what factor does the measured speed grow, and by what factor the speed of the model? (c) At its terminal speed the drag on a drop is as large as its weight. Use this to say whether the true drag on a drop of \qty{0.2}{mm} at \qty{0.72}{m/s} is larger or smaller than the model says. By what factor? (d) A drop of drizzle of \qty{0.2}{mm} falls from a cloud base \qty{500}{m} up, in a level wind of \qty{5.0}{m/s}. Find the time it takes to reach the ground and how far the wind carries it. Do the same for a drop of \qty{2.0}{mm} (@exr:drg-rain-data). (e) Explain why dust can stay in the air of a room for hours.
:::

::: exercise exr:drg-cargo (Supplies by parachute) {level=2 kind=context}
An aircraft drops a crate of supplies of mass \qty{150}{kg}. Before its canopy opens, the crate has $b = \qty{0.60}{kg/m}$, and under the open canopy $b = \qty{40}{kg/m}$, @fig:drg-exr-cargo. Leave out the mass of the canopy. (a) Find the terminal speed of the crate before and after the canopy opens. (b) From what height would the crate have to fall with no air to land at its speed under the canopy? (c) The canopy opens when the crate falls at its first terminal speed. Suppose that it filled with air at once. Find the drag at that moment, in newtons and as a multiple of the weight. Why is a real canopy made to fill over a few seconds? (d) The same canopy carries a load of \qty{300}{kg}. Find its terminal speed. By what factor is it larger than in (a)?
:::

::: figure fig:drg-exr-cargo {fig=s14-11-exr-cargo width=0.9}
A crate of supplies falls at its terminal speed (@exr:drg-cargo). (a) Before its canopy opens. (b) Under the open canopy. Draw the forces on the crate and its canopy in each panel yourself, with their lengths to scale.
:::

::: exercise exr:drg-scale (Big and small bodies of one shape) {level=3 kind=estimation}
(a) Two bodies have the same shape and are made of the same stuff. One is $k$ times as long as the other in each direction. Explain why its mass is $k^3$ times as large and its drag factor about $k^2$ times as large. Show that its terminal speed is $\sqrt{k}$ times as large. (b) Hailstones are balls of ice, with \qty{900}{kg} in each cubic metre. A ball of diameter $d$ has the volume $\pi d^3/6$ and the cross-section $\pi d^2/4$. Take $b$ as \qty{0.30}{kg/m^3} times the cross-section, as in @ex:drg-raindrop. Find the terminal speed of a hailstone \qty{2.0}{cm} across and of one \qty{4.0}{cm} across. Check the first with (a) and @ex:drg-raindrop. (c) A toy skydiver is a model of the skydiver of @ex:drg-skydiver at a tenth of the size, with the same density. Find its terminal speed. (d) The skydiver is \qty{1.8}{m} tall. Estimate the height of a body of the same shape and density that lands at \qty{5.0}{m/s}, as a skydiver does under a parachute. Why can an ant fall from a tree unhurt?
:::

## The lab

::: exercise exr:drg-filters (Coffee filters) {level=2 kind=data}
A student does the lab of @sec:drg-cases-lab with paper coffee filters, @fig:drg-exr-filters. A pack of 100 filters reads \qty{132}{g} on her kitchen scale, which reads to \qty{1}{g}. She drops stacks of one to four filters from \qty{1.50}{m}, five times each, and finds the speed below the \qty{0.70}{m} mark. The table gives her mean terminal speeds and half their ranges (made up).

| filters | 1 | 2 | 3 | 4 |
| --- | --- | --- | --- | --- |
| mean $v_t$ (m/s) | 1.15 | 1.60 | 1.98 | 2.27 |
| half range (m/s) | 0.03 | 0.04 | 0.05 | 0.05 |

(a) Find the mass of one filter with its uncertainty, and the mass of each stack. (b) Find $v_t^2$ for each stack, with its uncertainty $2 v_t \Delta v$. (c) Plot $v_t^2$ against $m$ on the grid of the figure. Draw the best line through the origin, and the steepest and least steep lines through the origin and all the error bars. Find $b$ with its uncertainty, as in @ex:drg-lab-slope. (d) Find $b$ from one filter, as in @ex:drg-lab-one-case. Do the two values agree? (e) She then drops a stack of eight filters, and finds \qty{2.98}{m/s} (made up). What does your line predict? From rest, a stack reaches 99 percent of its terminal speed after a fall of about $2m/b$. Use this to explain the difference.
:::

::: figure fig:drg-exr-filters {fig=s14-11-exr-filters width=0.9}
The square of the terminal speed of stacks of one to four coffee filters against their mass (made up, @exr:drg-filters). Each error bar is $2 v_t \Delta v$. Draw the best line through the origin and the steepest and least steep lines yourself.
:::

::: exercise exr:drg-frame-rate (A slow-motion video) {level=2 kind=data}
A friend does the lab of @sec:drg-cases-lab with paper cases, but films in slow motion at 240 frames per second. Her phone saves each video to play at 30 frames per second. Tracker reads the frame rate from the file, so it counts 30 frames for each second. The true terminal speeds are those of the table of @sec:drg-cases-lab, for example \qty{0.996}{m/s} for one case and \qty{1.970}{m/s} for four. (a) By what factor is each time in her table of $t$ and $y$ too long? Are her distances right? (b) Find the terminal speeds of one case and of four cases that she reads. (c) Find the drag factor that she gets from one case of \qty{0.50}{g}. Compare it with the result of @ex:drg-lab-one-case. (d) Her four points of $v_t^2$ against $m$ still lie on a straight line through the origin. Explain why, and name the kind of error. (e) Suggest a check that shows the fault, and a way to fix it.
:::

## Misconceptions

::: exercise exr:drg-claims (Four wrong claims) {level=1 kind=context}
Each claim below is wrong. For each claim, say what is wrong and give the right idea. Name the box of @sec:drg-misconceptions or the section that settles it. (a) "A raindrop that falls at a steady speed has no forces on it, so the air does nothing to it." (b) "Drop a steel ball and a plastic ball of the same size from a tall tower. They reach the same terminal speed, because all bodies fall alike." (c) "A car at \qty{100}{km/h} has twice the drag that it has at \qty{50}{km/h}." (d) "A camera on a skydiver films her friend, who opens her parachute and shoots up out of the picture. So the parachute pulls the friend up."
:::
