---
title: "Lab: the spectrum of a voice"
---

This lab turns the tools of the chapter on your own voice. You record five vowels, a whistle and a plucked string with a phone, and a short program computes the spectrum of each recording. From the spectra you read the pitch and the first two formants of each vowel, the width of the line of the whistle for pieces of several lengths, and the missing harmonics of the string. The audio spectrum of [phyphox]{.idx} shows the same spectra live, as a check. The tables and the graphs of this lab show simulated readings, computed from the model voice of @sec:fou-voice, not a measurement.

## Reading a spectrum {#sec:fou-lab-reading}

The program of @sim:fou-fourier reads a recording in the [WAV format]{.idx}, takes a piece of it, and computes the amplitude of the piece with the Hann window at each frequency. Its core is the function below, from `examples/M2/spectrum`, whose test checks a tone at a line and at the edges of the line. It is the sum of @eq:fou-dft with the window of @eq:fou-hann, at any frequency $f$, scaled so that a tone of amplitude $A$ at $f$ gives $A$.

```go file=examples/M2/spectrum/spectrum.go region=at
var s complex128 // the sum of w_n x_n e^{-2 pi i f n dt}
sw := 0.0
for i := range x {
    s += complex(x[i]*w[i], 0) * cmplx.Rect(1, -2*math.Pi*f*float64(i)*dt)
    sw += w[i]
}
return 2 * cmplx.Abs(s) / sw // a tone of amplitude A at f gives A
```

A piece of the length $t_w = \qty{0.25}{s}$ at $\qty{48}{kHz}$ has 12000 samples, and by @eq:fou-bin its bins are $1/t_w = \qty{4}{Hz}$ apart. The program finds each peak and refines its frequency with a parabola through three bins, to a small part of a bin.

*The pitch.* The lines of a vowel sit at $nf_1$. The line 10 is ten times as far from zero as the line 1, so its frequency over 10 gives $f_1$ with a tenth of the error of one reading, as in @ex:fou-pitch.

*The formants.* A formant is a peak of the envelope, and it need not sit on a line. The strongest line of a hump is the line nearest the top of the hump, so it lies within about $f_1/2$ of the formant. For a voice at $\qty{125}{Hz}$ this is about $\qty{60}{Hz}$: 20 percent of an $F_1$ near $\qty{300}{Hz}$, and 3 percent of an $F_2$ near $\qty{2000}{Hz}$.

*The width of a line.* A steady tone gives a Hann peak whose height falls to one half at one bin on each side, as @exr:fou-hann-bins shows on the bins. So the full width of the peak at half its height is two bins,
$$ f_w = \frac{2}{t_w} , $$ {#eq:fou-lab-width}
for any piece of a steady tone. This is the rough rule @eq:fou-rough-rule, with the number 2 for the Hann window and for widths at half the amplitude. A sound whose pitch wanders during the piece gives a wider peak.

*The missing harmonics.* A string of the length $L$ plucked at the distance $d$ from the bridge has harmonics with the amplitudes
$$ a_n \propto \frac{\lvert\sin(n\pi d/L)\rvert}{n} , $$ {#eq:fou-lab-pluck}
as @sec:fou-whistle-guitar found for $d = L/5$. The harmonic $n$ is missing when $nd/L$ is a whole number, because the pluck then sits on a node of that harmonic.

::: lab lab:fou-voice-spectrum (The spectrum of a voice) {kind=home kit=phone}
*Goal.* Part one: record the vowels of the words hod, head, heed, hawed and who'd on one steady note, and read the pitch and the formants $F_1$ and $F_2$ of each from its spectrum. Place the five vowels in the plane of @fig:fou-vowels (b). Part two: read the width of the line of a steady whistle for pieces of five lengths, and test @eq:fou-lab-width. Part three: pluck a string at a quarter of its length, and find the missing harmonics of @eq:fou-lab-pluck.

*Kit.* A phone with the free app phyphox, and a recorder app that saves WAV files at $\qty{48}{kHz}$ or $\qty{44.1}{kHz}$. The free program [Audacity]{.idx} on a computer can turn other files into WAV files and show where each sound starts. A computer with the free Go compiler and the folder `sims` of this handbook, for the program of @sim:fou-fourier. A guitar, or a nylon cord pulled tight over two pencils, as in @lab:stw-string-tube. A stack of books, a tape measure, and a quiet room with soft furniture, which echoes less than a bare one.

*Set-up.* @fig:fou-lab-setup shows the set-up to scale.

1. Put the stack of books on a table, and lay the phone on top with its microphone toward you.
2. Sit so that your mouth is at the height of the phone and \qty{20}{cm} from the microphone. Nearer, the puffs of your breath reach the microphone; further away, the echoes of the room are louder.
3. Switch off fans and other machines that hum.

::: figure fig:fou-lab-setup {fig=m2-09-lab-setup width=1}
The set-up, to scale. (a) The phone on a stack of books, with its microphone \qty{20}{cm} from the mouth. (b) A guitar string of \qty{65}{cm}, plucked at a quarter of its length from the bridge, with the displacement drawn larger than in life. The grey curve is the harmonic 4. Find the node of the harmonic 4 at the pluck point.
:::

*Part one, method.*

1. Open the audio spectrum of phyphox, and sing "ah" on a low note that is easy for you. The lines should be evenly spaced. If they wobble, hold the note steadier.
2. Start the recorder. Say the vowels of hod, head, heed, hawed and who'd on the same note, each held for about \qty{2}{s}, with a short pause between them. Keep the same distance from the phone.
3. Copy the file to the computer, and find the time at the middle of each vowel, in Audacity or from the graph of the recorder.
4. In the folder `sims`, run the program on a piece of \qty{0.25}{s} from the middle of each vowel, as `go run ./M2/fourier -wav vowels.wav -from 3.5 -dur 0.25 -out hod`. It prints the peaks with their levels and writes them to the file `wav_peaks.csv`.

*Part one, analysis.*

1. Number the peaks from the lowest. Check that the line 10 is close to ten times the line 1, and divide its frequency by 10 to get $f_1$.
2. Find the first two humps of the lines. Leave out the fundamental: it is strong in every vowel because the source is strongest there. Write down the number and the frequency of the strongest line of each hump, as $F_1$ and $F_2$.
3. Plot $F_1$ against $F_2$ for the five vowels on a copy of @fig:fou-vowels (b), with an error bar of $f_1/2$ in each direction.
4. Hold each vowel again in front of the audio spectrum of phyphox, and check that the app shows the same humps.

*Part one, simulated readings.* These are simulated readings, not a measurement. They come from the model voice of @sec:fou-voice, with a pitch that wobbles by 0.4 percent, as a held note does. The formants are those of a model reader, 2 to 7 percent above the means for men [@peterson1952].

| Word | Line 10 (Hz) | $f_1$ (Hz) | Line of $F_1$ | $F_1$ (Hz) | Line of $F_2$ | $F_2$ (Hz) |
| --- | --- | --- | --- | --- | --- | --- |
| hod | 1223.6 | 122.4 | 6 | 734 | 9 | 1101 |
| head | 1253.5 | 125.4 | 4 | 501 | 15 | 1881 |
| heed | 1291.7 | 129.2 | 2 | 258 | 18 | 2326 |
| hawed | 1227.8 | 122.8 | 5 | 614 | 7 | 860 |
| who'd | 1276.0 | 127.6 | 2 | 255 | 7 | 893 |

@fig:fou-lab-vowels shows three of the spectra. The pitch is not the same for the five vowels, though the reader tried to hold one note: it ranges from \qty{122.4}{Hz} to \qty{129.2}{Hz}. So half the pitch, the error of a formant, is between \qty{61}{Hz} and \qty{65}{Hz}.

::: figure fig:fou-lab-vowels {fig=m2-09-lab-vowels width=1}
The lines of three vowels in the simulated readings, in decibels below the strongest line. The hollow dot marks the line 10, and the two lines in colour are the readings of $F_1$ and $F_2$, with their frequencies in hertz. Count the lines from zero up to the hollow dot in each spectrum.
:::

@fig:fou-lab-formants places the five readings in the plane of the formants. Each lies within \qty{45}{Hz} of the mean of Peterson and Barney for the same word. For the five words in the order of the table, $F_1$ differs by \qty{4}{Hz}, \qty{-29}{Hz}, \qty{-12}{Hz}, \qty{44}{Hz} and \qty{-45}{Hz}. $F_2$ differs by \qty{11}{Hz}, \qty{41}{Hz}, \qty{36}{Hz}, \qty{20}{Hz} and \qty{23}{Hz}. All ten differences are smaller than half the pitch, so the reader's vowels sit at the places of the vowels of men. The plane tells the five vowels apart. The closest pair, hod and hawed, are \qty{120}{Hz} apart in $F_1$ and \qty{241}{Hz} apart in $F_2$, two and four times the error.

::: figure fig:fou-lab-formants {fig=m2-09-lab-formants width=0.8}
The simulated readings of the five vowels (colour), with error bars of half the pitch, and the means for men of ten vowels (grey) [@peterson1952]. Compare each coloured point with the grey dot of the same word.
:::

The model reader has $F_1 = \qty{760}{Hz}$, \qty{560}{Hz}, \qty{290}{Hz}, \qty{590}{Hz} and \qty{320}{Hz}, and $F_2 = \qty{1150}{Hz}$, \qty{1880}{Hz}, \qty{2350}{Hz}, \qty{880}{Hz} and \qty{920}{Hz}, in the same order. Each reading lies within \qty{65}{Hz} of these, about half the pitch, as the rule predicts. Eight of the ten readings are low. The lines of the source fall as $1/n$, so of two lines at the same distance from a formant the lower one is stronger.

*Part two, method.*

1. Whistle a steady note for \qty{2}{s}, and record it.
2. Run the program on pieces of \qty{0.02}{s}, \qty{0.05}{s}, \qty{0.1}{s}, \qty{0.2}{s} and \qty{0.5}{s} from the same start, with `-step 0.5` so that the spectrum has a point every \qty{0.5}{Hz}.
3. In each file `wav.csv`, find the two frequencies on each side of the peak where the level is 6.0 dB below the peak, half the amplitude. Their difference is $f_w$.

*Part two, analysis.* Plot $f_w$ against $1/t_w$. By @eq:fou-lab-width the points lie on a line through zero with the slope 2.

*Part two, simulated readings.* These are simulated readings, not a measurement, of a model whistle at \qty{1500}{Hz} whose pitch wanders by \qty{3}{Hz} in about a second. Its second harmonic is 34 dB below the line, so a whistle is close to a pure tone.

| $t_w$ (s) | 0.02 | 0.05 | 0.1 | 0.2 | 0.5 |
| --- | --- | --- | --- | --- | --- |
| $f_w$ (Hz) | 100.0 | 40.0 | 20.0 | 10.0 | 4.57 |
| $t_wf_w$ | 2.00 | 2.00 | 2.00 | 2.00 | 2.29 |

For the four shorter pieces the product is 2.00, as @eq:fou-lab-width predicts, and @fig:fou-lab-whistle-string (a) shows them on the line. A piece ten times shorter gives a line ten times wider: this is @sec:fou-bursts with your own whistle. The longest piece gives \qty{4.57}{Hz} in place of \qty{4.00}{Hz}. During half a second the whistle wanders by a few hertz, and the peak shows the wander as well as the length of the piece.

*Part three, method.*

1. Tune the open A string of the guitar to \qty{110}{Hz}, with the audio spectrum of phyphox.
2. Measure the length $L$ of the string from the nut to the bridge, and mark the point at $L/4$ from the bridge with a small piece of tape.
3. Pluck the string at the mark with a pick, and record \qty{2}{s}.
4. Run the program on \qty{0.25}{s} from \qty{0.2}{s} after the pluck, and write down the levels of the lines 1 to 10.

*Part three, simulated readings.* These are simulated readings, not a measurement. They come from @eq:fou-lab-pluck for a string of \qty{65}{cm} plucked at $d = \qty{15.9}{cm}$, $0.245L$, with a colouring by the body of the guitar of up to 2.5 dB. The levels are in decibels below the strongest line.

| $n$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Level (dB) | 0.0 | -6.4 | -10.0 | -31.9 | -17.1 | -16.5 | -16.4 | -34.5 | -19.9 | -20.0 |

@fig:fou-lab-whistle-string (b) shows the levels. The lines 4 and 8 are 15 dB to 22 dB below their neighbours, so they are the missing harmonics, and $d/L = 1/4$. They are not zero, because the pick is \qty{3}{mm} from the node at $L/4 = \qty{16.25}{cm}$. With $d/L = 0.245$, @eq:fou-lab-pluck puts the line 4 at $\lvert\sin(0.98\pi)\rvert/4 = 0.0157$ and the line 1 at $\sin(0.245\pi) = 0.696$, a ratio of $0.0226$, or $-32.9$ dB, within 1.0 dB of the reading. The other lines differ from the ideal levels for $d = L/4$ by up to 4 dB. The body of the guitar radiates some frequencies better than others.

::: figure fig:fou-lab-whistle-string {fig=m2-09-lab-whistle-string width=1}
Simulated readings, not a measurement. (a) The full width at half height of the line of a whistle against one over the length of the piece, with the line $f_w = 2/t_w$ (dashed). (b) The levels of the harmonics 1 to 10 of a string plucked near a quarter of its length (bars), and the ideal levels for a pluck at $L/4$ (hollow dots). Find the point in (a) that leaves the line, and the two short bars in (b).
:::

*Your record.* Make the three tables and the three graphs. If the line 10 is not close to ten times the line 1, you may have missed a weak fundamental, or counted a peak of noise as a line. If the lines of a vowel are smeared at high frequencies, your pitch changed during the piece. Take a shorter piece, or hold the note steadier. If your readings of $F_1$ for heed and who'd look the same, that is expected. They differ by less than half the pitch, and the lines cannot separate them.

::: safety
Keep the speaker volume low to protect your hearing when you play your recordings back, and keep headphones quiet too. Keep the phone dry. Sing and whistle softly, on notes that are easy for you, and stop if your throat gets sore. A guitar string can snap when you tune it, so keep your face away from the string while you turn the peg.
:::
:::
