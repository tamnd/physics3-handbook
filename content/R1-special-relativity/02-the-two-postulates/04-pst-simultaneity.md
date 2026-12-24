---
title: The relativity of simultaneity
---

Each frame can now set its clocks to one time, by the rule of @sec:pst-synchronising. The coach of @fig:pst-opening has its clocks, set by its passengers, and the platform has its own. Both use light, and both find that light moves at $c$. This section asks whether the two sets of clocks agree, and finds that they cannot.

## The flash in the coach

Start in the frame of the coach. The lamp hangs at the middle, and light runs to the two doors at the speed $c$ by the second postulate. The two distances are equal, so the light reaches the two doors at the same moment by the clocks of the coach. The passenger has nothing more to say.

Now take the frame of the platform. Let $L$ be the length of the coach as measured on the platform, and $v$ its speed. The passenger may find another length, and Chapter 3 shows that she does. The argument does not need it. At $t = 0$ the lamp flashes at the middle of the coach. By the second postulate the light moves at $c$ in both directions on the platform too, whatever the motion of the lamp. The rear door starts $L/2$ behind the flash and moves forward at $v$, so it meets the light when $ct = L/2 - vt$. The front door starts $L/2$ ahead and runs away at $v$, so the light catches it when $ct = L/2 + vt$. The two times are

$$
t_\mathrm{r} = \frac{L/2}{c + v} , \qquad t_\mathrm{f} = \frac{L/2}{c - v} .
$$ {#eq:pst-arrivals}

The rear door comes to meet the light, and it is reached first. @fig:pst-coach shows the flash in both frames.

::: figure fig:pst-coach {fig=r1-02-coach width=1 interactive=pst-coach}
The flash in the coach in two frames, at three moments each. (a) In the frame of the coach the light reaches the two doors at the same moment. (b) In the frame of the platform the coach is \qty{24}{m} long and moves at $0.6c$. The light reaches the rear door after \qty{25.0}{ns} and the front door after \qty{100.1}{ns}. In the moving figure, set the speed of the coach.
:::

::: example ex:pst-coach (The flash in a fast coach)
*Problem.* The coach of @fig:pst-coach moves at $v = 0.6c$, and its length on the platform is $L = \qty{24}{m}$. When does the light reach each door, by the clocks of the platform?

*Solution.* With $L/2 = \qty{12}{m}$, @eq:pst-arrivals gives

$$
t_\mathrm{r} = \frac{\qty{12}{m}}{1.6c} = \qty{25.0}{ns} , \qquad t_\mathrm{f} = \frac{\qty{12}{m}}{0.4c} = \qty{100.1}{ns} .
$$

The light reaches the rear door \qty{75.1}{ns} before the front door.

*Check.* At $v = 0$ both times are $12/c = \qty{40.0}{ns}$, as they should be. The difference is $t_\mathrm{f} - t_\mathrm{r} = Lv/(c^2 - v^2)$, which is $\qty{24}{m} \times 0.6/(0.64c) = \qty{75.1}{ns}$.
:::

Both observers are right. For the passenger the two arrivals happen at the same time, and for the person on the platform they do not. Neither of them is fooled by the time that light takes to reach the eye. Each has a lattice of clocks, set by Einstein's rule, and reads the clocks beside the doors. The difference is in the events themselves, as two frames describe them.

::: definition def:pst-simultaneity (The relativity of simultaneity)
The **relativity of simultaneity**: take two events at different places that happen at the same time in one inertial frame. In a frame that moves along the line that joins them, they happen at different times. In the second frame, the event that lies further along the direction in which that frame moves happens first.
:::

The Galilean transformation has $t' = t$, so that two events at one time in one frame are at one time in all. The two postulates together do not allow that. The rule $t' = t$ was never tested at speeds near $c$. It was taken for granted, since all the speeds of daily life are tiny next to $c$.

## The rear clock is ahead

The passengers set the two clocks at the doors by the flash itself. Light from the middle reaches both doors at the same moment in their frame. So the two clocks are set to show the same reading, say zero, when the light arrives. Einstein's rule would set them in the same way. What does the person on the platform think of these clocks?

::: derivation der:pst-lag (The lag of the front clock, to first order in v/c)
On the platform, the rear door receives the light first, and its clock shows zero then. The front clock shows zero later, when the light reaches it, by @eq:pst-arrivals:

$$
t_\mathrm{f} - t_\mathrm{r} = \frac{L/2}{c - v} - \frac{L/2}{c + v} = \frac{Lv}{c^2 - v^2} .
$$

During that time the rear clock runs on. If it keeps its rate, it shows $t_\mathrm{f} - t_\mathrm{r}$ at the moment when the front clock shows zero. So on the platform, at one moment, the rear clock is ahead of the front clock by $Lv/(c^2 - v^2)$. When $v$ is small next to $c$, the term $v^2$ in the denominator can be dropped, and the lag is

$$
\Delta t = \frac{Lv}{c^2} .
$$ {#eq:pst-lag}
:::

The derivation made two assumptions that hold to first order in $v/c$. The clocks of the coach keep their rate when they move, and the length of the coach is the same in both frames. Chapter 3 corrects both, and finds that the two corrections cancel. @eq:pst-lag is exact when $L$ is the length of the coach in its own frame, which the passengers measure.

::: example ex:pst-train-lag (The lag on a fast train)
*Problem.* A train \qty{200}{m} long runs at \qty{300}{km/h}. Its clocks at the front and at the rear are set by Einstein's rule in the frame of the train. By how much is the rear clock ahead of the front clock, for the clocks of the ground?

*Solution.* The speed is $300/3.6 = \qty{83.3}{m/s}$. Then @eq:pst-lag gives

$$
\Delta t = \frac{\qty{200}{m} \times \qty{83.3}{m/s}}{(\qty{2.998e8}{m/s})^2} = \qty{1.85e-13}{s} = \qty{0.185}{ps} .
$$

*Check.* Light crosses the train in $200/c = \qty{667}{ns}$. The lag is that time multiplied by $v/c = 2.8 \times 10^{-7}$. The rule $t' = t$ fails by about a quarter of a millionth of the time of light across the train, which is why nobody noticed it.
:::

@fig:pst-lag shows the lag for bodies of three sizes. A train at \qty{300}{km/h} has a lag of \qty{0.185}{ps}. In that time light covers \qty{56}{\micro m}, about the width of a hair. Even a body as long as the Earth, moving at \qty{30}{km/s}, gets a lag of only \qty{4}{\micro s}. Yet clocks of the navigation satellites must agree to a few nanoseconds, so their makers must count this effect.

::: figure fig:pst-lag {fig=r1-02-lag width=0.8}
The lag $Lv/c^2$ of the rear clock against the speed $v$, on logarithmic scales. The three lines are a coach of \qty{24}{m}, a train of \qty{200}{m}, and the diameter of the Earth, \qty{12742}{km}. The dot marks the train at \qty{300}{km/h}, \qty{0.185}{ps}.
:::

## Lightning at both ends of a train

Einstein told the same story with lightning in his popular book of 1917 [@einstein1920, Chapter 9]. Lightning strikes the track at two points A and B, \qty{200}{m} apart. The two strikes happen at the same time in the frame of the ground. A person at the midpoint M, on the ground, receives the light from both strikes at once. A train runs from A toward B, and at the moment of the strikes a passenger is beside M (@fig:pst-lightning).

::: figure fig:pst-lightning {fig=r1-02-lightning width=1}
Lightning at both ends of a train, after Einstein [@einstein1920]. (a) Two strikes at A and B, \qty{200}{m} apart, at the same time in the frame of the ground. A passenger at the middle of the train is beside the midpoint M. (b) A moment later: the passenger has moved toward B, and the light from B reaches her before the light from A.
:::

The passenger moves toward B. In the frame of the ground the light from B meets her after $\qty{100}{m}/(c + v)$, and the light from A catches her after $\qty{100}{m}/(c - v)$. At \qty{300}{km/h} the light from B comes first by $\qty{200}{m} \times v/(c^2 - v^2) = \qty{0.185}{ps}$.

Now take the frame of the train. The strikes left marks on the train at its two ends, and the passenger sits halfway between them. In her frame light moves at $c$ in both directions, and it came the same distance from each mark. She received the light from B first, so the strike at B happened first. For her, the strike at B came \qty{0.185}{ps} before the strike at A. This is the rule of @def:pst-simultaneity. The train moves toward B, and B lies further along its motion, so the strike at B happens first in the frame of the train. In @fig:pst-coach the platform moves toward the rear of the coach, as the passengers see it. So the rear door is reached first in the frame of the platform.

Can the order of two events change from frame to frame? For two events that one signal could connect, never. In Chapter 1, @exr:gal-events had two flashes \qty{900}{m} and \qty{3.0}{s} apart. Light covers $9 \times 10^{8}$ m in \qty{3.0}{s}, far more than \qty{900}{m}. No frame makes these two flashes simultaneous, and none reverses their order. Only events so far apart that light cannot go from one to the other in time can change their order, or happen at once. Chapter 5 draws these events in spacetime and shows why cause and effect keep their order.

::: check chk:pst-simultaneity
1. In @ex:pst-coach, at what speed of the coach would the light reach the front door three times later than the rear door?
2. A passenger on the train of @ex:pst-train-lag walks from the rear clock to the front clock. Does the lag of \qty{0.185}{ps} change if she runs? What changes the lag?
3. Two firecrackers explode at the two ends of a platform \qty{400}{m} long, at the same time for the clocks of the platform. A train passes at \qty{200}{km/h}. Which explosion comes first for the clocks of the train, and by how much?
4. Light from a supernova and from a quasar reach a telescope on the same night. Were the two events simultaneous in the frame of the Earth? Explain the difference between that question and the one of this section.
:::
