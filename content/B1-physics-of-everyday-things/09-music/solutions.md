---
title: Solutions
---

## Check yourself

::: answer chk:mus-ready
1. The period is $T_\mathrm{p} = \qty{60}{s}/25 = \qty{2.4}{s}$, and the frequency is $f = 1/T_\mathrm{p} = \qty{0.42}{Hz}$.
2. $v = \qty{1000}{m}/\qty{2.9}{s} = \qty{340}{m/s}$, to two significant figures.
3. The cord holds the weight, so $F_\mathrm{T} = mg = \qty{7.0}{kg} \times \const{g} = \qty{68.7}{N}$.
4. At $x = 0$, $\pi$ and $2\pi$.
5. $\log_{10} 1000 = 3$. Each factor of 10 in $x$ adds 1 to $\log_{10} x$.
:::

::: answer chk:mus-sound
1. The data give $v = \qty{343.36}{m/s}$ at $\qty{20}{°C}$, so the distance is $\qty{343.36}{m/s} \times \qty{6.0}{s} = \qty{2.1e3}{m}$, or $\qty{2.1}{km}$. The rule of three seconds for each kilometre gives $\qty{2}{km}$.
2. At $\qty{0}{°C}$, $v = \qty{331.45}{m/s}$, and by @eq:mus-wave-speed $\lambda = v/f = \qty{331.45}{m/s}/\qty{82.4}{Hz} = \qty{4.02}{m}$.
3. The levels differ by 40 dB. By @eq:mus-decibel that is $20\log_{10}(p_1/p_2) = 40$, so $p_1/p_2 = 10^2 = 100$. The street has 100 times the pressure amplitude.
:::

::: answer chk:mus-strings
1. The wave makes a round trip of $2L$ in each period, so $v = 2Lf_1 = 2 \times \qty{0.650}{m} \times \qty{110}{Hz} = \qty{143}{m/s}$.
2. By @eq:mus-fundamental the factor is $\sqrt{70/60} = 1.080$, a rise of 8.0 percent.
3. Halfway along, $\qty{325}{mm}$ from the nut, at the twelfth fret. There the swinging length is half, so the frequency doubles. The tension and the mass per length are the same for both lengths, so they cancel in the ratio. The place is the same at any tension.
:::

::: answer chk:mus-pipes
1. By @eq:mus-closed-pipe the closed pipe has $L = v/(4f_1) = \qty{343}{m/s}/(4 \times \qty{220}{Hz}) = \qty{0.390}{m}$. By @eq:mus-open-pipe the open pipe has $L = v/(2f_1) = \qty{0.780}{m}$. The open pipe is longer, by the factor 2.
2. A test tube is closed at the bottom, so it is a closed pipe with one open end. By @eq:mus-end-correction, $L_\mathrm{eff} = \qty{0.15}{m} + 0.6 \times \qty{0.0080}{m} = \qty{0.1548}{m}$, and $f_1 = \qty{343}{m/s}/(4 \times \qty{0.1548}{m}) = \qty{554}{Hz}$.
3. The frequency goes as $1/\sqrt{V}$. Half the frequency needs four times the volume.
:::

::: answer chk:mus-timbre
1. A pluck at $\beta = 1/3$ gives $\sin(n\pi/3) = 0$ when $n$ is a multiple of 3. The harmonics 3, 6, 9 and 12 are missing.
2. At the middle, $\beta = 1/2$ and $\sin(5\pi/2) = 1$, so $b_5/b_1 = 1/25$. The level is $20\log_{10}(1/25) = -28.0$ dB.
3. The peaks are the harmonics of $\qty{196}{Hz}$, so the pitch is that of $\qty{196}{Hz}$, the note G3. A guitar and a violin give peaks at the same four frequencies. The heights of the peaks differ, as in @fig:mus-spectra.
:::

::: answer chk:mus-scales
1. By @eq:mus-beats the string is $\qty{4}{Hz}$ away from the fork, at $\qty{436}{Hz}$ or $\qty{444}{Hz}$. The beats do not tell which.
2. With $k = 3$, $f = \qty{440}{Hz} \times 2^{3/12} = \qty{523.25}{Hz}$. That is C5.
3. Four steps above A3 give $\qty{220}{Hz} \times 2^{4/12} = \qty{277.18}{Hz}$. The equal third is $\qty{2.18}{Hz}$ above the pure one.
:::

## Problems

::: answer exr:mus-thunder
(a) $\qty{337}{m/s}$. (b) $\qty{1.5}{km}$. (c) The rule gives a distance 1.2 percent short, about $\qty{19}{m}$.
:::

::: solution exr:mus-thunder
(a) At $\qty{10}{°C}$ the absolute temperature is $\qty{283.15}{K}$, so @eq:mus-sound-speed gives
$$ v = \qty{331.45}{m/s} \times \sqrt{\frac{\qty{283.15}{K}}{\qty{273.15}{K}}} = \qty{337.46}{m/s} . $$
The data have $\qty{337.46}{m/s}$ at $\qty{10}{°C}$ too.

(b) The light arrives at once, so the sound took the whole $\qty{4.5}{s}$. The distance is $\qty{337.46}{m/s} \times \qty{4.5}{s} = \qty{1519}{m}$, or $\qty{1.5}{km}$ to the two figures of the time.

(c) The rule uses three seconds for each kilometre, a speed of $\qty{333}{m/s}$. That is 1.2 percent slow, so the rule gives $\qty{1.50}{km}$, about $\qty{19}{m}$ short. Your count of the seconds is far less sure than that, so the rule is good enough.
:::

::: answer exr:mus-sound-data
(a) $\qty{331.45}{m/s}$ and $\qty{349.15}{m/s}$, with the ratio 1.0534. (b) The model gives 1.0535. (c) 0.66 percent. (d) $\qty{432.4}{Hz}$.
:::

::: solution exr:mus-sound-data
(a) The rows at $\qty{0}{°C}$ and $\qty{30}{°C}$ give $\qty{331.45}{m/s}$ and $\qty{349.15}{m/s}$ in the column `c_dry`. Their ratio is $349.15/331.45 = 1.0534$.

(b) The absolute temperatures are $\qty{273.15}{K}$ and $\qty{303.15}{K}$, and $\sqrt{303.15/273.15} = 1.0535$. The two ratios differ by one part in ten thousand, so the speed in dry air goes as $\sqrt{T}$ to that precision, as @eq:mus-sound-speed says.

(c) The column `c_rh100` gives $\qty{351.47}{m/s}$ at $\qty{30}{°C}$. That is $\qty{2.32}{m/s}$ more than dry air, or $2.32/349.15 = 0.66$ percent. Water molecules are lighter than the mean molecule of air, so damp air carries sound a little faster.

(d) The pitch of a flute goes as the speed of sound in it. The data give $\qty{343.36}{m/s}$ at $\qty{20}{°C}$ and $\qty{337.46}{m/s}$ at $\qty{10}{°C}$, so the note falls to
$$ f = \qty{440}{Hz} \times \frac{337.46}{343.36} = \qty{432.4}{Hz} , $$
1.7 percent flat, nearly a third of a fret. In play, the breath of the player warms the air in the flute and makes up part of this.
:::

::: answer exr:mus-hearing
(a) $\qty{17}{m}$, $\qty{0.34}{m}$ and $\qty{1.7}{cm}$. (b) The first two are longer than a head; the third is shorter.
:::

::: solution exr:mus-hearing
(a) By @eq:mus-wave-speed, $\lambda = v/f$:
$$ \frac{\qty{343.36}{m/s}}{\qty{20}{Hz}} = \qty{17}{m} , \qquad \frac{\qty{343.36}{m/s}}{\qty{1.0e3}{Hz}} = \qty{0.34}{m} , \qquad \frac{\qty{343.36}{m/s}}{\qty{2.0e4}{Hz}} = \qty{0.017}{m} . $$

(b) The waves of $\qty{20}{Hz}$ and $\qty{1.0}{kHz}$ are longer than a head of $\qty{0.18}{m}$, the first about a hundred times longer. The wave of $\qty{20}{kHz}$, at $\qty{1.7}{cm}$, is ten times shorter. A long wave bends round the head, and a short one is blocked by it. So a high sound is fainter in the ear turned away from the source.
:::

::: answer exr:mus-decibel
(a) $\qty{1.0}{Pa}$. (b) 316. (c) $1.97 \times 10^{-4}$.
:::

::: solution exr:mus-decibel
(a) Solve @eq:mus-decibel for $p$: $p = p_0 \times 10^{L_p/20} = \qty{20}{µPa} \times 10^{94/20} = \qty{1.0}{Pa}$. Sound meters are checked with a source of this level.

(b) The levels differ by 50 dB, so $p_1/p_2 = 10^{50/20} = 316$.

(c) At 120 dB, $p = \qty{20}{µPa} \times 10^{6} = \qty{20}{Pa}$, and $\qty{20}{Pa}/\const{atm} = 1.97 \times 10^{-4}$. Even a sound that hurts changes the pressure of the air by two parts in ten thousand.
:::

::: answer exr:mus-bass
(a) $\qty{71.2}{m/s}$. (b) $\qty{1.0e2}{N}$. (c) A mass of $\qty{10}{kg}$; about 1.4 times the tension of a guitar string.
:::

::: solution exr:mus-bass
(a) The wave makes a round trip of $2L$ in each period, so $v = 2Lf_1 = 2 \times \qty{0.864}{m} \times \qty{41.20}{Hz} = \qty{71.2}{m/s}$.

(b) By @eq:mus-string-speed, $F_\mathrm{T} = \mu v^2 = \qty{0.020}{kg/m} \times (\qty{71.2}{m/s})^2 = \qty{101}{N}$, or $\qty{1.0e2}{N}$ to the two figures of the mass.

(c) $m = F_\mathrm{T}/g = \qty{101}{N}/\const{g} = \qty{10}{kg}$. That is $101/70 = 1.4$ times the tension of a guitar string. The bass string sounds an octave below the low E of a guitar. It gets there with more length and more mass, not with a slack string.
:::

::: answer exr:mus-frets
(a) $0.94387^{12} = 0.5000$. (b) $\qty{36.5}{mm}$ and $\qty{325.0}{mm}$. (c) $\qty{34.4}{mm}$ and $\qty{19.3}{mm}$.
:::

::: solution exr:mus-frets
(a) After $j$ frets the length is $L_j = L \times (2^{-1/12})^j = L \times 2^{-j/12}$. For $j = 12$ this is $L \times 2^{-1} = L/2$. With the rounded factor, $0.94387^{12} = 0.5000$.

(b) Fret $j$ lies $L - L_j = L(1 - 2^{-j/12})$ from the nut. For $j = 1$ that is $\qty{650}{mm} \times 0.05613 = \qty{36.5}{mm}$, and for $j = 12$ it is $\qty{650}{mm} \times 0.5 = \qty{325.0}{mm}$.

(c) The second fret lies at $\qty{650}{mm} \times (1 - 2^{-2/12}) = \qty{70.9}{mm}$, so the first gap is $\qty{34.4}{mm}$. The eleventh fret lies at $\qty{305.7}{mm}$, so the gap from it to the twelfth is $\qty{19.3}{mm}$. Each fret takes away the same fraction, 5.6 percent, of the length that is left. The length left gets shorter as you go up the neck. So the gaps shrink by the same factor $0.94387$ from each fret to the next.
:::

::: answer exr:mus-violin
(a) $\qty{0.600}{g/m}$. (b) $\qty{0.82}{mm}$. (c) $\qty{109}{mm}$ from the nut.
:::

::: solution exr:mus-violin
(a) By @eq:mus-fundamental, $\mu = F_\mathrm{T}/(2Lf_1)^2 = \qty{50}{N}/(2 \times \qty{0.328}{m} \times \qty{440}{Hz})^2 = \qty{50}{N}/(\qty{288.6}{m/s})^2 = \qty{6.00e-4}{kg/m}$, or $\qty{0.600}{g/m}$.

(b) A round string of width $d$ has $\mu = \rho\pi d^2/4$, so
$$ d = \sqrt{\frac{4\mu}{\pi\rho}} = \sqrt{\frac{4 \times \qty{6.00e-4}{kg/m}}{\pi \times \qty{1140}{kg/m^3}}} = \qty{8.2e-4}{m} = \qty{0.82}{mm} . $$

(c) The frequency goes as $1/L$, so the swinging length must be $\qty{328}{mm} \times 440/659.3 = \qty{218.9}{mm}$. The finger goes $\qty{328}{mm} - \qty{218.9}{mm} = \qty{109}{mm}$ from the nut. A violin has no frets, so the player must find this place by ear.
:::

::: answer exr:mus-piano
(a) $\qty{6.17e-3}{kg/m}$ and $\qty{649}{N}$. (b) $3.9 \times 10^{-4}$. (c) 1.2 percent, about a fifth of a fret.
:::

::: solution exr:mus-piano
(a) $\mu = \rho\pi d^2/4 = \qty{7850}{kg/m^3} \times \pi \times (\qty{1.0e-3}{m})^2/4 = \qty{6.17e-3}{kg/m}$. By @eq:mus-fundamental,
$$ F_\mathrm{T} = \mu\,(2Lf_1)^2 = \qty{6.17e-3}{kg/m} \times (2 \times \qty{0.62}{m} \times \qty{261.6}{Hz})^2 = \qty{649}{N} , $$
nine times the tension of a guitar string.

(b) By @eq:mus-stiff,
$$ B = \frac{\pi^3 E d^4}{64\,F_\mathrm{T} L^2} = \frac{\pi^3 \times \qty{2.0e11}{Pa} \times (\qty{1.0e-3}{m})^4}{64 \times \qty{649}{N} \times (\qty{0.62}{m})^2} = 3.9 \times 10^{-4} . $$

(c) For $n = 8$, $\sqrt{1 + Bn^2} = \sqrt{1 + 3.9 \times 10^{-4} \times 64} = 1.012$. The eighth mode is 1.2 percent sharp of $8f_1$, a fifth of the step of one fret. A trained ear hears it, and so tuners stretch the octaves of a piano.
:::

::: hint exr:mus-pulse-speed
For the runner, the piece at the top moves on a circle at the speed $v$, as a car does on a curve. Its mass is $\mu\,\Delta s$. The arc turns through the angle $\Delta s/R$. So the string at each end of the piece is tilted by half that angle, and for a small angle $\sin x \approx x$.
:::

::: answer exr:mus-pulse-speed
(a) $\mu\,\Delta s\,v^2/R$. (b) $F_\mathrm{T}\,\Delta s/R$, towards the centre. (c) $v = \sqrt{F_\mathrm{T}/\mu}$.
:::

::: solution exr:mus-pulse-speed
(a) The piece has the mass $\mu\,\Delta s$ and moves on a circle of radius $R$ at the speed $v$. A body on a circle needs a force towards the centre of its mass times $v^2/R$, so the piece needs
$$ F_\mathrm{c} = \frac{\mu\,\Delta s\,v^2}{R} . $$

(b) The arc turns through the angle $\Delta s/R$. At each end the tension pulls along the string, which is tilted by $\Delta s/(2R)$ below the line across the top. The parts of the two pulls along that line cancel. The parts towards the centre add up to
$$ 2F_\mathrm{T}\sin\frac{\Delta s}{2R} \approx \frac{F_\mathrm{T}\,\Delta s}{R} . $$

(c) The pull of the tension is the only force across the string, so it must supply the force of (a):
$$ \frac{\mu\,\Delta s\,v^2}{R} = \frac{F_\mathrm{T}\,\Delta s}{R} , \qquad v = \sqrt{\frac{F_\mathrm{T}}{\mu}} . $$
Both $\Delta s$ and $R$ cancel. A sharp bend and a gentle one move at the same speed. So every part of the hump moves together, and the hump keeps its shape. This is @eq:mus-string-speed. The argument needs a small slope. Then the tension is the same all along, and the piece moves only across the line of the string.
:::

::: answer exr:mus-two-pipes
(a) $\qty{429}{Hz}$, $\qty{858}{Hz}$ and $\qty{1.29}{kHz}$. (b) $\qty{214}{Hz}$, $\qty{643}{Hz}$ and $\qty{1.07}{kHz}$. (c) None.
:::

::: solution exr:mus-two-pipes
(a) By @eq:mus-open-pipe, $f_n = nv/(2L) = n \times \qty{343}{m/s}/\qty{0.80}{m} = n \times \qty{428.75}{Hz}$. So the first three are $\qty{429}{Hz}$, $\qty{858}{Hz}$ and $\qty{1.29}{kHz}$.

(b) By @eq:mus-closed-pipe, $f_n = nv/(4L) = n \times \qty{214.4}{Hz}$ with $n = 1, 3, 5$. So they are $\qty{214}{Hz}$, $\qty{643}{Hz}$ and $\qty{1.07}{kHz}$.

(c) None. The closed pipe has the odd multiples of $\qty{214.4}{Hz}$. The open pipe has the multiples of $\qty{428.75}{Hz}$, which are the even multiples of $\qty{214.4}{Hz}$. Closing one end drops the note by an octave and gives a new set of frequencies.
:::

::: answer exr:mus-resonance-tube
(a) $\lambda = \qty{0.670}{m}$ and $v = \qty{343}{m/s}$. (b) $\qty{8.5}{mm}$, against $0.6r = \qty{9.0}{mm}$. (c) The correction is the same for both lengths and cancels.
:::

::: solution exr:mus-resonance-tube
(a) The air column is a pipe closed by the water and open at the rim. Its first two modes fit a quarter and three quarters of a wavelength between the water and the node of pressure above the rim. That node lies the same distance $e$ above the rim for both, so the two lengths are $\lambda/4 - e$ and $3\lambda/4 - e$. They differ by $\lambda/2$, so
$$ \lambda = 2 \times (\qty{0.494}{m} - \qty{0.159}{m}) = \qty{0.670}{m} , \qquad v = f\lambda = \qty{512}{Hz} \times \qty{0.670}{m} = \qty{343}{m/s} . $$
That is the speed of sound in air at $\qty{20}{°C}$.

(b) A quarter wavelength is $\qty{0.1675}{m}$, so $e = \qty{0.1675}{m} - \qty{0.159}{m} = \qty{0.0085}{m}$, or $\qty{8.5}{mm}$. @eq:mus-end-correction gives $0.6 \times \qty{15}{mm} = \qty{9.0}{mm}$. The two differ by half a millimetre, less than the error of reading each length.

(c) Both lengths carry the same $e$, so the difference $\ell_2 - \ell_1$ is free of it. The method needs neither the radius of the tube nor the rule of @eq:mus-end-correction.
:::

::: answer exr:mus-organ
(a) $\qty{10.5}{m}$. (b) $\qty{5.25}{m}$. (c) No, it lies below $\qty{20}{Hz}$. A listener feels it as a throb and hears its harmonics.
:::

::: solution exr:mus-organ
(a) By @eq:mus-open-pipe with $n = 1$, $L = v/(2f_1) = \qty{343.36}{m/s}/(2 \times \qty{16.35}{Hz}) = \qty{10.5}{m}$, as tall as a house of three floors.

(b) By @eq:mus-closed-pipe with $n = 1$, $L = v/(4f_1) = \qty{5.25}{m}$, half as long.

(c) The young ear hears from about $\qty{20}{Hz}$, so the fundamental lies below the range of hearing. The listener feels it as a slow throb in the floor and the benches. The ear hears the harmonics of the open pipe, at $\qty{32.7}{Hz}$, $\qty{49.1}{Hz}$ and higher, and takes their pitch as the low C.
:::

::: answer exr:mus-bottle-organ
(a) $\qty{136}{Hz}$. (b) $\qty{0.19}{L}$. (c) About $\qty{0.31}{L}$ of water. Too much water makes the note higher than A3.
:::

::: solution exr:mus-bottle-organ
(a) The neck has $A = \pi r^2 = \pi \times (\qty{0.0090}{m})^2 = \qty{2.545e-4}{m^2}$ and $L_\mathrm{eff} = \qty{0.070}{m} + 1.4 \times \qty{0.0090}{m} = \qty{0.0826}{m}$. With $V = \qty{5.0e-4}{m^3}$, @eq:mus-helmholtz gives
$$ f = \frac{\qty{343}{m/s}}{2\pi}\sqrt{\frac{\qty{2.545e-4}{m^2}}{\qty{5.0e-4}{m^3} \times \qty{0.0826}{m}}} = \qty{136}{Hz} . $$

(b) Solve @eq:mus-helmholtz for the volume:
$$ V = \frac{A}{L_\mathrm{eff}}\left(\frac{v}{2\pi f}\right)^2 = \frac{\qty{2.545e-4}{m^2}}{\qty{0.0826}{m}} \times \left(\frac{\qty{343}{m/s}}{2\pi \times \qty{220}{Hz}}\right)^2 = \qty{1.9e-4}{m^3} , $$
or $\qty{0.19}{L}$.

(c) The water must fill $\qty{0.50}{L} - \qty{0.19}{L} = \qty{0.31}{L}$. Too much water leaves less air, so the note goes above A3, and you pour a little out. With the body nearly full, the air no longer acts as one spring under a plug, and the model fails.
:::

::: answer exr:mus-pluck-fifth
(a) The harmonics 5 and 10. (b) $-7.9$ dB and $-14.9$ dB. (c) At $\qty{217}{mm}$ from either end.
:::

::: solution exr:mus-pluck-fifth
(a) The pluck is at $\beta = \qty{130}{mm}/\qty{650}{mm} = 0.2 = 1/5$. In @eq:mus-pluck, $\sin(n\pi/5) = 0$ when $n$ is a multiple of 5. Among the first twelve, the harmonics 5 and 10 are missing.

(b) The factor in front of the sine is the same for every $n$, so it cancels in a ratio. That leaves
$$ \frac{b_n}{b_1} = \frac{\sin(n\pi\beta)}{n^2 \sin(\pi\beta)} . $$
With $\sin 36° = 0.5878$ and $\sin 72° = \sin 108° = 0.9511$, the second harmonic has $0.9511/(4 \times 0.5878) = 0.405$. The third has $0.9511/(9 \times 0.5878) = 0.180$. In decibels these are $20\log_{10} 0.405 = -7.9$ dB and $20\log_{10} 0.180 = -14.9$ dB.

(c) The third harmonic is missing when $\sin(3\pi\beta) = 0$, so $\beta = 1/3$ or $2/3$. Both are a third of the way along from one end: $\qty{650}{mm}/3 = \qty{217}{mm}$ from the bridge or from the nut.
:::

::: answer exr:mus-spectra-data
(a) Flute 4, clarinet 5, violin 7, guitar 7. (b) Ten of the twelve give $\qty{442.50}{Hz}$; the harmonics 2 and 9 give 0.1 percent more. (c) 0.56.
:::

::: solution exr:mus-spectra-data
(a) A level of $-20$ dB or more is within 20 dB of the strongest harmonic, which is at 0 dB.

- The flute has its harmonics 1, 2, 3 and 6 above $-20$ dB. Its fourth is at $-20.3$ dB, outside by 0.3 dB. That makes 4.
- The clarinet has its first five harmonics, from 0 dB to $-18.5$ dB. That makes 5.
- The violin has its first seven, from 0 dB to $-14.8$ dB. That makes 7.
- The guitar has its harmonics 1 to 6 and its eighth, at $-19.7$ dB. That makes 7.

The flute has the fewest strong harmonics, so it sounds the purest of the four.

(b) Ten of the quotients are $\qty{442.50}{Hz}$, the measured fundamental. The harmonics 2 and 9 give $\qty{885.9}{Hz}/2 = \qty{442.95}{Hz}$ and $\qty{3986.5}{Hz}/9 = \qty{442.94}{Hz}$. These stray by $\qty{0.45}{Hz}$, or 0.1 percent. The harmonics of a bowed string are whole multiples of the fundamental, to this precision.

(c) A level of $-5.0$ dB means $20\log_{10}(b_1/b_\mathrm{max}) = -5.0$, so $b_1/b_\mathrm{max} = 10^{-5.0/20} = 0.56$. The first harmonic of the flute has a little more than half the amplitude of its second.
:::

::: answer exr:mus-decay-data
(a) $\qty{13.9}{dB/s}$. (b) $\qty{4.3}{s}$. (c) At $\qty{1.175}{s}$ and $\qty{1.275}{s}$; the fundamental lasts longest, until $\qty{3.075}{s}$.
:::

::: solution exr:mus-decay-data
(a) The table gives $-13.9$ dB at $\qty{0.525}{s}$ and $-41.7$ dB at $\qty{2.525}{s}$. The fall is $\qty{27.8}{dB}$ in $\qty{2.000}{s}$, or $\qty{13.9}{dB/s}$.

(b) At this rate a fall of 60 dB takes $\qty{60}{dB}/(\qty{13.9}{dB/s}) = \qty{4.3}{s}$. The recording reaches its noise sooner, since the note starts only some 46 dB above it at $\qty{0.525}{s}$.

(c) The column `h2_dB` first reads $-60$ at $\qty{1.175}{s}$, and `h3_dB` first reads $-60$ at $\qty{1.275}{s}$. The fundamental first reads $-60$ at $\qty{3.075}{s}$, so it lasts longest. The high harmonics fade first, as @sec:mus-timbre says.
:::

::: answer exr:mus-phone
(a) $\qty{147}{Hz}$. (b) D3. (c) A clarinet, which acts as a pipe closed at one end.
:::

::: solution exr:mus-phone
(a) The peaks are 147, 294, 441 Hz and so on, each $\qty{147}{Hz}$ above the one before. They are the whole multiples of $\qty{147}{Hz}$, so that is the fundamental.

(b) Solve @eq:mus-equal for the steps:
$$ k = 12\log_2\frac{\qty{147}{Hz}}{\qty{440}{Hz}} = -18.98 . $$
The nearest whole number is $k = -19$, which gives $\qty{440}{Hz} \times 2^{-19/12} = \qty{146.83}{Hz}$. That is D3, nineteen steps below A4.

(c) A pipe closed at one end has only the odd harmonics, by @eq:mus-closed-pipe. A clarinet acts as such a pipe, closed at the reed, as @sec:mus-pipes says. Its lowest note is near D3, so it could have played this note. A flute is open at both ends and would give strong even harmonics.
:::

::: answer exr:mus-fork-tuning
(a) $\qty{109.5}{Hz}$ or $\qty{110.5}{Hz}$. (b) $\qty{110.5}{Hz}$. (c) Lower the tension by 0.90 percent.
:::

::: solution exr:mus-fork-tuning
(a) Two beats each second put the fourth harmonic $\qty{2}{Hz}$ from the fork, at $\qty{438}{Hz}$ or $\qty{442}{Hz}$. The fundamental is a quarter of that, $\qty{109.5}{Hz}$ or $\qty{110.5}{Hz}$.

(b) More tension raises the pitch. If the fourth harmonic had been at $\qty{438}{Hz}$, it would move towards the fork, and the beats would slow. They got faster, so the harmonic was at $\qty{442}{Hz}$, and the string at $\qty{110.5}{Hz}$.

(c) By @eq:mus-fundamental the frequency goes as $\sqrt{F_\mathrm{T}}$, so the tension goes as $f^2$. The new tension is $(110.00/110.5)^2 = 0.991$ times the old one. From $\qty{110.5}{Hz}$ she must lower it by 0.90 percent, and a little more to undo her first turn of the peg.
:::

::: answer exr:mus-thirds
(a) $\qty{275.00}{Hz}$ and $\qty{277.18}{Hz}$. (b) No beats pure; $\qty{8.73}{Hz}$ equal. (c) No beats pure; $\qty{0.74}{Hz}$ equal.
:::

::: solution exr:mus-thirds
(a) The pure third is $\qty{220}{Hz} \times 5/4 = \qty{275.00}{Hz}$. By @eq:mus-equal, four steps up give $\qty{220}{Hz} \times 2^{4/12} = \qty{277.18}{Hz}$.

(b) The fifth harmonic of A3 is $5 \times \qty{220}{Hz} = \qty{1100}{Hz}$. In pure tuning the fourth harmonic of C-sharp 4 is $4 \times \qty{275}{Hz} = \qty{1100}{Hz}$ too, and there are no beats. In equal temperament it is $4 \times \qty{277.18}{Hz} = \qty{1108.73}{Hz}$. By @eq:mus-beats they beat at $\qty{8.73}{Hz}$.

(c) The third harmonic of A3 is $\qty{660}{Hz}$. The pure E4 is $\qty{330}{Hz}$, whose second harmonic is also $\qty{660}{Hz}$, with no beats. Seven equal steps give $\qty{220}{Hz} \times 2^{7/12} = \qty{329.63}{Hz}$, with the second harmonic at $\qty{659.26}{Hz}$. They beat at $\qty{0.74}{Hz}$, once in more than a second. That is a slow swell, hard to hear. The equal third beats more than eight times each second, which the ear hears as a roughness.
:::

::: answer exr:mus-comma
(a) An odd number cannot equal an even one. (b) 1.013643, or 0.235 of a step. (c) Narrower by the factor 1.00113, or 0.113 percent.
:::

::: hint exr:mus-comma
For (a), write the stack as $(3/2)^p = 2^q$ and clear the fractions. Then ask whether each side is odd or even.
:::

::: solution exr:mus-comma
(a) Suppose $(3/2)^p = 2^q$. Multiply both sides by $2^p$:
$$ 3^p = 2^{p+q} . $$
The left side is a product of threes, so it is odd. The right side has $p + q \ge 1$, so it is even. No odd number equals an even one, so no such $p$ and $q$ exist.

(b) The factor is $(3/2)^{12}/2^7 = 3^{12}/2^{19} = 531441/524288 = 1.013643$. A step of equal temperament is the factor $2^{1/12}$. The number of steps is the logarithm in that base:
$$ 12\log_2 1.013643 = 0.235 . $$
So twelve pure fifths overshoot seven octaves by a little less than a quarter of a step, as @fig:mus-fifths shows.

(c) Divide a pure fifth by an equal one, then raise the result to the twelfth power:
$$ \left(\frac{3/2}{2^{7/12}}\right)^{12} = \frac{(3/2)^{12}}{2^7} = 1.013643 . $$
So the ratio is the twelfth root of the factor of (b), $1.013643^{1/12} = 1.00113$. Each equal fifth is 0.113 percent narrower than $3/2$. Its value is $1.5/1.00113 = 1.49831$, the same as in @sec:mus-scales, where the difference was rounded to 0.11 percent.
:::

::: answer exr:mus-lab-high-e
(a) $\qty{0.398}{g/m}$. (b) $\qty{2.83}{kg}$, inside the safe load of $\qty{6}{kg}$. (c) $\qty{41.8}{Hz/N^{1/2}}$.
:::

::: solution exr:mus-lab-high-e
(a) As in the lab, $\mu = \rho\pi d^2/4$ with $\rho = \qty{7850}{kg/m^3}$:
$$ \mu = \qty{7850}{kg/m^3} \times \frac{\pi \times (\qty{0.254e-3}{m})^2}{4} = \qty{3.98e-4}{kg/m} , $$
or $\qty{0.398}{g/m}$.

(b) Solve @eq:mus-fundamental for the tension:
$$ F_\mathrm{T} = \mu\,(2Lf_1)^2 = \qty{3.98e-4}{kg/m} \times (2 \times \qty{0.600}{m} \times \qty{220}{Hz})^2 = \qty{27.7}{N} . $$
The bucket and its load must have the mass $m = F_\mathrm{T}/g = \qty{27.7}{N}/\const{g} = \qty{2.83}{kg}$. That is less than half the safe load of $\qty{6}{kg}$.

(c) By @eq:mus-fundamental, $f_1 = \sqrt{F_\mathrm{T}}/(2L\sqrt{\mu})$. The slope is
$$ s = \frac{1}{2L\sqrt{\mu}} = \frac{1}{2 \times \qty{0.600}{m} \times \sqrt{\qty{3.98e-4}{kg/m}}} = \qty{41.8}{Hz/N^{1/2}} . $$
The thin string has 0.346 times the mass per length of the G string from the lab, so its slope is $1/\sqrt{0.346} = 1.70$ times as steep.
:::
