---
title: Summary
---

*Sound.*

- Sound is a longitudinal wave of pressure. Each layer of air moves to and fro about its place, and the pattern of high and low pressure travels.
- In dry air the speed of sound grows as $\sqrt{T}$, $v = \qty{331.45}{m/s}\,\sqrt{T/\qty{273.15}{K}}$ (@eq:mus-sound-speed): $\qty{343.36}{m/s}$ at $\qty{20}{°C}$, and $\qty{0.59}{m/s}$ more for each degree.
- A wave moves one wavelength in each period, so $v = f\lambda$ (@eq:mus-wave-speed). The source sets $f$, and the air sets $v$.
- The ear hears the frequency as the pitch, from about $\qty{20}{Hz}$ to $\qty{20}{kHz}$. An octave is a factor of 2 in frequency.
- Loudness is the amplitude. The sound level is $L_p = 20\log_{10}(p/p_0)\ \mathrm{dB}$ with $p_0 = \qty{20}{µPa}$ (@eq:mus-decibel); twice the amplitude adds 6 dB.

*Strings.*

- A wave on a string runs at $v = \sqrt{F_\mathrm{T}/\mu}$ (@eq:mus-string-speed), $\qty{428}{m/s}$ on the high E string of a guitar.
- A string fixed at both ends holds a whole number of half wavelengths, so $f_n = (n/2L)\sqrt{F_\mathrm{T}/\mu}$ (@eq:mus-string-modes). The modes are the harmonics $n f_1$.
- Twice the tension raises the pitch by the factor $\sqrt{2} = 1.41$; half the length doubles it; a heavier string sounds lower.
- The six strings of a guitar carry about $\qty{70}{N}$ each. So the low ones are heavier, up to sixteen times the mass per length of the high E. The three low strings are wound.
- A stiff string has modes above $n f_1$, $f_n = n f_1\sqrt{1 + Bn^2}$ (@eq:mus-stiff), and $B$ grows as $d^4$.

*Pipes and bottles.*

- In a pipe the air swings along the pipe. A closed end has no motion of the air, and an open end has no change of pressure.
- A pipe open at both ends has $f_n = nv/(2L)$ with all the harmonics (@eq:mus-open-pipe). A pipe closed at one end has $f_n = nv/(4L)$ with only the odd ones (@eq:mus-closed-pipe), an octave lower.
- Each open end adds about $0.6r$ to the length (@eq:mus-end-correction). For a flute of $\qty{0.60}{m}$ this lowers the note by 1.9 percent.
- A flute acts as an open pipe and a clarinet as a closed one. Both go sharp in warm air, by 1.7 percent from $\qty{20}{°C}$ to $\qty{30}{°C}$.
- A bottle is a Helmholtz resonator. A plug of air in the neck swings on the spring of the air in the body, with $f = (v/2\pi)\sqrt{A/(V L_\mathrm{eff})}$ (@eq:mus-helmholtz). Water in the bottle raises its note.

*Timbre.*

- A note that repeats is a sum of harmonics at $f_1$, $2f_1$, $3f_1$ and on. Their strengths, the spectrum, give the note its timbre.
- On the same A4, the recorded flute has three strong harmonics, while the violin has seven within 15 dB of its fundamental (@fig:mus-spectra).
- A string plucked at the fraction $\beta$ of its length has the amplitudes $b_n \propto \sin(n\pi\beta)/n^2$ (@eq:mus-pluck). A pluck at the middle has no even harmonics; a pluck near the bridge sounds brighter.
- A note also has an attack and a decay. The recorded guitar note falls by about 14 dB each second, and its high harmonics die first.

*Scales.*

- Two notes sound smooth together when their harmonics coincide: the octave $2$, the fifth $3/2$ and the fourth $4/3$.
- Two tones of nearly the same frequency beat at $f_\mathrm{b} = \lvert f_2 - f_1\rvert$ (@eq:mus-beats). Guitarists tune by making the beats stop.
- Twelve pure fifths overshoot seven octaves by 1.36 percent, since $(3/2)^{12} = 129.75$ and $2^7 = 128$.
- Equal temperament splits the octave into twelve steps of $2^{1/12} = 1.059463$. With A4 at $\qty{440}{Hz}$, the note $k$ steps above it has $f = \qty{440}{Hz} \times 2^{k/12}$ (@eq:mus-equal). Its fifth is 0.11 percent narrow.
- The lab finds the mass per length of a string from the slope of $f_1$ against $\sqrt{F_\mathrm{T}}$.

## Quantities

| Quantity | Symbol | Formula | Unit |
| --- | --- | --- | --- |
| speed of sound in dry air | $v$ | $\qty{331.45}{m/s}\,\sqrt{T/\qty{273.15}{K}}$ | $\mathrm{m/s}$ |
| frequency | $f$ | $1/T_\mathrm{p}$ | $\mathrm{Hz}$ |
| wavelength | $\lambda$ | $v/f$ | $\mathrm{m}$ |
| sound level | $L_p$ | $20\log_{10}(p/p_0)$ | $\mathrm{dB}$ |
| speed of a wave on a string | $v$ | $\sqrt{F_\mathrm{T}/\mu}$ | $\mathrm{m/s}$ |
| frequency of mode $n$ of a string | $f_n$ | $(n/2L)\sqrt{F_\mathrm{T}/\mu}$ | $\mathrm{Hz}$ |
| stiffness number of a string | $B$ | $\pi^3 E d^4/(64\,F_\mathrm{T} L^2)$ | $1$ |
| frequency of mode $n$ of an open pipe | $f_n$ | $nv/(2L)$ | $\mathrm{Hz}$ |
| frequency of mode $n$ of a closed pipe | $f_n$ | $nv/(4L)$, $n$ odd | $\mathrm{Hz}$ |
| sounding length of a pipe | $L_\mathrm{eff}$ | $L + 0.6r$ for each open end | $\mathrm{m}$ |
| frequency of a Helmholtz resonator | $f$ | $(v/2\pi)\sqrt{A/(V L_\mathrm{eff})}$ | $\mathrm{Hz}$ |
| amplitude of mode $n$ of a pluck | $b_n$ | $2h\sin(n\pi\beta)/(n^2\pi^2\beta(1 - \beta))$ | $\mathrm{m}$ |
| beat frequency | $f_\mathrm{b}$ | $\lvert f_2 - f_1\rvert$ | $\mathrm{Hz}$ |
| frequency in equal temperament | $f$ | $\qty{440}{Hz} \times 2^{k/12}$ | $\mathrm{Hz}$ |

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $v$ | the speed of a wave | @sec:mus-sound |
| $T$ | the absolute temperature of the air | @sec:mus-sound |
| $f$ | the frequency | @sec:mus-sound |
| $T_\mathrm{p}$ | the period of a sound | @sec:mus-sound |
| $\lambda$ | the wavelength | @sec:mus-sound |
| $p$ | the pressure amplitude of a sound | @sec:mus-sound |
| $p_0$ | the pressure amplitude of the faintest sound, $\qty{20}{µPa}$ | @sec:mus-sound |
| $L_p$ | the sound level | @sec:mus-sound |
| $F_\mathrm{T}$ | the tension of a string | @sec:mus-strings |
| $\mu$ | the mass per length of a string | @sec:mus-strings |
| $L$ | the swinging length of a string, or the length of a pipe | @sec:mus-strings |
| $n$ | the number of a mode | @sec:mus-strings |
| $f_n$ | the frequency of mode $n$ of a string or a pipe | @sec:mus-strings |
| $f_1$ | the fundamental frequency, the lowest frequency of a string or a pipe | @sec:mus-strings |
| $\lambda_n$ | the wavelength of mode $n$ | @sec:mus-strings |
| $\rho$ | the density of a wire, or of air | @sec:mus-strings |
| $d$ | the width of a wire | @sec:mus-strings |
| $E$ | the Young modulus of a wire | @sec:mus-strings |
| $B$ | the stiffness number of a string | @sec:mus-strings |
| $r$ | the inner radius of a pipe or a neck | @sec:mus-pipes |
| $L_\mathrm{eff}$ | the sounding length of a pipe, or of the plug in a neck | @sec:mus-pipes |
| $A$ | the cross section of a neck | @sec:mus-pipes |
| $L_\mathrm{n}$ | the length of a neck | @sec:mus-pipes |
| $V$ | the volume of the body of a bottle | @sec:mus-pipes |
| $K$ | the bulk modulus of air | @sec:mus-pipes |
| $x$ | how far the plug is pushed in | @sec:mus-pipes |
| $b_n$ | the amplitude of mode $n$ of a plucked string | @sec:mus-timbre |
| $h$ | the height of a pluck | @sec:mus-timbre |
| $\beta$ | the pluck point, as a fraction of the length | @sec:mus-timbre |
| $f_\mathrm{b}$ | the beat frequency | @sec:mus-scales |
| $f_2$ | the frequency of a second tone, which beats with a tone at $f_1$ | @sec:mus-scales |
| $k$ | the number of steps from A4 | @sec:mus-scales |
| $s$ | the slope of $f_1$ against $\sqrt{F_\mathrm{T}}$ | @sec:mus-string-lab |
| $m$ | the mass of the bucket and its water | @sec:mus-string-lab |
