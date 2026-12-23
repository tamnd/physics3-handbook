---
title: Notes
---

## History

::: note {for=history}
**Mersenne and the laws of the string.** In 1636 Marin Mersenne, a friar in Paris, printed the rules of a stretched string [@mersenne1636]. The frequency goes as one over the length and as the square root of the tension. It goes as one over the square root of the weight of each length. He used strings so long and slack that he could count their swings by eye, and from them he found the frequencies of shorter strings. These are the three trends of @eq:mus-fundamental, found by measurement a century before the wave equation.

**Helmholtz and his resonators.** In the 1860s Hermann von Helmholtz asked why two instruments sound different on one note. He made hollow spheres of glass or brass, each with a wide mouth and a small nipple for the ear [@helmholtz1885]. Each sphere was a resonator of the kind in @sec:mus-pipes, tuned to one frequency. Held to the ear, it made one harmonic of a sound loud and left the others faint. With a set of them he could pick a note apart into its harmonics.

**Rayleigh and the open end.** In his *Theory of Sound* of 1877 and 1878, Rayleigh worked out the modes of strings and pipes [@rayleigh1877; @rayleigh1878]. In the second volume he showed that the air outside an open end moves with the air inside. He also set bounds on the correction for an end set in a wall. The value $0.6133r$ for a thin pipe with a free end came only in 1948, from an exact solution by Levine and Schwinger [@levine1948].

**Helmholtz and the colour of a note.** With his resonators Helmholtz split the notes of many instruments into their harmonics [@helmholtz1885]. He found that the timbre of a steady note follows the strengths of its harmonics, as in @sec:mus-timbre. He also explained why the octave and the fifth sound smooth: their harmonics coincide, and the near misses of other pairs beat and sound rough.

**A standard A.** Before the twentieth century the A of orchestras and organs differed from one city to another. The international standard ISO 16 of 1975 fixed A4 at $\qty{440}{Hz}$ [@iso1975], and @eq:mus-equal ties every other note to it.
:::

## Sources and further reading

- **Sound.** Chapter 17 of OpenStax College Physics treats the speed of sound, the sound level and the standing waves in pipes [@urone2022]. OpenStax University Physics, Volume 1, gives the same with more mathematics in its Chapters 16 and 17 [@ling2016].
- **The speed of sound.** Cramer gives the speed of sound in real air as a formula [@cramer1993]. It takes in the temperature, the pressure, the humidity and the carbon dioxide. The data set `speed-of-sound-air` of M2 is computed from it.
- **Instruments.** Fletcher and Rossing is the standard book on the physics of musical instruments [@fletcher1998]. It treats the stiff string, the guitar, pipes with their end corrections, the flute and the clarinet.
- **Helmholtz.** *On the Sensations of Tone* is long but still readable, and free [@helmholtz1885]. Its first part describes the resonators and how Helmholtz used them. Its later parts treat beats and the building of scales.
- **Recorded notes.** The University of Iowa Musical Instrument Samples are free recordings of single notes on many instruments [@fritts2026]. They were made in a room without echoes. The data set `instrument-notes` measures four of them. Download others and compare their spectra.

## Model limits

- **Dry air.** @eq:mus-sound-speed holds for dry air as an ideal gas. Damp air is faster by up to 0.66 percent at $\qty{30}{°C}$, as the data show.
- **A small swing.** @eq:mus-string-modes holds for a small amplitude. A hard pluck stretches the string, so its tension and its pitch are a little higher at first and fall as the swing dies away.
- **The ends of a string.** @eq:mus-stiff is for ends that hold the string but let it turn. A string clamped at its ends has modes a little higher still. The bridge of a guitar also moves, so its end is not fixed in full.
- **A pipe of one width.** @eq:mus-open-pipe and @eq:mus-closed-pipe hold for a pipe of one width. A cone, as in an oboe or a saxophone, has all the harmonics, although the reed closes its narrow end.
- **The end correction.** The value $0.6r$ holds for a thin pipe with a free end at low frequency. An end set in a wide flat plate adds about $0.8r$. At high frequency the correction shrinks.
- **A plucked string.** @eq:mus-pluck is for a thin string pulled into a sharp corner. A finger rounds the corner and a pick sharpens it, and the body of the instrument passes some harmonics better than others. So the model gives the missing harmonics well and the other levels only roughly.
- **One recording.** Each spectrum of @fig:mus-spectra comes from one player, one instrument, one microphone and one room. Another recording of the same note gives other levels, by several decibels.
- **Beats.** @eq:mus-beats holds for two tones of about the same amplitude. If one is much weaker, the swells are shallow and harder to hear.
- **Equal temperament.** The fifths are 0.11 percent narrow and the major thirds 0.79 percent wide. Singers and string players often tune their thirds and fifths pure by ear, and so drift a little from @eq:mus-equal.
- **A small bottle.** @eq:mus-helmholtz needs a bottle much smaller than the wavelength, and its correction of $1.4r$ to the neck is rough. A real bottle with a tapered neck has no clear length $L_\mathrm{n}$. So the model gives the size of its note, not the note to a fret.

## Uses today

- **Tuning apps.** A phone tuner records a note, finds its fundamental frequency and shows how far it lies from the nearest note. A guitarist then turns the peg, which changes the tension as @ex:mus-ten-percent describes.
- **Strings.** String makers list the tension of each string at its note and length, worked out from $\mu$ by @eq:mus-fundamental, as @tbl:mus-strings does.
- **Organs.** An organ has one pipe for each note on each stop. The builders cut each pipe to length. Then they tune it by a sleeve or a flap at the open end, which changes the end correction.
- **Loudspeakers.** Many loudspeaker boxes have a short tube in the front. The air in the tube and the air in the box form a Helmholtz resonator, which adds to the bass near its frequency.
- **Electronic tuners and pianos.** An electronic piano stores the frequencies of @eq:mus-equal, and a tuner app compares a note with them. Piano tuners still listen for beats between the harmonics of two notes.
- **Sound synthesis.** A synthesizer can build a note by adding harmonics with chosen strengths. Change the strengths, and the same pitch sounds like another instrument.
- **A car with one window open.** At speed, it can throb at a low note, near the bottom of hearing or below. The air in the window is the plug, and the air in the car is the spring.

## Talk about it

- A guitar string snaps while you tune it. Was it more likely to be a thin string or a thick one, and why?
- Why does a guitar keep its tuning when the room warms up, while a flute goes sharp?
- Fill a glass with water and tap it with a spoon. Then blow across an empty bottle and fill it in the same way. Why do the two notes move in opposite ways?
- A child's toy xylophone has bars of metal that get shorter for higher notes. A panpipe has pipes that get shorter too. What sets the pitch in each?
- An organ pipe of $\qty{10}{m}$ makes a note below the range of hearing. Why would anyone build it?
- A singer and a guitar play the same note. Which differs, the period or the shape of the wave, and how would a phone show it?
- Why does a guitar have frets at fixed places, while a violin has none?

## Where it goes

A source sets the frequency of a sound, and the air carries it at a speed that grows as $\sqrt{T}$. A string fixed at both ends has the modes $f_n = (n/2L)\sqrt{F_\mathrm{T}/\mu}$, all whole multiples of the fundamental. A tighter string sounds higher, by the square root of the rise of the tension. Air in a pipe has its own modes. A pipe open at both ends has all the harmonics, and a pipe closed at one end has only the odd ones, an octave lower. A bottle holds a plug of air on a spring of air. The mix of harmonics is the timbre of a note, and the place of a pluck, the attack and the decay all change it. Notes sound smooth together when their harmonics coincide, and close harmonics beat. Twelve pure fifths do not make seven octaves, so modern instruments split the octave into twelve equal steps of $2^{1/12}$. M6 takes up the loudness of sound, the ear, and the acoustics of rooms.
