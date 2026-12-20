---
title: Coherence
---

Two violins play the same note in a hall, but nobody finds quiet lines between them. Two lamps light a desk, and the desk shows no dark bands. The pattern of @sec:itf-two-sources needs more than two sources: it needs two sources whose phases keep in step. This section shows what happens to the pattern when the phase of one source changes, slowly, steadily or at random. It ends with the usual way to make two sources that keep in step: split one source in two.

## A steady pattern {#sec:itf-steady}

Let the two sources of @sec:itf-path-difference have the phase constants $\varphi_1$ and $\varphi_2$, so that the waves at the point $P$ are

$$ \psi_1 = A\cos(\omega t - kr_1 + \varphi_1), \qquad \psi_2 = A\cos(\omega t - kr_2 + \varphi_2). $$

The steps of @der:itf-phasor-two hold with $\alpha = -kr_1 + \varphi_1$ and $\beta = -kr_2 + \varphi_2$. The phase difference of the two waves at $P$ is now

$$ \phi = k\Delta + \varphi_1 - \varphi_2, $$ {#eq:itf-phase-sources}

and @eq:itf-two-intensity gives the intensity with this $\phi$. The pattern stays in one place when $\phi$ at each point stays the same. This needs two conditions. The two sources have the same frequency, and the difference $\varphi_1 - \varphi_2$ stays fixed. Two sources that meet these conditions are coherent. **Coherence** is this property: a fixed relation between the phases of two waves, over the time of the measurement. Only coherent sources give a steady pattern of loud and quiet places.

## A phase difference of the sources {#sec:itf-source-phase}

A fixed phase difference of the sources moves the pattern but keeps its shape. By @eq:itf-phase-sources a loud line has $k\Delta + \varphi_1 - \varphi_2 = 2\pi n$, so

$$ \Delta = n\lambda - \frac{\varphi_1 - \varphi_2}{2\pi}\,\lambda. $$

Each line moves to a new value of $\Delta$, by the same fraction of a wavelength. The lines are still hyperbolas, and far away they are still directions.

Two speakers that one amplifier drives with the wires of one speaker swapped give an example. The cone of that speaker moves out while the other moves in, so $\varphi_1 - \varphi_2 = \pi$. Now the loud lines have $\Delta = (n + \frac{1}{2})\lambda$, and the quiet lines have $\Delta = n\lambda$. The perpendicular bisector, $\Delta = 0$, becomes a quiet line, as @fig:itf-opposite shows. This matters most for the low notes. When $\lambda$ is much longer than $d$, every point has $|\Delta| \le d \ll \lambda/2$, so in open air the two waves nearly cancel in all directions, and the bass becomes weak everywhere.

::: figure fig:itf-opposite {fig=m2-12-opposite width=1}
Two speakers in opposite phase. (a) Compare the map with @fig:itf-two-sources: each loud line has become a quiet line, and the middle line is now quiet. (b) Far away, each peak of one curve sits at a zero of the other.
:::

## Two different tones {#sec:itf-two-tones}

Now let the two sources play a little apart in frequency, $f_1$ and $f_2$. The phase difference of the two waves at $P$ grows steadily with the time. Write $\omega_2 t = \omega_1 t + 2\pi(f_2 - f_1)t$. Then the second wave is a wave of the frequency $f_1$ with the phase constant $\varphi_2 + 2\pi(f_2 - f_1)t$. When $f_2 - f_1$ is small, this phase changes slowly, and @eq:itf-phase-sources gives

$$ \phi(t) = k\Delta - 2\pi(f_2 - f_1)\,t, $$ {#eq:itf-two-tones}

with $\varphi_1 = \varphi_2$ at $t = 0$. The two wave numbers also differ a little. For two close frequencies of sound this difference is small near the sources, and we leave it out. The pattern of @eq:itf-two-intensity is still there at each instant, but it moves. A loud line has $\Delta = n\lambda + (f_2 - f_1)\lambda t$. In the time $1/|f_2 - f_1|$, each loud line moves to the place of the next one. At a fixed point the sound goes from loud to quiet and back $|f_2 - f_1|$ times per second. These are the [beats]{.idx key="beats!in an interference pattern"} of @eq:cpl-beats, now seen at each point of the pattern. @sec:dsp-two-waves showed the same sum of two close frequencies as a pattern that moves along a line.

::: example ex:itf-violins (Two violins that do not give a steady pattern)
Two violinists stand $\qty{2.0}{m}$ apart in a large hall. Both tune to $\qty{440}{Hz}$, but the second plays $\qty{441}{Hz}$. Take $v = \qty{343}{m/s}$, and leave out the echoes of the hall. Describe the pattern, and find what a listener hears on average.

*Solution.* The wavelength is $\lambda = (\qty{343}{m/s})/(\qty{440}{Hz}) = \qty{0.7795}{m}$. At $t = 0$ the two violins are in phase, and far away the loud lines are those of @eq:itf-far-angles. The first two are at $\theta = 0$ and at $\sin\theta = \lambda/d = 0.3898$, $\theta = \qty{22.9}{°}$. By @eq:itf-two-tones the loud line at $\theta = 0$ moves to $\qty{22.9}{°}$ in $1/(\qty{1}{Hz}) = \qty{1}{s}$, toward $S_1$, the violin of the lower note (@fig:itf-two-tones). A listener at a fixed seat hears the sound swell and fade once per second. Over many seconds, $\cos\phi$ takes all its values equally often, so its mean is zero. By @eq:itf-two-general the listener hears on average $I_1 + I_2$.

*Check.* The two wave numbers differ by $2\pi(\qty{1}{Hz})/(\qty{343}{m/s}) = \qty{0.018}{rad/m}$. Over a path of $\qty{10}{m}$ this shifts $\phi$ by $\qty{0.18}{rad}$, a small part of a cycle, so we could leave it out. Real players also drift in pitch and change their phase with each stroke of the bow, so in a real hall the pattern also wanders at random.
:::

::: figure fig:itf-two-tones {fig=m2-12-two-tones width=1}
The mean intensity of the two violins at three instants. Follow the solid loud line from one panel to the next, and watch the listener $P$ go from a loud place to a quiet one.
:::

## Random phases {#sec:itf-random-phases}

The phase of a real source drifts. If the phase difference of two sources jumps at random, many times during a measurement, the pattern moves to a new place after each jump. A microphone or the ear takes the mean over all these patterns.

::: derivation der:itf-incoherent (The intensities of incoherent sources add)
Let the phase difference of the two waves at $P$ be $\phi = \phi_P + \chi$, where $\phi_P$ stays fixed and $\chi$ changes at random. Let each value of $\chi$ in a full turn be equally likely. The mean of the cosine over $\chi$ is
$$ \langle\cos(\phi_P + \chi)\rangle = \frac{1}{2\pi}\int_0^{2\pi}\cos(\phi_P + \chi)\,\mathrm{d}\chi = \frac{\sin(\phi_P + 2\pi) - \sin\phi_P}{2\pi} = 0. $$
The mean of @eq:itf-two-general is then
$$ \langle I\rangle = I_1 + I_2. $$ {#eq:itf-incoherent}
:::

Two sources whose phase difference changes at random in this way are [incoherent]{.idx key="sources!incoherent"}. For incoherent sources the intensities add, at every point. @fig:itf-incoherent shows four patterns of the speakers of @ex:itf-two-speakers, each with a [random phase difference]{.idx key="phase difference!random"} of the sources, and the mean of many of them. Each pattern has its loud and quiet angles, but the mean is flat.

::: figure fig:itf-incoherent {fig=m2-12-incoherent width=1}
Incoherent sources. (a) Four patterns, each for one random phase difference of the sources: the zeros move. (b) Their mean over many phases: compare its level with the line $I/I_1 = 2$.
:::

This is why the sources of everyday life show no quiet lines. Two violins are never tuned to the same frequency exactly, and the phase of each changes as the player moves the bow. Two people who talk use different frequencies, and these change from one sound to the next. A lamp sends out light from a great many atoms. Each atom sends a short burst of wave with its own phase. So the phase of the light of one lamp changes at random, much faster than an eye or a camera can follow. Two lamps are always incoherent. Their intensities add, and the desk is evenly bright.

## One source split in two {#sec:itf-split}

The way to make two coherent sources is to take one source and split it. One phone drives two speakers through a split cable. Each change in the phase or the frequency of the phone reaches both speakers at the same time, so $\varphi_1 - \varphi_2$ stays fixed. The quiet lines of @ex:itf-two-speakers then stay in one place. Two phones that play one sound file are close to coherent, but not fully. Each phone keeps its own clock, and two clocks never agree exactly. The two frequencies differ a little, and the pattern drifts slowly across the room, as in @sec:itf-two-tones. A problem at the end of the chapter measures this drift.

[Thomas Young]{.idx key="Young, Thomas"} used the same idea for light [@young1804]. He let a narrow beam of sunlight into a dark room and put a thin card into it. The light that passed on the two sides of the card came from one source, so the two parts were coherent. In the shadow of the card Young saw bright and dark bands. When he stopped the light on one side of the card, the bands went away. Later forms of the experiment light two narrow slits, or two small holes close together, from one source. For red light of $\lambda = \qty{633}{nm}$, two slits $\qty{0.50}{mm}$ apart and a screen $\qty{2.0}{m}$ away, @eq:itf-far-angles gives bands $\lambda L/d = \qty{2.5}{mm}$ apart, where $L$ is the distance to the screen and the angles are small. The light of two separate lamps gives no bands, for the reason of @sec:itf-random-phases. Volume E3 Optics takes up the experiment of Young and the coherence of light.

::: check chk:itf-coherence
1. One amplifier drives two speakers, and the wires of one speaker are swapped. Is the sound loud or quiet far away on the perpendicular bisector?
2. Two tuning forks of $\qty{256}{Hz}$ and $\qty{258}{Hz}$ ring near each other. How long does a fixed point take to go from loud to quiet and back to loud?
3. At a point, each of two sources gives $I_1$ when the other is off. What is the mean intensity at the point when the sources are incoherent? What is it when they are coherent and in phase at the point?
4. Young split one beam of sunlight with a card. Why would the light of two separate lamps, one on each side of the card, give no bands?
:::
