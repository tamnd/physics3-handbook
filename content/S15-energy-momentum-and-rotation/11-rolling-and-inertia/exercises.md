---
title: Problems
---

Give each answer with its unit and the number of significant figures that the data allow. Take $g = \qty{9.81}{m/s^2}$. Each moment of inertia belongs to a body and an axis, so name the axis each time. A light rod or string has no mass, and you may leave out friction at an axle and air drag unless the problem gives them. Use angles of turn in radians.

## Mass and where it is

::: exercise exr:moi-three-masses (Three masses on a rod) {level=1 kind=computation}
Three small bodies sit on a light rod \qty{0.80}{m} long, @fig:moi-exr-three-masses. The bodies are \qty{0.30}{kg} at the end A, \qty{0.60}{kg} at B, \qty{0.40}{m} from A, and \qty{0.20}{kg} at the other end C. The rod can turn about an axis through A or about an axis through B, each at right angles to the rod. (a) Find the moment of inertia of the rod and its bodies about the axis through A. (b) Find it about the axis through B. (c) Say about which axis the rod is harder to turn, and by what factor.
:::

::: figure fig:moi-exr-three-masses {fig=s15-11-exr-three-masses width=0.8}
The light rod of @exr:moi-three-masses with its three bodies. The two axes, through A and through B, are at right angles to the page.
:::

::: exercise exr:moi-sliding-weights (Weights that slide out) {level=2 kind=computation}
A light bar \qty{1.0}{m} long turns about a vertical axis through its middle. Two small weights of \qty{0.40}{kg} sit on the bar, one on each side, each \qty{0.10}{m} from the axis. A motor gives the bar a torque of \qty{0.20}{N m}, counterclockwise seen from above. (a) Find the moment of inertia and the angular acceleration of the bar. (b) The bar is stopped, and the weights are moved out to the ends of the bar, \qty{0.50}{m} from the axis. They are held there, and the motor turns the bar again with the same torque. Find the new moment of inertia and the new angular acceleration. (c) Say which arrangement is harder to turn. (d) The distance of each weight became five times as large. Explain why the moment of inertia became 25 times as large.
:::

## Bodies from the table

::: exercise exr:moi-table-bodies (Three bodies from the table) {level=1 kind=computation}
Use @tbl:moi-shapes to find the moment of inertia of each body. (a) The head of a potter's wheel is a solid disc of \qty{8.0}{kg} with a radius of \qty{0.25}{m}. Find its moment of inertia about its axle. (b) A football is close to a thin hollow sphere of \qty{0.43}{kg} with a radius of \qty{0.11}{m}. Find its moment of inertia about an axis through its centre. (c) A metre stick is a thin rod of \qty{0.15}{kg} and \qty{1.00}{m} long. Find its moment of inertia about an axis across the stick through its middle, and about an axis across the stick through one end.
:::

::: exercise exr:moi-bicycle-wheel (A bicycle wheel) {level=2 kind=estimation}
This problem asks for an estimate, not an exact value. The rim and the tyre of a bicycle wheel have a mass of \qty{1.2}{kg}, and most of this mass is about \qty{0.33}{m} from the axle. (a) Treat the rim and the tyre as a thin ring, and leave out the spokes and the hub. Estimate the moment of inertia of the wheel about its axle. (b) The wheel has 36 spokes, each of \qty{7.0}{g} and \qty{0.30}{m} long. Treat each spoke as a thin rod that turns about one end at the axle. Estimate the moment of inertia of all the spokes together. (c) Find what the spokes add to the estimate of (a), as a percentage. Say whether the estimate of (a) is a fair one.
:::

## The second law for turning

::: exercise exr:moi-roundabout (A push on a roundabout) {level=2 kind=context}
A playground roundabout is close to a solid disc of \qty{200}{kg} with a radius of \qty{1.5}{m}. It turns on a vertical axle through its centre, and it starts at rest. A person runs beside it and pushes on its rim with a steady force of \qty{60}{N}, along the rim and counterclockwise seen from above. (a) Find the moment of inertia of the roundabout and the torque of the push about the axle. (b) Find the angular acceleration. (c) Find the time that the roundabout takes for its first full turn. (d) Find its angular velocity at the end of that turn, and the speed of its rim.
:::

::: exercise exr:moi-wheel-data (A wheel from its data) {level=2 kind=data}
A wheel turns on a fixed axle with little friction. A light string is wound on its rim, of radius \qty{0.050}{m}, and a mass $m$ hangs from the free end. A light gate gives the acceleration $a$ of the falling mass. For $m = 0.10$, 0.20 and \qty{0.30}{kg}, the readings are $a = 0.88$, 1.65 and \qty{2.25}{m/s^2}, @fig:moi-exr-wheel-data. These readings are simulated: a computer made them to show what such a run gives. (a) Start from @eq:moi-pulley and show that $I = m R^2 (g/a - 1)$. (b) Find $I$ from each reading, and the mean of the three values. (c) The mass becomes three times as large, from \qty{0.10}{kg} to \qty{0.30}{kg}. Find the factor by which $a$ grows, and say why it is less than three. (d) Use the mean $I$ to predict $a$ for a mass of \qty{0.40}{kg}.
:::

::: figure fig:moi-exr-wheel-data {fig=s15-11-exr-wheel-data width=0.8}
The simulated readings of @exr:moi-wheel-data: the acceleration of the falling mass for three hanging masses on one wheel. The dashed line runs from the origin through the first point, as if $a$ grew in proportion to $m$.
:::

## Rolling

::: exercise exr:moi-bowling-ball (A bowling ball on a ramp) {level=2 kind=context}
A bowling ball of \qty{7.0}{kg} with a radius of \qty{0.11}{m} starts from rest at the top of a ramp. It rolls without slipping and loses \qty{0.60}{m} of height, and you may treat it as a uniform solid ball. (a) Find its speed and its angular velocity at the bottom. (b) Find its kinetic energy at the bottom, and split it into the part of the centre and the rotational part. (c) For a solid disc and a ring that roll without slipping, find the share of the kinetic energy that is rotational. Put the ball, the disc and the ring in order of this share, the largest first.
:::

::: exercise exr:moi-pipe-race (A cylinder and a pipe) {level=3 kind=derivation}
(a) Use @eq:moi-slope-a to show that a body that rolls without slipping never has a larger acceleration down a slope than $g\sin\theta$. Say when the two are equal. (b) A solid cylinder and a thin-walled pipe start together from rest at the top of a board \qty{2.0}{m} long at 8.0° to the level. Both roll without slipping. Find the acceleration of each, and the time each takes to reach the bottom. (c) Find how far down the board the pipe has rolled when the cylinder reaches the bottom. (d) Show that the answer to (c), as a share of the length of the board, depends neither on the length nor on the angle.
:::
