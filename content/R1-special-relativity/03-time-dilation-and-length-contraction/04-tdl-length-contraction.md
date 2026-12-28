---
title: Moving rods are short
---

Ride with a muon of Frisch and Smith. In its own frame it is at rest, and it lives \qty{2.2}{\micro s} on average like any muon at rest. Its clock is not slow. Yet 72 percent of the muons that leave the summit reach the sea. So by the muon's clock the trip must take far less than \qty{6.4}{\micro s}. The answer is that, for the muon, the mountain is short.

## How to measure a moving rod

The length of a rod at rest is easy to define. Lay a ruler beside it and read the ends. For a rod that moves, the ends must be marked at the same time, or the rod moves between the two marks. "At the same time" is the time of the frame doing the measuring, by its clocks set by Einstein's rule. After the marks are made, the distance between them can be measured at leisure.

::: definition def:tdl-contraction (Length contraction)
Let a rod have the length $L_0$ in the frame in which it is at rest. In a frame in which it moves along its length at the speed $v$, it is

$$
L = \frac{L_0}{\gamma} = L_0 \sqrt{1 - v^2/c^2} .
$$ {#eq:tdl-contraction}

Since $\gamma > 1$, the rod is longest in its own frame. This is **length contraction**.
:::

::: derivation der:tdl-contraction (Length contraction from time dilation)
Let a rod of length $L_0$ lie at rest on the platform, and let a clock move along it at the speed $v$ (@fig:tdl-rod). Take two events: the clock passes the left end, and the clock passes the right end. In the frame of the platform the clock covers $L_0$, so the time between the events is $L_0/v$.

The moving clock is present at both events. By @eq:tdl-dilation it reads the shorter time

$$
\Delta t_0 = \frac{L_0}{\gamma v} .
$$

Now take the frame of the clock. In it the rod moves past at the speed $v$, since each frame sees the other move at the same speed. The two ends pass the clock one after the other, a time $\Delta t_0$ apart on the clock. In that time the rod moves the distance $v\,\Delta t_0$. That is its length in this frame:

$$
L = v\,\Delta t_0 = \frac{L_0}{\gamma} .
$$

Marks made at once at the two ends would be the same distance apart, since every point of the rod moves at the same speed.
:::

::: figure fig:tdl-rod {fig=r1-03-rod width=1 interactive=tdl-rod}
A rod of length $L_0$ at rest on the platform, and a clock that moves along it at $v = 0.6c$. (a) The frame of the platform: the clock takes $L_0/v$ to pass the rod, and its own reading grows by $L_0/(\gamma v)$. (b) The frame of the clock: the rod moves to the left at $v$, and its two ends pass the clock $L_0/(\gamma v)$ apart. The rod is $L_0/\gamma$ long, $0.8L_0$ here.
:::

The train of @sec:tdl-time-dilation gave an example. Clocks A and B stand \qty{1.80}{km} apart on the platform. For the train they move at $0.6c$, and @eq:tdl-contraction puts them $1.80/1.25 = \qty{1.44}{km}$ apart. That is the distance that the train found from the speed and the \qty{8.0}{\micro s} of the trip.

## The lag is exact

Chapter 2 found the lag $Lv/c^2$ of the clocks of a moving coach (@eq:pst-lag), with two assumptions. The coach had the same length on the platform as in its own frame, and its clocks kept their rate. Both are now known to be wrong, and the two errors cancel.

::: derivation der:tdl-lag (The lag with slow clocks and a short coach)
A coach of length $L$ in its own frame moves at $v$ along the platform. A lamp in its middle flashes, and the clocks at its two ends are set to zero when the light reaches them. On the platform the coach is $L/\gamma$ long, so each end starts $L/(2\gamma)$ from the lamp. The rear end comes toward the light, which reaches it after $L/(2\gamma)/(c + v)$. The front end runs away, and the light reaches it after $L/(2\gamma)/(c - v)$.

The difference of the two times, on the clocks of the platform, is

$$
\frac{L}{2\gamma}\left(\frac{1}{c - v} - \frac{1}{c + v}\right) = \frac{L}{2\gamma} \cdot \frac{2v}{c^2 - v^2} = \frac{\gamma L v}{c^2} .
$$

The last step uses $c^2 - v^2 = c^2/\gamma^2$. The rear clock starts first and runs on during this time. It runs slow, so it advances only $1/\gamma$ of the time. When the front clock starts at zero, the rear clock reads $Lv/c^2$, exactly @eq:pst-lag.
:::

## The atmosphere in the frame of the muon

The muon of @ex:tdl-fs has $\gamma = 9$. For it the mountain moves up at $0.99381c$, and its height of \qty{1907}{m} contracts to $1907/9 = \qty{212}{m}$. The sea rises through \qty{212}{m} in \qty{0.711}{\micro s} by the muon's clock. That is the same time as the \qty{0.711}{\micro s} that the ground found on the muon's slow clock. The two frames give the same survival, 72 percent, and the same count at sea level.

::: example ex:tdl-atmosphere (The atmosphere for a muon of \qty{10}{GeV})
*Problem.* A muon with the energy \qty{10}{GeV} is made \qty{15}{km} above the ground and falls straight down. Its rest energy is \qty{105.7}{MeV}, so $\gamma = 10\,000/105.7 = 94.6$. How thick is the \qty{15}{km} of air in the frame of the muon? How long does the muon take to cross it, by its own clock? What fraction of such muons survives the fall?

*Solution.* By @eq:tdl-contraction the air is

$$
L = \frac{15\,000}{94.6} = \qty{158.5}{m}
$$

thick for the muon. The ground comes up at nearly $c$, so the crossing takes $158.5/(2.998 \times 10^8) = \qty{0.529}{\micro s}$. The survival is $e^{-0.529/2.197} = 0.786$.

*Check.* In the frame of the ground the fall takes $15\,000/c = \qty{50.0}{\micro s}$. The muon lives $\gamma\tau_\mu = 94.6 \times 2.197 = \qty{207.9}{\micro s}$, and @eq:tdl-decay-moving gives $e^{-50.0/207.9} = 0.786$, the same fraction.
:::

In the frame of the ground the muon survives because its clock runs slow. In the frame of the muon its clock is normal and the air is thin. The two stories agree on everything that can be counted. Both frames agree that the muon reaches the ground, and on what its own clock reads when it gets there. For the muon of @ex:tdl-atmosphere that reading is \qty{0.529}{\micro s}. For a muon of $\gamma = 9$ it is \qty{5.6}{\micro s} in both frames (@fig:tdl-two-frames).

::: figure fig:tdl-two-frames {fig=r1-03-two-frames width=1 interactive=tdl-two-frames}
The fall of a muon of $\gamma = 9$ in two frames. (a) The frame of the ground. The air is \qty{15}{km} thick, and the fall takes \qty{50.3}{\micro s} on its clocks. The muon's clock advances \qty{5.6}{\micro s}. (b) The frame of the muon. The air is \qty{1.67}{km} thick and moves up at $0.994c$. The muon's clock again reads \qty{5.6}{\micro s} when the ground arrives.
:::

## No contraction across the motion

The brush argument of @sec:pst-light-clock showed that a rod across the motion keeps its length. Two upright rods, each with a brush at its top, must agree on whether a mark is made. The argument works because the two rods pass each other at one place, and both frames see the same event. Along the motion it fails. The two ends of a rod are at two places, and the frames disagree on which events at two places happen at once.

So a moving body is short only along its motion. A ball at $0.866c$, where $\gamma = 2$, is half as long in its direction of motion, and keeps its full width across it. It is a flattened ball, not a smaller one.

The contraction does not press the atoms of the rod together, and the rod feels no force. In its own frame nothing has changed. The frame that measures the rod marks its ends at once by its own clocks. Those clocks disagree with the rod's clocks about what happens at once, and so the length differs.

::: check chk:tdl-contraction
1. A rod \qty{1.00}{m} long at rest moves along its length at $0.8c$. How long is it in the frame of the laboratory?
2. A spaceship \qty{100}{m} long passes the Earth at $0.6c$. How long is it for the Earth, and how long does it take to pass a point on the Earth?
3. A cube of side \qty{1.0}{m} moves along one of its edges at $0.6c$. What is its volume in the laboratory?
4. In @ex:tdl-atmosphere, what would the thickness of the air be for a muon of \qty{1}{GeV}?
:::
