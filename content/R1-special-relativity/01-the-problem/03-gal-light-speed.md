---
title: One speed for light
---

Sound in air moves at about \qty{343}{m/s}, but relative to what? Relative to the air, and so a wind changes its speed over the ground. Light has a speed too, and Maxwell's equations fix its value. This section asks the same question of light, and finds that the equations give no answer. The answer that physicists gave in the nineteenth century, a medium called the ether, sets up the rest of the chapter.

## A speed from two constants

E1 found that Maxwell's equations allow waves of electric and magnetic field in empty space, and that they move at the speed (@eq:emw-c)

$$
c = \frac{1}{\sqrt{\mu_0 \varepsilon_0}} .
$$ {#eq:gal-c}

The two constants come from tables and coils. The constant $\varepsilon_0$ sets the force between two charges at rest; $\mu_0$ sets the force between two wires that carry currents. Neither has anything to do with light, and yet together they give $c = \const{c}$.

Maxwell made the comparison in 1865 with the numbers of his time [@maxwell1865]. Weber and Kohlrausch had compared a charge measured by its force at rest with the same charge measured by the magnetic effect of its current. Their ratio gave a speed of 310,740,000 metres per second. Three measurements of the speed of light stood beside it: Fizeau's toothed wheel, Foucault's turning mirror and the aberration of the stars (@fig:gal-maxwell). Maxwell judged that the numbers "agree sufficiently well", and he concluded that light "is an electromagnetic disturbance in the form of waves" [@maxwell1865].

::: figure fig:gal-maxwell {fig=r1-01-maxwell-1865 width=0.9}
The speeds that Maxwell compared in 1865 [@maxwell1865]. The top row comes only from measurements of charges and currents, by Weber and Kohlrausch. The other three rows are measurements of the speed of light: Fizeau's toothed wheel, Foucault's turning mirror and the aberration of starlight. The grey line is the modern value $c$. The four values spread by about 6 percent, and the electrical value falls among the optical ones.
:::

## The wave equation does not survive

The speed $c$ sits in the wave equation that E1 derived from Maxwell's equations. For a wave that moves along $x$ with its electric field along $y$, it reads

$$
\frac{\partial^2 E_y}{\partial x^2} - \frac{1}{c^2} \frac{\partial^2 E_y}{\partial t^2} = 0 .
$$ {#eq:gal-wave}

E1 wrote the same equation for a wave along $z$ (@eq:emw-wave-1d). Every wave of the form $f(x - ct)$ or $f(x + ct)$ solves it, for any shape $f$. The equation sends every shape at the speed $c$, one way or the other. The principle of relativity asks whether the equation keeps its form in the frame $S'$ of a train, the way $F = ma$ did in @sec:gal-transformation.

::: derivation der:gal-wave (The wave equation in a moving frame)
Write the field as a function of the coordinates of $S'$, with $x' = x - vt$ and $t' = t$ from @eq:gal-transformation. A change of $x$ at a fixed $t$ changes only $x'$, so

$$
\frac{\partial}{\partial x} = \frac{\partial}{\partial x'} .
$$

A change of $t$ at a fixed $x$ changes $t'$ at the same rate and $x'$ at the rate $-v$, so by the chain rule

$$
\frac{\partial}{\partial t} = \frac{\partial}{\partial t'} - v \frac{\partial}{\partial x'} .
$$

Apply the second rule twice:

$$
\frac{\partial^2}{\partial t^2} = \frac{\partial^2}{\partial t'^2} - 2v \frac{\partial^2}{\partial x' \partial t'} + v^2 \frac{\partial^2}{\partial x'^2} .
$$

Put the two rules into @eq:gal-wave and collect the terms:

$$
\left( 1 - \frac{v^2}{c^2} \right) \frac{\partial^2 E_y}{\partial x'^2} + \frac{2v}{c^2} \frac{\partial^2 E_y}{\partial x' \partial t'} - \frac{1}{c^2} \frac{\partial^2 E_y}{\partial t'^2} = 0 .
$$ {#eq:gal-wave-moving}
:::

The equation in $S'$ has a new term with a mixed derivative, and the factor in front of the first term has changed. Its solutions are waves $f(x' - (c - v)t')$ and $f(x' + (c + v)t')$, as you can check by putting them in. In the train, light moves forward at $c - v$ and backward at $c + v$ (@fig:gal-wave).

::: figure fig:gal-wave {fig=r1-01-wave-frames width=1}
One pulse of light in two frames, if the Galilean transformation holds. (a) In the frame $S$ the pulse moves at $c$; its graph against $x$ at three times shows equal steps. (b) In the frame $S'$, which moves after the pulse at $v = 0.3c$, the steps shrink to $(c - v)$ times the time. The speed $0.3c$ is chosen only to make the change visible.
:::

So Maxwell's equations do not keep their form under the Galilean transformation. They hold in one frame, with light at $c$ in every direction, and in no other. Either the equations are wrong, or the transformation is, or there is one frame that differs from all the others.

## The speed of sound has a frame

Sound gives a familiar case of the third choice. The wave equation for sound in air has the same form as @eq:gal-wave, with the speed of sound $c_\mathrm{s}$ in place of $c$. It holds in the frame of the air. In a wind, the air moves, and sound runs faster downwind than upwind (@fig:gal-sound).

::: figure fig:gal-sound {fig=r1-01-sound width=1}
Sound in a wind. A whistle at the left sends a pulse to a wall \qty{1}{km} away, and the echo comes back. (a) In still air the pulse moves at \qty{343}{m/s} both ways. (b) In a wind of \qty{10}{m/s} along the line, it moves at \qty{353}{m/s} downwind and \qty{333}{m/s} back. The round trip takes \qty{5.836}{s} instead of \qty{5.831}{s}.
:::

::: example ex:gal-sound-wind (An echo in a wind)
*Problem.* A whistle and a wall stand \qty{1000}{m} apart. Sound moves at $c_\mathrm{s} = \qty{343}{m/s}$ in the air, and a wind of \qty{10}{m/s} blows from the whistle toward the wall. How long does the echo take to return? Compare it with the time in still air.

*Solution.* Downwind the sound moves at $343 + 10 = \qty{353}{m/s}$ over the ground, and upwind at $343 - 10 = \qty{333}{m/s}$. The times are

$$
t = \frac{\qty{1000}{m}}{\qty{353}{m/s}} + \frac{\qty{1000}{m}}{\qty{333}{m/s}} = \qty{2.833}{s} + \qty{3.003}{s} = \qty{5.836}{s} .
$$

In still air the round trip takes $2000/343 = \qty{5.831}{s}$. The wind adds \qty{5}{ms}, a fraction of $8.5 \times 10^{-4}$.

*Check.* The wind gains \qty{10}{m/s} on the way out and loses it on the way back. But the slow leg lasts longer, so the losses win. The fraction $8.5 \times 10^{-4}$ equals $(10/343)^2$: the effect depends on the square of the ratio of the speeds, not on the ratio itself. @sec:gal-ether-wind shows why.
:::

The echo carries a lesson. A person at the whistle needs only a clock and the time that the echo takes in still air. From the round trip by itself she can find the wind, without a weather vane. If light behaves as sound does, a person in a laboratory can do the same. With a clock and the time that light takes with no wind, she can find the motion of the laboratory through the frame of light.

## The ether

Every wave that physicists knew in 1865 had a medium: water for waves on a pond, air for sound, the string for a guitar. So they took for granted that light was a wave in a medium too, and they named it the **ether**. Maxwell wrote of "an ethereal medium filling space and permeating bodies" [@maxwell1865]. The ether had to fill the space between the stars, since starlight crosses it. It had to be stiff, for the waves were fast, and yet the planets moved through it with no drag that anyone could find.

With the ether the puzzle of the wave equation goes away. Maxwell's equations hold in the frame of the ether, as the equation of sound holds in the frame of the air. In any frame that moves through the ether, light should go faster one way than the other, by the rule of @eq:gal-velocity. The ether is the one frame that differs from all the others. It is at rest in an absolute sense, and the principle of relativity fails for light.

::: example ex:gal-headlamp (The headlamp of a car)
*Estimate.* Return to the car of @fig:gal-predict, at \qty{30}{m/s}. Suppose the ether is at rest relative to the road. By how much does the light of the headlamp beat the light of a lamp at rest by the road, over \qty{100}{m}?

*Solution.* By @eq:gal-velocity, the light of the headlamp moves at $c + \qty{30}{m/s}$ over the road. The fraction of the extra speed is

$$
\frac{\qty{30}{m/s}}{c} = 1.0 \times 10^{-7} .
$$

Light crosses \qty{100}{m} in $100/c = \qty{334}{ns}$, and the headlamp beats the lamp by $1.0 \times 10^{-7}$ of that time, about \qty{33}{fs}.

*Check.* A femtosecond is $10^{-15}$ of a second, and light covers \qty{0.3}{µm} in that time. A race between two lamps is hopeless at such speeds. The speed of the Earth round the Sun is a thousand times more, and that gives a far better chance, as the next section shows.
:::

So the question "relative to what?" has a clear answer in the nineteenth century: relative to the ether. And the answer can be tested. The Earth moves round the Sun at about \qty{30}{km/s}, and it cannot be at rest in the ether all year round. A laboratory on the Earth should feel an ether wind.

::: check chk:gal-light-speed
1. Show that $1/\sqrt{\mu_0 \varepsilon_0}$ has the unit of a speed. Take $\mu_0$ in newtons per square ampere and $\varepsilon_0$ in square coulombs per newton per square metre.
2. Put $E_y = f(x' - (c - v)t')$ into @eq:gal-wave-moving and check that it is a solution.
3. A whistle and a wall stand \qty{500}{m} apart in a wind of \qty{20}{m/s} along the line. Find the time of the echo, and the fraction by which it exceeds the time in still air.
4. Why did physicists of the nineteenth century think that light needed a medium? Name one property that the medium had to have.
:::
