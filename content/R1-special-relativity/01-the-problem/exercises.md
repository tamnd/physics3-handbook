---
title: Exercises
---

## The principle of relativity

::: exercise exr:gal-predict-check {level=1 kind=computation}
Look at the answers that you wrote for @fig:gal-predict. (a) Was your speed of the ball over the road \qty{50}{m/s}? (b) What speed did you give the light of the lamps over the road? By the Galilean rule of @eq:gal-velocity, by how many parts in $10^8$ does it exceed $c$? (c) Did your answer for the light depend on what the light moves through? Say what @sec:gal-light-speed adds.
:::

::: exercise exr:gal-pendulum-plane {level=1 kind=computation}
A pendulum \qty{0.50}{m} long hangs in the cabin of a plane. (a) Find its period on the ground, with $g = \const{g}$. (b) Find its period in the plane at cruise, at \qty{250}{m/s} on a straight, level course. (c) During the take-off run the plane accelerates at \qty{2.5}{m/s^2}. At what angle from the vertical does the pendulum hang at rest in the cabin then?
:::

::: exercise exr:gal-earth-frame {level=2 kind=estimation}
A laboratory on the Earth is not quite an inertial frame. (a) Find the acceleration of the Earth toward the Sun, from its speed of \qty{29.8}{km/s} and its distance $\const{au}$. (b) Find the acceleration of a point on the equator toward the axis of the Earth, which turns once in \qty{86164}{s} with a radius of $\const{R_E_mean}$. (c) Give both as fractions of $g$. Why can a lab on a table treat its frame as inertial?
:::

## The Galilean transformation

::: exercise exr:gal-two-boosts {level=2 kind=derivation}
The frame $S'$ moves at $v_1$ along the $x$ axis of $S$, and the frame $S''$ moves at $v_2$ along the $x'$ axis of $S'$. All three origins coincide at the time zero. Use @eq:gal-transformation twice to find $x''$ and $t''$ in terms of $x$ and $t$. Show that the result is a Galilean transformation with the speed $v_1 + v_2$.
:::

::: exercise exr:gal-events {level=1 kind=computation}
Two flashes happen in the frame $S$ at $x = 0$, $t = 0$ and at $x = \qty{900}{m}$, $t = \qty{3.0}{s}$. (a) Find their coordinates in a frame $S'$ that moves at $v = \qty{300}{m/s}$. (b) What is special about the two flashes in $S'$? (c) Is there a frame in which the two flashes happen at one time? Say why, with @eq:gal-transformation.
:::

::: exercise exr:gal-elastic {level=2 kind=computation}
A puck of \qty{0.20}{kg} slides at \qty{3.0}{m/s} on an air table and hits a puck of the same mass at rest, head on. The collision is elastic, so the first puck stops and the second moves on at \qty{3.0}{m/s}. (a) Check the momentum and the kinetic energy before and after in the frame of the table. (b) Do the same in a frame moving at \qty{1.5}{m/s} along the line. (c) In which frame do the two pucks simply swap their velocities with a change of sign? What is that frame called in M1?
:::

## Light and the ether

::: exercise exr:gal-cabin-sound {level=1 kind=computation}
A passenger at the front of the cabin of a plane at cruise, at \qty{250}{m/s}, claps; a passenger \qty{30}{m} behind hears it. (a) Relative to what does the sound move at \qty{343}{m/s}? (b) How long does the clap take to reach the passenger behind? (c) How long would it take for a passenger \qty{30}{m} in front? Explain the answers with the principle of relativity.
:::

::: exercise exr:gal-wave-back {level=2 kind=derivation}
Put $E_y = f(x' + (c + v)t')$ into @eq:gal-wave-moving and show that it is a solution, for any function $f$. Then show that $E_y = f(x' - ct')$ is not a solution unless $v = 0$.
:::

::: exercise exr:gal-maxwell-spread {level=1 kind=data}
The four speeds of @fig:gal-maxwell are 310,740,000; 314,858,000; 298,000,000 and 308,000,000 metres per second. (a) Find the difference of each from the modern $c$, in percent. (b) Find the mean of the three optical values and its spread. (c) Was Maxwell right that the electrical value agrees with them?
:::

## The ether wind

::: exercise exr:gal-swimmer {level=1 kind=computation}
@fig:gal-exr-swimmer shows a swimmer who swims at \qty{1.25}{m/s} relative to the water of a river \qty{60}{m} wide that flows at \qty{0.75}{m/s}. (a) In which direction must she head to cross straight to the point opposite? (b) How long does she take to cross and come back? (c) How long would she take to swim \qty{60}{m} upstream and back along the bank? Which trip is shorter, and by what fraction?
:::

::: figure fig:gal-exr-swimmer {fig=r1-01-exr-swimmer width=0.8}
A river \qty{60}{m} wide flows to the right at \qty{0.75}{m/s}, for @exr:gal-swimmer. A swimmer at A swims at \qty{1.25}{m/s} relative to the water. Path (a) crosses straight to B and back; path (b) goes \qty{60}{m} upstream along the bank to C and back.
:::

::: exercise exr:gal-unequal-arms {level=3 kind=derivation}
The two arms of a real interferometer cannot be made equal to a fraction of a wavelength. Let the arm along the ether wind have the length $L_1$ and the arm across it $L_2$ (@fig:gal-exr-arms). (a) With @eq:gal-times-small, find $t_\parallel - t_\perp$ to the order $\beta^2$. (b) Turn the apparatus by $90^\circ$, so that the arm of length $L_2$ lies along the wind. Find the new difference. (c) Show that the change of the difference is $(L_1 + L_2)\beta^2/c$, so the turn still shows the wind. Why does the unequal length not spoil the test?
:::

::: figure fig:gal-exr-arms {fig=r1-01-exr-arms width=0.8}
An interferometer with unequal arms, for @exr:gal-unequal-arms. The arm of length $L_1$ lies along the ether wind $v$ and the arm of length $L_2$ across it. A turn by $90^\circ$ swaps the two directions.
:::

::: exercise exr:gal-beta-series {level=2 kind=computation}
(a) Find the exact difference $1/(1 - \beta^2) - 1/\sqrt{1 - \beta^2}$ for $\beta = 0.1$ and for $\beta = 10^{-4}$, and compare each with $\beta^2/2$. (b) Your calculator may give zero for $\beta = 10^{-4}$. Why? (c) Show that the next term of the series is $\tfrac58 \beta^4$, and check it against the result for $\beta = 0.1$.
:::
