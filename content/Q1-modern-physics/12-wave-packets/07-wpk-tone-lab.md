---
title: "Lab: short tones and narrow slits"
---

The width relation of Section 2 is a property of all waves, not only of matter waves. In this lab you measure it twice at home. A short burst of sound has a wide spectrum, and a narrow slit spreads a laser beam. In both cases the product of the two widths stays fixed while each width changes by a factor of 40 or 4. Shull's neutrons in Section 6 obey the same rule as the light.

## Two trades

A tone of frequency $f_0$ switched on for a time $T$ and then off is a burst with a rectangular envelope. By the transform of a rectangle in M2 (@eq:fou-rect; @sec:fou-bursts), its power spectrum is
$$
P(f) = P_0\left(\frac{\sin u}{u}\right)^2, \qquad u = \pi(f - f_0)T.
$$ {#eq:wpk-burst-spectrum}
This is the shape of @eq:wpk-slit-pattern, with $f - f_0$ in place of $\theta$ and $T$ in place of $a/\lambda$. The peak has its first zeros at $f_0 \pm 1/T$, and its full width at half height is
$$
\Delta f = \frac{0.886}{T}.
$$ {#eq:wpk-burst-width}
The rule needs a burst of many cycles, $f_0T \gg 1$, and sharp edges. A burst of $\qty{1000}{Hz}$ that lasts $\qty{10}{ms}$ holds 10 cycles and has $\Delta f = \qty{89}{Hz}$. One of $\qty{200}{ms}$ has $\Delta f = \qty{4.4}{Hz}$.

A burst of light behaves in the same way. With $E = hf$, a burst of length $T$ has photons whose energies spread by $\Delta E = 0.886\,h/T$. This is the rule of energy and time behind the natural linewidth of Section 5 (@eq:wpk-linewidth), for a rectangular burst in place of a decay.

For the slit, the dark places on a wall at the distance $L$ lie at $y_n = n\lambda L/a$ (@eq:dbw-hair-minima). The dark places of the orders $-3$ and $3$ are
$$
D_3 = \frac{6\lambda L}{a}
$$ {#eq:wpk-lab-d3}
apart. A photon that reaches the first dark place has the sideways momentum $p_{y,1} = p\,y_1/L = h/a$, by @eq:wpk-slit. So the product $a\,p_{y,1}/h = a D_3/(6\lambda L)$ should be 1 for every slit. Three conditions apply, as in @lab:dbw-hair-mesh: a beam wider than the slit, a wall in the far field, $L \gg a^2/\lambda$, and small angles. A slit of $\qty{0.40}{mm}$ in red light has $a^2/\lambda = \qty{0.25}{m}$, and the wall is $\qty{2}{m}$ away.

## The lab

::: lab lab:wpk-tone-bursts (Short tones and narrow slits) {kind=home kit=phone}
*Goal.* Measure the width of the spectrum of tone bursts from $\qty{5}{ms}$ to $\qty{200}{ms}$ long, and the spread of a laser beam behind slits from $\qty{0.10}{mm}$ to $\qty{0.40}{mm}$ wide. Show that the product of the two widths is the same for every burst and for every slit.

*Kit.* A phone with a sound recorder, or with phyphox [@staacks2018]. A computer with a speaker and the free audio program Audacity. A red laser pointer, class 2, below $\qty{1}{mW}$, with its wavelength on the label, here $(650 \pm 10)\ \mathrm{nm}$. Two single-edged razor blades with a metal back. A card with a window about $\qty{10}{mm}$ by $\qty{20}{mm}$, a pack of printer paper of $\qty{80}{g/m^2}$, adhesive tape, a rubber band and a pile of books. A sheet of white paper on a wall, a ruler of $\qty{30}{cm}$, a tape measure and a sharp pencil.

*Set-up.* For the sound, make a file in Audacity with six bursts of a sine of $\qty{1000}{Hz}$, $\qty{5}{ms}$, 10, 20, 50, 100 and $\qty{200}{ms}$ long, each followed by $\qty{3}{s}$ of silence. Place the phone $\qty{30}{cm}$ from the speaker, @fig:wpk-lab-setup (a). For the light, measure the thickness of 100 sheets of the paper with the ruler, about $\qty{10}{mm}$, so one sheet is about $\qty{0.10}{mm}$. Lay the two blades on the card over the window, edges facing, with a strip of one sheet between them at each end. Tape the blades down and pull the strips out. This gives a slit $\qty{0.10}{mm}$ wide. Make three more cards with 2, 3 and 4 sheets. Lay the pointer on the books and measure $\qty{2.00}{m}$ from the slit to the paper, @fig:wpk-lab-setup (b).

::: figure fig:wpk-lab-setup {fig=q1-12-lab-setup width=1 alt="Two panels, not to scale. Panel a: a laptop at the left, labelled computer, with a speaker, from which three short arcs spread to the right towards a phone standing upright, labelled phone. A dimension line between them is marked 30 cm. Panel b: a laser pointer lies on a pile of books at the left. Its beam goes to the right through a card that holds two razor blades with a narrow gap between them, drawn as an inset seen along the beam. Behind the card the beam spreads into a fan that reaches a sheet of paper on a wall at the right. A dimension line from the card to the wall is marked L equals 2.00 m."}
The set-up of the lab, not to scale. (a) The computer plays the tone bursts, and the phone $\qty{30}{cm}$ away records them. (b) The laser beam passes a slit between two razor blades and spreads on a wall at $L = \qty{2.00}{m}$. The inset shows the card seen along the beam.
:::

*Steps.*

1. Close the windows and doors, and start the recording on the phone. Play the file once at a moderate volume.
2. Copy the recording to the computer and open it in Audacity. Select $\qty{2}{s}$ of the recording with one burst in the middle.
3. Open Analyze, Plot Spectrum. Choose the Hann window, the size 65 536 and a linear frequency axis. The bins are then $\qty{0.67}{Hz}$ apart at a sample rate of 44 100 per second (@eq:fou-bin).
4. Read the frequency of the peak and its level in decibels. Move the cursor to the two frequencies where the level is 3 dB below the peak, and call them LOW and HIGH. Half the power is 3 dB below.
5. Repeat for the other five bursts.
6. Darken the room. Put the card with one sheet in the beam and turn it until the pattern spreads at right angles to the blades.
7. Mark the middles of the third dark places on both sides of the bright middle, and read them on the ruler as LEFT and RIGHT.
8. Repeat for the cards with 2, 3 and 4 sheets.

*Analysis.* For each burst, $\Delta f = \text{HIGH} - \text{LOW}$. By @eq:wpk-burst-width, $\Delta f$ is proportional to $1/T$. Fit a straight line through zero to $\Delta f$ against $1/T$ (math3:P2, Chapter 10); its slope should be 0.886. For each slit, $D_3 = \text{RIGHT} - \text{LEFT}$. Take the nominal width $a$ from the number of sheets and fit a line through zero to $D_3$ against $1/a$. By @eq:wpk-lab-d3 its slope is $6\lambda L$. Compute also $aD_3/(6\lambda L)$ for each slit.

*A sample record.* The readings in @tbl:wpk-lab-bursts and @tbl:wpk-lab-slits are simulated, not measured. The model for the sound has the widths of @eq:wpk-burst-width and a random error on each reading of $\qty{0.3}{Hz}$ plus 1 percent of the half width, read to $\qty{1}{Hz}$. The model for the light has true widths of 0.104, 0.196, 0.305 and $\qty{0.394}{mm}$, since paper strips are not exact spacers. It has $\lambda = \qty{650}{nm}$, $L = \qty{2.000}{m}$, the middle of the pattern at $\qty{150.4}{mm}$ on the ruler and a random error of $\qty{0.6}{mm}$ on each mark, read to $\qty{1}{mm}$. Take your own readings and use your own numbers.

| $T$ (ms) | LOW (Hz) | HIGH (Hz) | $\Delta f$ (Hz) | $T\,\Delta f$ |
| --- | --- | --- | --- | --- |
| 5 | 912 | 1089 | 177 | 0.885 |
| 10 | 955 | 1044 | 89 | 0.890 |
| 20 | 978 | 1023 | 45 | 0.900 |
| 50 | 991 | 1009 | 18 | 0.900 |
| 100 | 995 | 1005 | 10 | 1.000 |
| 200 | 998 | 1002 | 4 | 0.800 |

: A simulated record of the tone bursts: the two frequencies 3 dB below the peak and their difference. The readings come from a model, not from a real kit. {#tbl:wpk-lab-bursts}

| Sheets | $a$ (mm) | LEFT (mm) | RIGHT (mm) | $D_3$ (mm) | $aD_3/(6\lambda L)$ |
| --- | --- | --- | --- | --- | --- |
| 1 | 0.10 | 113 | 188 | 75 | 0.962 |
| 2 | 0.20 | 132 | 171 | 39 | 1.000 |
| 3 | 0.30 | 137 | 165 | 28 | 1.077 |
| 4 | 0.40 | 141 | 161 | 20 | 1.026 |

: A simulated record of the slits: the nominal width from the number of sheets and the readings of the third dark places on both sides. The readings come from a model, not from a real kit. {#tbl:wpk-lab-slits}

*Results.* The spectra of three of the bursts in @fig:wpk-lab-bursts show the trade: ten times longer, ten times narrower. The line through zero for the sound has the slope $0.887 \pm 0.003$, @fig:wpk-lab-fits (a), where the error is the standard error from the scatter. A rectangular burst should give 0.886. The products $T\,\Delta f$ of the two longest bursts stray furthest, because a reading to $\qty{1}{Hz}$ is a large part of a width of 4 or $\qty{10}{Hz}$. The fit weights the wide spectra most, which are read with the smallest relative error.

::: figure fig:wpk-lab-bursts {fig=q1-12-lab-bursts width=1 alt="Two graphs. Graph a: three short bursts of a sine wave against the time in milliseconds, from minus 110 to 110, stacked one above the other and labelled 10 ms, 50 ms and 200 ms. The 200 ms burst nearly fills the axis. Graph b: the power, scaled to 1 at the peak, against the frequency in hertz, from 900 to 1100. Three peaks at 1000 hertz: a wide one labelled 10 ms with zeros at 900 and 1100, a narrower one labelled 50 ms, and a very narrow one labelled 200 ms. A dashed horizontal line at one half crosses all three."}
Simulated tone bursts of $\qty{1000}{Hz}$ and their spectra, from a model, not from a real kit. (a) The bursts of 10, 50 and $\qty{200}{ms}$, with the oscillation drawn ten times slower than it is. (b) Their power spectra, @eq:wpk-burst-spectrum, each scaled to 1 at its peak. The dashed line at half the peak power, 3 dB below the peak, meets each peak at LOW and HIGH.
:::

For the light the line has the slope $S = (7.64 \pm 0.15)\ \mathrm{mm^2}$, @fig:wpk-lab-fits (b). Then $\lambda = S/(6L) = (637 \pm 13)\ \mathrm{nm}$, which agrees with the label within the two errors. The four products $aD_3/(6\lambda L)$ scatter by about 5 percent. The readings explain only a part of it: 1 percent for the slit of one sheet and 4 percent for the slit of four. The rest comes from the strips of paper, which set each width only to about 5 percent. Their mean is $1.016$ with a standard error of $0.024$. With the error of 1.5 percent in $\lambda$, which is common to all four, $a\,p_{y,1} = (1.02 \pm 0.03)\,h$.

::: figure fig:wpk-lab-fits {fig=q1-12-lab-fits width=1 alt="Two graphs. Graph a: the width delta f in hertz, from 0 to 200, against 1 over T in 1 over seconds, from 0 to 220. Six dots lie close to a straight line through the origin, the highest at 200 and 177 hertz. Graph b: the distance D3 in millimetres, from 0 to 90, against 1 over a in 1 over millimetres, from 0 to 11. Four dots lie close to a straight line through the origin, the highest at 10 and 75."}
The fits of the simulated records, from a model, not from a real kit. (a) The width of the spectrum against $1/T$, with the line through zero of slope 0.887. (b) The distance between the third dark places against $1/a$, with the line through zero of slope $\qty{7.64}{mm^2}$.
:::

*Doubts.* A speaker does not stop at once. It rings for about a millisecond, which lengthens the shortest burst and narrows its spectrum. Echoes from the walls lengthen every burst, and they are weaker close to the speaker. The longest bursts are limited by the reading to $\qty{1}{Hz}$ and by the bins of $\qty{0.67}{Hz}$. For the light, the strips of paper differ in thickness, and the blades may not be parallel. The edges of a razor blade are straight to a few micrometres, far better than needed. The label of the pointer gives the largest common error.

*Your record.* Make the two tables and the two plots with your own readings. Then make a burst whose loudness rises and falls in a Gaussian, with Audacity's envelope tool. Does its spectrum have side peaks?

::: safety
Never look into the laser beam, and never point it at a person or an animal. The blades can reflect the beam: keep your eyes above its height and look only at the wall. Use a pointer of class 2, below $\qty{1}{mW}$. Hold the razor blades only by their metal backs, and keep them in their cover when they are not taped to a card. Play the bursts at a moderate volume, never with earphones.
:::
:::

::: check chk:wpk-tone-bursts
1. A burst of $\qty{1000}{Hz}$ lasts $\qty{25}{ms}$. What width of its spectrum at half height do you expect?
2. Why does the analysis fit a line through zero instead of averaging the products $T\,\Delta f$?
3. A slit of four sheets gives $D_3 = \qty{20}{mm}$. What do you expect for a slit of eight sheets?
:::
