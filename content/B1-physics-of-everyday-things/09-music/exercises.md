---
title: Problems
---

Give each answer with the number of significant figures of the data. Unless a problem gives other values, take the speed of sound in air at $\qty{20}{°C}$ as $v = \qty{343}{m/s}$. Take a guitar string as $\qty{650}{mm}$ long from the nut to the bridge.

## Sound

::: exercise exr:mus-thunder (Thunder on a cool night) {level=1 kind=computation}
On a night at $\qty{10}{°C}$ you see a flash of lightning and hear the thunder $\qty{4.5}{s}$ later. (a) Use @eq:mus-sound-speed to find the speed of sound in the dry air. (b) How far away was the flash? (c) By how much does the rule of three seconds for each kilometre miss the distance?
:::

::: exercise exr:mus-sound-data (The speed of sound from the data) {level=2 kind=data}
Use the extract `speed.csv` of the data set `speed-of-sound-air` [@cramer1993]. (a) Read the speed in dry air at $\qty{0}{°C}$ and at $\qty{30}{°C}$, and find their ratio. (b) Compare the ratio with the square root of the ratio of the absolute temperatures. (c) By what percent is air at a relative humidity of 100 percent faster than dry air at $\qty{30}{°C}$? (d) A flute is tuned to $\qty{440}{Hz}$ in dry air at $\qty{20}{°C}$. What does the same note sound at in dry air at $\qty{10}{°C}$, read from the data?
:::

::: exercise exr:mus-hearing (The size of sound) {level=1 kind=computation}
(a) Find the wavelengths in air at $\qty{20}{°C}$, with $v = \qty{343.36}{m/s}$, of sounds of $\qty{20}{Hz}$, $\qty{1.0}{kHz}$ and $\qty{20}{kHz}$. (b) A head is about $\qty{18}{cm}$ wide. Which of the three waves are longer than a head, and which are shorter?
:::

::: exercise exr:mus-decibel (Loud and soft) {level=1 kind=computation}
Use @eq:mus-decibel. (a) What pressure amplitude does a sound of 94 dB have? (b) A rock concert is at 110 dB and a talk at 60 dB. By what factor do their pressure amplitudes differ? (c) What fraction of $\const{atm}$ is the pressure amplitude of a sound of 120 dB?
:::

## Strings

::: exercise exr:mus-bass (The low string of a bass guitar) {level=1 kind=computation}
The lowest string of a bass guitar is tuned to E1, at $\qty{41.20}{Hz}$. Its swinging length is $\qty{864}{mm}$, and it has a mass of $\qty{20}{g}$ for each metre. (a) Find the speed of a wave on it. (b) Find its tension. (c) What mass would hang from a cord with the same tension, and how does the tension compare with the $\qty{70}{N}$ of a guitar string?
:::

::: exercise exr:mus-frets (Where the frets go) {level=2 kind=computation}
Each fret of a guitar shortens the swinging length by the same fraction. The length after one fret is $2^{-1/12} = 0.94387$ times the length before it (@fig:mus-exr-frets). (a) Show that twelve frets halve the length. (b) How far from the nut are the first fret and the twelfth fret? (c) How far apart are the first and the second fret, and the eleventh and the twelfth? Why do the frets crowd together towards the bridge?
:::

::: figure fig:mus-exr-frets {fig=b1-09-exr-frets width=0.85}
The neck of a guitar from the nut to the bridge, with its first twelve frets drawn to scale. The swinging length is $L$ for the open string and $L_j$ when the string is pressed onto fret $j$. The twelfth fret lies halfway between the nut and the bridge.
:::

::: exercise exr:mus-violin (The A string of a violin) {level=2 kind=computation}
The A string of a violin is tuned to $\qty{440}{Hz}$. Its swinging length is $\qty{328}{mm}$ and its tension is $\qty{50}{N}$. (a) Find its mass per length. (b) Find the width of a plain nylon string of that mass, with the density $\qty{1140}{kg/m^3}$. (c) Where must the player press the string to play E5, at $\qty{659.3}{Hz}$? Give the distance from the nut.
:::

::: exercise exr:mus-piano (A stiff piano string) {level=2 kind=computation}
A string of a piano for middle C, at $\qty{261.6}{Hz}$, is a plain steel wire $\qty{1.0}{mm}$ across and $\qty{0.62}{m}$ long. Steel has the density $\qty{7850}{kg/m^3}$ and the Young modulus $\qty{200}{GPa}$. (a) Find its mass per length and its tension. (b) Use @eq:mus-stiff to find $B$. (c) By what percent is its eighth mode sharp of $8 f_1$? Compare with the step of one fret, 5.9 percent.
:::

::: exercise exr:mus-pulse-speed (The speed of a pulse from a circle) {level=3 kind=derivation}
A hump runs at the speed $v$ along a string with the tension $F_\mathrm{T}$ and the mass per length $\mu$. Run beside it at the same speed, so that the hump stands still and the string slides through it at the speed $v$ (@fig:mus-exr-pulse-frame). Near its top the hump is an arc of a circle of radius $R$. (a) A short piece of the string at the top has the length $\Delta s$. What force towards the centre does it need to follow the arc at the speed $v$? (b) The tension pulls on both ends of the piece, along the string. Find the sum of these pulls when the arc is short. (c) Set the two equal and find $v$. Show that the answer depends neither on $R$ nor on the shape of the hump.
:::

::: figure fig:mus-exr-pulse-frame {fig=b1-09-exr-pulse-frame width=0.7}
The top of a hump on a string, seen by a runner who moves with it. The string slides through the hump at the speed $v$. A short piece of length $\Delta s$ at the top follows an arc of radius $R$. The tension $F_\mathrm{T}$ pulls on each of its ends along the string. The slope of the hump is drawn larger than on a real string.
:::

## Pipes and bottles

::: exercise exr:mus-two-pipes (An open and a closed pipe) {level=1 kind=computation}
A plastic pipe is $\qty{0.40}{m}$ long and thin. Ignore the end corrections. (a) Find its first three frequencies when it is open at both ends. (b) Find its first three frequencies when you close one end with your palm. (c) Which of the frequencies of (b) are also in (a)?
:::

::: exercise exr:mus-resonance-tube (A tube in water) {level=2 kind=computation}
A student holds a ringing tuning fork of $\qty{512}{Hz}$ over a tube of inner radius $\qty{15}{mm}$ that stands in a tall jar of water (@fig:mus-exr-resonance-tube). She lifts the tube and finds the sound loudest when the air above the water is $\qty{15.9}{cm}$ long and again at $\qty{49.4}{cm}$. (a) The water closes the lower end. Explain why the two lengths differ by half a wavelength, and find the wavelength and the speed of sound. (b) The lowest mode has a quarter wavelength from the water to the node of pressure above the rim. Find how far above the rim it lies, and compare with @eq:mus-end-correction. (c) Why does the method of (a) need no end correction?
:::

::: figure fig:mus-exr-resonance-tube {fig=b1-09-exr-resonance-tube width=0.6}
A tuning fork over a tube that stands in a jar of water. The air column from the water to the rim has the length $\ell$, and the tube can be lifted to change it. The node of pressure of the lowest mode lies a distance $e$ above the rim.
:::

::: exercise exr:mus-organ (The lowest organ pipe) {level=2 kind=computation}
The lowest note of a large church organ is C0, at $\qty{16.35}{Hz}$. (a) How long is an open pipe with this note in air at $\qty{20}{°C}$, with $v = \qty{343.36}{m/s}$? Ignore the end corrections. (b) Organ builders save room with stopped pipes, closed at the top. How long is a stopped pipe with the same note? (c) Can a young ear hear this note? What does a listener notice instead?
:::

::: exercise exr:mus-bottle-organ (A bottle tuned to A3) {level=2 kind=computation}
A bottle has a body of $\qty{0.50}{L}$ and a straight neck $\qty{7.0}{cm}$ long with an inner radius of $\qty{9.0}{mm}$. (a) Use @eq:mus-helmholtz with the plug length $L_\mathrm{n} + 1.4r$ to find its note when it is empty. (b) What volume of air in the body gives A3, at $\qty{220}{Hz}$? (c) How much water must you pour in? What happens to the note if you pour in too much?
:::

## Timbre

::: exercise exr:mus-pluck-fifth (A pluck at a fifth) {level=1 kind=computation}
A guitar string of $\qty{650}{mm}$ is plucked $\qty{130}{mm}$ from the bridge. (a) Which of its first twelve harmonics are missing? (b) Use @eq:mus-pluck to find the levels of the second and the third harmonics, in decibels against the fundamental. (c) Where must the string be plucked so that the third harmonic is missing?
:::

::: exercise exr:mus-spectra-data (Four spectra from the data) {level=2 kind=data}
Use the extract `harmonics.csv` of the data set `instrument-notes` [@fritts2026]. (a) For each instrument, count the harmonics among the first twelve that lie within 20 dB of the strongest one. (b) For the violin, divide each value of `f_Hz` by `n`. How far do the results stray from the measured fundamental? (c) The first harmonic of the flute is at $-5.0$ dB. What fraction of the amplitude of the strongest harmonic does it have?
:::

::: exercise exr:mus-decay-data (How fast a guitar note dies) {level=2 kind=data}
Use the extract `guitar-envelope.csv` of the data set `instrument-notes` [@fritts2026], also drawn in @fig:mus-decay. (a) Read the level `h1_dB` of the fundamental at 0.525 s and at 2.525 s, and find the rate of its fall in decibels each second. (b) At this rate, how long does the fundamental take to fall by 60 dB? (c) At what times do the second and the third harmonics first reach the noise, at $-60$ dB? Which harmonic lasts longest?
:::

::: exercise exr:mus-phone (A spectrum on a phone) {level=1 kind=data}
@fig:mus-exr-phone shows the spectrum of a held note on a phone. (a) Read the frequencies of the peaks and find the fundamental. (b) Use @eq:mus-equal to name the note. (c) The even harmonics are far weaker than the odd ones. Which instrument of @sec:mus-pipes could have played it, and why?
:::

::: figure fig:mus-exr-phone {fig=b1-09-exr-phone width=0.85}
The spectrum of a held note as a phone app shows it, with the level in decibels against the strongest peak. The peaks stand at 147, 294, 441, 588, 735, 882, 1029 and $\qty{1176}{Hz}$. The spectrum is simulated, not measured.
:::

## Scales

::: exercise exr:mus-fork-tuning (Tuning with a fork) {level=1 kind=computation}
A guitarist sounds a tuning fork of $\qty{440}{Hz}$ together with the open A string, which should be at $\qty{110}{Hz}$. She hears two beats each second between the fork and the fourth harmonic of the string. (a) What can the fundamental of the string be? (b) She tightens the string a little, and the beats get faster. Which of the answers to (a) was right? (c) By what percent must she change the tension to reach $\qty{110.00}{Hz}$?
:::

::: exercise exr:mus-thirds (Rough thirds and smooth fifths) {level=2 kind=computation}
Take A3 at $\qty{220}{Hz}$. (a) Find C-sharp 4 a pure major third above it, in the ratio $5/4$, and four steps above it in equal temperament. (b) The fifth harmonic of A3 and the fourth harmonic of C-sharp 4 nearly coincide. Find how fast they beat in each tuning. (c) Do the same for the fifth from A3 to E4, seven steps up, with the third harmonic of A3 and the second of E4. Why does a piano sound rougher on a major third than on a fifth?
:::

::: exercise exr:mus-comma (Why fifths never close) {level=3 kind=derivation}
(a) Show that no stack of $p \ge 1$ pure fifths can equal a whole number $q$ of octaves. (b) Twelve pure fifths overshoot seven octaves by the factor $(3/2)^{12}/2^7$. Find this factor, and express it as a fraction of one step of equal temperament, $2^{1/12}$. (c) Equal temperament closes the circle: twelve of its fifths, $2^{7/12}$ each, make exactly seven octaves. Show that each of its fifths is narrower than $3/2$ by the twelfth root of the factor of (b), and compare with the 0.11 percent of @sec:mus-scales.
:::

::: hint
For (a), write the stack as $(3/2)^p = 2^q$ and clear the fractions. Then ask whether each side is odd or even.
:::

## The lab

::: exercise exr:mus-lab-high-e (The lab with a thinner string) {level=2 kind=computation}
A friend repeats @lab:mus-tension-pitch with a plain high E string, $\qty{0.254}{mm}$ across, and the same $L = \qty{600}{mm}$. (a) Find its mass per length. (b) What mass must hang from it for the note A3, at $\qty{220}{Hz}$? Is this inside the safe load of the lab? (c) Find the slope of $f_1$ against $\sqrt{F_\mathrm{T}}$ that the friend should get.
:::
