---
title: Timbre
---

Ask a friend to play the A above middle C on a flute, and then on a violin, while you stand in the next room. The two notes have the same pitch, $\qty{440}{Hz}$, and they can be equally loud. Still you know at once which is which, and a clarinet or a guitar on the same note is as easy to tell. Pitch and loudness are the same, so something else in the wave must differ. What is it?

## A note is a sum of harmonics

Any sound that repeats with the period $1/f_1$ can be built from pure tones at $f_1$, $2f_1$, $3f_1$ and so on. M2 shows how to find the share of each tone, by the method of Fourier (@sec:stw-fourier-series). A string or a pipe makes such a sum by itself, since it swings in many of its modes at once (@sec:mus-strings). The ear hears the sum as one note at the pitch $f_1$. The strengths of the harmonics give the note its colour, its [timbre]{.idx}.

A list of the strengths, one for each harmonic, is the [spectrum]{.idx} of the note. We give each strength as a level in decibels, against the strongest harmonic of the same note. A harmonic at $-20$ dB has a tenth of the amplitude of the strongest one, by the rule of @eq:mus-decibel. A harmonic at $-40$ dB has a hundredth.

The data set `instrument-notes` holds four real notes, recorded at the University of Iowa [@fritts2026]. A flute, a clarinet, a violin and a guitar each play A4, loud. The program `fetch.py` of the data set takes half a second of each recording. It finds the fundamental and then measures the first twelve harmonics. @fig:mus-spectra shows the four spectra.

::: figure fig:mus-spectra {fig=b1-09-spectra width=1}
The spectra of the note A4 on four instruments, from the data set `instrument-notes` [@fritts2026]. The panels show (a) a flute, (b) a clarinet, (c) a violin and (d) a guitar. Each bar is the level of one harmonic, in decibels against the strongest harmonic of that note. The measured fundamentals are 444.75, 440.50, 442.50 and $\qty{434.50}{Hz}$.
:::

The four notes share their frequencies, at whole multiples of about $\qty{440}{Hz}$. They differ in the heights of the bars.

- The flute has three strong harmonics. Its second is the strongest, with the first at $-5.0$ dB and the third at $-3.5$ dB. From the fourth harmonic up, every one is at least 16 dB down. Few harmonics give a soft, round note.
- The clarinet has a strong fundamental, and its next four harmonics lie between $-9$ and $-19$ dB. @sec:mus-pipes found only odd harmonics for a pipe closed at one end. That rule holds for the low notes of a clarinet. This A4 is a higher note, played with the pipe in a higher mode, and its even harmonics are present.
- The violin is the richest. Its fifth harmonic is only 4.3 dB below the fundamental, and its seventh only 5.1 dB. All of the first seven lie within 15 dB of the fundamental. Many strong harmonics give a bright, edgy note.
- The guitar has its first two harmonics level, the next three near $-11$ dB, and then a gap at the seventh, at $-30.6$ dB.

One recording is one example, not the instrument itself. A different flute, player or room gives other bars. The pattern, though, holds well enough that you can name the instrument from the spectrum.

## Where the string is plucked

A guitarist can change the timbre without changing the note. A pluck over the sound hole gives a warm, soft note. A pluck close to the bridge gives a thin, bright one, at the same pitch. M2 finds the amplitude of each mode of a string pulled aside at one point and let go (@eq:stw-pluck-coefficients). For a pluck to the height $h$ at the fraction $\beta$ of the length, mode $n$ has the amplitude
$$ b_n = \frac{2h}{n^2\pi^2\beta(1 - \beta)}\,\sin(n\pi\beta) . $$ {#eq:mus-pluck}
The law holds for a thin, flexible string pulled into a sharp corner, with a small slope. The factor $1/n^2$ makes the high harmonics weak. The sine is zero for each mode with a node at the pluck point, so a pluck there cannot start that mode.

@fig:mus-pluck compares two plucks. At the middle, $\beta = 1/2$, every even mode has a node at the pluck point and is missing. The odd ones fall fast: the third is at $1/9$ of the fundamental, or $-19.1$ dB. Near the bridge, at $\beta = 1/10$, the second harmonic is at $-6.5$ dB and the third at $-10.7$ dB. More of the sound is in the high harmonics, and the note sounds brighter. In the moving version of the figure you can pluck the string at any point and watch the spectrum change.

::: figure fig:mus-pluck {fig=b1-09-pluck width=1 interactive=mus-string-modes}
A string plucked (a) at the middle and (b) a tenth of the way from the bridge, drawn at the moment of release. Each panel also gives the levels of its first twelve harmonics against the fundamental, from @eq:mus-pluck. A pluck at the middle has no even harmonics. A pluck near the end has strong high ones, and only its tenth harmonic is missing.
:::

The guitar of @fig:mus-spectra plays A4 at the fifth fret, so its string swings over $\qty{487}{mm}$. Its seventh harmonic is weak. A pluck a seventh of the way along, about $\qty{7}{cm}$ from the bridge, would give exactly such a gap. Its other levels do not follow @eq:mus-pluck, though. A finger makes a rounded corner, not a sharp one, and the body of the guitar passes some frequencies better than others. The opening figure of the chapter, @fig:mus-opening, uses a pluck at a fifth, which has no fifth harmonic.

## The start and the end of a note

A spectrum describes the steady part of a note, but a note also starts and stops. Tap the record button on a phone and pluck a guitar string. The sound jumps up within a few thousandths of a second and then dies away. A flute or a violin starts more slowly. The breath or the bow needs some hundredths of a second to build up the swing. Then it holds the note for as long as the player goes on. The start of a note is its [attack]{.idx}, and the ear uses it, along with the spectrum, to tell instruments apart.

@fig:mus-decay follows the first three harmonics of the guitar note after the pluck. In the first 0.3 s the fundamental falls by 13 dB. Then it falls steadily, by about 14 dB each second from 0.5 s to 2.5 s, then faster, and is 60 dB down after 3.1 s. The second and the third harmonics die faster and reach the noise of the recording, at $-60$ dB, within 1.3 s. So the note grows darker as it fades.

::: figure fig:mus-decay {fig=b1-09-decay width=0.85}
The levels of the first three harmonics of the guitar note A4 against the time after the pluck, from the data set `instrument-notes` [@fritts2026]. Each level is measured over a window of 0.05 s and is given in decibels against the largest level of the fundamental. The levels at $-60$ dB are at the noise of the recording.
:::

Why do the high harmonics fade first? A string loses a little energy in each cycle: to the air, to the bridge, and to friction inside the metal as it bends. A high harmonic makes more cycles each second than the fundamental, and it bends the string into shorter curves. So it loses its energy sooner.

## A spectrum on a phone

A phone can draw a spectrum. The free app phyphox has a tool called Audio Spectrum, which records a short stretch of sound and shows the strength at each frequency. Hold the phone near a guitar and pluck an open string. A row of peaks appears, at whole multiples of the fundamental. The phone has a small microphone and the room adds echoes, so the heights of the peaks are rough. Their frequencies are sharp.

Your own voice works too. Sing "ooo" on a steady note, then "eee" on the same note. The peaks stay at the same frequencies, because the pitch has not changed. Their heights change. The shape of your mouth makes some harmonics louder than others, and you hear the change as another vowel.

::: check chk:mus-timbre
1. Use @eq:mus-pluck. Which harmonics are missing when a string is plucked a third of the way along?
2. For a pluck at the middle, find the level of the fifth harmonic in decibels against the fundamental.
3. A phone shows peaks at $\qty{196}{Hz}$, $\qty{392}{Hz}$, $\qty{588}{Hz}$ and $\qty{784}{Hz}$. What is the pitch of the note, and how would a guitar and a violin on this note differ on the screen?
:::
