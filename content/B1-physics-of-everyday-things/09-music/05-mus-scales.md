---
title: Scales
---

At a birthday party a father and a small child sing the same song. His voice is an octave below hers, at half the frequency, and yet they seem to sing the same notes. On a guitar, pluck the open A string and then the same string pressed at the twelfth fret. The two notes blend so well that they are given one letter. Other pairs sound rough, like two neighbouring notes of a piano struck together. Why do some pairs of notes sound smooth together, and why does a guitar have twelve frets to the octave?

## Notes that share harmonics

Each note of a string or a pipe is a set of harmonics, at whole multiples of its fundamental (@sec:mus-timbre). Take A2 at $\qty{110}{Hz}$, with harmonics at 110, 220, 330, 440 Hz and on up. A3, an octave higher, has harmonics at 220, 440, 660 Hz. Each of them is also a harmonic of A2. When the two notes sound together, the higher one adds nothing new, and the ear hears them as one colour.

Now take E3 at $\qty{165}{Hz}$, in the ratio $3/2$ to A2. Its harmonics are 165, 330, 495, 660 Hz. Every second one lands on every third harmonic of A2, at 330, 660 and 990 Hz. Musicians call this pair a [fifth]{.idx}. D3 at $\qty{146.7}{Hz}$, in the ratio $4/3$, is a [fourth]{.idx}. Its harmonics meet those of A2 at every fourth harmonic of A2, at 440 and 880 Hz. @fig:mus-intervals lines up the four notes. The simpler the ratio, the more of the harmonics coincide, and the smoother the pair sounds.

::: figure fig:mus-intervals {fig=b1-09-intervals width=1}
The harmonics of four notes up to $\qty{1000}{Hz}$, each as a row of ticks. The notes are A2 at $\qty{110}{Hz}$ and the notes in the ratios $4/3$, $3/2$ and $2$ above it, D3, E3 and A3. A dot marks each harmonic that coincides with a harmonic of A2. The octave shares all its harmonics with A2, the fifth every second one and the fourth every third one.
:::

## Beats

What happens when two harmonics almost coincide? Strike two tuning forks of $\qty{440}{Hz}$ and $\qty{443}{Hz}$ together. You hear one tone that swells and fades three times each second. At one moment the two waves are in step and add. One sixth of a second later the faster one has gained half a cycle, and the two cancel. A sixth of a second after that they are in step again. These swells are [beats]{.idx}, and M2 finds their rate (@eq:cpl-beat-period):
$$ f_\mathrm{b} = \lvert f_2 - f_1 \rvert . $$ {#eq:mus-beats}
The rule holds for two tones of about the same amplitude, close enough in frequency that the ear hears one tone. @fig:mus-beats shows the two waves and their sum. In the moving version a slider sets the difference of the two frequencies.

::: figure fig:mus-beats {fig=b1-09-beats width=0.85 interactive=mus-beats}
Two pure tones of $\qty{440}{Hz}$ and $\qty{443}{Hz}$ over one second, and their sum. Each wave is drawn as its envelope, a band between its highest and lowest pressure. The sum swells and fades three times, at the rate $f_\mathrm{b} = \qty{3}{Hz}$.
:::

Slow beats, a few each second, sound like a throb. Faster ones, some tens each second, blur into a rough, sour sound. So two notes sound rough together when their harmonics nearly coincide but miss by some tens of hertz.

Guitarists tune by beats. Press the low E string at the fifth fret, which should give A2, and pluck it together with the open A string. If the two are $\qty{2}{Hz}$ apart, you hear two beats each second. Turn the peg of the E string a little. If the beats slow down, keep turning until they stop. If they speed up, turn the other way.

## Twelve fifths do not make seven octaves

An old way to build a scale uses fifths only. Start at A and go up a fifth, a factor $3/2$, to E. Go up another fifth to B, and so on. Whenever a note leaves the octave above the start, halve its frequency to bring it back. After twelve fifths you have passed every note of the twelve on a piano, and you are back near A, seven octaves up.

Near, but not on it. Twelve fifths give the factor $(3/2)^{12} = 129.75$, and seven octaves give $2^7 = 128$. The last note comes out 1.36 percent sharp of the A it should match. That is about a quarter of the step from one fret to the next. @fig:mus-fifths shows the circle of fifths that fails to close. No number of fifths can ever close it. A stack of $p$ fifths equal to $q$ octaves would need $3^p = 2^{p+q}$, an odd number equal to an even one.

::: figure fig:mus-fifths {fig=b1-09-fifths width=0.7}
The circle of fifths built from the ratio $3/2$. Each step goes up a fifth, and the angle around the circle shows where the note falls within its octave. After twelve steps the circle misses its start, A, by 1.36 percent of the frequency, here drawn to scale as a gap of $\qty{7.0}{°}$.
:::

A scale tuned by pure fifths sounds fine for songs that start on some notes and sour for others, where the leftover gap lands. Builders of organs and harpsichords spent centuries sharing the gap out in different ways.

## Equal temperament

Modern instruments split the octave into twelve equal steps. Each step, from one fret to the next or from one note of a piano to the next, multiplies the frequency by the same factor. Twelve steps must make an octave, so the factor is the twelfth root of 2,
$$ 2^{1/12} = 1.059463 . $$
The international standard ISO 16 fixes A4 at $\qty{440}{Hz}$ [@iso1975]. The note $k$ steps above A4, or below it for a negative $k$, then has the frequency
$$ f = \qty{440}{Hz} \times 2^{k/12} . $$ {#eq:mus-equal}
This is [equal temperament]{.idx}. Middle C lies nine steps below A4, at $\qty{261.63}{Hz}$.

The price is that no interval except the octave is pure. A fifth is seven steps, $2^{7/12} = 1.49831$, which is 0.11 percent below $3/2$. A fourth is five steps, $2^{5/12} = 1.33484$, and 0.11 percent above $4/3$. A major third is four steps, $2^{4/12} = 1.25992$, and 0.79 percent above the ratio $5/4$. The gain is that a scale sounds the same whatever note it starts on, so a song can be moved up or down without retuning.

::: example ex:mus-seven-frets (Seven frets up)
Press the A string of a guitar, tuned to $\qty{110}{Hz}$, at the seventh fret. Find the note, and compare it with the pure fifth $3/2 \times \qty{110}{Hz} = \qty{165}{Hz}$. How fast do the third harmonic of A2 and the second harmonic of the new note beat? How far from the nut is the seventh fret on a guitar of $\qty{650}{mm}$?

*Estimate.* Seven frets make a fifth in equal temperament, about $3/2$, so the note is near $\qty{165}{Hz}$. Both harmonics lie near $\qty{330}{Hz}$, so the beats are slow. Each fret shortens the string by about 6 percent, so seven frets take off about a third of it, some $\qty{210}{mm}$.

*Solution.* By @eq:mus-equal, seven steps up from $\qty{110}{Hz}$ give
$$ f = \qty{110}{Hz} \times 2^{7/12} = \qty{164.81}{Hz} , $$
the note E3. It is $\qty{0.19}{Hz}$ below the pure fifth. The third harmonic of A2 is at $\qty{330.00}{Hz}$, and the second harmonic of E3 is at $\qty{329.63}{Hz}$. By @eq:mus-beats they beat at $\qty{0.37}{Hz}$, once in 2.7 s. The frequency goes as one over the swinging length, so the length from the fret to the bridge is $\qty{650}{mm} \times 2^{-7/12} = \qty{433.8}{mm}$. The distance from the nut to the fret is then
$$ \qty{650}{mm} \times (1 - 2^{-7/12}) = \qty{216.2}{mm} . $$

*Check.* The fret lies a third of the way along, and $\qty{433.8}{mm}/\qty{650}{mm} = 0.667$ is two thirds. That is the length that a pure fifth would need, to 0.11 percent. A beat once in about three seconds is a slow waver that few listeners notice, so a fifth on a guitar sounds pure.
:::

@exr:mus-frets places the first twelve frets in the same way. The twelfth fret halves the length, as a fret for the octave must.

::: check chk:mus-scales
1. A tuning fork of $\qty{440}{Hz}$ and a guitar string give four beats each second. What can the frequency of the string be?
2. Use @eq:mus-equal to find the frequency of the note three steps above A4.
3. The pure major third above A3, at $\qty{220}{Hz}$, has $\qty{275}{Hz}$. Find the major third of equal temperament, four steps above A3, and how far apart the two are in hertz.
:::
