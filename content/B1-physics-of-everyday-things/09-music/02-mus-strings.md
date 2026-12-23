---
title: Strings
---

Stretch a rubber band between your thumb and finger and pluck it. Stretch it further and pluck again, and the twang is higher. Now hold the band at the same stretch but pinch it in the middle, so that only half of it can swing. The note jumps up again. A guitar uses both tricks. The pegs set how hard each string pulls, and the frets set how much of it can swing. A third trick is in the strings themselves, which are thick at the bottom of the neck and thin at the top. What sets the pitch of a string, and how do these three things change it?

## A wave on a string

Flick one end of a long rope tied to a post, and a hump runs along it. The rope does not travel; the shape does. A guitar string carries such a wave too, far faster. @fig:mus-pulse shows why the speed depends on the tension and on the mass.

::: figure fig:mus-pulse {fig=b1-09-pulse width=0.85}
A hump moving to the right along a string with the tension $F_\mathrm{T}$. A short piece of the string at the front of the hump is pulled by the tension at each of its ends. The two pulls point along the string, and their sum points across it and moves the piece sideways. The steepness of the hump is drawn larger than on a real string.
:::

Each small piece of the string is pulled by the tension at both of its ends. Where the string is straight, the two pulls cancel. Where the string bends, they do not, and the sum pulls the piece towards the straight line. A larger tension gives a larger pull, so each piece is set in motion sooner, and the hump runs faster. A heavier string has more mass in each piece to move, so the hump runs slower. M2 finds the speed from the wave equation (@eq:weq-speed):
$$ v = \sqrt{\frac{F_\mathrm{T}}{\mu}} , $$ {#eq:mus-string-speed}
where $\mu$ is the mass of each metre of the string. The law holds for a thin, flexible string with a small slope everywhere. The units agree: $\mathrm{N}/(\mathrm{kg/m})$ is $\mathrm{m^2/s^2}$.

The high E string of a guitar is a plain steel wire $\qty{0.254}{mm}$ across. Steel has the density $\qty{7850}{kg/m^3}$, so one metre of the wire has the mass
$$ \mu = \rho\,\frac{\pi d^2}{4} = \qty{7850}{kg/m^3} \times \frac{\pi \times (\qty{0.254e-3}{m})^2}{4} = \qty{3.98e-4}{kg/m} , $$
less than half a gram. Pulled with $\qty{73}{N}$, as @ex:mus-high-e finds, it carries a wave at $\qty{428}{m/s}$, faster than sound in air.

## Fixed ends and modes

A guitar string is held at the nut and at the bridge, and these two points cannot move. A wave that reaches an end comes back upside down. The waves going each way add up to a [[standing-wave|standing wave]], a shape that swings in place without moving along. Only some shapes fit: the string must be at rest at both ends, so its length must hold a whole number of half wavelengths. @fig:mus-modes shows the first four.

::: figure fig:mus-modes {fig=b1-09-modes width=0.85}
The first four modes of a string of length $L$ fixed at both ends. Each mode is drawn at its two extremes. Mode $n$ has $n$ half wavelengths along the string, $n - 1$ points in between that stay at rest, and the frequency $n f_1$.
:::

Mode $n$ has the wavelength $\lambda_n = 2L/n$. Its frequency is the speed over the wavelength, $f_n = v/\lambda_n$, and with @eq:mus-string-speed this gives
$$ f_n = \frac{n}{2L}\sqrt{\frac{F_\mathrm{T}}{\mu}}, \qquad n = 1, 2, 3, \dots $$ {#eq:mus-string-modes}
This is the law of the string, as M2 derives it (@eq:stw-string-frequencies). It holds for a thin, flexible string of one mass per length, fixed at both ends and swinging with a small amplitude. The frequencies are whole multiples of the lowest one, the fundamental $f_1$. These multiples are the [[harmonic|harmonics]] of the string, and the [[fundamental-frequency|fundamental frequency]] is the pitch we hear.

A plucked string swings in many of its modes at once. @fig:mus-harmonics shows the frequencies of the first modes of the A string of a guitar. They lie on a straight line through zero. The ear hears the mix as one note at the pitch of $f_1$, coloured by the others. Later in this chapter the mix becomes the timbre of the note.

::: figure fig:mus-harmonics {fig=b1-09-harmonics width=0.7}
The frequencies $f_n$ of the first eight modes of the A string of a guitar, tuned to $f_1 = \qty{110}{Hz}$, from @eq:mus-string-modes. The points lie on a straight line through zero with the slope $\qty{110}{Hz}$.
:::

## Tension, length and mass

@eq:mus-string-modes has three things a player can change. Its fundamental is
$$ f_1 = \frac{1}{2L}\sqrt{\frac{F_\mathrm{T}}{\mu}} . $$ {#eq:mus-fundamental}
The tension sits under a square root, so a tighter string sounds higher, but by less than the rise of the tension. Twice the tension gives $\sqrt{2} = 1.41$ times the frequency, not twice. This answers the first Predict question of the chapter. A shorter string sounds higher in proportion: half the length gives twice the frequency. A heavier string sounds lower, again with a square root.

::: example ex:mus-high-e (The tension of the high E string)
The high E string of a guitar is tuned to $\qty{329.6}{Hz}$. Its swinging length, from the nut to the bridge, is $\qty{650}{mm}$, and its mass per length is $\qty{3.98e-4}{kg/m}$. Find its tension.

*Estimate.* The wave makes a round trip of $2L = \qty{1.3}{m}$ in each period, so its speed is about $1.3 \times 330$, some $\qty{430}{m/s}$. The tension is $\mu v^2$, about $4 \times 10^{-4} \times 1.8 \times 10^{5}$, some $\qty{70}{N}$.

*Solution.* Solve @eq:mus-fundamental for the tension:
$$ F_\mathrm{T} = \mu\,(2Lf_1)^2 = \qty{3.98e-4}{kg/m} \times (2 \times \qty{0.650}{m} \times \qty{329.6}{Hz})^2 = \qty{73.0}{N} . $$

*Check.* That is the weight of a mass of $\qty{7.4}{kg}$, a heavy bag of shopping, hung on a wire a quarter of a millimetre across. A guitar has six such strings, so its neck carries some $\qty{400}{N}$.
:::

::: example ex:mus-ten-percent (A turn of the peg)
A guitarist turns the peg of a string so that its tension rises by 10 percent. By how much does the pitch rise? On a guitar, one fret raises a note by 5.9 percent. Compare.

*Estimate.* The frequency goes as the square root of the tension. So a small rise of the tension gives about half that rise in the frequency, some 5 percent.

*Solution.* With the same length and the same string, @eq:mus-fundamental gives
$$ \frac{f_1'}{f_1} = \sqrt{\frac{F_\mathrm{T}'}{F_\mathrm{T}}} = \sqrt{1.10} = 1.049 . $$
The pitch rises by 4.9 percent, a little less than one fret.

*Check.* For a small change, half the percentage is a good guide: 10 percent of the tension gives 5 percent of the pitch. A tuner that shows the pitch to a tenth of a percent needs the tension to two tenths of a percent.
:::

Frets change the length. Press the string onto a fret, and only the part from the fret to the bridge swings. The twelfth fret sits halfway along, so it gives twice the frequency, the octave. The frets get closer together towards the bridge. Each one shortens the swinging length by the same fraction, 5.6 percent, and that raises the pitch by 5.9 percent.

## The six strings of a guitar

A guitar in standard tuning has six strings of one length, $\qty{650}{mm}$, tuned to E2, A2, D3, G3, B3 and E4, from $\qty{82.41}{Hz}$ to $\qty{329.63}{Hz}$. The top note is four times the bottom one. If all six strings had the same mass per length, the top one would need sixteen times the tension of the bottom one. That would bend the neck unevenly and break the thin end. So makers give the strings roughly equal tensions, and make the low ones heavier.

@tbl:mus-strings asks what each string must weigh for a tension of $\qty{70}{N}$. By @eq:mus-fundamental the mass per length is $\mu = F_\mathrm{T}/(2Lf_1)^2$. For the top three strings the table also gives the width of a plain steel wire of that mass.

| String | $f_1$ (Hz) | $v$ (m/s) | $\mu$ (g/m) | plain steel width (mm) |
| --- | --- | --- | --- | --- |
| E4 | 329.63 | 428.5 | 0.381 | 0.249 |
| B3 | 246.94 | 321.0 | 0.679 | 0.332 |
| G3 | 196.00 | 254.8 | 1.078 | 0.418 |
| D3 | 146.83 | 190.9 | 1.921 | wound |
| A2 | 110.00 | 143.0 | 3.423 | wound |
| E2 | 82.41 | 107.1 | 6.099 | wound |
: The six strings of a guitar of $\qty{650}{mm}$, each with the tension $\qty{70}{N}$, from @eq:mus-fundamental. The speed is $2Lf_1$. The last column is the width of a plain steel wire of density $\qty{7850}{kg/m^3}$ with that mass per length. {#tbl:mus-strings}

The widths of the top three come out close to the strings that shops sell: 0.254, 0.330 and $\qty{0.432}{mm}$ in a light set. @fig:mus-guitar-strings shows the masses. The low E string must weigh sixteen times as much as the high E. A plain steel wire would need to be nearly $\qty{1}{mm}$ across, and the next part shows why such a wire sounds wrong. So the three low strings are wound. A thin steel core carries the tension, and a spiral of wire wrapped round it adds mass without much stiffness.

::: figure fig:mus-guitar-strings {fig=b1-09-guitar-strings width=0.85}
The mass per length of the six strings of a guitar of $\qty{650}{mm}$, each at a tension of $\qty{70}{N}$, from @tbl:mus-strings, on a log axis. Most strings are 1.78 times as heavy as the next one up; from B3 to G3 the factor is 1.59. The three plain strings and the three wound strings are marked.
:::

## Real strings are stiff

A steel wire resists bending, a little. The law of @eq:mus-string-modes ignores this, and for a thin string it does no harm. For a thick one it does. The stiffness adds its own push back towards the straight line, and it pushes harder on the short bends of the high modes. So each mode sounds a little higher than $n f_1$, and the higher the mode, the more it is sharp. For a round wire with ends that hold it but do not clamp its slope, the modes are [@fletcher1998]
$$ f_n = n f_1\sqrt{1 + Bn^2}, \qquad B = \frac{\pi^3 E d^4}{64\,F_\mathrm{T} L^2} , $$ {#eq:mus-stiff}
where $E$ is the Young modulus of the wire, $d$ its width and $f_1$ the frequency of @eq:mus-fundamental. The rule holds when $Bn^2$ is small.

Take $E = \qty{200}{GPa}$ for steel. For the high E string, $B$ is $1.3 \times 10^{-5}$, and its tenth mode is sharp by less than a tenth of a percent. The ear cannot tell. For a plain steel low E string of $\qty{0.995}{mm}$ at $\qty{70}{N}$, $B$ is $3.2 \times 10^{-3}$, and the tenth mode is sharp by 15 percent. The harmonics no longer fit one note, and the string sounds dull and out of tune with itself. @fig:mus-stiff compares the two. Winding keeps $d$ of the core small, and $B$ goes as $d^4$. Piano strings are thick and short at the top, and piano tuners stretch their octaves a little to match the sharp harmonics.

::: figure fig:mus-stiff {fig=b1-09-stiff width=0.7}
The frequency of mode $n$ over $n f_1$ for two steel strings of $\qty{650}{mm}$, from @eq:mus-stiff. The plain high E string stays on the line at 1. A plain steel wire of $\qty{0.995}{mm}$ tuned to low E has modes that climb above it.
:::

::: check chk:mus-strings
1. The A string of a guitar of $\qty{650}{mm}$ is tuned to $\qty{110}{Hz}$. Find the speed of a wave on it.
2. A string is tightened from $\qty{60}{N}$ to $\qty{70}{N}$. By what factor does its pitch rise?
3. Where must you press the A string to play $\qty{220}{Hz}$, and why does this place not depend on the tension?
:::
