---
title: Oscillators
---

An amplifier that rings has failed. An oscillator is a loop built to fail on purpose, at one frequency and with a controlled size. It needs no input: a little noise is enough to start it, and the loop does the rest. This section states the condition for a loop to oscillate. It builds two oscillators from an op-amp, resistors and capacitors, and then explains the howl of the opening.

## The condition for oscillation

Take away the input of @fig:fbk-block and follow a sine of frequency $f_0$ once round the loop. Every block multiplies it by its gain, and every connection by its sign. If the product is exactly 1, the sine comes back the same as it left, and it keeps itself going for ever.

::: definition def:fbk-barkhausen (Barkhausen criterion)
The **Barkhausen criterion**: a loop with no input keeps a sine of frequency $f_0$ going if the gain once round it is 1 at $f_0$. The gain includes the sign of every connection. Its size must be 1, and its phase a whole number of turns.
:::

In the loops of the last section, the node took the signal away, and the condition was $L = -1$. An oscillator usually feeds the signal straight back, with no minus sign, and the condition is $L = 1$. The two say the same thing.

The phase picks the frequency. In most loops it is a whole number of turns at only one frequency, or at a few. The size decides whether anything happens. If it is less than 1 there, a sine dies away. If it is more, the sine grows on every trip. A real oscillator is set a little above 1, so that it starts from noise by itself. Then something must stop the growth. Otherwise the output grows until the op-amp hits its supply, and the clipped wave is no longer a sine.

## The Wien bridge oscillator

::: figure fig:fbk-wien {fig=e2-06-wien width=1}
(a) A Wien bridge oscillator. The op-amp amplifies by $K = 1 + R_\mathrm{f}/R_\mathrm{g} = 3$. The Wien network feeds the fraction $\beta_\mathrm{f}$ of the output back to the non-inverting input. It is a resistor and a capacitor in series, then a resistor and a capacitor side by side. All four parts are $R = \qty{10}{kΩ}$ and $C = \qty{10}{nF}$. (b) The size and the phase of $\beta_\mathrm{f}$ against the frequency in units of $f_0 = 1/(2\pi RC) = \qty{1.59}{kHz}$. The size peaks at $1/3$ at $f_0$, and the phase is zero there and nowhere else.
:::

@fig:fbk-wien (a) shows the oscillator that William Hewlett built for his thesis in 1939 [@hewlett1939]. It is a non-inverting amplifier of gain $K$ whose input comes from its own output through a network of two resistors and two capacitors.

::: derivation der:fbk-wien (The fraction fed back by a Wien network) {lean="none: physics3-lean does not state the Wien network yet; it is asked for, with its frequency and its fraction of one third"}
The series part has the impedance $Z_\mathrm{s} = R + 1/(\mathrm{i}\omega C)$, and the parallel part $Z_\mathrm{p} = R/(1 + \mathrm{i}\omega RC)$. The network is a divider, so
$$ \beta_\mathrm{f} = \frac{Z_\mathrm{p}}{Z_\mathrm{s} + Z_\mathrm{p}} = \frac{1}{1 + Z_\mathrm{s}/Z_\mathrm{p}} . $$
With $x = \omega RC$, the ratio is $Z_\mathrm{s}/Z_\mathrm{p} = (1 + 1/(\mathrm{i}x))(1 + \mathrm{i}x) = 2 + \mathrm{i}(x - 1/x)$. So
$$ \beta_\mathrm{f} = \frac{1}{3 + \mathrm{i}(x - 1/x)} , \qquad f_0 = \frac{1}{2\pi RC} , \qquad \beta_\mathrm{f}(f_0) = \frac{1}{3} . $$ {#eq:fbk-wien}
The phase is zero only where $x = 1$.
:::

::: definition def:fbk-wien (Wien bridge oscillator)
A **Wien bridge oscillator** is a non-inverting amplifier of gain $K = 3$ whose input is fed from its output through a Wien network. By the Barkhausen criterion it oscillates at $f_0 = 1/(2\pi RC)$, where the network gives back one third of the output with no phase.
:::

With $R = \qty{10}{kΩ}$ and $C = \qty{10}{nF}$, $f_0 = \qty{1.59}{kHz}$. The gain of 3 needs $R_\mathrm{f} = 2R_\mathrm{g}$, for example $\qty{20}{kΩ}$ and $\qty{10}{kΩ}$. At other frequencies the phase is not zero: at $f_0/2$ it is $+26.6^\circ$, at $2f_0$ it is $-26.6^\circ$. A sine at such a frequency comes back shifted, so it cannot keep itself going. Only $f_0$ survives.

::: figure fig:fbk-growth {fig=e2-06-growth width=1}
The start of the oscillator of @fig:fbk-wien on $\qty{5.0}{V}$ with $K = 3.2$, from an output of $\qty{1}{\mu V}$. A model of the circuit gives it, with an op-amp that stops at its supplies. (a) The size of the output on a log scale. It grows by the factor $\mathrm{e}$ each millisecond and reaches $\qty{1}{V}$ after $\qty{13.6}{ms}$; then the supplies stop it near $\qty{2.5}{V}$. (b) The output from $\qty{12}{ms}$ to $\qty{16}{ms}$: a growing sine that ends with flat tops.
:::

The gain must be exactly 3, but a real gain is never exact. With $K$ a little above 3, the sine grows as $\mathrm{e}^{\sigma t}$ with $\sigma = (K - 3)/(2RC)$. This is the damping of the second-order circuits of Chapter 2 with its sign turned round. With $K = 3.2$, $\sigma = \qty{1000}{s^{-1}}$, and @fig:fbk-growth shows the start. From $\qty{1}{\mu V}$ of noise the output reaches $\qty{1}{V}$ in $\ln(10^6)/\sigma = \qty{14}{ms}$. Then it hits the supplies and the tops of the wave are cut off. With $K = 2.9$ the sine dies away instead.

Hewlett's answer was a small lamp in place of $R_\mathrm{g}$. The current of the oscillator warms the filament, and its resistance rises with the temperature. A larger output makes the lamp hotter, $R_\mathrm{g}$ larger and the gain smaller. The loop settles where the gain is exactly 3, with a pure sine far from the supplies. This is a second, slow loop of negative feedback that holds the size of the first. The first product of the Hewlett-Packard company, the HP 200A, was this oscillator. Today the lamp is often replaced by two diodes across part of $R_\mathrm{f}$, which lower the gain as the output grows.

## The phase-shift oscillator

::: figure fig:fbk-phase-shift {fig=e2-06-phase-shift width=0.9}
A phase-shift oscillator. Three sections of a capacitor $C = \qty{10}{nF}$ in series and a resistor $R = \qty{10}{kΩ}$ to the reference turn the phase of the output by $180^\circ$ at $\qty{650}{Hz}$. The third resistor runs into the inverting input, where the voltage stays at the reference, and the op-amp with $R_\mathrm{f} = 29R = \qty{290}{kΩ}$ inverts and amplifies by 29.
:::

An inverting amplifier turns a sine upside down, a phase of $180^\circ$. A network that turns it another $180^\circ$ closes a loop with a whole turn. One section of a capacitor in series and a resistor across gives at most $90^\circ$, and only where its output is nearly zero. How many sections does the loop need, then? Three reach $180^\circ$ at a frequency where they still pass a usable fraction.

::: example ex:fbk-phase-shift (A phase-shift oscillator)
*Problem.* The ladder of @fig:fbk-phase-shift has three sections of $C = \qty{10}{nF}$ and $R = \qty{10}{kΩ}$. With $x = 1/(\omega RC)$, the voltage on the third resistor over the voltage at the output of the op-amp is
$$ \beta_\mathrm{f} = \frac{1}{1 - 5x^2 - \mathrm{i}(6x - x^3)} . $$
Find the frequency of the oscillator and the resistor $R_\mathrm{f}$ that it needs.

*Solution.* The phase is $180^\circ$ where $\beta_\mathrm{f}$ is a negative real number, so the imaginary part must vanish: $6x = x^3$, or $x^2 = 6$. Then $\beta_\mathrm{f} = 1/(1 - 30) = -1/29$. The frequency is
$$ f_0 = \frac{1}{2\pi\sqrt{6}\,RC} = \frac{1}{2\pi \times 2.449 \times \qty{10}{kΩ} \times \qty{10}{nF}} = \qty{650}{Hz} . $$
The third resistor feeds the inverting input, which stays at the reference, so the amplifier gives $-R_\mathrm{f}/R$. The loop gain is $(-R_\mathrm{f}/R)(-1/29) = 1$ for $R_\mathrm{f} = 29R = \qty{290}{kΩ}$.

*Check.* Three sections lose a factor 29, much more than the factor 3 of the Wien network. That is the price of turning the phase with nothing but resistors and capacitors. @exr:fbk-ladder derives the ladder.
:::

## The howl

The howl of the opening is an oscillator that nobody built. Its loop runs from the microphone through the amplifier to the speaker, and back through the air. Its gain has three parts. The first is the gain of the chain at the peak of its band. Call it $K$ with the microphone at $\qty{1}{m}$. The sound pressure falls as $1/d$ with the distance $d$, so the loop has $K/d$ at a distance $d$. The second part is the band of the chain. Microphone, amplifier and speaker pass a band like that of @eq:sig-bandpass, here with its peak at $f_\mathrm{s} = \qty{2.5}{kHz}$ and $Q = 1.5$. The third part is the delay of the sound, $\tau = d/c$, which turns the phase by $2\pi f\tau$:
$$ L(f) = \frac{K}{d}\,\frac{1}{1 + \mathrm{i}Q\,(f/f_\mathrm{s} - f_\mathrm{s}/f)}\,\mathrm{e}^{-2\pi\mathrm{i}f\tau} , \qquad \tau = \frac{d}{c} . $$ {#eq:fbk-howl}
The numbers of this section take $K = 1.05$, a loud setting, and $c = \qty{343}{m/s}$. The model has only the direct sound; in a real hall the walls send it back along more paths, with more delays and so more pitches.

::: figure fig:fbk-howl {fig=e2-06-howl width=1 interactive=fbk-howl}
The size of the loop gain of @eq:fbk-howl on the curve of the band (dashed). The dots mark the pitches where its phase is a whole number of turns. (a) The microphone at $\qty{1.0}{m}$: the delay is $\qty{2.9}{ms}$, and the pitches lie about $\qty{320}{Hz}$ apart. Two of them pass the line $\lvert L\rvert = 1$; the one at $\qty{2407}{Hz}$, with 1.043, wins. (b) At $\qty{0.50}{m}$ the band is twice as high and the pitches twice as far apart; $\qty{2717}{Hz}$ wins with 2.04. In the moving figure you move the microphone and turn the gain.
:::

The phase picks the allowed pitches. Without the band, the phase of $L$ is a whole number of turns where $f\tau$ is a whole number. For $d = \qty{1.0}{m}$ these are the multiples of $1/\tau = \qty{343}{Hz}$. The band adds its own phase, which pulls the pitches a little towards its peak. They come out about $\qty{320}{Hz}$ apart: 1760, 2085, 2407, 2730 and $\qty{3057}{Hz}$ near the peak. Why does the howl choose one of these and not $\qty{1}{kHz}$? The size decides. At $\qty{1}{kHz}$ the band passes less than a third of its peak, and $\lvert L\rvert$ is far below 1. At $\qty{2407}{Hz}$, $\lvert L\rvert = 1.043$, the largest of all. The pitch $\qty{2730}{Hz}$ also has more than 1, but it grows more slowly, and the faster pitch fills the amplifier first.

A factor of 1.043 a trip does not sound like much. Each trip takes $\qty{2.9}{ms}$, though, so in one second there are 343 of them. A whisper of noise grows ten thousand times in $\ln(10^4)/\ln 1.043 = 217$ trips, or $\qty{0.63}{s}$. That is the howl that swells in half a second after somebody turns the volume up.

::: example ex:fbk-howl-pitch (The microphone moves closer)
*Problem.* The microphone of @fig:fbk-predict moves from $\qty{1.0}{m}$ to $\qty{0.50}{m}$, with the same gain. What is the new pitch, and how fast does it grow?

*Solution.* The delay halves to $\qty{1.46}{ms}$, so the allowed pitches are about twice as far apart: 1484, 2110, 2717 and $\qty{3351}{Hz}$. The loop gain doubles, to $2K$ at the peak. The pitch $\qty{2717}{Hz}$ lies nearest the peak of the band and wins, with $\lvert L\rvert = 2.04$. It grows ten thousand times in about $\ln(10^4)/\ln 2.04 = 13$ trips, or about $\qty{20}{ms}$: the howl starts at once. That is an estimate. The band needs time to follow a sound that grows so fast, and it slows the growth by about a tenth.

*Check.* The pitch did not double. The delay sets only the spacing of the allowed pitches, and the band decides which of them wins. So a howl always sits near the peak of the band. At $\qty{0.40}{m}$ the winner is $\qty{2562}{Hz}$, and at $\qty{0.25}{m}$ it is $\qty{2696}{Hz}$.
:::

The same loop gives the cures. Halve the gain, and $\lvert L\rvert$ at $\qty{1}{m}$ falls to 0.52: the hall is quiet. Move the microphone to $\qty{2}{m}$, and the factor $1/d$ does the same. Point the microphone away from the speaker, which lowers $K$. A notch filter at the winning pitch removes it, though the next pitch may then take over. Turning the sign of the amplifier moves every allowed pitch by half a spacing, to $\qty{2568}{Hz}$ at $\qty{1}{m}$, but it does not stop the howl.

::: check chk:fbk-oscillators
1. A Wien bridge oscillator has $R = \qty{4.7}{kΩ}$ and $C = \qty{22}{nF}$, and $R_\mathrm{g} = \qty{10}{kΩ}$. Find its frequency and the $R_\mathrm{f}$ it needs.
2. The gain of the oscillator of @fig:fbk-wien is set to $K = 2.9$. What happens to a small sine, and how fast?
3. A phase-shift oscillator has $C = \qty{22}{nF}$ and $R = \qty{10}{kΩ}$. Find its frequency and $R_\mathrm{f}$.
4. A microphone stands $\qty{1.5}{m}$ from its speaker. Find the delay of the loop and the spacing of the allowed pitches, before the band pulls them.
:::
