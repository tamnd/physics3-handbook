---
title: Two ways to one place
---

A second slit makes some places darker. No sum of two counts can do that, because a count is never negative. So behind the counts there must be a quantity that can cancel. This section finds it and computes the three curves of the experiment from it.

## The three runs in numbers

Measure the place of a dot by the angle $\theta$, seen from the slits, between the dot and the straight-on direction. Let $P_1(\theta)$ be the number of electrons that land in a narrow strip at $\theta$ with only slit 1 open. Let $P_2(\theta)$ be the number with only slit 2 open, and $P_{12}(\theta)$ the number with both open. All three belong to the same beam and the same time. As the unit we take the count at the centre with one slit open.

Now make a guess. Suppose that each electron goes through one slit, and that the other slit makes no difference to it. Then the electrons of the two slits add like grains of sand from two funnels, and $P_{12} = P_1 + P_2$. The dashed curve in @fig:wfn-three-curves shows this sum. The measured pattern has the shape of the solid curve: bright places with dark places between them. No sum of two broad humps has such dark places.

::: figure fig:wfn-three-curves {fig=q2-01-three-curves width=1}
The counts behind the slits of the experiment, computed from @eq:wfn-two-slit. The dotted curve is one slit open, the dashed curve is the sum for the two slits, and the solid curve is both slits open. The unit is the count at the centre with one slit open. A dot marks the first dark place, at $\qty{0.092}{mrad}$.
:::

@tbl:wfn-three-places gives the numbers at three places. At the centre the sum says 2, and the count is 4. At $\qty{0.092}{mrad}$ the sum says 1.92, and the count is 0. In between there is a place where the sum is right. So the guess is wrong, and we have to give up one part of it. The other slit does make a difference to each electron.

| Angle (mrad) | One slit, $P_1$ | Sum, $P_1 + P_2$ | Both slits, $P_{12}$ |
|---|---|---|---|
| 0 | 1.00 | 2.00 | 4.00 |
| 0.046 | 0.99 | 1.98 | 1.98 |
| 0.092 | 0.96 | 1.92 | 0.00 |

: The counts at three places on the screen, in units of the count at the centre with one slit open. {#tbl:wfn-three-places}

## Add first, then square

Waves can cancel. In M2 two loudspeakers played one tone, and at some places the sum of the two waves was silence. Electrons follow the same arithmetic, as Q1 said in Chapter 11. To each way belongs a probability amplitude, which is a complex number.

Write $\Psi_1(\theta)$ for the wave that reaches the angle $\theta$ when only slit 1 is open, and $\Psi_2(\theta)$ for the wave of slit 2. Born's rule says that the count is proportional to the square of the absolute value of the wave. In our units
$$ P_1 = |\Psi_1|^2 , \qquad P_2 = |\Psi_2|^2 . $$ {#eq:wfn-single}

With both slits open, both waves reach the screen. The Schrödinger equation is linear: if two waves solve it, their sum solves it too. So the wave behind the open pair is $\Psi_1 + \Psi_2$, and the count is
$$ P_{12} = |\Psi_1 + \Psi_2|^2 . $$ {#eq:wfn-both}

The order matters. We add first and square afterwards. The next steps show what this order changes.

::: derivation der:wfn-cross-term (The term that the sum of the counts lacks)
The square of the absolute value is the number times its complex conjugate:
$$ |\Psi_1 + \Psi_2|^2 = (\Psi_1 + \Psi_2)(\Psi_1^* + \Psi_2^*) = |\Psi_1|^2 + |\Psi_2|^2 + \Psi_1^*\Psi_2 + \Psi_1\Psi_2^* . $$
The last two terms are complex conjugates of each other. Their imaginary parts cancel, and their real parts add. To see the size of the sum, write each wave with its absolute value and its phase:
$$ \Psi_1 = |\Psi_1|\,e^{i\alpha_1} , \qquad \Psi_2 = |\Psi_2|\,e^{i\alpha_2} . $$
Then $\Psi_1^*\Psi_2 = |\Psi_1||\Psi_2|\,e^{i(\alpha_2 - \alpha_1)}$. Its real part is $|\Psi_1||\Psi_2|\cos(\alpha_2 - \alpha_1)$, and twice this real part is the sum. With $\delta = \alpha_2 - \alpha_1$,
$$ P_{12} = P_1 + P_2 + 2\sqrt{P_1 P_2}\,\cos\delta . $$ {#eq:wfn-cross-term}
:::

The third term is the one that the sand lacks. It is positive where the two waves arrive in step, and negative where they arrive out of step. Where it is negative, a second way takes electrons away. That answers the question of the chapter in one line of algebra. The rest of the section shows where it happens.

## Amplitudes as arrows

A complex number is an arrow in a plane. Its length is the absolute value, and its angle is the phase. To add two complex numbers, put the tail of the second arrow at the tip of the first. The sum is the arrow from start to end. @fig:wfn-arrows does this at the three places of the table.

::: figure fig:wfn-arrows {fig=q2-01-arrows width=1 interactive=wfn-arrows}
The amplitudes of the two slits as arrows of equal length, and their sum (thick). (a) At the centre the arrows point the same way, and the sum has twice the length of one. (b) At half the way to the dark place they stand at a right angle. (c) At the dark place they are opposite, and the sum has no length. The count is the square of the length of the sum.
:::

At the centre the sum of the arrows is twice as long as one arrow, so the count is four times as large. At the dark place each arrow is as long as before. Both waves are there, and either slit would send electrons to this place if it were open by itself. But the arrows point in opposite directions, and their sum is zero.

What turns the arrows? The two ways have different lengths. For a screen far away, the way from one slit is longer than the other by $d\sin\theta$, where $d$ is the distance between the centres of the slits (@eq:itf-far-delta). The angles here are below a thousandth of a radian, so $\sin\theta = \theta$ to seven digits. Each wavelength $\lambda$ of extra length turns the arrow once round. The phase between the two arrows is therefore
$$ \delta = \frac{2\pi d\,\theta}{\lambda} . $$ {#eq:wfn-delta}

The slits are equally wide, so the arrows have equal lengths, and $P_2 = P_1$. Then @eq:wfn-cross-term gives $P_{12} = 2P_1(1 + \cos\delta)$. With $1 + \cos\delta = 2\cos^2(\delta/2)$ this becomes
$$ P_{12} = 4P_1\cos^2\frac{\pi d\,\theta}{\lambda} . $$ {#eq:wfn-two-slit}

This is the formula of M2 for two loudspeakers, @eq:itf-two-intensity. The curve $P_1$ is the pattern of one slit of width $a$ (@eq:itf-gap-intensity), a broad hump that ends at the angle $\lambda/a$. What is new is the meaning. There $I$ was the loudness of a wave in air. Here $P_{12}$ counts whole electrons.

::: example ex:wfn-bach (The stripes of the experiment)
The electrons have the kinetic energy $E = \qty{600}{eV}$, and $d = \qty{272}{nm}$. The mass is $m_\mathrm{e} = \const{m_e}$. Find the angle between two bright stripes, and the first dark place.

The momentum of an electron is
$$ p = \sqrt{2m_\mathrm{e}E} = \qty{1.323e-23}{kg m/s} . $$
De Broglie's relation gives the wavelength
$$ \lambda = \frac{h}{p} = \qty{50.07}{pm} , $$
less than the size of an atom. By @eq:wfn-two-slit there is a bright stripe each time $d\theta/\lambda$ is a whole number. So the angle between two bright stripes is
$$ \frac{\lambda}{d} = \qty{1.841e-4}{rad} . $$
This is $\qty{0.184}{mrad}$. On a screen $\qty{1}{m}$ away the stripes would lie $\qty{0.18}{mm}$ apart. The first dark place is at half this angle, $\qty{0.092}{mrad}$.
:::

## No electron is lost

Four times as many electrons at the centre, from only two slits: where do they come from? Go along one whole stripe, from one dark place to the next. In @eq:wfn-cross-term the cosine runs once through all its values, and its mean is zero. So averaged over a stripe, the third term gives nothing, and the mean count is $P_1 + P_2$. Two open slits let through twice as many electrons as one. The third term does not make electrons or destroy them. It moves them from the dark places to the bright ones.

## The phase that counts

Turn both arrows of @fig:wfn-arrows by the same angle $\beta$. The picture turns as a whole, and the sum keeps its length. In symbols, $|e^{i\beta}\Psi_1 + e^{i\beta}\Psi_2|^2 = |\Psi_1 + \Psi_2|^2$, because $|e^{i\beta}| = 1$. No count on the screen changes. A phase common to all the ways has no effect, and no experiment can find it.

Now turn only the second arrow, by an angle $\varphi$. The two arrows meet at a new angle, and the sum changes. The angle between two amplitudes that add at one place is their **relative phase**. In @eq:wfn-delta we get $\delta + \varphi$ in place of $\delta$, and the pattern becomes
$$ P_{12} = 4P_1\cos^2\left(\frac{\pi d\,\theta}{\lambda} + \frac{\varphi}{2}\right) . $$ {#eq:wfn-shifted}

The bright stripes move sideways by the fraction $\varphi/(2\pi)$ of the distance between two stripes, @fig:wfn-phase-shift. The hump $P_1$ stays where it is. For $\varphi = \pi$ the bright and the dark places change roles, and the centre becomes dark.

::: figure fig:wfn-phase-shift {fig=q2-01-phase-shift width=0.8}
The pattern of two slits when the wave of slit 2 gets an extra phase $\varphi$. From top to bottom $\varphi = 0$, $\pi/2$ and $\pi$. The stripes move under the dashed curve $4P_1$, which stays where it is. The dotted line marks the centre of the screen.
:::

How could one way get an extra phase? An electric potential does it. An electron that passes a region of positive potential moves faster there, and its wavelength is shorter. Its arrow then turns by a few more degrees on the way. You compute the size in @exr:wfn-phase-voltage. Thirty millivolts along one thousandth of a millimetre are enough to turn the bright places dark.

With one slit open you would never notice the extra phase, since $|e^{i\varphi}\Psi_2|^2 = |\Psi_2|^2$. A phase shows itself only where two ways meet. There is one more condition. The amplitudes add only when nothing in the apparatus keeps a record of the way that the electron took. If something does, the third term is gone, and the counts add as for sand. Q1 shows such a case in Chapter 11.

::: check chk:wfn-two-slits
1. At some place $P_1 = P_2 = 1$ and the relative phase is $60^\circ$. Find $P_{12}$, and compare it with $P_1 + P_2$.
2. A friend says: "At the dark places the electrons from slit 1 hit the electrons from slit 2, and both are lost." The beam is turned down until one electron a second arrives. Which fact speaks against the friend, and where do the electrons go?
3. Both waves get the same extra phase of $90^\circ$. What happens to the stripes? What happens if only the wave of slit 1 gets it?
:::
