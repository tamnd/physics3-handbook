---
title: Exercises
---

## The postulates

::: exercise exr:pst-predict-check {level=1 kind=computation}
Look at the answers that you wrote for the prediction about @fig:pst-opening. (a) Did you say that the light reaches the rear door first for the person on the platform? (b) Did you think that the passenger would agree? (c) Did your answer use the rule $u' = u - v$ for the light? Find the speeds that it gives on the platform for the light going forward and backward, at $v = 0.6c$. Which postulate does it break?
:::

::: exercise exr:pst-binary {level=2 kind=estimation}
In 1913 de Sitter argued from double stars against a speed of light that depends on its source. A star in a double system moves at \qty{30}{km/s} toward us in one part of its orbit and away from us in another. The system is 1000 light years away. (a) Suppose that light moves at $c + v$ when the star approaches and $c - v$ when it recedes. Find the difference of the times that the two lights take to reach us, in days. Use $2Dv/c^2$ for a distance $D$. (b) Many such stars have orbits of a few days. What would we see? (c) The orbits look like ordinary orbits. What limit does a difference of less than a tenth of a day put on $k$ in the speed $c + kv$?
:::

::: exercise exr:pst-rod-current {level=2 kind=computation}
The rod of @ex:pst-rod slides on two rails joined by a resistor of \qty{0.40}{\ohm}, and the rest of the circuit has no resistance. (a) Find the current, and the power that the resistor turns into heat. (b) The current in the rod feels a magnetic force $I\ell B$ that opposes the motion. Find the push that keeps the rod moving at a steady speed, and the power of that push. (c) A passenger on the rod uses the electric field $E = vB$ instead. Find the electromotive force and the current that she computes. Do the two frames agree?
:::

## Clocks and frames

::: exercise exr:pst-gps-clock {level=1 kind=computation}
A receiver of satellite navigation finds its distance to a satellite from the time that the signal takes, multiplied by $c$. (a) What error of distance does an error of \qty{1}{ns} in the time give? (b) The receiver has a quartz clock that may be off by \qty{1}{ms}. What error would that give? (c) Why does a receiver need a fourth satellite to find three coordinates?
:::

::: exercise exr:pst-moon {level=1 kind=computation}
A laser pulse sent to a mirror on the Moon returns \qty{2.56}{s} later. (a) How far away is the mirror? (b) An astronaut on the Moon flashes a lamp, and a telescope on the Earth sees the flash at 22:00:00.00. At what time did the flash happen, in the frame of the Earth? (c) Would a person on the Moon, with a clock set by Einstein's rule, agree?
:::

## Setting clocks

::: exercise exr:pst-three-clocks {level=2 kind=computation}
Three clocks A, B and C stand on a line, with B \qty{300}{m} from A and C \qty{600}{m} from A, on the same side. Light takes \qty{1.0}{\micro s} for each \qty{300}{m}. (a) A sends a flash at $t_1 = 0$. B reflects it at $t_2 = \qty{3.5}{\micro s}$ on its own face, and it returns at $t_4 = \qty{2.0}{\micro s}$. Find the offset of B. (b) Later A sends a flash at $t_1 = \qty{10.0}{\micro s}$, C reflects it at $t_2 = \qty{9.0}{\micro s}$, and it returns at $t_4 = \qty{14.0}{\micro s}$. Find the offset of C. (c) B now sends a flash to C at \qty{20.0}{\micro s} on the face of B. Predict the readings of C and of B, and find the offset of C relative to B by Einstein's rule. (d) Show that it is the difference of the offsets of (a) and (b).
:::

::: exercise exr:pst-ntp-path {level=1 kind=computation}
A computer and a time server exchange packets as in @ex:pst-ntp. The readings are $t_1 = \qty{0}{ms}$, $t_2 = \qty{40.0}{ms}$, $t_3 = \qty{40.5}{ms}$ and $t_4 = \qty{30.5}{ms}$. (a) Find the offset and the delay of one way by @eq:pst-ntp. (b) The packet in fact took \qty{20.0}{ms} out and \qty{10.0}{ms} back. Find the true offset, and the error of the rule. (c) Show that the error is half the difference of the two trips.
:::

::: exercise exr:pst-one-way {level=3 kind=derivation}
Replace Einstein's rule with $t_2 = t_1 + \varepsilon (t_4 - t_1)$, with a number $\varepsilon$ between 0 and 1; Einstein's rule is $\varepsilon = 1/2$. (a) Show that, with clocks set in this way, light moves at $c/(2\varepsilon)$ from A to B and at $c/(2(1 - \varepsilon))$ from B to A. (b) Show that a round trip of light from A to B and back, timed on clock A, still takes $2L/c$ for a distance $L$. (c) Why can no experiment with one clock find $\varepsilon$?
:::

## The relativity of simultaneity

::: exercise exr:pst-fast-coach {level=1 kind=computation}
A coach \qty{30}{m} long on the platform moves at $0.8c$, and a lamp at its middle flashes. (a) When does the light reach each door, by the clocks of the platform? (b) Which door does the light reach first, and by how much? (c) Check your answer with $Lv/(c^2 - v^2)$.
:::

::: exercise exr:pst-plane-lightning {level=1 kind=computation}
Two flashes of lightning strike the ground \qty{10}{km} apart, at the same time for the clocks of the ground. A plane flies at \qty{250}{m/s} along the line from the first strike to the second. (a) Which strike happens first in the frame of the plane? (b) By how much, in picoseconds, to first order in $v/c$? (c) Could the crew detect it with clocks that agree to \qty{1}{ns}?
:::

::: exercise exr:pst-equator {level=2 kind=estimation}
Clocks stand at many points round the equator. Each is set from its western neighbour by Einstein's rule, in the frame that turns with the Earth. Take that frame as an inertial frame that moves at the speed of the ground, as if the equator were a straight line. (a) The equator is \qty{40074}{km} long and turns once in \qty{86164}{s}. Find the speed of the ground. (b) Use @eq:pst-lag to find the lag that builds up over the whole equator, in the frame of the axis of the Earth. (c) After a full turn the last clock is set against the first. What do they disagree by? This is the Sagnac effect, which the clocks of satellite navigation correct.
:::

## The light clock

::: exercise exr:pst-clock-08 {level=1 kind=computation}
The light clock of @ex:pst-light-clock, with mirrors \qty{0.15}{m} apart, rides in a coach at $0.8c$. (a) Find $\gamma$ and the tick on the platform. (b) How far does the clock move during one tick, and how long is each slanted side of the path of the light? (c) Check that the light covers each slanted side at $c$.
:::

::: exercise exr:pst-gamma-speeds {level=1 kind=computation}
At what fraction of $c$ is the Lorentz factor (a) 1.01, (b) 2, (c) 10? (d) Which of the three speeds would make the clocks of a body run slow by one percent?
:::

::: exercise exr:pst-airliner {level=2 kind=estimation}
An airliner flies at \qty{250}{m/s} for \qty{10}{h}. Leave out the rotation of the Earth and the effect of height. (a) Use @eq:pst-gamma-small to find how much less time a clock on board shows than a clock on the ground. (b) Could the boards of @sec:pst-two-clocks-lab, which count in steps of \qty{8}{ns}, show the difference? (c) A caesium clock keeps time to about one part in $10^{13}$ over a day. Could it?
:::

::: exercise exr:pst-clock-along {level=3 kind=derivation}
Turn the light clock of @sec:pst-light-clock so that its light runs along the motion of the coach. Suppose first that its length $L$ on the platform is the same as in the coach. (a) Show that a round trip of the light takes $\gamma^2 T_0$ by the clocks of the platform. (b) An upright light clock beside it takes $\gamma T_0$. Why must the two clocks keep the same rate on the platform? (c) What length must the clock along the motion have on the platform, so that both take $\gamma T_0$?
:::

## The lab

::: exercise exr:pst-lab-drift {level=2 kind=computation}
In the lab of @sec:pst-two-clocks-lab, each count is \qty{8}{ns}. Two exchanges \qty{0.50}{s} apart by the clock of A give the offsets $5\,351\,258.5$ and $5\,352\,033.5$ counts. (a) Find the difference of the rates of the two crystals, in parts per million. (b) Predict the offset at a press of the button \qty{0.80}{s} after the first exchange. (c) The two counts at that press differ by $5\,352\,499$. Did the rule work?
:::

::: exercise exr:pst-lab-cables {level=2 kind=computation}
Board A sends over \qty{30}{m} of network cable, in which a signal moves at $0.70c$. Board B answers over \qty{50}{m} of coaxial cable, in which it moves at $0.66c$. (a) Find the two delays. (b) Find the delay of one way that @eq:pst-ntp gives. (c) By how much, in nanoseconds and in counts of \qty{8}{ns}, is the offset that the rule finds wrong? Is it too large or too small?
:::
