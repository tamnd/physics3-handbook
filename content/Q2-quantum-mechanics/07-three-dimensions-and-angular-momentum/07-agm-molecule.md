---
title: Molecules that turn
---

The telescope of the opening saw lines at 1, 2, 3 and 4 times one frequency. The numbers $l(l + 1)$ explain them. But the picture is not complete. What is the wave function of a molecule that turns? Why does it never jump from $l = 2$ to $l = 0$ at once? And how can a radio line tell you the length of a bond, or the temperature of a place where nobody has ever been?

## A stick in space

Take two atoms with the masses $m_1$ and $m_2$. In mechanics their motion against each other is the motion of one particle. It has the reduced mass $\mu$ of @eq:reduced-mass, and its position is the arrow from one atom to the other. The same holds here. The bond pulls and pushes along this arrow, so its energy depends on the distance only. This is the problem of @sec:agm-radial.

The distance itself is easy. The bond is a stiff spring, and one step of its vibration costs 557 times as much as the first line of the opening. In a cold cloud no molecule can pay for it. So the distance stays at its value $r_0$ in the lowest state. Only the direction is left. A body like this is called a **rigid rotor**: a stick of fixed length that can point anywhere. Its energy is
$$ \hat{H} = \frac{\hat{L}^2}{2I} , \qquad I = \mu r_0^2 . $$ {#eq:agm-rotor}

So the states of the stick are the spherical harmonics. The balls of @fig:agm-harmonics get a new meaning. A dark place on the ball is a direction in which the axis of the molecule often points. For $l = 0$ the stick points everywhere with the same probability, and no arrow on it says that it turns. The energies are those of @eq:agm-turning, and each level holds $2l + 1$ states.

A line belongs to a step from $l$ to $l - 1$. Subtract the two energies:
$$ h\nu = \frac{\hbar^2}{2I}\,\bigl[\,l(l + 1) - (l - 1)\,l\,\bigr] = \frac{\hbar^2}{I}\,l . $$ {#eq:agm-rotor-line}
The levels move apart, and the lines have equal gaps, @fig:agm-rotor-levels. In books about molecules this quantum number is mostly written $J$.

::: figure fig:agm-rotor-levels {fig=q2-07-rotor-levels width=1 interactive=agm-rotor}
(a) The levels of carbon monoxide, with the degeneracy at the right. Each arrow is a jump that sends out a line. (b) The measured frequencies of these lines [@pickett1998]. In the moving figure you set the length of the bond and the two masses until your lines stand on the measured ones.
:::

::: example ex:agm-co-size (A ruler of radio waves)
The first line of carbon monoxide lies at $\qty{115.271}{GHz}$. How far apart are the two atoms?

*Moment of inertia.* @eq:agm-rotor-line with $l = 1$ and $\hbar = h/2\pi$ gives $I = h/(4\pi^2\nu) = \qty{1.456e-46}{kg.m^2}$.

*Reduced mass.* The common isotopes have 12.000 and 15.995 atomic mass units. So $\mu = 12.000 \times 15.995/27.995 = 6.856$ units, which is $\qty{1.1385e-26}{kg}$.

*Distance.* $r_0 = \sqrt{I/\mu} = \qty{1.131e-10}{m}$, or $\qty{113.1}{pm}$.

*Compare.* From many bands of the molecule the lowest point of the well is known. It lies at $\qty{112.8}{pm}$ [@huber1979]. Our value is larger by 0.3 pm, and this is not a fault of the telescope. Even in its lowest state the molecule vibrates, and the well is wider on the outer side.
:::

The gas is more than a thousand light years away. Still you know the length of the bond to less than one percent.

## What does not turn

A stick can also spin about its own axis, like a drill. Why do we leave this out? The two nuclei sit on the axis. Only the electrons have a distance from it, and they are light. So the moment of inertia for this turn is several thousand times smaller than $I$. By @eq:agm-rotor-line the first step is then several thousand times larger, and this means some electronvolts. A radio wave or a collision in a cold gas cannot do it.

The same argument holds for a single atom. In a gas at room temperature nobody finds atoms that turn as a whole, and now you know why. A small moment of inertia makes a large step. Classical physics had no answer to this. The heat that a gas can store was a riddle for decades because of it.

## Why the steps are steps of one

From $l = 2$ to $l = 0$ the photon would have three times the energy of the first line. There is no line that starts at $l = 2$ and ends at $l = 0$. What forbids it?

Think of the molecule as an antenna. Oxygen and carbon share their electrons unevenly, so one end of the molecule is a little positive and the other a little negative. If the axis swings up and down, charge swings up and down, and this sends out waves. A state with a sharp energy does not swing (@sec:sst-motion). You need two of them. Take equal parts of $l = 0$ and $l = 1$, @fig:agm-light. The density is
$$ \Bigl|\tfrac{1}{\sqrt2}\bigl(Y_0^0 + Y_1^0\,e^{-2\pi i\nu t}\bigr)\Bigr|^2 = \frac{1}{8\pi}\bigl(1 + 3\cos^2\theta + 2\sqrt3\,\cos\theta\,\cos 2\pi\nu t\bigr) . $$ {#eq:agm-swing}
The last term is positive on one side and negative on the other. So the axis points mostly up, half a period later mostly down, and so on. It swings with the frequency $\nu$, exactly the frequency of the line.

::: figure fig:agm-light {fig=q2-07-light width=1}
The density over the directions for two sums, now and half a period later. (a) and (b): equal parts of $l = 0$ and $l = 1$. The positive end points mostly up, and then mostly down. (c) and (d): equal parts of $l = 0$ and $l = 2$. The shape changes, but up and down stay equal.
:::

For $l = 0$ and $l = 2$ the shape breathes, and nothing swings. Up and down are equal at each moment, so the charges stay in balance. Now for any two states.

::: derivation der:agm-one-step (Which pairs swing?)
The mean of $\cos\theta$ tells how far the axis leans towards $+z$. In a sum of the states $l$ and $l'$ the swinging part of this mean contains the integral of $Y_{l'}^*\cos\theta\,Y_l$ over all directions. For which pairs is it zero?

*What $\cos\theta$ does.* $Y_l$ is a sum of products of $l$ factors $x$, $y$, $z$, divided by $r^l$. The factor $\cos\theta = z/r$ adds one more. The functions that you can build from up to $l + 1$ factors are sums of spherical harmonics with numbers up to $l + 1$. So $\cos\theta\,Y_l$ holds nothing beyond $l + 1$. The integral picks out the part with the number $l'$, and it is zero if $l' > l + 1$.

*The other way round.* The integral is the same if $\cos\theta$ works on $Y_{l'}$. So it is also zero if $l > l' + 1$. This leaves $l' = l - 1$, $l$ and $l + 1$.

*The mirror.* On the other side of the centre $\cos\theta$ changes its sign. If $l' = l$, the two functions have the same parity (@eq:agm-parity), and the whole product changes its sign. Each direction cancels the opposite one. So $l' = l$ is out as well.
:::

What is left is $l' = l \pm 1$. A rule of this kind is called a *selection rule*. We took the axis $z$ here, but for $x$ and $y$ the same steps hold. Light goes the way back too: a wave that passes pushes the two ends in opposite directions, and lifts the molecule from $l$ to $l + 1$. The rule also fits a fact about light. A photon takes angular momentum with it.

The rule needs two ends that differ. In a molecule of hydrogen, nitrogen or oxygen the two ends are equal. Turn it as you like, no charge swings, and there is no line of this kind. Most of a dark cloud is hydrogen, and it is silent. This is why astronomers listen to carbon monoxide.

## A thermometer far away

The strength of a line tells how many molecules are in the upper level. And this tells the temperature. In a gas that has come to rest with itself, each *state* with the energy $E$ gets the Boltzmann factor of @eq:stt-factor. But a level has $2l + 1$ states. So the part of the molecules in the level $l$ is
$$ p_l \propto (2l + 1)\,e^{-E_l/k_\mathrm{B}T} . $$ {#eq:agm-population}
One factor grows with $l$ and the other one falls. So the lowest level is often not the fullest, @fig:agm-population.

::: figure fig:agm-population {fig=q2-07-population width=1}
The parts of the molecules of carbon monoxide in each level, at three temperatures. The numbers come from @eq:agm-population.
:::

::: example ex:agm-cloud-thermometer (How cold is the cloud?)
Compare the levels $l = 1$ and $l = 2$ of carbon monoxide at 10 and at $\qty{30}{K}$.

*Energies.* The step from 0 to 1 is $E_1 = h\nu_1$. Divided by $k_\mathrm{B}$ this is $\qty{5.53}{K}$. The level 2 has three times this energy, so $E_2/k_\mathrm{B} = \qty{16.6}{K}$.

*Ratio.* The step between the two is $\qty{11.06}{K}$ in this unit. So
$$ \frac{p_2}{p_1} = \frac53\,e^{-11.06/T} . $$
With $T$ in kelvins this gives 0.55 at $\qty{10}{K}$ and 1.15 at $\qty{30}{K}$.

*Turn it round.* An astronomer measures two lines, finds the ratio, and solves for $T$. Dark clouds have about $\qty{10}{K}$ in this way.

*Check.* At a high temperature the ratio goes to $\frac53$. This is the ratio of the numbers of states, as it must be.
:::

The method has a condition. The light of the first line must get out. In thick clouds it is swallowed by other molecules of the same kind on its way. Then one takes a rare isotope, which has its own lines a little beside the common ones. @exr:agm-isotope shows how far beside.

::: check chk:agm-molecule
1. You replace the oxygen atom by a heavier isotope. The bond stays the same. Do the lines move up or down?
2. Nitrogen and oxygen make up most of the air, and neither has lines like those of carbon monoxide. Water has many. What does this tell you about the two kinds of molecules?
3. The lowest level has the largest Boltzmann factor. Why can another level hold more molecules?
:::
