---
title: The equivalence principle again
---

M1 stated the equivalence principle for bodies that fall (@sec:einstein-box). In a small region and for a short time, a freely falling frame is an inertial frame. A frame with the proper acceleration $g$ then cannot be told from a frame at rest in a uniform gravity $g$. This section widens the principle to all of physics, as Einstein did in 1907, and asks what it means for the special relativity of the earlier chapters.

## From falling bodies to all of physics

The tests of M1 drop bodies of different kinds and watch them fall together (@sec:eotvos-tests). They test the principle for mechanics. Einstein went further. He assumed that no experiment of any kind can tell the two rooms of @fig:eqv-opening apart: not with balls, and not with light, clocks, magnets or atoms either [@einstein1907b]. In its full form the principle reads:

> In a small region of space and for a short time, the laws of physics in a freely falling frame are the laws of special relativity. In a room with the proper acceleration $g$ they are the laws of a room at rest in a uniform gravity $g$.

The second sentence follows from the first. A room at rest on the Earth has the proper acceleration $g$ upward, since its floor holds it up against gravity, and the accelerometer of a phone on its floor reads $g$ (M1, @sec:accelerometer). A rocket in empty space with the proper acceleration $g$ has the same reading. In both rooms a freely falling frame accelerates at $g$ downward past the room, and in it the laws of special relativity hold. So the laws in the two rooms are the same.

The principle has a strong claim at its centre. Light, clocks and the energy of atoms have no mass of their own to compare with the pull of gravity. Yet the principle says that they behave in a gravity $g$ as they do in a rocket. So we can find what gravity does to light and clocks without a theory of gravity. We work out what happens in a rocket with special relativity, and carry the answer over to the Earth.

## A laboratory on the ground

Every experiment of this volume was done in a laboratory that stands on the ground. That laboratory is not an inertial frame. A freely falling frame is, and the laboratory accelerates upward past it at $g$. By the equivalence principle the laboratory is a rocket with the proper acceleration $g$. So the right question is how large the errors are when we treat it as inertial.

Light crosses a laboratory \qty{3}{m} across in \qty{10}{ns}. In that time a freely falling frame falls by $\tfrac{1}{2}gt^2 = 0.5 \times 9.81 \times (1.0 \times 10^{-8})^2 = \qty{4.9e-16}{m}$, so the path of light in the laboratory bends down by that much. A ball that moves at $0.99c$ across the room bends by nearly the same tiny amount. The rates of clocks at two heights $h$ apart differ by $gh/c^2$, as @sec:eqv-clocks shows, which is $1.1 \times 10^{-16}$ for each metre of height.

These errors are far below what the experiments of the earlier chapters could see. The muons of @sec:tdl-muons-cosmic, the beams of the accelerators and the light in the arms of Michelson and Morley all lived in a rocket at $g$ without noticing. Only the best clocks of today see the effect over a few metres, and @sec:eqv-clocks meets them.

## Only in a small region

The principle holds only near one place. The gravity of the Earth points to its centre and gets weaker with height, so a large room on the Earth is not a room in a uniform gravity. Two balls let go side by side move closer as they fall, and two balls one above the other move apart. M1 called the difference the tidal force (M1, @sec:tidal-acceleration). No choice of frame can remove it. A freely falling frame is an inertial frame only over a region in which the tidal force is below what we can measure.

::: example ex:eqv-station (How far the space station is an inertial frame)
*Problem.* The International Space Station circles the Earth \qty{400}{km} up, at the distance $r = \qty{6771}{km}$ from the centre, and falls freely. Take a frame that falls with the station and does not turn. A ball is let go at rest in that frame, \qty{50}{m} below the centre of mass of the station, on the line to the centre of the Earth. Take $GM_E = \qty{3.986e14}{m^3/s^2}$. (a) Find the acceleration of free fall at the station. (b) Find the acceleration of the ball in that frame. (c) How far does the ball drift from its place in \qty{60}{s}?

*Solution.* (a) The acceleration of free fall is $GM_E/r^2 = 3.986 \times 10^{14}/(6.771 \times 10^6)^2 = \qty{8.69}{m/s^2}$, 89 per cent of its value on the ground.

(b) The ball is at the distance $r - d$ with $d = \qty{50}{m}$. Gravity there exceeds gravity at the centre of mass by $GM_E/(r - d)^2 - GM_E/r^2 \approx 2GM_E d/r^3$. To the first order in $d/r$ that is $2 \times 8.69 \times 50/(6.771 \times 10^6) = \qty{1.3e-4}{m/s^2}$, toward the Earth. In the frame that falls with the station the ball drifts down with this acceleration, $1.3 \times 10^{-5}$ of $g$. The real station also turns once in each orbit. For a body at rest relative to its walls the turning adds $GM_E d/r^3$, so the pull outward there is $3GM_E d/r^3$.

(c) In \qty{60}{s} it drifts by $\tfrac{1}{2} \times 1.3 \times 10^{-4} \times 60^2 = \qty{0.23}{m}$.

*Check.* At the centre of mass of the station the drift is zero. A metre from it the acceleration is \qty{2.6e-6}{m/s^2}, and a ball drifts by \qty{5}{mm} in a minute. Within a metre of its centre the station removes gravity to about three parts in $10^7$ of $g$.
:::

So the principle has two sides. Near one place, gravity can be removed by a choice of frame, and special relativity holds in that frame. Over a large region, no single frame removes it. A frame that is inertial everywhere, which special relativity takes for granted, does not exist where there is gravity. General relativity, in R2, puts the small frames together into one spacetime.

::: check chk:eqv-principle
1. A phone lies on the floor of a rocket in empty space, which keeps the proper acceleration $g$. Another phone lies on a table on the Earth. What does each accelerometer read? Can the phones tell the two cases apart?
2. Light crosses a room \qty{30}{m} wide. How far does it bend down in the room, by the equivalence principle?
3. The station of @ex:eqv-station is about \qty{100}{m} long. Can an astronaut at one end drop a pen and watch it float at rest for an hour? Why?
4. Why does the principle need the words "for a short time" as well as "in a small region"?
:::
