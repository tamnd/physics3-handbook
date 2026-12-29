---
title: Pulses and clocks
---

Lie down in a scanner in a hospital, and you hear knocking and humming. What you do not hear is the push itself. Many times each second a coil around you sends out a short radio wave at $\qty{63.9}{MHz}$. It tips the protons in the water of your body by an angle that somebody has chosen. This section is about choosing angles.

## The angle of a push

At resonance the turning frame is simple. The strong field is gone, and the arrow turns around the weak field with the angular frequency $\Omega$. If the push lasts for the time $t$, it turns the arrow by the angle
$$ \theta = \Omega\,t , \qquad P_2 = \sin^2\frac{\theta}{2} . $$ {#eq:tdp-angle}
A push with a chosen length is a *pulse*, and it is named after its angle, @fig:tdp-pulses.

::: figure fig:tdp-pulses {fig=q2-13-pulses width=1 interactive=tdp-pulses}
Three pulses at resonance, in the turning frame. The arrow starts at the upper pole and turns around the weak field. (a) A half pulse, $\theta = 90°$. Both states are equally probable. (b) A pulse that turns the state over, $\theta = 180°$. (c) A pulse of $360°$. The arrow is back.
:::

*A pulse of $180°$* turns the state over. Its time is $\pi/\Omega$.

*A pulse of $90°$* leaves the arrow on the equator. Each of the two states has the probability $\frac12$. Suppose that all nuclei started in state 1. Then this is not a mixture of nuclei that are up and nuclei that are down. Each nucleus points sideways, in the same direction as all the others. In ordinary matter only a small surplus of the nuclei starts in this way, and @ex:tdp-scanner counts it.

*A pulse of $360°$* does nothing that you can see in $P_2$. So think back to the second question at the start. The field turned the nucleus over. Twice the field in the same time gives $360°$, and the nucleus is left as it was.

## A magnet that sends

What do the protons do after a pulse of $90°$? The push is off, and the arrow lies on the equator. In the laboratory it runs around the strong field, 63.9 million times each second. Now many protons run together, all in step. They are a small turning magnet, and a turning magnet makes a voltage in a coil. Felix Bloch and Edward Purcell showed this with their groups in 1946 [@bloch1946; @purcell1946]. The signal comes from ordinary matter: paraffin in one laboratory, water in the other.

The scanner adds a trick. It makes the strong field slightly stronger on one side of your body than on the other. Then each place answers with its own frequency, and a computer sorts the frequencies into a picture.

::: example ex:tdp-scanner (A pulse for your head)
A scanner has a field of $\qty{1.5}{T}$. Its pulse has a turning field of $\qty{10}{\micro T}$. (a) What is the frequency? (b) How long is a pulse of $90°$? (c) Before the pulse, how many more protons are in the lower state than in the upper one, out of a million?

*(a)* $\qty{42.58}{MHz/T} \times \qty{1.5}{T} = \qty{63.9}{MHz}$.

*(b)* $\Omega/2\pi = \qty{426}{Hz}$, as in @ex:tdp-proton. A quarter of a period takes $\qty{0.59}{ms}$.

*(c)* The levels differ by $hf = \qty{4.23e-26}{J}$. The heat of the body has $k_\mathrm{B}T = \qty{4.28e-21}{J}$ at $\qty{310}{K}$. By the rule of Boltzmann the difference of the two shares is $hf/(2k_\mathrm{B}T) = 4.9 \times 10^{-6}$. So 5 protons of a million make the signal, and all the others cancel. A strong magnet helps because it makes this number larger.
:::

## Two half pulses and a wait

To find a frequency well, you must push for a long time. But it is hard to keep a push the same over a long way. In 1950 Norman Ramsey found a better plan [@ramsey1950]. Give a short pulse of $90°$. Then wait for a long time $T$ without any push. Then give the second pulse of $90°$.

::: figure fig:tdp-ramsey {fig=q2-13-ramsey width=1}
The plan of Ramsey, in the turning frame. (a) The first pulse brings the arrow to the equator. (b) During the wait it runs along the equator by the angle $\delta T$. (c) The second pulse. If the arrow has not moved, it goes down to the lower pole. If it has moved by $180°$, it goes back up.
:::

@fig:tdp-ramsey shows what happens. During the wait the atom is a hand that runs with $\omega_0$. The source of the push has its own hand, and it runs with $\omega$. The second pulse compares the two hands. If they are still together, the two pulses add up to $180°$. If they are half a turn apart, the second pulse undoes the first one.

::: derivation der:tdp-ramsey (The fringes)
*First pulse.* A turn by $90°$ around $x$ takes state 1 to $b_1 = 1/\sqrt2$, $b_2 = -i/\sqrt2$. We take the pulse to be so short that $\delta$ does not matter during it.

*Wait.* Without a push only the diagonal of the table is left, with $\pm\frac12\hbar\delta$. So $b_1$ gets the factor $e^{-i\delta T/2}$, and $b_2$ gets $e^{+i\delta T/2}$.

*Second pulse.* The same turn gives $b_2^\text{new} = (b_2 - i\,b_1)/\sqrt2$. Put in the two values:
$$ b_2^\text{new} = -\frac{i}{2}\bigl(e^{i\delta T/2} + e^{-i\delta T/2}\bigr) = -i\cos\frac{\delta T}{2} . $$
:::

$$ P_2 = \cos^2\frac{\delta T}{2} . $$ {#eq:tdp-ramsey}

If you turn the knob of the frequency, $P_2$ goes up and down, @fig:tdp-fringes. These are *fringes*, as in the two slits of Chapter 1. There one electron had two ways to a place. Here one atom has two ways to state 2: it can change in the first pulse or in the second. The two ways add as amplitudes. One fringe is
$$ \Delta f = \frac{1}{T} $$ {#eq:tdp-fringe}
wide, from top to top. The pulses may be short and rough. Only the wait must be long and quiet.

::: figure fig:tdp-fringes {fig=q2-13-fringes width=1}
The probability of state 2 after two half pulses, against the detuning, calculated with @eq:tdp-push. (a) The whole pattern. Its width comes from the short pulses. (b) The middle, for a wait of 10 times and of 20 times the length of a pulse.
:::

## A clock made of atoms

Now turn the idea around. Let the source of the push be a clock that may run a little wrong. Let atoms check it. If $P_2$ is at the top of the middle fringe, the source has the frequency of the atoms. If $P_2$ drops, a circuit pushes the source back. This is an **atomic clock**.

Louis Essen and Jack Parry built the first good one in 1955, with a beam of caesium [@essen1955]. The two levels are the two ways to put the spin of the nucleus and the spin of the outer electron together. All caesium atoms in the world have them at the same distance. Since 1967 this is the definition of the second: 9 192 631 770 periods of this push are one second, exactly [@bipm2019].

::: figure fig:tdp-clock {fig=q2-13-clock width=1}
A clock with a fountain of caesium atoms. (a) A cloud of cold atoms is thrown upward. It passes the microwaves on the way up and again on the way down. These are the two half pulses. (b) The fringe in the middle for a wait of half a second.
:::

::: example ex:tdp-clock (A fountain of atoms)
Cold caesium atoms fly up through a box with microwaves. They rise $\qty{0.31}{m}$ above it and fall back through it, @fig:tdp-clock. (a) How long is the wait? (b) How wide is a fringe, compared with the frequency? (c) A clock should be wrong by less than one second in 300 million years. How well must it find the middle of the fringe?

*(a)* Up and down takes $T = 2\sqrt{2h/g} = \qty{0.50}{s}$.

*(b)* The tops are $1/T = \qty{2.0}{Hz}$ apart, and a fringe is $\qty{1.0}{Hz}$ wide at half height. This is $1.1 \times 10^{-10}$ of $\qty{9.19}{GHz}$.

*(c)* 300 million years are $\qty{9.5e15}{s}$. One second of this is a part of $1.1 \times 10^{-16}$. The clock must find the middle to a millionth of the width of the fringe. It takes many atoms and a long mean to do this. A slower atom would help more. But in a fountain a wait of one second needs a height of $\qty{1.2}{m}$.
:::

::: check chk:tdp-pulses
1. A pulse of $90°$ lasts $\qty{8}{\micro s}$. How long is a pulse of $180°$ with the same field? How strong must the field be, compared with the first one, to turn over in $\qty{8}{\micro s}$?
2. Two half pulses follow each other at once, without a wait, at resonance. What is $P_2$? What is it if the wait gives $\delta T = 180°$?
3. A clock uses a wait of $\qty{10}{ms}$ (a beam). How far apart are the fringes?
:::
