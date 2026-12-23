---
title: "Lab: the spectrum of a square wave"
---

Set a tone generator to a square wave, and the phone buzzes. A second phone next to it can show you what the buzz is made of. By @eq:fsr-square-series you expect only the odd harmonics, with the amplitudes $A_n/A_1 = 1/n$. The first spectrum that you record will not show $1/n$. In this lab you find out why, and you take the cause out with a second set of readings. @fig:fsr-lab-setup shows the set-up.

::: figure fig:fsr-lab-setup {fig=f3-14-lab-setup width=0.8}
The set-up from above. Two phones lie flat on a folded towel, with their bottom edges \qty{10}{cm} apart. Phone A plays a square wave of \qty{200}{Hz} from the speaker in its bottom edge. Phone B shows the audio spectrum that its microphone records.
:::

::: lab lab:fsr-square-wave (The harmonics of a square wave) {kind=home kit=phone}
*Goal.* Measure the amplitudes of the harmonics 1, 3, 5 and 7 of a square wave from a phone, and compare their ratios with $1/n$.

*Kit.* Two phones with phyphox [@staacks2018], version 1.2.1 or later, whose tone generator can play a sine, a square wave or a sawtooth. If you have only one phone, a laptop can play the tones in place of phone A, with the tone generator of the free program Audacity, and the phone records the spectrum. A folded towel, a ruler, a pencil and a quiet room. A computer for the analysis helps but is not necessary.

*Steps.*

1. Lay the towel on a table. Put the two phones on it, end to end, with their bottom edges \qty{10}{cm} apart. Mark the place of phone B with pencil lines on a sheet of paper under it.
2. On phone A, open the tone generator. Set a square wave of \qty{200}{Hz}, and set the volume of the phone to about half.
3. On phone B, open the audio spectrum. If it lets you choose the number of samples, take 4096; at 48000 samples per second the points of the spectrum are then \qty{11.7}{Hz} apart. Start the tone, start the measurement, stop it after \qty{2}{s}, and save the data.
4. Lift phone B and put it back on its marks. Record four more spectra in the same way, five in all.
5. Read the height $P_n$ of the line at 200, 600, 1000 and \qty{1400}{Hz} in each spectrum, from the exported data or from the graph.
6. Now set phone A to a sine, at the same volume, and play \qty{200}{Hz}. Record five spectra, with phone B lifted and put back each time, and read the height $H_1$ of the line. Do the same at 600, 1000 and \qty{1400}{Hz} for $H_3$, $H_5$ and $H_7$.

Keep the volume and the places of the phones the same through all the steps. Do not use a case that covers the speaker or the microphone.

::: safety
A square wave sounds harsh and carries more power than a sine of the same peak. Keep the volume at half or less, keep the phones away from your ears, and stop if the sound is unpleasant. Tell the people near you before you start.
:::
:::

## The analysis

*Simulated readings.* The readings below are simulated readings, not a measurement. We made them with a model of a phone speaker, which passes low frequencies poorly, and of a phone microphone. Each placing of phone B adds a scatter of 4 percent. The program of @fig:fsr-lab-ratios makes the same numbers each time it runs. Use your own numbers.

*The spectrum.* @fig:fsr-lab-spectrum shows one spectrum of the square wave. The lines stand at the odd multiples of \qty{200}{Hz}, as the series predicts. But the highest line is the harmonic 3, and the fundamental is 10.1 dB below it. A square wave has its harmonic 3 at 9.5 dB below the fundamental, by @eq:fsr-decibels. Small lines at the even harmonics, 36 to 41 dB below the harmonic 3, come from the speaker: the square wave has none.

::: figure fig:fsr-lab-spectrum {fig=f3-14-lab-spectrum width=0.8}
Simulated readings of @lab:fsr-square-wave: one spectrum of the square wave of \qty{200}{Hz}, as phone B shows it, in decibels below the highest line. The numbers give the harmonic of each line. The odd harmonics (accent) are the wave; the fundamental is 10.1 dB below the harmonic 3. The even harmonics (grey), near $-40$ dB, come from the speaker.
:::

The five spectra of the square wave give these heights, in the units of the screen:

| Spectrum | $P_1$ | $P_3$ | $P_5$ | $P_7$ |
| --- | --- | --- | --- | --- |
| 1 | 11.7 | 37.4 | 27.3 | 17.4 |
| 2 | 12.0 | 38.4 | 28.0 | 17.9 |
| 3 | 11.4 | 36.7 | 26.7 | 17.1 |
| 4 | 11.9 | 38.1 | 27.7 | 17.7 |
| 5 | 12.4 | 39.9 | 29.1 | 18.6 |

The heights change by a few percent from one placing to the next, but the ratios in each spectrum stay almost fixed. Take $P_n/P_1$ in each spectrum, and then the mean of the five: $P_3/P_1 = 3.207(5)$, $P_5/P_1 = 2.337(3)$ and $P_7/P_1 = 1.493(3)$. The number in brackets is the standard deviation of the five over $\sqrt{5}$. The square wave has $1/3$, $1/5$ and $1/7$, so the readings are about ten times too high.

*The chain.* Between the number in phone A and the number on the screen of phone B are the speaker, the air, the microphone and the program. This chain passes some frequencies better than others. The sines measure it: they all have the same setting, so the height $H_n$ shows how well the chain passes the frequency $nf$. The sines give:

| Spectrum | $H_1$ | $H_3$ | $H_5$ | $H_7$ |
| --- | --- | --- | --- | --- |
| 1 | 9.52 | 85.6 | 103 | 96.8 |
| 2 | 8.94 | 93.0 | 106 | 98.7 |
| 3 | 9.14 | 90.0 | 107 | 95.9 |
| 4 | 8.78 | 90.4 | 107 | 99.4 |
| 5 | 9.41 | 89.7 | 107 | 93.9 |
| mean | 9.16(14) | 89.7(12) | 106.0(8) | 96.9(10) |

The chain passes \qty{200}{Hz} 21.3 dB below \qty{1000}{Hz}, almost twelve times weaker in amplitude (@fig:fsr-lab-ratios a). A small speaker cannot move enough air at low frequencies. The microphone, the room and the place of each line between two points of the spectrum also enter $H_n$. They enter $P_n$ in the same way, so a division takes all of them out at once.

*The amplitudes.* Divide each ratio by the ratio of the chain:
$$ \frac{A_n}{A_1} = \frac{P_n/P_1}{H_n/H_1} . $$ {#eq:fsr-lab-ratio}
This gives $A_3/A_1 = 0.327(7)$, $A_5/A_1 = 0.202(3)$ and $A_7/A_1 = 0.141(3)$. The errors come from the errors of $P_n/P_1$, $H_1$ and $H_n$, added in quadrature. The ratios of the wave, 0.333, 0.200 and 0.143, lie 0.9, 0.6 and 0.7 uncertainties away (@fig:fsr-lab-ratios b).

::: figure fig:fsr-lab-ratios {fig=f3-14-lab-ratios width=1}
Simulated readings of @lab:fsr-square-wave. (a) The chain of speaker and microphone: the mean height of a sine at each frequency, in decibels below that at \qty{1000}{Hz}, with the errors of the means. (b) The ratios $A_n/A_1$ on log-log axes: as read from the spectrum (open circles), and divided by the chain with @eq:fsr-lab-ratio (dots with error bars), against the line $1/n$ of the square wave.
:::

*Check.* If the tone generator gives the square wave and the sine the same peak, as a digital generator does, the fundamental of the square wave is $4/\pi = 1.273$ times the sine, by @eq:fsr-square-series. The readings give $P_1/H_1 = 11.88/9.16 = 1.30(3)$, 0.9 uncertainties from $4/\pi$.

*The result.* After the division by the chain, the harmonics 3, 5 and 7 of the square wave are 0.327(7), 0.202(3) and 0.141(3) of the fundamental, in agreement with $1/n$. The even harmonics are more than 36 dB below the harmonic 3.

*What the lab shows.* A spectrum shows the source times the response of the chain that measures it. Here the chain changes the ratios by a factor of ten, and without the sines you would think that the series is wrong. Your ear is not misled: you hear a tone of \qty{200}{Hz} the whole time, though the line at \qty{200}{Hz} is the weakest of the four. @exr:fsr-lab-predict, @exr:fsr-lab-sawtooth and @exr:fsr-lab-bins take the lab further.
